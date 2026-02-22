# Cargo Theft Incident Data Dictionary

**Version:** 1.0  
**Schema Reference:** `incident_schema.json` (JSON Schema Draft 2020-12)  
**Last Updated:** 2026-02-22  

This data dictionary documents every field in the Cargo Theft Incident unified schema. The schema accommodates data from five source types: FBI NIBRS, carrier surveys, insurance claims, voluntary reports, and industry databases (e.g., CargoNet, NICB).

---

## How to Read This Dictionary

| Column | Description |
|--------|-------------|
| **Field Name** | JSON path from root object (dot notation for nested fields) |
| **Type** | JSON Schema data type. `[type, null]` indicates nullable fields |
| **Required** | Whether the field must be present for a valid record |
| **Description** | Business definition and analytical purpose |
| **Valid Values** | Enumerated values, format constraints, or range restrictions |
| **Source Mapping** | Which data sources typically populate this field |
| **Notes** | Data quality considerations, business rules, or implementation guidance |

### Source Abbreviations

| Abbreviation | Source |
|---|---|
| **NIBRS** | FBI National Incident-Based Reporting System |
| **CS** | Carrier Survey instrument |
| **IC** | Insurance Claims data |
| **VR** | Voluntary Reports (industry self-reporting) |
| **IDB** | Industry Databases (CargoNet, NICB, Overhaul, etc.) |

---

## 1. Root-Level Fields

| Field Name | Type | Required | Description | Valid Values | Source Mapping | Notes |
|---|---|---|---|---|---|---|
| `incident_id` | string | Yes | Unique identifier for this incident record, assigned upon ingestion into the unified database. | UUID v4 format (e.g., `550e8400-e29b-41d4-a716-446655440000`) | Generated internally | Not sourced from external systems. Assigned during ETL ingestion. |
| `source` | string | Yes | The primary data source from which this incident record originated. | `nibrs`, `carrier_survey`, `insurance_claim`, `voluntary_report`, `industry_database` | Assigned during ingestion | Determines which fields are expected to be populated. NIBRS records have ORI/offense codes; carrier surveys have USDOT; insurance claims have claim numbers. |
| `source_record_id` | string or null | No | Original record identifier from the source system. | Free text | NIBRS: Incident Number (DE 2); CS: Survey response ID; IC: Claim number; IDB: CargoNet case ID | Enables traceability back to the originating system. Should be preserved for deduplication. |
| `report_date` | string | Yes | Date when the incident was reported to the source system. | ISO 8601 date: `YYYY-MM-DD` | All sources | May differ significantly from incident_date, especially for insurance claims filed weeks after the event. |
| `incident_date` | string | Yes | Date when the cargo theft occurred or was discovered. | ISO 8601 date: `YYYY-MM-DD` | NIBRS: DE 3; CS: Q2; IC: Date of loss; VR: Incident date; IDB: Event date | For thefts discovered after the fact, this is the discovery date. Use incident_end_date for the range. |
| `incident_time` | string or null | No | Approximate time of theft in 24-hour format. | `HH:MM` or `HH:MM:SS` (regex: `^([01]\d\|2[0-3]):[0-5]\d(:[0-5]\d)?$`) | NIBRS: DE 3 (hour only); CS: Q3; IDB: Event time | Often unknown for thefts at rest. NIBRS only captures the hour. Carrier surveys may collect approximate timeframe (e.g., "overnight"). |
| `incident_end_date` | string or null | No | End date for incidents spanning multiple days. | ISO 8601 date: `YYYY-MM-DD` | CS: Q2b; IC: Coverage period | Used when cargo was last seen on one date and theft discovered on another. Null for single-day incidents. |

---

## 2. Location Object

All fields nested under `location.*`.

| Field Name | Type | Required | Description | Valid Values | Source Mapping | Notes |
|---|---|---|---|---|---|---|
| `location.state` | string | Yes | Two-letter USPS state abbreviation where the theft occurred. | `^[A-Z]{2}$` (e.g., `CA`, `TX`, `FL`) | All sources | Required for all records. Minimum geographic resolution. Top states for cargo theft: CA, TX, FL, IL, GA. |
| `location.state_fips` | string or null | No | Two-digit FIPS state code. | `^\\d{2}$` (e.g., `06` for CA, `48` for TX) | NIBRS, geocoded records | Enables joins to Census and BLS datasets. Can be derived from state abbreviation. |
| `location.county_fips` | string or null | No | Five-digit FIPS county code (state + county). | `^\\d{5}$` (e.g., `06037` for Los Angeles County) | NIBRS: derived from ORI; geocoded records | Available from NIBRS via agency ORI lookup. Can be geocoded from address/ZIP for other sources. |
| `location.city` | string or null | No | City or municipality name where the theft occurred. | Free text | CS: Q4; IC: Loss location; VR: City; IDB: City | Not standardized across sources. Consider Census place name normalization for analysis. |
| `location.zip_code` | string or null | No | Five-digit or ZIP+4 postal code. | `^\\d{5}(-\\d{4})?$` (e.g., `90210`, `90210-1234`) | CS: Q4; IC: Loss location ZIP; VR: ZIP | Good geographic granularity for hotspot mapping. Not available from NIBRS. |
| `location.latitude` | number or null | No | Latitude coordinate (WGS84 datum). | 24.0 to 72.0 (US territory bounds including Alaska) | Geocoded from address; IDB: GPS coordinates | Available when GPS-equipped vehicles provide location data, or geocoded from address fields. |
| `location.longitude` | number or null | No | Longitude coordinate (WGS84 datum). | -180.0 to -65.0 (US territory bounds including Alaska/Hawaii) | Geocoded from address; IDB: GPS coordinates | Paired with latitude for spatial analysis. |
| `location.location_type` | string or null | No | Type of location where the theft occurred. | `truck_stop`, `distribution_center`, `warehouse`, `rail_yard`, `port_facility`, `staging_area`, `en_route`, `rest_area`, `parking_lot`, `intermodal_facility`, `drop_lot`, `shipper_facility`, `receiver_facility`, `fuel_station`, `weigh_station`, `other`, null | CS: Q5; IDB: Location type; VR: Location type | Aligns with CargoNet location categories. Not directly available from NIBRS (uses different location coding). Insurance claims may not specify. |
| `location.location_type_other` | string or null | No | Free-text description when location_type is 'other'. | Free text | CS: Q5a; VR: Location detail | Business rule: Should be null when location_type is any value other than 'other'. |
| `location.nibrs_location_code` | string or null | No | NIBRS Data Element 9 (Location Type) two-digit code. | `^\\d{2}$`. Key codes: `02`=Bank, `08`=Commercial/Office, `14`=Hotel/Motel, `18`=Parking Lot/Garage, `19`=Rental Storage, `20`=Residence, `25`=Other/Unknown | NIBRS only | NIBRS uses a different location taxonomy than the industry. See source_crosswalk.md for mapping between NIBRS codes and location_type. |
| `location.highway_route` | string or null | No | Highway or route designation for en-route thefts. | Free text (e.g., `I-10`, `US-95`, `SR-99`) | CS: Q5b; VR: Route info; IDB: Route | Primarily relevant when location_type is 'en_route'. Useful for identifying high-risk corridors. |

---

## 3. Theft Classification Object

All fields nested under `theft_classification.*`.

| Field Name | Type | Required | Description | Valid Values | Source Mapping | Notes |
|---|---|---|---|---|---|---|
| `theft_classification.theft_type` | string | Yes | Primary classification of the theft method. | `straight_theft`, `hijacking`, `pilferage`, `fictitious_pickup`, `strategic_fraud`, `warehouse_theft`, `rail_theft`, `facility_burglary`, `identity_fraud`, `cyber_enabled`, `other` | CS: Q6; IDB: Theft type; VR: Theft category | **straight_theft**: Entire trailer/container taken. **hijacking**: Vehicle taken by force/threat. **pilferage**: Partial theft from sealed cargo. **fictitious_pickup**: Fraudulent carrier identity to obtain cargo. **strategic_fraud**: Sophisticated fraud schemes. NIBRS records require mapping from offense codes (see crosswalk). |
| `theft_classification.theft_type_other` | string or null | No | Free-text description when theft_type is 'other'. | Free text | CS: Q6a; VR: Detail | Business rule: Populate only when theft_type = 'other'. |
| `theft_classification.attempted_vs_completed` | string or null | No | Whether the theft was attempted or completed. | `attempted`, `completed`, null | NIBRS: DE 7; CS: Q7; IDB: Status | Maps directly to NIBRS Data Element 7 (Offense Attempted/Completed): `A` = attempted, `C` = completed. |
| `theft_classification.mode` | string or null | No | Transportation mode of the cargo at the time of theft. | `truck`, `rail`, `maritime`, `air`, `intermodal`, `pipeline`, `other`, null | CS: Q8; IC: Shipment mode; IDB: Mode | Truck accounts for ~85% of cargo theft nationally. Mode may be inferred from location_type (e.g., rail_yard → rail) when not directly reported. |
| `theft_classification.supply_chain_stage` | string or null | No | Stage in the supply chain where the theft occurred. | `in_transit`, `at_rest_origin`, `at_rest_destination`, `at_rest_intermediate`, `warehouse`, `intermodal_transfer`, `last_mile`, `cross_dock`, `other`, null | CS: Q9; IDB: Supply chain position | Critical for vulnerability analysis. 'at_rest_intermediate' captures stops at truck stops, rest areas, etc. during transit. Not directly available from NIBRS or most insurance claims. |
| `theft_classification.modus_operandi` | string or null | No | Free-text narrative of the theft method. | Free text (max 2000 chars recommended) | NIBRS: Narrative; VR: Description; IDB: MO notes | Valuable for trend analysis and identifying organized crime patterns. May contain sensitive investigative details — redact before publication. |
| `theft_classification.force_used` | boolean or null | No | Whether physical force, weapons, or threats were used. | `true`, `false`, null | NIBRS: DE 13 (Type Weapon/Force); CS: Q10; IDB: Violence indicator | Distinguishes hijacking/robbery from opportunistic theft. NIBRS provides granular weapon type data via DE 13. |

---

## 4. Cargo Items Array

Array of objects at `cargo_items[].*`. Supports multiple commodity types per incident.

| Field Name | Type | Required | Description | Valid Values | Source Mapping | Notes |
|---|---|---|---|---|---|---|
| `cargo_items[].commodity_type_stcc` | string or null | No | Standard Transportation Commodity Code (STCC). | `^\\d{2,7}$` (e.g., `2011` for meat products) | CS: Q12 (if known); IC: Commodity code; IDB: STCC | Used primarily by railroads and intermodal carriers. May not be available for motor carrier incidents. 2-digit = broad category, 7-digit = specific product. |
| `cargo_items[].commodity_type_nmfc` | string or null | No | National Motor Freight Classification code. | Alphanumeric NMFC code | CS: Q12a; IC: Freight class | Used by LTL (less-than-truckload) carriers. Complements STCC for motor carrier shipments. Not applicable to rail or maritime. |
| `cargo_items[].commodity_description` | string | Yes | Human-readable description of the stolen commodity. | Free text (e.g., "consumer electronics — televisions") | All sources | Required for every cargo item. Should be specific enough for commodity categorization but must not include proprietary brand or lot information in published data. |
| `cargo_items[].commodity_category` | string or null | No | Standardized commodity category for analytical grouping. | `food_beverage`, `electronics`, `pharmaceuticals`, `metals`, `automotive_parts`, `clothing_textiles`, `household_goods`, `industrial_equipment`, `building_materials`, `chemicals`, `alcohol_tobacco`, `tobacco_vaping`, `personal_care`, `medical_devices`, `agricultural_products`, `fuel_energy`, `retail_mixed`, `other`, null | CS: Q11; IDB: Commodity category; IC: Product type | Aligns with CargoNet's top theft commodity categories. Can be assigned algorithmically from commodity_description or STCC code when not directly reported. |
| `cargo_items[].nibrs_property_code` | string or null | No | NIBRS Data Element 15 (Property Description) two-digit code. | `^\\d{2}$`. Key codes: `03`=Automobiles, `04`=Bicycles, `17`=Consumable Goods, `26`=Household Goods, `38`=Office Equipment, `77`=Other | NIBRS only | NIBRS property description codes are very broad and do not map cleanly to cargo theft commodity categories. See crosswalk for approximate mapping. |
| `cargo_items[].declared_value` | number or null | No | Declared shipment value from the bill of lading. | >= 0 (USD) | CS: Q13; IC: Insured value; IDB: Declared value | May differ substantially from actual market value. Shippers sometimes under-declare to reduce freight costs. Over-declaration may indicate insurance fraud. |
| `cargo_items[].estimated_stolen_value` | number | Yes | Estimated dollar value of the stolen portion. | >= 0 (USD) | NIBRS: DE 16; CS: Q14; IC: Claim amount; IDB: Loss value | **Primary loss metric.** Required for every cargo item. Valuation methods differ across sources — see valuation_method field. NIBRS uses "value of property" (DE 16). |
| `cargo_items[].valuation_method` | string or null | No | Method used to determine estimated_stolen_value. | `wholesale`, `retail`, `replacement_cost`, `declared`, `insurance_assessed`, `unknown`, null | CS: Q14a; IC: Basis of claim | **Critical for cross-source comparison.** Wholesale values are typically 30-50% lower than retail. Insurance-assessed values may include adjustment factors. Unknown when source does not specify. |
| `cargo_items[].estimated_recovered_value` | number or null | No | Estimated dollar value of cargo recovered. | >= 0 (USD) | NIBRS: DE 16 (recovered); IDB: Recovered value | Null when recovery status is unknown. May be less than stolen value due to damage, depreciation, or partial recovery. |
| `cargo_items[].unit_of_measure` | string or null | No | Unit of measure for quantity fields. | Free text (e.g., `pallets`, `cases`, `pounds`, `each`, `cartons`) | CS: Q15; IC: Unit; IDB: UOM | Not standardized across sources. Varies by commodity type. |
| `cargo_items[].quantity_stolen` | number or null | No | Quantity of cargo stolen in the specified unit. | >= 0 | CS: Q15; IC: Quantity lost; IDB: Qty stolen | Null when quantity is unknown. For full-load thefts, quantity may not be itemized. |
| `cargo_items[].quantity_recovered` | number or null | No | Quantity of cargo recovered. | >= 0 | IDB: Qty recovered | Null when unknown. Should be <= quantity_stolen. |
| `cargo_items[].hazmat` | boolean or null | No | Whether the stolen cargo included hazardous materials. | `true`, `false`, null | CS: Q16; IC: Hazmat flag | Triggers additional regulatory reporting requirements. Relevant for public safety and environmental response. |

---

## 5. Vehicle Object

Nullable object at `vehicle.*`. Null when vehicle information is unavailable or not applicable.

| Field Name | Type | Required | Description | Valid Values | Source Mapping | Notes |
|---|---|---|---|---|---|---|
| `vehicle.vehicle_type` | string or null | No | Type of vehicle or conveyance involved. | `tractor_trailer`, `straight_truck`, `container`, `rail_car`, `van`, `box_truck`, `flatbed`, `tanker`, `refrigerated`, `other`, null | CS: Q17; IDB: Vehicle type; VR: Equipment type | Most common: tractor_trailer (~60%), straight_truck (~15%), container (~10%). Not directly captured in NIBRS cargo theft data. |
| `vehicle.vehicle_stolen` | boolean or null | No | Whether the vehicle/tractor itself was stolen. | `true`, `false`, null | NIBRS: Offense 240; CS: Q18; IDB: Vehicle stolen flag | Distinguishes cargo-only theft (cargo removed from unattended trailer) from vehicle theft (entire rig taken). NIBRS captures this via Motor Vehicle Theft offense code 240. |
| `vehicle.vehicle_recovered` | boolean or null | No | Whether the stolen vehicle was subsequently recovered. | `true`, `false`, null | NIBRS: DE 17; IDB: Vehicle recovery | Business rule: Should be null if vehicle_stolen is false or null. |
| `vehicle.trailer_number` | string or null | No | Trailer identification number. | Free text | CS: Q19; IDB: Trailer ID | **PII consideration:** Should be anonymized or excluded from published datasets. Useful for cross-referencing with law enforcement recovery databases. |
| `vehicle.trailer_type` | string or null | No | Specific trailer type description. | Free text (e.g., `dry van 53ft`, `reefer 48ft`, `chassis`, `intermodal container 40ft`) | CS: Q17a; IDB: Equipment detail | More granular than vehicle_type. Useful for analyzing theft patterns by equipment type. |
| `vehicle.seal_intact` | boolean or null | No | Whether the trailer/container seal was intact after theft discovery. | `true`, `false`, null | CS: Q20; IDB: Seal status | **Key forensic indicator.** Intact seal + missing cargo suggests insider involvement or theft at origin. Broken seal suggests in-transit pilferage or unauthorized access. |
| `vehicle.gps_equipped` | boolean or null | No | Whether the vehicle/cargo had GPS tracking. | `true`, `false`, null | CS: Q21; IDB: Technology flags | Relevant for evaluating technology effectiveness in theft prevention and recovery. |
| `vehicle.security_features` | array or null | No | Security features present at time of theft. | Array of: `gps_tracker`, `electronic_seal`, `king_pin_lock`, `air_brake_lock`, `covert_tracking`, `geofencing`, `camera_system`, `alarm_system`, `other` | CS: Q22; IDB: Security features | Multiple selections allowed. Useful for analyzing whether security investments reduce theft success rates. |

---

## 6. Victim Object

All fields nested under `victim.*`.

| Field Name | Type | Required | Description | Valid Values | Source Mapping | Notes |
|---|---|---|---|---|---|---|
| `victim.victim_type` | string | Yes | Primary role of the victim entity in the supply chain. | `carrier`, `shipper`, `receiver`, `3pl`, `broker`, `warehouse`, `intermodal_operator`, `other` | NIBRS: DE 25 (Type of Victim); CS: Q23; IC: Policyholder type; IDB: Victim type | Determines which entity bears the primary loss. **carrier**: Motor carrier transporting the goods. **shipper**: Entity that shipped/consigned the goods. **3pl**: Third-party logistics provider. **broker**: Freight broker who arranged transport. |
| `victim.victim_type_other` | string or null | No | Free-text description when victim_type is 'other'. | Free text | CS: Q23a | Business rule: Populate only when victim_type = 'other'. |
| `victim.carrier_usdot` | string or null | No | FMCSA USDOT number for the carrier involved. | `^\\d{1,8}$` (1-8 digit number) | CS: Q24; IDB: USDOT; FMCSA cross-reference | **Key join field** to FMCSA SAFER database for carrier size, safety rating, operating authority, and inspection history. **PII consideration:** Anonymize in published data — use carrier_size instead. |
| `victim.carrier_mc_number` | string or null | No | FMCSA Motor Carrier (MC) number. | `^\\d{1,7}$` (1-7 digit number) | CS: Q24a; IDB: MC number | Alternative carrier identifier. Required for interstate for-hire carriers. Same PII considerations as USDOT. |
| `victim.carrier_size` | string or null | No | Carrier fleet size category. | `small` (<50 power units), `medium` (50-500), `large` (>500), null | Derived from FMCSA data via carrier_usdot | Can be derived from FMCSA registration data when USDOT is available. Directly reported in some carrier surveys. |
| `victim.industry_naics` | string or null | No | NAICS code for the shipper or victim business. | `^\\d{2,6}$` (2-6 digit code). Key codes: `484`=Truck Transportation, `493`=Warehousing, `325`=Chemical Mfg, `311`=Food Mfg, `334`=Computer/Electronics Mfg | CS: Q25; IC: Policyholder industry; derived from business records | Enables analysis of which industries are most targeted. Full 6-digit provides maximum specificity; 2-3 digit available when exact code unknown. |
| `victim.multiple_victims` | boolean or null | No | Whether multiple entities sustained losses. | `true`, `false`, null | CS: Q26; IC: Multiple claimants flag | Common in cargo theft: carrier loses the vehicle, shipper loses the goods, receiver loses expected inventory. This field indicates complexity beyond a single victim. |

---

## 7. Reporting Object

All fields nested under `reporting.*`.

| Field Name | Type | Required | Description | Valid Values | Source Mapping | Notes |
|---|---|---|---|---|---|---|
| `reporting.reported_to_law_enforcement` | boolean | Yes | Whether the incident was reported to any law enforcement agency. | `true`, `false` | CS: Q27; IC: Police report filed; VR: LE reported; IDB: LE report flag | **Critical underreporting indicator.** Many carriers do not report thefts to law enforcement due to insurance concerns, reputational risk, or perceived futility. Required field to quantify the "dark figure" of cargo crime. |
| `reporting.law_enforcement_case_number` | string or null | No | Law enforcement case or report number. | Free text | NIBRS: DE 2 (Incident Number); CS: Q27a; IC: Police report # | **PII consideration:** Anonymize in published data. Useful for deduplication and cross-referencing with NIBRS. |
| `reporting.law_enforcement_agency_ori` | string or null | No | NIBRS Originating Agency Identifier (ORI). | `^[A-Z]{2}\\d{7}$` (2 letters + 7 digits, e.g., `CA0190000`) | NIBRS: DE 1 (ORI Number) | Only populated for NIBRS-sourced records. Enables joins to FBI agency reference data for agency name, jurisdiction, and population served. |
| `reporting.law_enforcement_agency_name` | string or null | No | Name of the reporting law enforcement agency. | Free text | CS: Q27b; VR: Agency name; derived from ORI | Human-readable supplement to ORI code. Can be derived from ORI via FBI agency lookup tables. |
| `reporting.nibrs_offense_codes` | array or null | No | NIBRS UCR offense code(s) for this incident. | Array of: `120` (Robbery), `220` (Burglary/B&E), `23D` (Theft From Building), `23F` (Theft From Motor Vehicle), `23H` (All Other Larceny), `240` (Motor Vehicle Theft), `26A` (False Pretenses/Swindle), `26B` (Credit Card/ATM Fraud), `26C` (Impersonation), `26E` (Wire Fraud), `210` (Extortion/Blackmail), `270` (Embezzlement), `510` (Bribery) | NIBRS only | Per the FBI NIBRS Cargo Theft Addendum, these 13 offense codes are the only valid codes when Data Element 2A (Cargo Theft) = Y. An incident may involve multiple offenses. |
| `reporting.nibrs_cargo_theft_flag` | string or null | No | NIBRS Data Element 2A — cargo theft flag. | `Y` (Yes), `N` (No), null | NIBRS only | Mandatory for all NIBRS property crime incidents. Set to Y when the incident meets the UCR cargo theft definition. Only applicable to NIBRS-sourced records. |
| `reporting.insurance_claim_filed` | boolean or null | No | Whether an insurance claim was filed. | `true`, `false`, null | CS: Q28; IC: always true; IDB: Claim indicator | For insurance-sourced records, this is always true by definition. Useful for survey and voluntary report records to understand insurance utilization rates. |
| `reporting.insurance_claim_amount` | number or null | No | Dollar amount of the insurance claim. | >= 0 (USD) | IC: Claim amount; IDB: Claim value | May differ from estimated_stolen_value due to deductibles, coverage limits, policy exclusions, or insurer assessment. |
| `reporting.insurance_claim_status` | string or null | No | Current status of the insurance claim. | `pending`, `approved`, `denied`, `settled`, `withdrawn`, null | IC: Claim status | Point-in-time status. May change over the life of the claim. 'settled' indicates final payment made. |
| `reporting.reported_to_cargonet` | boolean or null | No | Whether reported to CargoNet (Verisk). | `true`, `false`, null | CS: Q29; IDB: CargoNet indicator | CargoNet is the primary private-sector cargo theft database. Records originating from IDB where the source is CargoNet should have this set to true. |
| `reporting.reported_to_nicb` | boolean or null | No | Whether reported to the National Insurance Crime Bureau. | `true`, `false`, null | CS: Q30; IC: NICB reported | NICB focuses on insurance fraud and organized vehicle/cargo theft rings. |
| `reporting.reported_to_fmcsa` | boolean or null | No | Whether reported to FMCSA. | `true`, `false`, null | CS: Q31 | FMCSA does not currently have a dedicated cargo theft reporting mechanism but collects some data through safety complaints and investigation triggers. |
| `reporting.days_to_report` | integer or null | No | Days between incident_date and report_date. | >= 0 | Computed: report_date - incident_date | **Computed field.** Not directly sourced — calculated during ingestion. Useful for analyzing reporting timeliness across sources. |

---

## 8. Outcome Object

Nullable object at `outcome.*`. Null when outcome data is unavailable.

| Field Name | Type | Required | Description | Valid Values | Source Mapping | Notes |
|---|---|---|---|---|---|---|
| `outcome.cargo_recovered` | boolean or null | No | Whether any stolen cargo was recovered. | `true`, `false`, null | NIBRS: DE 14/17; IDB: Recovery flag; IC: Recovery status | Null when recovery status is unknown. Even partial recovery counts as true — see recovery_percentage for granularity. |
| `outcome.recovery_percentage` | number or null | No | Percentage of stolen cargo value recovered (0-100). | 0 to 100 | IDB: Recovery %; IC: Recovery amount / loss amount | Computed as (recovered_value / stolen_value) * 100 when item-level data is available. Direct reporting from some industry databases. |
| `outcome.recovery_date` | string or null | No | Date when cargo was recovered. | ISO 8601 date: `YYYY-MM-DD` | NIBRS: DE 17 (Date Recovered); IDB: Recovery date | Null if not recovered or date unknown. NIBRS captures this in Data Element 17. |
| `outcome.days_to_recovery` | integer or null | No | Days between incident_date and recovery_date. | >= 0 | Computed: recovery_date - incident_date | **Computed field.** Useful for understanding how quickly stolen cargo is recovered — critical for perishable goods. |
| `outcome.arrests_made` | boolean or null | No | Whether arrests were made. | `true`, `false`, null | NIBRS: Arrestee segment; IDB: Arrest flag | NIBRS provides detailed arrestee data (name, demographics, charges) in the Arrestee Segment. Only the boolean indicator is captured here. |
| `outcome.number_of_arrests` | integer or null | No | Total number of arrests made. | >= 0 | NIBRS: Count of arrestee records; IDB: Arrest count | Null when unknown. Should be >= 1 when arrests_made is true. |
| `outcome.prosecution_initiated` | boolean or null | No | Whether criminal prosecution was initiated. | `true`, `false`, null | IDB: Prosecution flag; LE follow-up | Rarely available from initial reports. May be updated as case progresses. |
| `outcome.organized_crime_suspected` | boolean or null | No | Whether organized criminal activity was suspected. | `true`, `false`, null | IDB: Org crime flag; LE intelligence | Important for understanding the sophistication of cargo theft operations. CargoNet and law enforcement intelligence may flag patterns indicative of organized rings. |
| `outcome.cross_border` | boolean or null | No | Whether the theft involved cross-border elements. | `true`, `false`, null | IDB: Cross-border flag; LE investigation | Indicates stolen cargo was moved across US borders or theft involved international criminal networks. Triggers federal jurisdiction considerations. |
| `outcome.insider_involvement` | boolean or null | No | Whether an insider was suspected or involved. | `true`, `false`, null | IDB: Insider flag; LE investigation | Insider involvement includes employees, contractors, or anyone with authorized access who facilitated the theft. Indicator of supply chain security vulnerabilities. |
| `outcome.nibrs_clearance_code` | string or null | No | NIBRS Data Element 4 (Cleared Exceptionally). | `A` (Death of offender), `B` (Prosecution declined), `C` (Juvenile/no custody), `D` (Victim refused to cooperate), `E` (Extradition denied), `N` (Not applicable), null | NIBRS only | Only populated for NIBRS-sourced records where the case was cleared exceptionally (not by arrest). Standard clearance by arrest is indicated by arrests_made = true. |

---

## 9. Metadata Object

All fields nested under `metadata.*`.

| Field Name | Type | Required | Description | Valid Values | Source Mapping | Notes |
|---|---|---|---|---|---|---|
| `metadata.data_quality_flag` | string | Yes | Quality classification for this record. | `verified`, `unverified`, `imputed`, `estimated`, `aggregate` | Assigned during quality assessment | **verified**: Cross-referenced across 2+ sources. **unverified**: Single source, not independently confirmed. **imputed**: Some fields statistically imputed. **estimated**: Values are estimates, not direct observations. **aggregate**: Record represents aggregated data (e.g., monthly insurance totals). |
| `metadata.confidence_score` | number or null | No | Data quality confidence score (0.0-1.0). | 0.0 to 1.0 | Computed during integration | Weighted score based on: source reliability (0.3), field completeness (0.3), cross-validation results (0.2), data recency (0.2). Null for newly ingested records pending quality assessment. |
| `metadata.fields_imputed` | array or null | No | List of field names that were imputed. | Array of JSON path strings (e.g., `["location.county_fips", "theft_classification.mode"]`) | Assigned during imputation | Enables analysts to distinguish observed from estimated values. Critical for methodological transparency. |
| `metadata.created_at` | string | Yes | Timestamp when record was created in unified database. | ISO 8601 datetime (e.g., `2026-01-15T14:30:00Z`) | System-generated | Immutable after initial creation. |
| `metadata.updated_at` | string | Yes | Timestamp when record was last modified. | ISO 8601 datetime | System-generated | Updated on any field change. Enables incremental data extracts. |
| `metadata.ingestion_batch_id` | string or null | No | Identifier for the data ingestion batch. | Free text (e.g., `nibrs-2025-q4`, `cargonet-2026-01-monthly`) | System-generated during ETL | Enables traceability to specific data loads. Useful for debugging data quality issues traced to specific ingestion runs. |
| `metadata.duplicate_flag` | boolean or null | No | Whether this record is a potential duplicate. | `true`, `false`, null | Assigned during deduplication | Incidents reported to multiple sources (e.g., both CargoNet and NIBRS) may generate duplicate records. Flagged during cross-source deduplication process. |
| `metadata.duplicate_of` | string or null | No | incident_id of the primary record if this is a duplicate. | UUID format | Assigned during deduplication | Points to the canonical record when this record is a confirmed duplicate. The canonical record should be the one with the highest data quality. |
| `metadata.notes` | string or null | No | Free-text notes about this record. | Free text | Analyst annotations; ingestion notes | May contain data quality observations, source-specific caveats, or analyst commentary. Not for public-facing data products. |

---

## Appendix A: Business Rules

### Validation Rules

1. **Date ordering**: `incident_date` <= `report_date` (theft occurs before or on report date)
2. **Date range**: If `incident_end_date` is present, `incident_date` <= `incident_end_date`
3. **Recovery date**: If `outcome.recovery_date` is present, `incident_date` <= `outcome.recovery_date`
4. **Recovery consistency**: If `outcome.cargo_recovered` is false, then `outcome.recovery_percentage` should be 0 or null
5. **Vehicle recovery**: If `vehicle.vehicle_stolen` is false, then `vehicle.vehicle_recovered` should be null
6. **Location other**: If `location.location_type` is not 'other', then `location.location_type_other` should be null
7. **NIBRS fields**: `nibrs_offense_codes`, `nibrs_cargo_theft_flag`, `nibrs_location_code`, and `nibrs_clearance_code` should only be populated when `source` = 'nibrs'
8. **Value consistency**: `total_estimated_loss` should equal sum of `cargo_items[].estimated_stolen_value` when item-level data exists
9. **Arrests count**: If `outcome.arrests_made` is true, `outcome.number_of_arrests` should be >= 1

### Deduplication Strategy

Records from different sources describing the same incident should be linked via:
1. **Exact match**: `source_record_id` + `source` combination is unique
2. **Fuzzy match**: Same `incident_date` + `location.state` + `location.zip_code` + similar `total_estimated_loss` (within 20%)
3. **Cross-reference**: `reporting.law_enforcement_case_number` matching across sources

### Data Quality Tiers

| Tier | Source | Expected Completeness | Typical Quality |
|---|---|---|---|
| 1 — High | NIBRS | 70-80% of fields | Standardized coding, law enforcement verified |
| 2 — Medium | CargoNet/IDB | 60-70% of fields | Industry-verified, may lack LE details |
| 3 — Medium | Insurance Claims | 50-60% of fields | Financial data strong, incident details variable |
| 4 — Variable | Carrier Survey | 40-80% of fields | Depends on respondent; self-reported |
| 5 — Variable | Voluntary Reports | 30-60% of fields | Lowest barrier to entry; quality varies widely |
