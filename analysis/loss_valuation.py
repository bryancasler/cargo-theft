"""
Loss estimation and cross-source value calibration for the National Cargo
Theft Data Collection Program.

Implements the valuation methodology from docs/methodology.md:
    - Section VI.2: Horvitz-Thompson weighted estimation
    - Section VI.5: Replacement cost standardization and cross-source calibration
    - Section VI.7: Variance estimation and confidence intervals

The core challenge is that different data sources report loss values on
different bases (wholesale, retail, replacement cost, insurance-assessed).
This module standardizes all values to a replacement cost basis and
produces weighted national loss estimates.

References:
    - Methodology: docs/methodology.md, Sections VI.2, VI.5, VI.7
    - Data Dictionary: schemas/data_dictionary.md, cargo_items[].valuation_method
    - Schema: schemas/incident_schema.json, total_estimated_loss
"""

from __future__ import annotations

import argparse
import logging
from typing import Any

import numpy as np
import pandas as pd
from scipy import stats

logger = logging.getLogger(__name__)

# ---------------------------------------------------------------------------
# Cross-source calibration factors (Methodology Section VI.5)
# ---------------------------------------------------------------------------

# Adjustment factors to convert source-specific valuations to replacement cost.
# Ranges from the methodology; midpoints used as defaults.
# These will be refined empirically from multi-source matched records.

SOURCE_CALIBRATION_FACTORS: dict[str, dict[str, float | str]] = {
    "nibrs": {
        "description": "Law enforcement estimate (conservative)",
        "factor_low": 1.15,
        "factor_high": 1.30,
        "factor_mid": 1.225,
    },
    "carrier_survey": {
        "description": "Self-reported estimate (varies)",
        "factor_low": 1.00,
        "factor_high": 1.00,
        "factor_mid": 1.00,  # Accept as reported
    },
    "insurance_claim": {
        "description": "Adjudicated claim value (may be capped by deductibles/limits)",
        "factor_low": 1.10,
        "factor_high": 1.25,
        "factor_mid": 1.175,
    },
    "voluntary_report": {
        "description": "Industry self-reported",
        "factor_low": 1.00,
        "factor_high": 1.00,
        "factor_mid": 1.00,  # Accept as reported
    },
    "industry_database": {
        "description": "CargoNet / industry-reported value",
        "factor_low": 1.00,
        "factor_high": 1.00,
        "factor_mid": 1.00,  # Accept as reported
    },
}


# ---------------------------------------------------------------------------
# Replacement cost standardization
# ---------------------------------------------------------------------------


def get_calibration_factor(
    source: str,
    *,
    use: str = "mid",
) -> float:
    """Look up the calibration factor for a given source.

    Parameters
    ----------
    source : str
        Data source (one of the five source types in the schema).
    use : str, default "mid"
        Which factor to return: ``"low"``, ``"mid"``, or ``"high"``.

    Returns
    -------
    float
        Multiplicative adjustment factor.

    Raises
    ------
    KeyError
        If *source* is not a recognized source type.
    """
    if source not in SOURCE_CALIBRATION_FACTORS:
        raise KeyError(
            f"Unknown source '{source}'. Valid sources: {list(SOURCE_CALIBRATION_FACTORS)}"
        )
    return SOURCE_CALIBRATION_FACTORS[source][f"factor_{use}"]


def standardize_to_replacement_cost(
    df: pd.DataFrame,
    *,
    value_col: str = "total_estimated_loss",
    source_col: str = "source",
    use: str = "mid",
    output_col: str = "replacement_cost_value",
) -> pd.DataFrame:
    """Standardize loss values to replacement cost basis.

    Applies source-specific calibration factors from Methodology Section VI.5
    to convert all loss values to a common replacement cost standard.

    Parameters
    ----------
    df : pd.DataFrame
        Incident DataFrame with loss values and source identifiers.
    value_col : str, default "total_estimated_loss"
        Column containing the raw loss value.
    source_col : str, default "source"
        Column containing the source type.
    use : str, default "mid"
        Calibration factor point: ``"low"``, ``"mid"``, or ``"high"``.
    output_col : str, default "replacement_cost_value"
        Name of the new standardized column.

    Returns
    -------
    pd.DataFrame
        Input DataFrame with an additional ``output_col`` column containing
        the calibrated replacement cost value.
    """
    df = df.copy()
    factors = df[source_col].map(
        lambda s: get_calibration_factor(str(s), use=use)
        if pd.notna(s) and str(s) in SOURCE_CALIBRATION_FACTORS
        else 1.0
    )
    df[output_col] = df[value_col] * factors
    df["calibration_factor_applied"] = factors

    logger.info(
        "Standardized %d values to replacement cost (factor=%s): "
        "raw total=$%,.0f → calibrated total=$%,.0f",
        df[value_col].notna().sum(),
        use,
        df[value_col].sum(),
        df[output_col].sum(),
    )
    return df


# ---------------------------------------------------------------------------
# Horvitz-Thompson weighted estimation (Methodology Section VI.2)
# ---------------------------------------------------------------------------


def horvitz_thompson_total(
    values: pd.Series,
    inclusion_probs: pd.Series,
) -> float:
    """Horvitz-Thompson estimator for a population total.

    Formula (Methodology Section VI.2, Appendix A):
        Ŷ_HT = Σᵢ∈s (yᵢ / πᵢ)

    Parameters
    ----------
    values : pd.Series
        Observed values (yᵢ) for sampled units.
    inclusion_probs : pd.Series
        Inclusion probabilities (πᵢ) for each sampled unit.
        Must be > 0 for all observations.

    Returns
    -------
    float
        Estimated population total.

    Raises
    ------
    ValueError
        If any inclusion probability is zero or negative.
    """
    if (inclusion_probs <= 0).any():
        raise ValueError("All inclusion probabilities must be > 0.")

    mask = values.notna() & inclusion_probs.notna()
    return float((values[mask] / inclusion_probs[mask]).sum())


def horvitz_thompson_variance(
    values: pd.Series,
    inclusion_probs: pd.Series,
) -> float:
    """Approximate variance of the Horvitz-Thompson estimator.

    Uses the Hájek approximation for with-replacement sampling:
        Var(Ŷ_HT) ≈ Σᵢ ((1 - πᵢ) / πᵢ²) · yᵢ²

    Parameters
    ----------
    values : pd.Series
        Observed values.
    inclusion_probs : pd.Series
        Inclusion probabilities.

    Returns
    -------
    float
        Estimated variance of Ŷ_HT.
    """
    mask = values.notna() & inclusion_probs.notna()
    y = values[mask]
    pi = inclusion_probs[mask]
    return float(((1 - pi) / pi**2 * y**2).sum())


def weighted_loss_estimate(
    df: pd.DataFrame,
    *,
    value_col: str = "replacement_cost_value",
    weight_col: str = "survey_weight",
    alpha: float = 0.10,
) -> dict[str, Any]:
    """Produce a weighted national loss estimate with confidence interval.

    Computes the Horvitz-Thompson total using survey weights (which are
    the inverse of inclusion probabilities, adjusted for nonresponse and
    calibrated per Methodology Section VI.3).

    Parameters
    ----------
    df : pd.DataFrame
        Survey-sourced incidents with calibrated values and weights.
    value_col : str, default "replacement_cost_value"
        Column with standardized loss values.
    weight_col : str, default "survey_weight"
        Column with survey weights (wᵢ = 1/πᵢ, adjusted).
    alpha : float, default 0.10
        Significance level for the confidence interval.

    Returns
    -------
    dict
        Keys: ``total_loss``, ``se``, ``ci_lower``, ``ci_upper``,
        ``ci_level``, ``n_incidents``, ``mean_loss``, ``median_loss``.
    """
    valid = df[[value_col, weight_col]].dropna()
    if valid.empty:
        return {
            "total_loss": 0.0, "se": np.nan, "ci_lower": np.nan,
            "ci_upper": np.nan, "ci_level": 1 - alpha, "n_incidents": 0,
            "mean_loss": np.nan, "median_loss": np.nan,
        }

    values = valid[value_col]
    weights = valid[weight_col]

    # Weighted total: Ŷ = Σ wᵢ · yᵢ
    total_loss = float((weights * values).sum())

    # Variance approximation
    weighted_n = float(weights.sum())
    weighted_mean = total_loss / weighted_n if weighted_n > 0 else 0
    residuals = values - weighted_mean
    variance = float((weights**2 * residuals**2).sum())
    se = np.sqrt(variance)

    z = stats.norm.ppf(1 - alpha / 2)

    return {
        "total_loss": total_loss,
        "se": se,
        "ci_lower": max(0, total_loss - z * se),
        "ci_upper": total_loss + z * se,
        "ci_level": 1 - alpha,
        "n_incidents": len(valid),
        "mean_loss": float(values.mean()),
        "median_loss": float(values.median()),
    }


# ---------------------------------------------------------------------------
# Loss breakdown analysis
# ---------------------------------------------------------------------------


def loss_by_group(
    df: pd.DataFrame,
    group_col: str,
    *,
    value_col: str = "replacement_cost_value",
) -> pd.DataFrame:
    """Compute loss statistics grouped by a categorical variable.

    Parameters
    ----------
    df : pd.DataFrame
        Incident DataFrame with calibrated loss values.
    group_col : str
        Column to group by (e.g., ``cargo_primary_category``,
        ``theft_theft_type``, ``theft_mode``).
    value_col : str, default "replacement_cost_value"
        Column with loss values.

    Returns
    -------
    pd.DataFrame
        One row per group with columns: group, n_incidents, total_loss,
        mean_loss, median_loss, pct_of_total.
    """
    valid = df[df[value_col].notna()].copy()
    if valid.empty:
        return pd.DataFrame()

    grand_total = valid[value_col].sum()

    grouped = (
        valid.groupby(group_col, observed=True)[value_col]
        .agg(["count", "sum", "mean", "median"])
        .reset_index()
    )
    grouped.columns = [group_col, "n_incidents", "total_loss", "mean_loss", "median_loss"]
    grouped["pct_of_total"] = (grouped["total_loss"] / grand_total * 100).round(2)
    grouped = grouped.sort_values("total_loss", ascending=False).reset_index(drop=True)

    return grouped


def loss_by_commodity(
    df: pd.DataFrame,
    *,
    value_col: str = "replacement_cost_value",
) -> pd.DataFrame:
    """Loss breakdown by commodity category.

    Parameters
    ----------
    df : pd.DataFrame
        Incident DataFrame.
    value_col : str
        Loss value column.

    Returns
    -------
    pd.DataFrame
        Loss statistics by ``cargo_primary_category``.
    """
    return loss_by_group(df, "cargo_primary_category", value_col=value_col)


def loss_by_theft_type(
    df: pd.DataFrame,
    *,
    value_col: str = "replacement_cost_value",
) -> pd.DataFrame:
    """Loss breakdown by theft type.

    Parameters
    ----------
    df : pd.DataFrame
        Incident DataFrame.
    value_col : str
        Loss value column.

    Returns
    -------
    pd.DataFrame
        Loss statistics by ``theft_theft_type``.
    """
    return loss_by_group(df, "theft_theft_type", value_col=value_col)


def loss_by_mode(
    df: pd.DataFrame,
    *,
    value_col: str = "replacement_cost_value",
) -> pd.DataFrame:
    """Loss breakdown by transportation mode.

    Parameters
    ----------
    df : pd.DataFrame
        Incident DataFrame.
    value_col : str
        Loss value column.

    Returns
    -------
    pd.DataFrame
        Loss statistics by ``theft_mode``.
    """
    return loss_by_group(df, "theft_mode", value_col=value_col)


# ---------------------------------------------------------------------------
# Sensitivity analysis
# ---------------------------------------------------------------------------


def calibration_sensitivity(
    df: pd.DataFrame,
    *,
    value_col: str = "total_estimated_loss",
    source_col: str = "source",
) -> pd.DataFrame:
    """Compute loss totals under low, mid, and high calibration scenarios.

    Useful for presenting the range of loss estimates arising from
    uncertainty in cross-source calibration factors (Methodology Section VI.5).

    Parameters
    ----------
    df : pd.DataFrame
        Incident DataFrame with raw loss values.
    value_col : str
        Column with raw (pre-calibration) values.
    source_col : str
        Column with source types.

    Returns
    -------
    pd.DataFrame
        One row per scenario (low, mid, high) with total_loss and pct_change
        relative to the raw (un-calibrated) total.
    """
    raw_total = df[value_col].sum()
    results = []

    for scenario in ("low", "mid", "high"):
        calibrated = standardize_to_replacement_cost(
            df, value_col=value_col, source_col=source_col, use=scenario,
        )
        cal_total = calibrated["replacement_cost_value"].sum()
        results.append({
            "scenario": scenario,
            "total_loss": cal_total,
            "pct_change_from_raw": ((cal_total - raw_total) / raw_total * 100)
            if raw_total > 0 else np.nan,
        })

    return pd.DataFrame(results)


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------


def main() -> None:
    """Command-line entry point for loss valuation analysis."""
    parser = argparse.ArgumentParser(
        description="Loss estimation and cross-source calibration for cargo theft."
    )
    parser.add_argument("data_path", help="Path to incident JSON/JSONL file")
    parser.add_argument("--schema", default=None, help="Path to incident_schema.json")
    parser.add_argument(
        "--calibration", choices=["low", "mid", "high"], default="mid",
        help="Calibration factor scenario (default: mid)",
    )
    parser.add_argument(
        "--sensitivity", action="store_true",
        help="Run sensitivity analysis across calibration scenarios",
    )
    args = parser.parse_args()

    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

    # Lazy import to avoid circular dependency
    from data_loader import load_and_prepare

    df = load_and_prepare(args.data_path, schema_path=args.schema)

    if args.sensitivity:
        print("\n=== Calibration Sensitivity Analysis ===")
        sens = calibration_sensitivity(df)
        print(sens.to_string(index=False))
        print()

    # Standardize
    df = standardize_to_replacement_cost(df, use=args.calibration)

    # Overall summary
    valid = df[df["replacement_cost_value"].notna()]
    print(f"\n=== Loss Valuation Summary (calibration={args.calibration}) ===")
    print(f"Incidents with loss values: {len(valid):,}")
    print(f"Total raw loss:             ${df['total_estimated_loss'].sum():,.0f}")
    print(f"Total calibrated loss:      ${valid['replacement_cost_value'].sum():,.0f}")
    print(f"Mean calibrated loss:       ${valid['replacement_cost_value'].mean():,.0f}")
    print(f"Median calibrated loss:     ${valid['replacement_cost_value'].median():,.0f}")

    # By commodity
    print("\n--- By Commodity Category ---")
    by_commodity = loss_by_commodity(df)
    if not by_commodity.empty:
        print(by_commodity.head(10).to_string(index=False))

    # By theft type
    print("\n--- By Theft Type ---")
    by_type = loss_by_theft_type(df)
    if not by_type.empty:
        print(by_type.to_string(index=False))

    # By mode
    print("\n--- By Transportation Mode ---")
    by_mode = loss_by_mode(df)
    if not by_mode.empty:
        print(by_mode.to_string(index=False))


if __name__ == "__main__":
    main()
