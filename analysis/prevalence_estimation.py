"""
Capture-recapture and prevalence estimation for the National Cargo Theft
Data Collection Program.

Implements the estimation methodology from docs/methodology.md:
    - Section VI.4: Capture-recapture for the dark figure
    - Section VI.7: Variance estimation and confidence intervals
    - Appendix A: Lincoln-Petersen and Chapman estimators

The four data sources used in the capture-recapture model are:
    A — NIBRS (law enforcement)
    B — Carrier Survey
    C — Insurance Claims
    D — Industry Databases (CargoNet, Overhaul, NICB)

References:
    - Methodology: docs/methodology.md, Sections VI.4, VI.7, Appendix A
    - Schema: schemas/incident_schema.json (source field, deduplication)
    - Data Dictionary: schemas/data_dictionary.md (Appendix A — Deduplication Strategy)
"""

from __future__ import annotations

import argparse
import itertools
import logging
from typing import Any

import numpy as np
import pandas as pd
from scipy import stats
from scipy.optimize import minimize

logger = logging.getLogger(__name__)

# ---------------------------------------------------------------------------
# Two-source estimators (Methodology Appendix A)
# ---------------------------------------------------------------------------


def lincoln_petersen(n1: int, n2: int, m12: int) -> float:
    """Classic Lincoln-Petersen two-source capture-recapture estimator.

    Estimates the total population size N from two independent samples.

    Formula (Methodology Appendix A):
        N̂ = (n₁ · n₂) / m₁₂

    Parameters
    ----------
    n1 : int
        Number of incidents captured by source 1.
    n2 : int
        Number of incidents captured by source 2.
    m12 : int
        Number of incidents captured by *both* sources (overlap).

    Returns
    -------
    float
        Estimated total population size.

    Raises
    ------
    ValueError
        If m12 is zero (no overlap makes estimation impossible).

    Notes
    -----
    This estimator is biased upward when the overlap *m₁₂* is small.
    Prefer :func:`chapman_estimator` for bias-corrected estimates.
    """
    if m12 == 0:
        raise ValueError(
            "Lincoln-Petersen requires m12 > 0 (at least one overlapping incident). "
            "Zero overlap means the sources may not be sampling the same population."
        )
    return (n1 * n2) / m12


def chapman_estimator(n1: int, n2: int, m12: int) -> float:
    """Chapman bias-corrected two-source capture-recapture estimator.

    A less-biased alternative to Lincoln-Petersen, especially when the
    overlap count *m₁₂* is small.

    Formula (Methodology Appendix A):
        N̂_c = ((n₁+1)(n₂+1) / (m₁₂+1)) − 1

    Parameters
    ----------
    n1 : int
        Number of incidents captured by source 1.
    n2 : int
        Number of incidents captured by source 2.
    m12 : int
        Number of incidents captured by *both* sources.

    Returns
    -------
    float
        Bias-corrected estimated total population size.
    """
    return ((n1 + 1) * (n2 + 1) / (m12 + 1)) - 1


def chapman_variance(n1: int, n2: int, m12: int) -> float:
    """Approximate variance of the Chapman estimator.

    Parameters
    ----------
    n1, n2, m12 : int
        Same as :func:`chapman_estimator`.

    Returns
    -------
    float
        Estimated variance of N̂_c.
    """
    numerator = (n1 + 1) * (n2 + 1) * (n1 - m12) * (n2 - m12)
    denominator = (m12 + 1) ** 2 * (m12 + 2)
    return numerator / denominator


def two_source_estimate(
    n1: int,
    n2: int,
    m12: int,
    *,
    alpha: float = 0.10,
) -> dict[str, Any]:
    """Compute two-source capture-recapture estimates with confidence interval.

    Uses the Chapman estimator for the point estimate and a normal
    approximation for the confidence interval.

    Parameters
    ----------
    n1 : int
        Count in source 1.
    n2 : int
        Count in source 2.
    m12 : int
        Overlap count.
    alpha : float, default 0.10
        Significance level for the confidence interval (default 90% CI,
        consistent with federal statistical practice per Methodology
        Section VI.7).

    Returns
    -------
    dict
        Keys: ``n_hat_lp`` (Lincoln-Petersen), ``n_hat_chapman``,
        ``variance``, ``se``, ``ci_lower``, ``ci_upper``, ``ci_level``,
        ``dark_figure_ratio``.
    """
    n_lp = lincoln_petersen(n1, n2, m12)
    n_chap = chapman_estimator(n1, n2, m12)
    var_chap = chapman_variance(n1, n2, m12)
    se = np.sqrt(var_chap)
    z = stats.norm.ppf(1 - alpha / 2)
    observed = n1 + n2 - m12  # unique observed incidents

    return {
        "n_hat_lp": n_lp,
        "n_hat_chapman": n_chap,
        "variance": var_chap,
        "se": se,
        "ci_lower": max(observed, n_chap - z * se),
        "ci_upper": n_chap + z * se,
        "ci_level": 1 - alpha,
        "observed_unique": observed,
        "dark_figure_ratio": n_chap / observed if observed > 0 else np.nan,
    }


# ---------------------------------------------------------------------------
# Four-source log-linear model (Methodology Section VI.4)
# ---------------------------------------------------------------------------


def build_contingency_table(
    df: pd.DataFrame,
    source_columns: dict[str, str],
) -> pd.DataFrame:
    """Build a 2⁴ contingency table indicating presence/absence in each source.

    Parameters
    ----------
    df : pd.DataFrame
        Deduplicated incident-level DataFrame.  Each row is a *unique incident*
        with boolean columns indicating whether it appeared in each source.
    source_columns : dict[str, str]
        Mapping of source label to boolean column name in *df*.
        Example: ``{"A_nibrs": "in_nibrs", "B_survey": "in_survey",
        "C_insurance": "in_insurance", "D_industry": "in_industry"}``.

    Returns
    -------
    pd.DataFrame
        One row per cell of the 2⁴ table, with columns for each source
        (0/1) and ``count``.  The (0,0,0,0) cell is excluded (unobserved).
    """
    labels = list(source_columns.keys())
    cols = list(source_columns.values())

    # Ensure boolean
    for c in cols:
        df[c] = df[c].astype(bool).astype(int)

    grouped = df.groupby(cols).size().reset_index(name="count")
    grouped.columns = labels + ["count"]

    # Remove the all-zero row if present (unobserved — that's what we estimate)
    all_zero_mask = (grouped[labels] == 0).all(axis=1)
    table = grouped[~all_zero_mask].copy()

    return table


def _loglinear_expected(params: np.ndarray, design: np.ndarray) -> np.ndarray:
    """Compute expected cell counts from log-linear parameters."""
    return np.exp(design @ params)


def fit_loglinear_model(
    contingency: pd.DataFrame,
    source_labels: list[str],
    *,
    interactions: list[tuple[int, ...]] | None = None,
    max_order: int = 2,
) -> dict[str, Any]:
    """Fit a log-linear model to the contingency table and estimate N.

    Implements the four-source log-linear approach from Methodology
    Section VI.4:

        log(m_S) = λ₀ + Σⱼ λⱼ · xⱼ + Σⱼ<k λⱼₖ · xⱼ · xₖ + …

    Parameters
    ----------
    contingency : pd.DataFrame
        Output of :func:`build_contingency_table`.  Must have columns for
        each source (0/1 values) and a ``count`` column.
    source_labels : list[str]
        Column names for the four source indicators.
    interactions : list[tuple[int, ...]], optional
        Specific interaction terms to include.  Each tuple contains indices
        (0-based) of the sources in the interaction.  If *None*, all
        pairwise interactions are included (default).
    max_order : int, default 2
        Maximum interaction order when ``interactions`` is None.

    Returns
    -------
    dict
        Keys: ``n_hat`` (estimated total), ``n_observed``, ``n_unobserved``,
        ``aic``, ``bic``, ``params``, ``dark_figure_ratio``.
    """
    counts = contingency["count"].values.astype(float)
    sources = contingency[source_labels].values.astype(float)
    n_cells = len(counts)
    n_sources = len(source_labels)

    # Build design matrix: intercept + main effects + interactions
    design_columns = [np.ones(n_cells)]  # intercept
    col_names = ["intercept"]

    # Main effects
    for j in range(n_sources):
        design_columns.append(sources[:, j])
        col_names.append(source_labels[j])

    # Interactions
    if interactions is None:
        interactions = []
        for order in range(2, max_order + 1):
            for combo in itertools.combinations(range(n_sources), order):
                interactions.append(combo)

    for combo in interactions:
        col = np.ones(n_cells)
        for j in combo:
            col *= sources[:, j]
        design_columns.append(col)
        col_names.append("x".join(source_labels[j] for j in combo))

    design = np.column_stack(design_columns)

    # Fit via Poisson regression (minimize negative log-likelihood)
    def neg_loglik(params: np.ndarray) -> float:
        mu = _loglinear_expected(params, design)
        mu = np.maximum(mu, 1e-10)
        # Poisson log-likelihood: Σ(y·log(μ) - μ - log(y!))
        return -np.sum(counts * np.log(mu) - mu)

    p0 = np.zeros(design.shape[1])
    p0[0] = np.log(np.mean(counts))

    result = minimize(neg_loglik, p0, method="L-BFGS-B")
    params = result.x

    # Estimate unobserved cell (all sources = 0)
    unobserved_design = np.zeros((1, design.shape[1]))
    unobserved_design[0, 0] = 1.0  # intercept only
    n_unobserved = float(_loglinear_expected(params, unobserved_design)[0])

    n_observed = int(counts.sum())
    n_hat = n_observed + n_unobserved
    n_params = design.shape[1]

    # AIC and BIC (Methodology Section VI.4)
    loglik = -neg_loglik(params)
    aic = 2 * n_params - 2 * loglik
    bic = n_params * np.log(n_cells) - 2 * loglik

    return {
        "n_hat": n_hat,
        "n_observed": n_observed,
        "n_unobserved": n_unobserved,
        "aic": aic,
        "bic": bic,
        "params": dict(zip(col_names, params)),
        "dark_figure_ratio": n_hat / n_observed if n_observed > 0 else np.nan,
    }


# ---------------------------------------------------------------------------
# Bootstrap confidence intervals (Methodology Section VI.7)
# ---------------------------------------------------------------------------


def bootstrap_capture_recapture(
    contingency: pd.DataFrame,
    source_labels: list[str],
    *,
    B: int = 1000,
    alpha: float = 0.10,
    interactions: list[tuple[int, ...]] | None = None,
    seed: int | None = 42,
) -> dict[str, Any]:
    """Bootstrap confidence interval for the four-source CR estimate.

    Resamples the observed data, re-estimates the log-linear model, and
    produces a percentile-based confidence interval (Methodology
    Section VI.7).

    Parameters
    ----------
    contingency : pd.DataFrame
        Output of :func:`build_contingency_table`.
    source_labels : list[str]
        Column names for source indicators.
    B : int, default 1000
        Number of bootstrap resamples.
    alpha : float, default 0.10
        Significance level (default 90% CI per federal practice).
    interactions : list[tuple[int, ...]], optional
        Passed to :func:`fit_loglinear_model`.
    seed : int, optional
        Random seed for reproducibility.

    Returns
    -------
    dict
        Keys: ``n_hat`` (point estimate), ``bootstrap_estimates`` (array),
        ``ci_lower``, ``ci_upper``, ``ci_level``, ``se_bootstrap``.
    """
    rng = np.random.default_rng(seed)

    # Point estimate
    base_result = fit_loglinear_model(
        contingency, source_labels, interactions=interactions
    )
    n_hat = base_result["n_hat"]

    # Expand contingency to individual-level records for resampling
    rows = []
    for _, row in contingency.iterrows():
        count = int(row["count"])
        record = row[source_labels].values
        for _ in range(count):
            rows.append(record)
    data_array = np.array(rows)
    n_obs = len(data_array)

    bootstrap_estimates: list[float] = []
    for b in range(B):
        # Resample with replacement
        indices = rng.choice(n_obs, size=n_obs, replace=True)
        resampled = data_array[indices]

        # Rebuild contingency
        boot_df = pd.DataFrame(resampled, columns=source_labels)
        boot_grouped = boot_df.groupby(source_labels).size().reset_index(name="count")

        try:
            boot_result = fit_loglinear_model(
                boot_grouped, source_labels, interactions=interactions
            )
            bootstrap_estimates.append(boot_result["n_hat"])
        except Exception:
            # Skip failed bootstrap iterations
            continue

    boot_arr = np.array(bootstrap_estimates)
    lo = np.percentile(boot_arr, 100 * alpha / 2)
    hi = np.percentile(boot_arr, 100 * (1 - alpha / 2))

    return {
        "n_hat": n_hat,
        "bootstrap_estimates": boot_arr,
        "ci_lower": lo,
        "ci_upper": hi,
        "ci_level": 1 - alpha,
        "se_bootstrap": float(np.std(boot_arr, ddof=1)),
        "n_bootstrap_valid": len(boot_arr),
        "dark_figure_ratio": base_result["dark_figure_ratio"],
    }


# ---------------------------------------------------------------------------
# Stratified analysis
# ---------------------------------------------------------------------------


def stratified_capture_recapture(
    df: pd.DataFrame,
    source_columns: dict[str, str],
    stratify_by: str,
    *,
    B: int = 1000,
    alpha: float = 0.10,
    min_cell_count: int = 5,
) -> pd.DataFrame:
    """Run capture-recapture separately within strata.

    Stratification relaxes the homogeneous detection probability assumption
    (Methodology Section VI.4, Assumption 4) by allowing detection
    probabilities to vary across theft types, value ranges, or regions.

    Parameters
    ----------
    df : pd.DataFrame
        Incident-level DataFrame with source indicator columns and the
        stratification variable.
    source_columns : dict[str, str]
        Mapping of source label → boolean column name.
    stratify_by : str
        Column name to stratify on (e.g., ``theft_theft_type``,
        ``value_range``, ``location_state``).
    B : int, default 1000
        Bootstrap resamples per stratum.
    alpha : float, default 0.10
        CI significance level.
    min_cell_count : int, default 5
        Minimum observed incidents in a stratum.  Strata below this
        threshold are skipped (unreliable estimates).

    Returns
    -------
    pd.DataFrame
        One row per stratum with columns: stratum, n_observed, n_hat,
        ci_lower, ci_upper, dark_figure_ratio.
    """
    source_labels = list(source_columns.keys())
    results: list[dict[str, Any]] = []

    for stratum_val, group in df.groupby(stratify_by, observed=True):
        if len(group) < min_cell_count:
            logger.info(
                "Skipping stratum %s=%s (n=%d < %d)",
                stratify_by, stratum_val, len(group), min_cell_count,
            )
            continue

        contingency = build_contingency_table(group.copy(), source_columns)
        try:
            boot = bootstrap_capture_recapture(
                contingency, source_labels, B=B, alpha=alpha,
            )
            results.append({
                "stratum": stratum_val,
                "n_observed": int(contingency["count"].sum()),
                "n_hat": boot["n_hat"],
                "ci_lower": boot["ci_lower"],
                "ci_upper": boot["ci_upper"],
                "se": boot["se_bootstrap"],
                "dark_figure_ratio": boot["dark_figure_ratio"],
            })
        except Exception as exc:
            logger.warning("CR failed for %s=%s: %s", stratify_by, stratum_val, exc)

    return pd.DataFrame(results)


# ---------------------------------------------------------------------------
# Dark figure computation
# ---------------------------------------------------------------------------


def compute_dark_figure(
    estimated_total: float,
    reported_total: int,
) -> dict[str, float]:
    """Compute the dark figure of cargo crime.

    The dark figure is the proportion of cargo theft incidents *not* reported
    to any existing data source (Methodology Section I.3, Objective 3).

    Parameters
    ----------
    estimated_total : float
        Estimated total incidents from capture-recapture.
    reported_total : int
        Total unique incidents observed across all sources.

    Returns
    -------
    dict
        Keys: ``dark_figure_ratio`` (estimated / reported),
        ``dark_figure_count`` (estimated unreported),
        ``reporting_rate`` (reported / estimated as pct).
    """
    if reported_total <= 0:
        return {
            "dark_figure_ratio": np.nan,
            "dark_figure_count": np.nan,
            "reporting_rate": np.nan,
        }

    unreported = estimated_total - reported_total
    return {
        "dark_figure_ratio": estimated_total / reported_total,
        "dark_figure_count": max(0, unreported),
        "reporting_rate": (reported_total / estimated_total) * 100 if estimated_total > 0 else np.nan,
    }


# ---------------------------------------------------------------------------
# Source overlap analysis
# ---------------------------------------------------------------------------


def compute_source_overlaps(
    df: pd.DataFrame,
    source_columns: dict[str, str],
) -> pd.DataFrame:
    """Compute pairwise overlap counts between data sources.

    Useful for understanding source independence (or lack thereof) and
    informing log-linear model specification (Methodology Section VI.4,
    Assumption 2).

    Parameters
    ----------
    df : pd.DataFrame
        Incident-level DataFrame with boolean source indicator columns.
    source_columns : dict[str, str]
        Mapping of source label → boolean column name.

    Returns
    -------
    pd.DataFrame
        Symmetric matrix of pairwise overlap counts.
    """
    labels = list(source_columns.keys())
    cols = list(source_columns.values())
    n = len(labels)

    overlap = np.zeros((n, n), dtype=int)
    for i in range(n):
        for j in range(n):
            mask_i = df[cols[i]].astype(bool)
            mask_j = df[cols[j]].astype(bool)
            overlap[i, j] = int((mask_i & mask_j).sum())

    return pd.DataFrame(overlap, index=labels, columns=labels)


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------


def main() -> None:
    """Command-line entry point for prevalence estimation.

    Demonstrates two-source capture-recapture with user-provided counts.
    For full four-source analysis, use the functions programmatically with
    incident-level data.
    """
    parser = argparse.ArgumentParser(
        description="Capture-recapture prevalence estimation for cargo theft."
    )
    subparsers = parser.add_subparsers(dest="command")

    # Two-source subcommand
    two_src = subparsers.add_parser(
        "two-source", help="Two-source Lincoln-Petersen / Chapman estimation"
    )
    two_src.add_argument("n1", type=int, help="Count in source 1")
    two_src.add_argument("n2", type=int, help="Count in source 2")
    two_src.add_argument("m12", type=int, help="Overlap count")
    two_src.add_argument("--alpha", type=float, default=0.10, help="CI significance level (default 0.10)")

    args = parser.parse_args()

    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

    if args.command == "two-source":
        result = two_source_estimate(args.n1, args.n2, args.m12, alpha=args.alpha)
        print("\n=== Two-Source Capture-Recapture ===")
        print(f"Source 1 count (n₁):       {args.n1:,}")
        print(f"Source 2 count (n₂):       {args.n2:,}")
        print(f"Overlap (m₁₂):             {args.m12:,}")
        print(f"Observed unique:           {result['observed_unique']:,}")
        print(f"Lincoln-Petersen N̂:        {result['n_hat_lp']:,.0f}")
        print(f"Chapman N̂_c:              {result['n_hat_chapman']:,.0f}")
        print(f"Standard error:            {result['se']:,.0f}")
        ci_pct = int(result["ci_level"] * 100)
        print(f"{ci_pct}% CI:                    [{result['ci_lower']:,.0f}, {result['ci_upper']:,.0f}]")
        print(f"Dark figure ratio:         {result['dark_figure_ratio']:.2f}x")
        dark = compute_dark_figure(result["n_hat_chapman"], result["observed_unique"])
        print(f"Estimated unreported:      {dark['dark_figure_count']:,.0f}")
        print(f"Reporting rate:            {dark['reporting_rate']:.1f}%")
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
