"""
Geographic analysis of cargo theft for the National Cargo Theft Data
Collection Program.

Implements state-level, regional, and sub-state geographic analysis from
docs/methodology.md:
    - Section VI.6: Small area estimation (Fay-Herriot models)
    - Section II.5: Geographic scope (50 states, DC, territories)
    - Section III.2: Regional stratification (West, Southwest, Southeast,
      Midwest, Northeast)

References:
    - Methodology: docs/methodology.md, Sections II.5, III.2, VI.6
    - Data Dictionary: schemas/data_dictionary.md, location fields
    - Schema: schemas/incident_schema.json, Location object
"""

from __future__ import annotations

import argparse
import logging
from pathlib import Path
from typing import Any

import matplotlib
matplotlib.use("Agg")  # Non-interactive backend for server/CI environments

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

logger = logging.getLogger(__name__)

# ---------------------------------------------------------------------------
# Regional definitions (Methodology Section III.2)
# ---------------------------------------------------------------------------

REGIONS: dict[str, list[str]] = {
    "West": ["AK", "CA", "CO", "HI", "ID", "MT", "NV", "OR", "UT", "WA", "WY"],
    "Southwest": ["AZ", "NM", "OK", "TX"],
    "Southeast": [
        "AL", "AR", "FL", "GA", "KY", "LA", "MS", "NC", "SC", "TN", "VA", "WV",
    ],
    "Midwest": [
        "IL", "IN", "IA", "KS", "MI", "MN", "MO", "NE", "ND", "OH", "SD", "WI",
    ],
    "Northeast": ["CT", "ME", "MA", "NH", "NJ", "NY", "PA", "RI", "VT"],
}

# Reverse lookup: state → region
STATE_TO_REGION: dict[str, str] = {}
for region, state_list in REGIONS.items():
    for st in state_list:
        STATE_TO_REGION[st] = region

# DC and territories default to nearest region or "Other"
STATE_TO_REGION.setdefault("DC", "Southeast")


def assign_region(state: str | None) -> str | None:
    """Map a two-letter state code to its survey region.

    Parameters
    ----------
    state : str or None
        Two-letter USPS state abbreviation.

    Returns
    -------
    str or None
        Region name, or None if the state code is unrecognized.
    """
    if state is None or pd.isna(state):
        return None
    return STATE_TO_REGION.get(str(state).upper())


# ---------------------------------------------------------------------------
# State-level analysis
# ---------------------------------------------------------------------------


def state_summary(
    df: pd.DataFrame,
    *,
    value_col: str = "total_estimated_loss",
    state_col: str = "location_state",
) -> pd.DataFrame:
    """Compute state-level incident counts and loss totals.

    Parameters
    ----------
    df : pd.DataFrame
        Incident DataFrame (output of ``data_loader.incidents_to_dataframe``).
    value_col : str
        Column with loss values.
    state_col : str
        Column with two-letter state codes.

    Returns
    -------
    pd.DataFrame
        One row per state with columns: state, n_incidents, total_loss,
        mean_loss, median_loss, pct_of_incidents, pct_of_loss, region.
    """
    grouped = (
        df.groupby(state_col, observed=True)
        .agg(
            n_incidents=(state_col, "size"),
            total_loss=(value_col, "sum"),
            mean_loss=(value_col, "mean"),
            median_loss=(value_col, "median"),
        )
        .reset_index()
        .rename(columns={state_col: "state"})
    )

    total_incidents = grouped["n_incidents"].sum()
    total_loss = grouped["total_loss"].sum()
    grouped["pct_of_incidents"] = (grouped["n_incidents"] / total_incidents * 100).round(2)
    grouped["pct_of_loss"] = (grouped["total_loss"] / total_loss * 100).round(2) if total_loss > 0 else 0.0
    grouped["region"] = grouped["state"].map(assign_region)
    grouped = grouped.sort_values("n_incidents", ascending=False).reset_index(drop=True)

    return grouped


def top_states(
    df: pd.DataFrame,
    n: int = 10,
    *,
    by: str = "n_incidents",
    **kwargs: Any,
) -> pd.DataFrame:
    """Return the top *n* states by incident count or loss value.

    Parameters
    ----------
    df : pd.DataFrame
        Incident DataFrame.
    n : int, default 10
        Number of top states to return.
    by : str, default "n_incidents"
        Sort column: ``"n_incidents"`` or ``"total_loss"``.
    **kwargs
        Passed to :func:`state_summary`.

    Returns
    -------
    pd.DataFrame
        Top *n* states.
    """
    summary = state_summary(df, **kwargs)
    return summary.sort_values(by, ascending=False).head(n).reset_index(drop=True)


# ---------------------------------------------------------------------------
# Regional aggregation
# ---------------------------------------------------------------------------


def regional_summary(
    df: pd.DataFrame,
    *,
    value_col: str = "total_estimated_loss",
    state_col: str = "location_state",
) -> pd.DataFrame:
    """Aggregate incident counts and losses by survey region.

    Uses the five-region definition from Methodology Section III.2.

    Parameters
    ----------
    df : pd.DataFrame
        Incident DataFrame.
    value_col : str
        Loss value column.
    state_col : str
        State code column.

    Returns
    -------
    pd.DataFrame
        One row per region with counts, losses, means, and percentages.
    """
    df = df.copy()
    df["region"] = df[state_col].map(assign_region)

    grouped = (
        df.groupby("region", observed=True)
        .agg(
            n_incidents=("region", "size"),
            total_loss=(value_col, "sum"),
            mean_loss=(value_col, "mean"),
            median_loss=(value_col, "median"),
            n_states=(state_col, "nunique"),
        )
        .reset_index()
    )

    total_inc = grouped["n_incidents"].sum()
    total_loss = grouped["total_loss"].sum()
    grouped["pct_of_incidents"] = (grouped["n_incidents"] / total_inc * 100).round(2)
    grouped["pct_of_loss"] = (grouped["total_loss"] / total_loss * 100).round(2) if total_loss > 0 else 0.0
    grouped = grouped.sort_values("n_incidents", ascending=False).reset_index(drop=True)

    return grouped


# ---------------------------------------------------------------------------
# Fay-Herriot small area estimation (Methodology Section VI.6)
# ---------------------------------------------------------------------------


def fay_herriot_estimate(
    direct_estimates: pd.Series,
    direct_variances: pd.Series,
    auxiliary_predictions: pd.Series,
) -> pd.DataFrame:
    """Fay-Herriot model-based small area estimation.

    Combines noisy direct survey estimates with auxiliary-data-based
    predictions to produce improved state-level estimates that borrow
    strength across areas (Methodology Section VI.6).

    The Fay-Herriot estimator is:
        θ̂_FH = γᵢ · ŷᵢ + (1 - γᵢ) · xᵢ'β̂

    where:
        γᵢ = σ²_v / (σ²_v + ψᵢ)  (shrinkage factor)
        σ²_v = between-area variance
        ψᵢ  = sampling variance of the direct estimate

    Parameters
    ----------
    direct_estimates : pd.Series
        Direct (survey-based) estimates by area, indexed by state.
    direct_variances : pd.Series
        Estimated sampling variance of each direct estimate.
    auxiliary_predictions : pd.Series
        Model-predicted values from auxiliary data (e.g., freight flow,
        FMCSA carrier population, CargoNet counts).

    Returns
    -------
    pd.DataFrame
        Columns: state, direct_estimate, auxiliary_prediction,
        fay_herriot_estimate, shrinkage_factor, mse_estimate.
    """
    # Align indices
    states = direct_estimates.index
    y = direct_estimates.reindex(states).values.astype(float)
    psi = direct_variances.reindex(states).values.astype(float)
    x_pred = auxiliary_predictions.reindex(states).values.astype(float)

    # Estimate between-area variance (method of moments)
    residuals = y - x_pred
    sigma_v_sq = max(0, np.mean(residuals**2) - np.mean(psi))

    # Shrinkage factors
    gamma = np.where(
        (sigma_v_sq + psi) > 0,
        sigma_v_sq / (sigma_v_sq + psi),
        0.5,  # fallback when variance is degenerate
    )

    # Fay-Herriot composite estimates
    fh_estimates = gamma * y + (1 - gamma) * x_pred

    # Approximate MSE
    mse = gamma * psi

    result = pd.DataFrame({
        "state": states,
        "direct_estimate": y,
        "auxiliary_prediction": x_pred,
        "fay_herriot_estimate": fh_estimates,
        "shrinkage_factor": gamma,
        "mse_estimate": mse,
    })

    logger.info(
        "Fay-Herriot: σ²_v=%.2f, avg shrinkage=%.3f",
        sigma_v_sq, np.mean(gamma),
    )
    return result


def benchmark_to_national(
    state_estimates: pd.DataFrame,
    national_total: float,
    *,
    estimate_col: str = "fay_herriot_estimate",
) -> pd.DataFrame:
    """Benchmark state-level estimates to sum to the national total.

    Ensures internal consistency: the sum of state estimates equals the
    independently estimated national total (Methodology Section VI.6).

    Parameters
    ----------
    state_estimates : pd.DataFrame
        State-level estimates from :func:`fay_herriot_estimate`.
    national_total : float
        National total estimate (from survey or capture-recapture).
    estimate_col : str
        Column containing the state estimates to benchmark.

    Returns
    -------
    pd.DataFrame
        Input DataFrame with a ``benchmarked_estimate`` column.
    """
    state_estimates = state_estimates.copy()
    raw_sum = state_estimates[estimate_col].sum()
    if raw_sum > 0:
        ratio = national_total / raw_sum
        state_estimates["benchmarked_estimate"] = state_estimates[estimate_col] * ratio
    else:
        state_estimates["benchmarked_estimate"] = 0.0
    state_estimates["benchmark_factor"] = national_total / raw_sum if raw_sum > 0 else np.nan

    return state_estimates


# ---------------------------------------------------------------------------
# Metro area analysis
# ---------------------------------------------------------------------------


def metro_area_summary(
    df: pd.DataFrame,
    *,
    city_col: str = "location_city",
    state_col: str = "location_state",
    value_col: str = "total_estimated_loss",
    top_n: int = 20,
) -> pd.DataFrame:
    """Identify hot-spot metro areas by incident count.

    Parameters
    ----------
    df : pd.DataFrame
        Incident DataFrame.
    city_col : str
        City name column.
    state_col : str
        State code column.
    value_col : str
        Loss value column.
    top_n : int, default 20
        Number of top metro areas to return.

    Returns
    -------
    pd.DataFrame
        Top metro areas with incident counts and loss totals.
    """
    valid = df[df[city_col].notna() & df[state_col].notna()].copy()
    if valid.empty:
        return pd.DataFrame()

    valid["metro"] = valid[city_col].astype(str) + ", " + valid[state_col].astype(str)

    grouped = (
        valid.groupby("metro", observed=True)
        .agg(
            n_incidents=("metro", "size"),
            total_loss=(value_col, "sum"),
            mean_loss=(value_col, "mean"),
        )
        .reset_index()
        .sort_values("n_incidents", ascending=False)
        .head(top_n)
        .reset_index(drop=True)
    )

    return grouped


# ---------------------------------------------------------------------------
# Visualization
# ---------------------------------------------------------------------------


def plot_state_heatmap(
    state_data: pd.DataFrame,
    *,
    value_col: str = "n_incidents",
    state_col: str = "state",
    title: str = "Cargo Theft Incidents by State",
    output_path: str | Path | None = None,
    figsize: tuple[float, float] = (14, 8),
) -> plt.Figure:
    """Generate a heatmap-style bar chart of state-level values.

    Since a true geographic heatmap requires shapefile data (not included),
    this produces a horizontal bar chart colored by value intensity—a
    practical alternative for report tables.

    Parameters
    ----------
    state_data : pd.DataFrame
        State-level summary (output of :func:`state_summary`).
    value_col : str
        Column to visualize.
    state_col : str
        Column with state abbreviations.
    title : str
        Chart title.
    output_path : str or Path, optional
        If provided, save the figure to this path.
    figsize : tuple
        Figure dimensions.

    Returns
    -------
    matplotlib.figure.Figure
        The generated figure.
    """
    sorted_data = state_data.sort_values(value_col, ascending=True).tail(25)

    fig, ax = plt.subplots(figsize=figsize)
    colors = plt.cm.YlOrRd(  # type: ignore[attr-defined]
        np.linspace(0.2, 0.9, len(sorted_data))
    )
    ax.barh(sorted_data[state_col], sorted_data[value_col], color=colors)
    ax.set_xlabel(value_col.replace("_", " ").title())
    ax.set_title(title)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    plt.tight_layout()

    if output_path:
        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        fig.savefig(output_path, dpi=150, bbox_inches="tight")
        logger.info("Saved heatmap to %s", output_path)

    return fig


def plot_regional_comparison(
    regional_data: pd.DataFrame,
    *,
    output_path: str | Path | None = None,
    figsize: tuple[float, float] = (10, 6),
) -> plt.Figure:
    """Generate a grouped bar chart comparing regions by incidents and losses.

    Parameters
    ----------
    regional_data : pd.DataFrame
        Output of :func:`regional_summary`.
    output_path : str or Path, optional
        Save path.
    figsize : tuple
        Figure dimensions.

    Returns
    -------
    matplotlib.figure.Figure
    """
    fig, axes = plt.subplots(1, 2, figsize=figsize)

    regions = regional_data["region"]

    # Incidents
    axes[0].barh(regions, regional_data["n_incidents"], color=sns.color_palette("Set2", len(regions)))
    axes[0].set_xlabel("Number of Incidents")
    axes[0].set_title("Incidents by Region")

    # Losses
    axes[1].barh(regions, regional_data["total_loss"] / 1e6, color=sns.color_palette("Set2", len(regions)))
    axes[1].set_xlabel("Total Loss ($M)")
    axes[1].set_title("Losses by Region")

    for ax in axes:
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)

    plt.tight_layout()

    if output_path:
        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        fig.savefig(output_path, dpi=150, bbox_inches="tight")
        logger.info("Saved regional comparison to %s", output_path)

    return fig


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------


def main() -> None:
    """Command-line entry point for geographic analysis."""
    parser = argparse.ArgumentParser(
        description="Geographic analysis of cargo theft incidents."
    )
    parser.add_argument("data_path", help="Path to incident JSON/JSONL file")
    parser.add_argument("--schema", default=None, help="Path to incident_schema.json")
    parser.add_argument("--top-n", type=int, default=10, help="Number of top states (default: 10)")
    parser.add_argument("--output-dir", default=None, help="Directory for output charts")
    args = parser.parse_args()

    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

    from data_loader import load_and_prepare

    df = load_and_prepare(args.data_path, schema_path=args.schema)

    # State summary
    states = state_summary(df)
    print("\n=== State-Level Summary ===")
    print(states.head(args.top_n).to_string(index=False))
    print(f"\nTotal states represented: {len(states)}")

    # Regional summary
    regions = regional_summary(df)
    print("\n=== Regional Summary ===")
    print(regions.to_string(index=False))

    # Top metro areas
    metros = metro_area_summary(df)
    if not metros.empty:
        print("\n=== Top Metro Areas ===")
        print(metros.head(args.top_n).to_string(index=False))

    # Charts
    if args.output_dir:
        output_dir = Path(args.output_dir)
        plot_state_heatmap(
            states, output_path=output_dir / "state_incidents_heatmap.png",
        )
        plot_regional_comparison(
            regions, output_path=output_dir / "regional_comparison.png",
        )
        print(f"\nCharts saved to {output_dir}")


if __name__ == "__main__":
    main()
