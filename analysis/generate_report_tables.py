"""
Generate summary tables for the National Cargo Theft Statistical Report.

Produces six formatted tables for the final report, output as both
markdown (for document inclusion) and CSV (for data archive) to
``analysis/output/``.

Tables:
    1. National Summary Statistics
    2. Incidents and Losses by Theft Type
    3. Incidents and Losses by Commodity Category
    4. Top 10 States by Incident Count and Loss Value
    5. Reporting Rate Analysis (from capture-recapture)
    6. Dark Figure Estimates

References:
    - Methodology: docs/methodology.md, Sections VI.2, VI.4, VI.5, VI.6
    - These tables correspond to the tables specified in the final report
      outline.
"""

from __future__ import annotations

import argparse
import logging
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd

logger = logging.getLogger(__name__)

# Import sibling modules — use lazy imports in CLI to avoid circular deps
# when used as a library, callers pass DataFrames directly.


# ---------------------------------------------------------------------------
# Output helpers
# ---------------------------------------------------------------------------


def _ensure_output_dir(output_dir: str | Path) -> Path:
    """Create the output directory if it doesn't exist."""
    path = Path(output_dir)
    path.mkdir(parents=True, exist_ok=True)
    return path


def _save_table(
    df: pd.DataFrame,
    name: str,
    output_dir: Path,
    *,
    title: str = "",
) -> None:
    """Save a DataFrame as both markdown and CSV.

    Parameters
    ----------
    df : pd.DataFrame
        Table data.
    name : str
        File base name (without extension).
    output_dir : Path
        Output directory.
    title : str, optional
        Markdown heading above the table.
    """
    # CSV
    csv_path = output_dir / f"{name}.csv"
    df.to_csv(csv_path, index=False)
    logger.info("Saved CSV: %s", csv_path)

    # Markdown
    md_path = output_dir / f"{name}.md"
    lines = []
    if title:
        lines.append(f"## {title}\n")
    lines.append(df.to_markdown(index=False))
    lines.append("")  # trailing newline
    md_path.write_text("\n".join(lines), encoding="utf-8")
    logger.info("Saved markdown: %s", md_path)


# ---------------------------------------------------------------------------
# Table 1: National Summary Statistics
# ---------------------------------------------------------------------------


def generate_table1_national_summary(
    df: pd.DataFrame,
    *,
    value_col: str = "total_estimated_loss",
) -> pd.DataFrame:
    """Table 1: National Summary Statistics.

    Provides an at-a-glance overview of the cargo theft landscape.

    Parameters
    ----------
    df : pd.DataFrame
        Full incident DataFrame.
    value_col : str
        Loss value column.

    Returns
    -------
    pd.DataFrame
        Two-column table: Metric / Value.
    """
    valid_loss = df[df[value_col].notna()][value_col]
    reported_le = df["reporting_reported_to_law_enforcement"]

    metrics = [
        ("Total Incidents", f"{len(df):,}"),
        ("Total Estimated Loss", f"${valid_loss.sum():,.0f}"),
        ("Mean Loss per Incident", f"${valid_loss.mean():,.0f}" if len(valid_loss) > 0 else "N/A"),
        ("Median Loss per Incident", f"${valid_loss.median():,.0f}" if len(valid_loss) > 0 else "N/A"),
        ("Incidents with Loss > $100K", f"{(valid_loss > 100_000).sum():,}"),
        ("Incidents with Loss > $1M", f"{(valid_loss > 1_000_000).sum():,}"),
        ("States Represented", f"{df['location_state'].nunique()}"),
        ("Data Sources Represented", f"{df['source'].nunique()}"),
        ("Reported to Law Enforcement", f"{reported_le.sum():,}" if reported_le.notna().any() else "N/A"),
        ("Pct Reported to Law Enforcement",
         f"{reported_le.mean() * 100:.1f}%" if reported_le.notna().any() else "N/A"),
        ("Date Range",
         f"{df['incident_date'].min().strftime('%Y-%m-%d')} to "
         f"{df['incident_date'].max().strftime('%Y-%m-%d')}"
         if df['incident_date'].notna().any() else "N/A"),
    ]

    return pd.DataFrame(metrics, columns=["Metric", "Value"])


# ---------------------------------------------------------------------------
# Table 2: Incidents and Losses by Theft Type
# ---------------------------------------------------------------------------


def generate_table2_by_theft_type(
    df: pd.DataFrame,
    *,
    value_col: str = "total_estimated_loss",
) -> pd.DataFrame:
    """Table 2: Incidents and Losses by Theft Type.

    Parameters
    ----------
    df : pd.DataFrame
        Incident DataFrame.
    value_col : str
        Loss value column.

    Returns
    -------
    pd.DataFrame
        Columns: Theft Type, Incidents, Pct of Total Incidents, Total Loss,
        Mean Loss, Median Loss, Pct of Total Loss.
    """
    from loss_valuation import loss_by_theft_type

    table = loss_by_theft_type(df, value_col=value_col)
    if table.empty:
        return table

    total_incidents = table["n_incidents"].sum()
    total_loss = table["total_loss"].sum()

    result = pd.DataFrame({
        "Theft Type": table["theft_theft_type"].str.replace("_", " ").str.title(),
        "Incidents": table["n_incidents"],
        "Pct of Total Incidents": (table["n_incidents"] / total_incidents * 100).round(1),
        "Total Loss": table["total_loss"].map("${:,.0f}".format),
        "Mean Loss": table["mean_loss"].map("${:,.0f}".format),
        "Median Loss": table["median_loss"].map("${:,.0f}".format),
        "Pct of Total Loss": table["pct_of_total"],
    })

    return result


# ---------------------------------------------------------------------------
# Table 3: Incidents and Losses by Commodity Category
# ---------------------------------------------------------------------------


def generate_table3_by_commodity(
    df: pd.DataFrame,
    *,
    value_col: str = "total_estimated_loss",
    top_n: int = 15,
) -> pd.DataFrame:
    """Table 3: Incidents and Losses by Commodity Category.

    Parameters
    ----------
    df : pd.DataFrame
        Incident DataFrame.
    value_col : str
        Loss value column.
    top_n : int, default 15
        Maximum categories to show.

    Returns
    -------
    pd.DataFrame
        Formatted table of commodity categories.
    """
    from loss_valuation import loss_by_commodity

    table = loss_by_commodity(df, value_col=value_col)
    if table.empty:
        return table

    table = table.head(top_n)
    total_incidents = table["n_incidents"].sum()

    result = pd.DataFrame({
        "Commodity Category": table["cargo_primary_category"].str.replace("_", " ").str.title(),
        "Incidents": table["n_incidents"],
        "Pct of Total Incidents": (table["n_incidents"] / total_incidents * 100).round(1),
        "Total Loss": table["total_loss"].map("${:,.0f}".format),
        "Mean Loss": table["mean_loss"].map("${:,.0f}".format),
        "Median Loss": table["median_loss"].map("${:,.0f}".format),
        "Pct of Total Loss": table["pct_of_total"],
    })

    return result


# ---------------------------------------------------------------------------
# Table 4: Top 10 States
# ---------------------------------------------------------------------------


def generate_table4_top_states(
    df: pd.DataFrame,
    *,
    value_col: str = "total_estimated_loss",
    n: int = 10,
) -> pd.DataFrame:
    """Table 4: Top 10 States by Incident Count and Loss Value.

    Parameters
    ----------
    df : pd.DataFrame
        Incident DataFrame.
    value_col : str
        Loss value column.
    n : int, default 10
        Number of states.

    Returns
    -------
    pd.DataFrame
        Top states with incident and loss data.
    """
    from geographic_analysis import state_summary

    states = state_summary(df, value_col=value_col)
    top = states.head(n).copy()

    result = pd.DataFrame({
        "Rank": range(1, len(top) + 1),
        "State": top["state"],
        "Region": top["region"],
        "Incidents": top["n_incidents"],
        "Pct of National Incidents": top["pct_of_incidents"],
        "Total Loss": top["total_loss"].map("${:,.0f}".format),
        "Mean Loss": top["mean_loss"].map("${:,.0f}".format),
        "Pct of National Loss": top["pct_of_loss"],
    })

    return result


# ---------------------------------------------------------------------------
# Table 5: Reporting Rate Analysis
# ---------------------------------------------------------------------------


def generate_table5_reporting_rates(
    df: pd.DataFrame,
) -> pd.DataFrame:
    """Table 5: Reporting Rate Analysis (from capture-recapture).

    Analyzes what proportion of incidents were reported to various
    entities, broken down by source.

    Parameters
    ----------
    df : pd.DataFrame
        Incident DataFrame.

    Returns
    -------
    pd.DataFrame
        Reporting rates by source type and reporting channel.
    """
    sources = df["source"].value_counts().index.tolist()
    rows = []

    for source in sources:
        subset = df[df["source"] == source]
        n = len(subset)

        le_rate = _safe_pct(subset, "reporting_reported_to_law_enforcement")
        ins_rate = _safe_pct(subset, "reporting_insurance_claim_filed")
        cn_rate = _safe_pct(subset, "reporting_reported_to_cargonet")
        nicb_rate = _safe_pct(subset, "reporting_reported_to_nicb")

        rows.append({
            "Source": source.replace("_", " ").title(),
            "N Incidents": n,
            "Reported to LE (%)": le_rate,
            "Insurance Claim Filed (%)": ins_rate,
            "Reported to CargoNet (%)": cn_rate,
            "Reported to NICB (%)": nicb_rate,
        })

    # Add overall row
    overall_n = len(df)
    rows.append({
        "Source": "All Sources",
        "N Incidents": overall_n,
        "Reported to LE (%)": _safe_pct(df, "reporting_reported_to_law_enforcement"),
        "Insurance Claim Filed (%)": _safe_pct(df, "reporting_insurance_claim_filed"),
        "Reported to CargoNet (%)": _safe_pct(df, "reporting_reported_to_cargonet"),
        "Reported to NICB (%)": _safe_pct(df, "reporting_reported_to_nicb"),
    })

    return pd.DataFrame(rows)


def _safe_pct(df: pd.DataFrame, col: str) -> str:
    """Compute percentage of True values, handling missing data."""
    if col not in df.columns:
        return "N/A"
    valid = df[col].dropna()
    if valid.empty:
        return "N/A"
    return f"{valid.mean() * 100:.1f}%"


# ---------------------------------------------------------------------------
# Table 6: Dark Figure Estimates
# ---------------------------------------------------------------------------


def generate_table6_dark_figure(
    cr_results: dict[str, Any] | None = None,
    *,
    observed_total: int = 0,
    estimated_total: float = 0.0,
    ci_lower: float = 0.0,
    ci_upper: float = 0.0,
    ci_level: float = 0.90,
    stratified_results: pd.DataFrame | None = None,
) -> pd.DataFrame:
    """Table 6: Dark Figure Estimates.

    Presents the capture-recapture estimates of total cargo theft including
    unreported incidents (Methodology Section VI.4).

    Parameters
    ----------
    cr_results : dict, optional
        Output of ``prevalence_estimation.bootstrap_capture_recapture``
        or ``two_source_estimate``.  If provided, overrides the scalar
        parameters.
    observed_total : int
        Total observed incidents across all sources.
    estimated_total : float
        CR-estimated total incidents.
    ci_lower, ci_upper : float
        Confidence interval bounds.
    ci_level : float
        Confidence level (e.g., 0.90 for 90%).
    stratified_results : pd.DataFrame, optional
        Output of ``prevalence_estimation.stratified_capture_recapture``.
        If provided, appended as stratum-level rows.

    Returns
    -------
    pd.DataFrame
        Formatted dark figure table.
    """
    from prevalence_estimation import compute_dark_figure

    # Use cr_results dict if provided
    if cr_results is not None:
        observed_total = cr_results.get("observed_unique", cr_results.get("n_observed", observed_total))
        estimated_total = cr_results.get("n_hat_chapman", cr_results.get("n_hat", estimated_total))
        ci_lower = cr_results.get("ci_lower", ci_lower)
        ci_upper = cr_results.get("ci_upper", ci_upper)
        ci_level = cr_results.get("ci_level", ci_level)

    dark = compute_dark_figure(estimated_total, observed_total)
    ci_pct = int(ci_level * 100)

    rows = [
        {"Measure": "Observed Incidents (All Sources)",
         "Estimate": f"{observed_total:,}",
         "Notes": "Unique incidents across NIBRS, Survey, Insurance, Industry DB"},
        {"Measure": "Estimated Total Incidents (CR)",
         "Estimate": f"{estimated_total:,.0f}",
         "Notes": "Capture-recapture point estimate"},
        {"Measure": f"{ci_pct}% Confidence Interval",
         "Estimate": f"[{ci_lower:,.0f}, {ci_upper:,.0f}]",
         "Notes": f"Bootstrap percentile CI (B=1,000)"},
        {"Measure": "Estimated Unreported Incidents",
         "Estimate": f"{dark['dark_figure_count']:,.0f}",
         "Notes": "Estimated total minus observed"},
        {"Measure": "Dark Figure Ratio",
         "Estimate": f"{dark['dark_figure_ratio']:.2f}x",
         "Notes": "Estimated total / observed total"},
        {"Measure": "Estimated Reporting Rate",
         "Estimate": f"{dark['reporting_rate']:.1f}%",
         "Notes": "Observed / estimated × 100"},
    ]

    # Add stratified results if available
    if stratified_results is not None and not stratified_results.empty:
        rows.append({"Measure": "", "Estimate": "", "Notes": ""})
        rows.append({"Measure": "--- By Stratum ---", "Estimate": "", "Notes": ""})
        for _, row in stratified_results.iterrows():
            rows.append({
                "Measure": f"  {row['stratum']}",
                "Estimate": f"{row['n_hat']:,.0f}",
                "Notes": f"Observed: {row['n_observed']:,}, "
                         f"Dark figure: {row['dark_figure_ratio']:.2f}x",
            })

    return pd.DataFrame(rows)


# ---------------------------------------------------------------------------
# Generate all tables
# ---------------------------------------------------------------------------


def generate_all_tables(
    df: pd.DataFrame,
    output_dir: str | Path = "analysis/output",
    *,
    value_col: str = "total_estimated_loss",
    cr_results: dict[str, Any] | None = None,
    stratified_cr: pd.DataFrame | None = None,
) -> dict[str, pd.DataFrame]:
    """Generate and save all six report tables.

    Parameters
    ----------
    df : pd.DataFrame
        Full incident DataFrame.
    output_dir : str or Path
        Directory for output files.
    value_col : str
        Loss value column.
    cr_results : dict, optional
        Capture-recapture results for Table 6.
    stratified_cr : pd.DataFrame, optional
        Stratified CR results for Table 6.

    Returns
    -------
    dict[str, pd.DataFrame]
        Mapping of table name → DataFrame.
    """
    out = _ensure_output_dir(output_dir)
    tables: dict[str, pd.DataFrame] = {}

    # Table 1
    t1 = generate_table1_national_summary(df, value_col=value_col)
    _save_table(t1, "table1_national_summary", out,
                title="Table 1: National Summary Statistics")
    tables["table1_national_summary"] = t1

    # Table 2
    t2 = generate_table2_by_theft_type(df, value_col=value_col)
    _save_table(t2, "table2_by_theft_type", out,
                title="Table 2: Incidents and Losses by Theft Type")
    tables["table2_by_theft_type"] = t2

    # Table 3
    t3 = generate_table3_by_commodity(df, value_col=value_col)
    _save_table(t3, "table3_by_commodity", out,
                title="Table 3: Incidents and Losses by Commodity Category")
    tables["table3_by_commodity"] = t3

    # Table 4
    t4 = generate_table4_top_states(df, value_col=value_col)
    _save_table(t4, "table4_top_states", out,
                title="Table 4: Top 10 States by Incident Count and Loss Value")
    tables["table4_top_states"] = t4

    # Table 5
    t5 = generate_table5_reporting_rates(df)
    _save_table(t5, "table5_reporting_rates", out,
                title="Table 5: Reporting Rate Analysis")
    tables["table5_reporting_rates"] = t5

    # Table 6
    if cr_results is not None:
        t6 = generate_table6_dark_figure(
            cr_results=cr_results,
            stratified_results=stratified_cr,
        )
    else:
        # Placeholder with observed-only data
        t6 = generate_table6_dark_figure(
            observed_total=len(df),
            estimated_total=0,
            ci_lower=0,
            ci_upper=0,
        )
    _save_table(t6, "table6_dark_figure", out,
                title="Table 6: Dark Figure Estimates")
    tables["table6_dark_figure"] = t6

    logger.info("Generated %d tables in %s", len(tables), out)
    return tables


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------


def main() -> None:
    """Command-line entry point for report table generation."""
    parser = argparse.ArgumentParser(
        description="Generate summary tables for the Cargo Theft Statistical Report."
    )
    parser.add_argument("data_path", help="Path to incident JSON/JSONL file")
    parser.add_argument("--schema", default=None, help="Path to incident_schema.json")
    parser.add_argument(
        "--output-dir", default="analysis/output",
        help="Output directory for tables (default: analysis/output)",
    )
    parser.add_argument(
        "--calibration", choices=["low", "mid", "high"], default=None,
        help="Apply loss calibration before generating tables",
    )
    args = parser.parse_args()

    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

    from data_loader import load_and_prepare

    df = load_and_prepare(args.data_path, schema_path=args.schema)

    # Optional calibration
    value_col = "total_estimated_loss"
    if args.calibration:
        from loss_valuation import standardize_to_replacement_cost
        df = standardize_to_replacement_cost(df, use=args.calibration)
        value_col = "replacement_cost_value"

    tables = generate_all_tables(df, args.output_dir, value_col=value_col)

    print(f"\n=== Report Tables Generated ===")
    print(f"Output directory: {args.output_dir}")
    print(f"Tables generated: {len(tables)}")
    for name, t in tables.items():
        print(f"  • {name}: {len(t)} rows")

    # Print Table 1 as a preview
    print(f"\n--- Table 1: National Summary Statistics ---")
    print(tables["table1_national_summary"].to_string(index=False))


if __name__ == "__main__":
    main()
