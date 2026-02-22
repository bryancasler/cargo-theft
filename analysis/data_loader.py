"""
Data loading and validation for the National Cargo Theft Data Collection Program.

Loads incident JSON/JSONL data files, validates against the unified incident schema
(schemas/incident_schema.json), applies business-rule quality checks from the
data dictionary (schemas/data_dictionary.md, Appendix A), and converts to a
pandas DataFrame for downstream analysis.

References:
    - Schema: schemas/incident_schema.json (JSON Schema Draft 2020-12)
    - Data Dictionary: schemas/data_dictionary.md (Appendix A — Business Rules)
    - Methodology: docs/methodology.md, Section VII (Data Quality and Validation)
"""

from __future__ import annotations

import argparse
import json
import logging
import sys
from pathlib import Path
from typing import Any

import jsonschema
import numpy as np
import pandas as pd

logger = logging.getLogger(__name__)

# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------

VALID_SOURCES: list[str] = [
    "nibrs",
    "carrier_survey",
    "insurance_claim",
    "voluntary_report",
    "industry_database",
]

NIBRS_ONLY_FIELDS: list[str] = [
    "reporting.nibrs_offense_codes",
    "reporting.nibrs_cargo_theft_flag",
    "location.nibrs_location_code",
    "outcome.nibrs_clearance_code",
]

# ---------------------------------------------------------------------------
# Schema loading
# ---------------------------------------------------------------------------


def load_schema(schema_path: str | Path | None = None) -> dict[str, Any]:
    """Load the incident JSON Schema from disk.

    Parameters
    ----------
    schema_path : str or Path, optional
        Path to ``incident_schema.json``.  When *None*, defaults to
        ``../schemas/incident_schema.json`` relative to this file.

    Returns
    -------
    dict
        Parsed JSON Schema document.

    Raises
    ------
    FileNotFoundError
        If the schema file does not exist at the resolved path.
    """
    if schema_path is None:
        schema_path = Path(__file__).resolve().parent.parent / "schemas" / "incident_schema.json"
    else:
        schema_path = Path(schema_path)

    if not schema_path.exists():
        raise FileNotFoundError(f"Schema file not found: {schema_path}")

    with open(schema_path, encoding="utf-8") as fh:
        return json.load(fh)


# ---------------------------------------------------------------------------
# Record-level loading
# ---------------------------------------------------------------------------


def load_incidents(
    data_path: str | Path,
    *,
    schema_path: str | Path | None = None,
    validate: bool = True,
    strict: bool = False,
) -> list[dict[str, Any]]:
    """Load incident records from a JSON or JSONL file.

    Supports two formats:
    * **JSON** — a single JSON array of incident objects.
    * **JSONL** — one JSON object per line (newline-delimited).

    Parameters
    ----------
    data_path : str or Path
        Path to the data file (``.json`` or ``.jsonl``).
    schema_path : str or Path, optional
        Path to ``incident_schema.json`` for validation.
    validate : bool, default True
        Whether to validate each record against the schema.
    strict : bool, default False
        When *True*, raise on the first validation error.  When *False*
        (the default), invalid records are logged and skipped.

    Returns
    -------
    list[dict]
        List of validated incident records.
    """
    data_path = Path(data_path)
    if not data_path.exists():
        raise FileNotFoundError(f"Data file not found: {data_path}")

    # ---- Load raw records ----
    raw_records: list[dict[str, Any]]
    if data_path.suffix == ".jsonl":
        raw_records = []
        with open(data_path, encoding="utf-8") as fh:
            for line_no, line in enumerate(fh, start=1):
                line = line.strip()
                if not line:
                    continue
                try:
                    raw_records.append(json.loads(line))
                except json.JSONDecodeError as exc:
                    logger.warning("Skipping malformed JSON at line %d: %s", line_no, exc)
    else:
        with open(data_path, encoding="utf-8") as fh:
            data = json.load(fh)
        if isinstance(data, list):
            raw_records = data
        else:
            raw_records = [data]

    logger.info("Loaded %d raw records from %s", len(raw_records), data_path)

    if not validate:
        return raw_records

    # ---- Schema validation ----
    schema = load_schema(schema_path)
    validator = jsonschema.Draft202012Validator(schema)

    valid_records: list[dict[str, Any]] = []
    for idx, record in enumerate(raw_records):
        errors = list(validator.iter_errors(record))
        if errors:
            msg = f"Record {idx} ({record.get('incident_id', 'unknown')}): {len(errors)} schema error(s)"
            if strict:
                detail = "; ".join(e.message for e in errors[:5])
                raise jsonschema.ValidationError(f"{msg} — {detail}")
            logger.warning("%s (skipped)", msg)
            for err in errors[:3]:
                logger.debug("  • %s: %s", ".".join(str(p) for p in err.absolute_path), err.message)
            continue
        valid_records.append(record)

    logger.info("Schema validation: %d/%d records valid", len(valid_records), len(raw_records))
    return valid_records


# ---------------------------------------------------------------------------
# Business-rule quality checks (Data Dictionary Appendix A)
# ---------------------------------------------------------------------------


def check_business_rules(record: dict[str, Any]) -> list[str]:
    """Apply business-rule validation checks to a single incident record.

    Implements the nine validation rules from the Data Dictionary
    (``schemas/data_dictionary.md``, Appendix A — Business Rules).

    Parameters
    ----------
    record : dict
        A single incident record conforming to the schema.

    Returns
    -------
    list[str]
        Human-readable descriptions of every rule violation found.
        An empty list means the record passes all checks.
    """
    warnings: list[str] = []
    rid = record.get("incident_id", "unknown")

    # Rule 1: incident_date <= report_date
    incident_date = record.get("incident_date")
    report_date = record.get("report_date")
    if incident_date and report_date and incident_date > report_date:
        warnings.append(f"[{rid}] Rule 1: incident_date ({incident_date}) > report_date ({report_date})")

    # Rule 2: incident_date <= incident_end_date
    end_date = record.get("incident_end_date")
    if incident_date and end_date and incident_date > end_date:
        warnings.append(f"[{rid}] Rule 2: incident_date ({incident_date}) > incident_end_date ({end_date})")

    # Rule 3: incident_date <= recovery_date
    outcome = record.get("outcome") or {}
    recovery_date = outcome.get("recovery_date")
    if incident_date and recovery_date and incident_date > recovery_date:
        warnings.append(f"[{rid}] Rule 3: incident_date ({incident_date}) > recovery_date ({recovery_date})")

    # Rule 4: if cargo_recovered is False, recovery_percentage should be 0 or null
    if outcome.get("cargo_recovered") is False:
        rp = outcome.get("recovery_percentage")
        if rp is not None and rp != 0:
            warnings.append(f"[{rid}] Rule 4: cargo_recovered=False but recovery_percentage={rp}")

    # Rule 5: if vehicle_stolen is False, vehicle_recovered should be null
    vehicle = record.get("vehicle") or {}
    if vehicle.get("vehicle_stolen") is False and vehicle.get("vehicle_recovered") is not None:
        warnings.append(f"[{rid}] Rule 5: vehicle_stolen=False but vehicle_recovered is not null")

    # Rule 6: if location_type != 'other', location_type_other should be null
    location = record.get("location") or {}
    if location.get("location_type") != "other" and location.get("location_type_other") is not None:
        warnings.append(f"[{rid}] Rule 6: location_type={location.get('location_type')} but location_type_other is set")

    # Rule 7: NIBRS-only fields populated only when source = 'nibrs'
    source = record.get("source")
    if source != "nibrs":
        reporting = record.get("reporting") or {}
        if reporting.get("nibrs_offense_codes") is not None:
            warnings.append(f"[{rid}] Rule 7: nibrs_offense_codes set for source={source}")
        if reporting.get("nibrs_cargo_theft_flag") is not None:
            warnings.append(f"[{rid}] Rule 7: nibrs_cargo_theft_flag set for source={source}")
        if location.get("nibrs_location_code") is not None:
            warnings.append(f"[{rid}] Rule 7: nibrs_location_code set for source={source}")
        if outcome.get("nibrs_clearance_code") is not None:
            warnings.append(f"[{rid}] Rule 7: nibrs_clearance_code set for source={source}")

    # Rule 8: total_estimated_loss == sum of cargo_items[].estimated_stolen_value
    cargo_items = record.get("cargo_items") or []
    total_loss = record.get("total_estimated_loss")
    if cargo_items and total_loss is not None:
        item_sum = sum(item.get("estimated_stolen_value", 0) for item in cargo_items)
        if abs(total_loss - item_sum) > 0.01:
            warnings.append(
                f"[{rid}] Rule 8: total_estimated_loss ({total_loss}) != "
                f"sum of cargo_items values ({item_sum})"
            )

    # Rule 9: if arrests_made is True, number_of_arrests >= 1
    if outcome.get("arrests_made") is True:
        n_arrests = outcome.get("number_of_arrests")
        if n_arrests is not None and n_arrests < 1:
            warnings.append(f"[{rid}] Rule 9: arrests_made=True but number_of_arrests={n_arrests}")

    return warnings


# ---------------------------------------------------------------------------
# DataFrame conversion
# ---------------------------------------------------------------------------


def _flatten_record(record: dict[str, Any]) -> dict[str, Any]:
    """Flatten a nested incident record into a single-level dict for DataFrame use.

    Nested objects (location, theft_classification, victim, reporting, outcome,
    metadata) are prefixed with their parent key.  ``cargo_items`` are aggregated
    into summary columns.
    """
    flat: dict[str, Any] = {}

    # Root-level scalar fields
    for key in (
        "incident_id", "source", "source_record_id",
        "report_date", "incident_date", "incident_time", "incident_end_date",
        "total_estimated_loss",
    ):
        flat[key] = record.get(key)

    # Nested objects → prefixed scalars
    for prefix, obj_key in [
        ("location", "location"),
        ("theft", "theft_classification"),
        ("victim", "victim"),
        ("reporting", "reporting"),
        ("outcome", "outcome"),
        ("meta", "metadata"),
    ]:
        obj = record.get(obj_key) or {}
        for k, v in obj.items():
            flat[f"{prefix}_{k}"] = v

    # Vehicle (nullable object)
    vehicle = record.get("vehicle") or {}
    for k, v in vehicle.items():
        flat[f"vehicle_{k}"] = v

    # Cargo items → aggregated summary
    items = record.get("cargo_items") or []
    flat["cargo_item_count"] = len(items)
    if items:
        flat["cargo_total_stolen_value"] = sum(
            it.get("estimated_stolen_value", 0) for it in items
        )
        flat["cargo_total_recovered_value"] = sum(
            it.get("estimated_recovered_value", 0) for it in items if it.get("estimated_recovered_value") is not None
        )
        categories = [it.get("commodity_category") for it in items if it.get("commodity_category")]
        flat["cargo_primary_category"] = categories[0] if categories else None
        flat["cargo_categories"] = categories if categories else None
        flat["cargo_has_hazmat"] = any(it.get("hazmat") is True for it in items)
    else:
        flat["cargo_total_stolen_value"] = None
        flat["cargo_total_recovered_value"] = None
        flat["cargo_primary_category"] = None
        flat["cargo_categories"] = None
        flat["cargo_has_hazmat"] = False

    return flat


def incidents_to_dataframe(
    records: list[dict[str, Any]],
    *,
    run_business_checks: bool = True,
) -> pd.DataFrame:
    """Convert validated incident records to a pandas DataFrame.

    Parameters
    ----------
    records : list[dict]
        Validated incident records (output of :func:`load_incidents`).
    run_business_checks : bool, default True
        Log business-rule warnings for each record.

    Returns
    -------
    pd.DataFrame
        Flattened DataFrame with proper dtypes.  Date columns are parsed as
        ``datetime64[ns]``, boolean columns as nullable ``boolean``, and
        categorical columns (source, theft_type, etc.) as ``category``.
    """
    if not records:
        return pd.DataFrame()

    # Flatten and optionally run business checks
    flat_rows: list[dict[str, Any]] = []
    for record in records:
        if run_business_checks:
            violations = check_business_rules(record)
            for v in violations:
                logger.warning("Business rule: %s", v)
        flat_rows.append(_flatten_record(record))

    df = pd.DataFrame(flat_rows)

    # ---- Dtype conversions ----

    # Dates
    date_cols = [
        "incident_date", "report_date", "incident_end_date",
        "outcome_recovery_date", "meta_created_at", "meta_updated_at",
    ]
    for col in date_cols:
        if col in df.columns:
            df[col] = pd.to_datetime(df[col], errors="coerce")

    # Booleans (nullable)
    bool_cols = [
        "reporting_reported_to_law_enforcement",
        "reporting_insurance_claim_filed",
        "reporting_reported_to_cargonet",
        "reporting_reported_to_nicb",
        "reporting_reported_to_fmcsa",
        "outcome_cargo_recovered",
        "outcome_arrests_made",
        "outcome_prosecution_initiated",
        "outcome_organized_crime_suspected",
        "outcome_cross_border",
        "outcome_insider_involvement",
        "vehicle_vehicle_stolen",
        "vehicle_vehicle_recovered",
        "vehicle_gps_equipped",
        "vehicle_seal_intact",
        "cargo_has_hazmat",
        "theft_force_used",
        "meta_duplicate_flag",
        "victim_multiple_victims",
    ]
    for col in bool_cols:
        if col in df.columns:
            df[col] = df[col].astype("boolean")

    # Categoricals
    cat_cols = {
        "source": VALID_SOURCES,
        "theft_theft_type": [
            "straight_theft", "hijacking", "pilferage", "fictitious_pickup",
            "strategic_fraud", "warehouse_theft", "rail_theft", "facility_burglary",
            "identity_fraud", "cyber_enabled", "other",
        ],
        "theft_mode": [
            "truck", "rail", "maritime", "air", "intermodal", "pipeline", "other",
        ],
        "theft_attempted_vs_completed": ["attempted", "completed"],
        "theft_supply_chain_stage": [
            "in_transit", "at_rest_origin", "at_rest_destination",
            "at_rest_intermediate", "warehouse", "intermodal_transfer",
            "last_mile", "cross_dock", "other",
        ],
        "location_location_type": [
            "truck_stop", "distribution_center", "warehouse", "rail_yard",
            "port_facility", "staging_area", "en_route", "rest_area",
            "parking_lot", "intermodal_facility", "drop_lot", "shipper_facility",
            "receiver_facility", "fuel_station", "weigh_station", "other",
        ],
        "victim_victim_type": [
            "carrier", "shipper", "receiver", "3pl", "broker",
            "warehouse", "intermodal_operator", "other",
        ],
        "victim_carrier_size": ["small", "medium", "large"],
        "meta_data_quality_flag": [
            "verified", "unverified", "imputed", "estimated", "aggregate",
        ],
        "cargo_primary_category": [
            "food_beverage", "electronics", "pharmaceuticals", "metals",
            "automotive_parts", "clothing_textiles", "household_goods",
            "industrial_equipment", "building_materials", "chemicals",
            "alcohol_tobacco", "tobacco_vaping", "personal_care",
            "medical_devices", "agricultural_products", "fuel_energy",
            "retail_mixed", "other",
        ],
    }
    for col, cats in cat_cols.items():
        if col in df.columns:
            df[col] = pd.Categorical(df[col], categories=cats)

    # Numeric
    numeric_cols = [
        "total_estimated_loss",
        "cargo_total_stolen_value",
        "cargo_total_recovered_value",
        "outcome_recovery_percentage",
        "outcome_number_of_arrests",
        "reporting_insurance_claim_amount",
        "reporting_days_to_report",
        "outcome_days_to_recovery",
        "meta_confidence_score",
        "location_latitude",
        "location_longitude",
    ]
    for col in numeric_cols:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")

    return df


# ---------------------------------------------------------------------------
# Filtering helpers
# ---------------------------------------------------------------------------


def filter_incidents(
    df: pd.DataFrame,
    *,
    source: str | list[str] | None = None,
    start_date: str | None = None,
    end_date: str | None = None,
    states: list[str] | None = None,
    theft_types: list[str] | None = None,
    exclude_duplicates: bool = True,
) -> pd.DataFrame:
    """Filter an incident DataFrame by common criteria.

    Parameters
    ----------
    df : pd.DataFrame
        Incident DataFrame from :func:`incidents_to_dataframe`.
    source : str or list[str], optional
        Keep only records from these source(s).
    start_date : str, optional
        ISO-8601 date string.  Keep incidents on or after this date.
    end_date : str, optional
        ISO-8601 date string.  Keep incidents on or before this date.
    states : list[str], optional
        Two-letter state abbreviations to include.
    theft_types : list[str], optional
        Theft-type enum values to include.
    exclude_duplicates : bool, default True
        Drop records where ``meta_duplicate_flag`` is True.

    Returns
    -------
    pd.DataFrame
        Filtered copy of the input DataFrame.
    """
    mask = pd.Series(True, index=df.index)

    if exclude_duplicates and "meta_duplicate_flag" in df.columns:
        mask &= df["meta_duplicate_flag"].fillna(False) == False  # noqa: E712

    if source is not None:
        sources = [source] if isinstance(source, str) else source
        mask &= df["source"].isin(sources)

    if start_date is not None:
        mask &= df["incident_date"] >= pd.Timestamp(start_date)

    if end_date is not None:
        mask &= df["incident_date"] <= pd.Timestamp(end_date)

    if states is not None:
        mask &= df["location_state"].isin(states)

    if theft_types is not None:
        mask &= df["theft_theft_type"].isin(theft_types)

    filtered = df.loc[mask].copy()
    logger.info("Filter: %d → %d records", len(df), len(filtered))
    return filtered


# ---------------------------------------------------------------------------
# Convenience: load everything in one call
# ---------------------------------------------------------------------------


def load_and_prepare(
    data_path: str | Path,
    *,
    schema_path: str | Path | None = None,
    validate: bool = True,
    strict: bool = False,
    **filter_kwargs: Any,
) -> pd.DataFrame:
    """Load, validate, convert, and filter incident data in one step.

    Combines :func:`load_incidents`, :func:`incidents_to_dataframe`, and
    :func:`filter_incidents` for quick interactive or scripted use.

    Parameters
    ----------
    data_path : str or Path
        Path to the JSON/JSONL data file.
    schema_path : str or Path, optional
        Path to ``incident_schema.json``.
    validate : bool, default True
        Validate each record against the schema.
    strict : bool, default False
        Raise on first schema error instead of skipping.
    **filter_kwargs
        Passed through to :func:`filter_incidents`.

    Returns
    -------
    pd.DataFrame
        Analysis-ready DataFrame.
    """
    records = load_incidents(data_path, schema_path=schema_path, validate=validate, strict=strict)
    df = incidents_to_dataframe(records)
    if filter_kwargs:
        df = filter_incidents(df, **filter_kwargs)
    return df


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------


def main() -> None:
    """Command-line entry point for data loading and validation."""
    parser = argparse.ArgumentParser(
        description="Load and validate cargo theft incident data."
    )
    parser.add_argument("data_path", help="Path to incident JSON or JSONL file")
    parser.add_argument("--schema", default=None, help="Path to incident_schema.json")
    parser.add_argument("--no-validate", action="store_true", help="Skip schema validation")
    parser.add_argument("--strict", action="store_true", help="Fail on first validation error")
    parser.add_argument("--source", nargs="*", help="Filter by source type(s)")
    parser.add_argument("--state", nargs="*", help="Filter by state abbreviation(s)")
    parser.add_argument("--start-date", help="Filter: incidents on or after (YYYY-MM-DD)")
    parser.add_argument("--end-date", help="Filter: incidents on or before (YYYY-MM-DD)")
    parser.add_argument("-v", "--verbose", action="store_true", help="Enable debug logging")
    args = parser.parse_args()

    logging.basicConfig(
        level=logging.DEBUG if args.verbose else logging.INFO,
        format="%(levelname)s: %(message)s",
    )

    df = load_and_prepare(
        args.data_path,
        schema_path=args.schema,
        validate=not args.no_validate,
        strict=args.strict,
        source=args.source,
        states=args.state,
        start_date=args.start_date,
        end_date=args.end_date,
    )

    print(f"\nLoaded {len(df)} incidents")
    print(f"Columns: {len(df.columns)}")
    print(f"\nSource distribution:\n{df['source'].value_counts().to_string()}")
    print(f"\nDate range: {df['incident_date'].min()} — {df['incident_date'].max()}")
    if "location_state" in df.columns:
        print(f"States represented: {df['location_state'].nunique()}")
    print(f"\nMissing values (top 10):")
    missing = df.isnull().sum().sort_values(ascending=False).head(10)
    print(missing.to_string())


if __name__ == "__main__":
    main()
