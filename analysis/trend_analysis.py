"""
Temporal trend analysis for the National Cargo Theft Data Collection Program.

Computes monthly, quarterly, and annual trends in cargo theft incidence,
loss severity, theft-type composition, and commodity targeting.

While the initial data collection covers a single 12-month reference period
(Methodology Section II.6), this module is designed to support multi-year
trend analysis as subsequent collection cycles produce longitudinal data.

References:
    - Methodology: docs/methodology.md, Sections II.6, X.6
    - Schema: schemas/incident_schema.json (incident_date, theft_classification,
      cargo_items)
    - Data Dictionary: schemas/data_dictionary.md
"""

from __future__ import annotations

import argparse
import logging
from pathlib import Path
from typing import Any

import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

logger = logging.getLogger(__name__)


# ---------------------------------------------------------------------------
# Time aggregation helpers
# ---------------------------------------------------------------------------


def _ensure_datetime(df: pd.DataFrame, col: str = "incident_date") -> pd.DataFrame:
    """Ensure the date column is datetime64 dtype."""
    df = df.copy()
    if not pd.api.types.is_datetime64_any_dtype(df[col]):
        df[col] = pd.to_datetime(df[col], errors="coerce")
    return df


def monthly_counts(
    df: pd.DataFrame,
    *,
    date_col: str = "incident_date",
) -> pd.DataFrame:
    """Count incidents per calendar month.

    Parameters
    ----------
    df : pd.DataFrame
        Incident DataFrame.
    date_col : str
        Datetime column.

    Returns
    -------
    pd.DataFrame
        Columns: year_month, n_incidents.
    """
    df = _ensure_datetime(df, date_col)
    df["year_month"] = df[date_col].dt.to_period("M")
    counts = (
        df.groupby("year_month")
        .size()
        .reset_index(name="n_incidents")
    )
    counts["year_month"] = counts["year_month"].astype(str)
    return counts


def quarterly_counts(
    df: pd.DataFrame,
    *,
    date_col: str = "incident_date",
) -> pd.DataFrame:
    """Count incidents per calendar quarter.

    Parameters
    ----------
    df : pd.DataFrame
        Incident DataFrame.
    date_col : str
        Datetime column.

    Returns
    -------
    pd.DataFrame
        Columns: year_quarter, n_incidents.
    """
    df = _ensure_datetime(df, date_col)
    df["year_quarter"] = df[date_col].dt.to_period("Q")
    counts = (
        df.groupby("year_quarter")
        .size()
        .reset_index(name="n_incidents")
    )
    counts["year_quarter"] = counts["year_quarter"].astype(str)
    return counts


def annual_counts(
    df: pd.DataFrame,
    *,
    date_col: str = "incident_date",
) -> pd.DataFrame:
    """Count incidents per calendar year.

    Parameters
    ----------
    df : pd.DataFrame
        Incident DataFrame.
    date_col : str
        Datetime column.

    Returns
    -------
    pd.DataFrame
        Columns: year, n_incidents.
    """
    df = _ensure_datetime(df, date_col)
    df["year"] = df[date_col].dt.year
    counts = (
        df.groupby("year")
        .size()
        .reset_index(name="n_incidents")
    )
    return counts


# ---------------------------------------------------------------------------
# Loss trends
# ---------------------------------------------------------------------------


def monthly_loss_summary(
    df: pd.DataFrame,
    *,
    date_col: str = "incident_date",
    value_col: str = "total_estimated_loss",
) -> pd.DataFrame:
    """Compute monthly loss statistics.

    Parameters
    ----------
    df : pd.DataFrame
        Incident DataFrame.
    date_col : str
        Datetime column.
    value_col : str
        Loss value column.

    Returns
    -------
    pd.DataFrame
        Columns: year_month, n_incidents, total_loss, mean_loss, median_loss.
    """
    df = _ensure_datetime(df, date_col)
    df["year_month"] = df[date_col].dt.to_period("M")

    summary = (
        df.groupby("year_month")
        .agg(
            n_incidents=("year_month", "size"),
            total_loss=(value_col, "sum"),
            mean_loss=(value_col, "mean"),
            median_loss=(value_col, "median"),
        )
        .reset_index()
    )
    summary["year_month"] = summary["year_month"].astype(str)
    return summary


def average_loss_trend(
    df: pd.DataFrame,
    *,
    date_col: str = "incident_date",
    value_col: str = "total_estimated_loss",
    freq: str = "M",
) -> pd.DataFrame:
    """Track average loss value over time at configurable frequency.

    Parameters
    ----------
    df : pd.DataFrame
        Incident DataFrame.
    date_col : str
        Datetime column.
    value_col : str
        Loss value column.
    freq : str, default "M"
        Pandas frequency string (``"M"`` = monthly, ``"Q"`` = quarterly).

    Returns
    -------
    pd.DataFrame
        Columns: period, mean_loss, median_loss, n_incidents.
    """
    df = _ensure_datetime(df, date_col)
    df["period"] = df[date_col].dt.to_period(freq)

    summary = (
        df.groupby("period")
        .agg(
            mean_loss=(value_col, "mean"),
            median_loss=(value_col, "median"),
            n_incidents=("period", "size"),
        )
        .reset_index()
    )
    summary["period"] = summary["period"].astype(str)
    return summary


# ---------------------------------------------------------------------------
# Year-over-year comparison
# ---------------------------------------------------------------------------


def year_over_year(
    df: pd.DataFrame,
    *,
    date_col: str = "incident_date",
    value_col: str = "total_estimated_loss",
) -> pd.DataFrame:
    """Compute year-over-year changes in incident count and total loss.

    Parameters
    ----------
    df : pd.DataFrame
        Incident DataFrame (must span at least two calendar years).
    date_col : str
        Datetime column.
    value_col : str
        Loss value column.

    Returns
    -------
    pd.DataFrame
        One row per year with incident count, total loss, and YoY percent
        changes.
    """
    df = _ensure_datetime(df, date_col)
    df["year"] = df[date_col].dt.year

    annual = (
        df.groupby("year")
        .agg(
            n_incidents=("year", "size"),
            total_loss=(value_col, "sum"),
            mean_loss=(value_col, "mean"),
        )
        .reset_index()
    )

    annual["incidents_yoy_pct"] = annual["n_incidents"].pct_change() * 100
    annual["loss_yoy_pct"] = annual["total_loss"].pct_change() * 100
    annual["mean_loss_yoy_pct"] = annual["mean_loss"].pct_change() * 100

    return annual


# ---------------------------------------------------------------------------
# Composition trends
# ---------------------------------------------------------------------------


def theft_type_trend(
    df: pd.DataFrame,
    *,
    date_col: str = "incident_date",
    type_col: str = "theft_theft_type",
    freq: str = "Q",
) -> pd.DataFrame:
    """Track theft-type composition over time.

    Shows how the mix of theft types changes across periods, useful for
    detecting emerging threats like fictitious pickups.

    Parameters
    ----------
    df : pd.DataFrame
        Incident DataFrame.
    date_col : str
        Datetime column.
    type_col : str
        Theft-type column.
    freq : str, default "Q"
        Aggregation frequency.

    Returns
    -------
    pd.DataFrame
        Columns: period, theft_type, count, pct_of_period.
    """
    df = _ensure_datetime(df, date_col)
    df["period"] = df[date_col].dt.to_period(freq)

    grouped = (
        df.groupby(["period", type_col])
        .size()
        .reset_index(name="count")
    )
    grouped["period"] = grouped["period"].astype(str)

    # Percentage within each period
    period_totals = grouped.groupby("period")["count"].transform("sum")
    grouped["pct_of_period"] = (grouped["count"] / period_totals * 100).round(2)

    return grouped.rename(columns={type_col: "theft_type"})


def commodity_trend(
    df: pd.DataFrame,
    *,
    date_col: str = "incident_date",
    cat_col: str = "cargo_primary_category",
    freq: str = "Q",
) -> pd.DataFrame:
    """Track commodity-targeting trends over time.

    Parameters
    ----------
    df : pd.DataFrame
        Incident DataFrame.
    date_col : str
        Datetime column.
    cat_col : str
        Commodity category column.
    freq : str, default "Q"
        Aggregation frequency.

    Returns
    -------
    pd.DataFrame
        Columns: period, commodity_category, count, pct_of_period.
    """
    df = _ensure_datetime(df, date_col)
    df["period"] = df[date_col].dt.to_period(freq)

    valid = df[df[cat_col].notna()].copy()
    grouped = (
        valid.groupby(["period", cat_col])
        .size()
        .reset_index(name="count")
    )
    grouped["period"] = grouped["period"].astype(str)

    period_totals = grouped.groupby("period")["count"].transform("sum")
    grouped["pct_of_period"] = (grouped["count"] / period_totals * 100).round(2)

    return grouped.rename(columns={cat_col: "commodity_category"})


# ---------------------------------------------------------------------------
# Seasonal patterns
# ---------------------------------------------------------------------------


def seasonal_pattern(
    df: pd.DataFrame,
    *,
    date_col: str = "incident_date",
    value_col: str = "total_estimated_loss",
) -> pd.DataFrame:
    """Compute average incidents and losses by calendar month (1-12).

    Identifies seasonal patterns such as holiday-season spikes.

    Parameters
    ----------
    df : pd.DataFrame
        Incident DataFrame.
    date_col : str
        Datetime column.
    value_col : str
        Loss value column.

    Returns
    -------
    pd.DataFrame
        One row per month (1-12) with average counts and losses.
    """
    df = _ensure_datetime(df, date_col)
    df["month"] = df[date_col].dt.month
    df["year"] = df[date_col].dt.year

    # Count incidents per (year, month), then average across years
    year_month = (
        df.groupby(["year", "month"])
        .agg(
            n_incidents=("month", "size"),
            total_loss=(value_col, "sum"),
        )
        .reset_index()
    )

    seasonal = (
        year_month.groupby("month")
        .agg(
            avg_incidents=("n_incidents", "mean"),
            avg_total_loss=("total_loss", "mean"),
            n_years=("year", "nunique"),
        )
        .reset_index()
    )

    month_names = {
        1: "January", 2: "February", 3: "March", 4: "April",
        5: "May", 6: "June", 7: "July", 8: "August",
        9: "September", 10: "October", 11: "November", 12: "December",
    }
    seasonal["month_name"] = seasonal["month"].map(month_names)

    return seasonal


def day_of_week_pattern(
    df: pd.DataFrame,
    *,
    date_col: str = "incident_date",
) -> pd.DataFrame:
    """Compute incident distribution by day of week.

    Parameters
    ----------
    df : pd.DataFrame
        Incident DataFrame.
    date_col : str
        Datetime column.

    Returns
    -------
    pd.DataFrame
        One row per day (0=Monday to 6=Sunday) with counts and percentages.
    """
    df = _ensure_datetime(df, date_col)
    df["day_of_week"] = df[date_col].dt.dayofweek  # 0=Monday

    counts = df["day_of_week"].value_counts().sort_index().reset_index()
    counts.columns = ["day_of_week", "n_incidents"]

    total = counts["n_incidents"].sum()
    counts["pct"] = (counts["n_incidents"] / total * 100).round(2)

    day_names = {
        0: "Monday", 1: "Tuesday", 2: "Wednesday", 3: "Thursday",
        4: "Friday", 5: "Saturday", 6: "Sunday",
    }
    counts["day_name"] = counts["day_of_week"].map(day_names)

    return counts


# ---------------------------------------------------------------------------
# Visualization
# ---------------------------------------------------------------------------


def plot_monthly_trend(
    monthly_data: pd.DataFrame,
    *,
    title: str = "Monthly Cargo Theft Incidents",
    output_path: str | Path | None = None,
    figsize: tuple[float, float] = (14, 6),
) -> plt.Figure:
    """Plot monthly incident count trend line.

    Parameters
    ----------
    monthly_data : pd.DataFrame
        Output of :func:`monthly_counts` or :func:`monthly_loss_summary`.
    title : str
        Chart title.
    output_path : str or Path, optional
        Save path.
    figsize : tuple
        Figure size.

    Returns
    -------
    matplotlib.figure.Figure
    """
    fig, ax = plt.subplots(figsize=figsize)
    x = range(len(monthly_data))
    ax.plot(x, monthly_data["n_incidents"], marker="o", markersize=4, linewidth=1.5)
    ax.fill_between(x, monthly_data["n_incidents"], alpha=0.15)

    # Label every 3rd month
    step = max(1, len(monthly_data) // 12)
    ax.set_xticks(x[::step])
    ax.set_xticklabels(monthly_data["year_month"].iloc[::step], rotation=45, ha="right")
    ax.set_ylabel("Number of Incidents")
    ax.set_title(title)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    plt.tight_layout()

    if output_path:
        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        fig.savefig(output_path, dpi=150, bbox_inches="tight")
        logger.info("Saved trend plot to %s", output_path)

    return fig


def plot_seasonal_pattern(
    seasonal_data: pd.DataFrame,
    *,
    title: str = "Seasonal Pattern of Cargo Theft",
    output_path: str | Path | None = None,
    figsize: tuple[float, float] = (12, 6),
) -> plt.Figure:
    """Plot seasonal (by month) incident pattern.

    Parameters
    ----------
    seasonal_data : pd.DataFrame
        Output of :func:`seasonal_pattern`.
    title : str
        Chart title.
    output_path : str or Path, optional
        Save path.
    figsize : tuple
        Figure size.

    Returns
    -------
    matplotlib.figure.Figure
    """
    fig, ax = plt.subplots(figsize=figsize)
    ax.bar(
        seasonal_data["month_name"],
        seasonal_data["avg_incidents"],
        color=sns.color_palette("coolwarm", 12),
    )
    ax.set_ylabel("Average Incidents per Month")
    ax.set_title(title)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()

    if output_path:
        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        fig.savefig(output_path, dpi=150, bbox_inches="tight")
        logger.info("Saved seasonal pattern to %s", output_path)

    return fig


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------


def main() -> None:
    """Command-line entry point for trend analysis."""
    parser = argparse.ArgumentParser(
        description="Temporal trend analysis of cargo theft incidents."
    )
    parser.add_argument("data_path", help="Path to incident JSON/JSONL file")
    parser.add_argument("--schema", default=None, help="Path to incident_schema.json")
    parser.add_argument("--output-dir", default=None, help="Directory for output charts")
    args = parser.parse_args()

    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

    from data_loader import load_and_prepare

    df = load_and_prepare(args.data_path, schema_path=args.schema)

    # Monthly trend
    monthly = monthly_counts(df)
    print("\n=== Monthly Incident Counts ===")
    print(monthly.to_string(index=False))

    # Quarterly trend
    quarterly = quarterly_counts(df)
    print("\n=== Quarterly Incident Counts ===")
    print(quarterly.to_string(index=False))

    # Year-over-year
    yoy = year_over_year(df)
    print("\n=== Year-over-Year Comparison ===")
    print(yoy.to_string(index=False))

    # Average loss trend
    avg_loss = average_loss_trend(df)
    print("\n=== Monthly Average Loss Trend ===")
    print(avg_loss.to_string(index=False))

    # Theft type composition (quarterly)
    tt_trend = theft_type_trend(df)
    print("\n=== Theft Type Composition (Quarterly, Top Types) ===")
    top_types = tt_trend.groupby("theft_type")["count"].sum().nlargest(5).index
    print(tt_trend[tt_trend["theft_type"].isin(top_types)].to_string(index=False))

    # Seasonal
    season = seasonal_pattern(df)
    print("\n=== Seasonal Pattern ===")
    print(season.to_string(index=False))

    # Day of week
    dow = day_of_week_pattern(df)
    print("\n=== Day of Week Pattern ===")
    print(dow.to_string(index=False))

    # Charts
    if args.output_dir:
        output_dir = Path(args.output_dir)
        plot_monthly_trend(monthly, output_path=output_dir / "monthly_trend.png")
        plot_seasonal_pattern(season, output_path=output_dir / "seasonal_pattern.png")
        print(f"\nCharts saved to {output_dir}")


if __name__ == "__main__":
    main()
