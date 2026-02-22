# Source Crosswalk: Mapping Data Elements Across Sources

**Version:** 1.0  
**Schema Reference:** `incident_schema.json`  
**Last Updated:** 2026-02-22  

This crosswalk maps equivalent data elements across the five primary data sources to the unified Cargo Theft Incident schema. Use this document to understand how source-specific fields translate into the standardized schema, and where gaps exist for each source.

---

## Source Legend

| Source Code | Full Name | Description |
|---|---|---|
| **NIBRS** | FBI National Incident-Based Reporting System | Federal law enforcement incident reporting; uses UCR offense codes and standardized data elements |
| **CargoNet** | CargoNet (Verisk) | Primary private-sector cargo theft database; industry-standard theft type classification |
| **CS** | Carrier Survey | Survey instrument administered to motor carriers; references question numbers (Q1, Q2, etc.) |
| **IC** | Insurance Claims | Data from cargo insurance claim filings; standardized by insurance industry conventions |
| **VR** | Voluntary Reports | Industry self-reports submitted to DOT or partner organizations |

---

## 1. Incident Identification & Timing

| Concept | NIBRS Field | CargoNet Field | Carrier Survey Q# | Insurance Field | Standardized Field |
|---|---|---|---|---|---|
| Record ID | DE 2: Incident Number | Case ID | Response ID (auto) | Claim Number | `source_record_id` |
| Data source | — (implied) | — (implied) | — (implied) | — (implied) | `source` |
| Report date | Submission date to state UCR | Report date | Survey completion date (Q1) | Claim filing date | `report_date` |
| Incident date | DE 3: Incident Date/Hour | Event date | Q2: Date of theft | Date of loss | `incident_date` |
| Incident time | DE 3: Hour (00-23 only) | Event time | Q3: Approximate time | Not collected | `incident_time` |
| Date range end | Not collected | Event end date | Q2b: Date theft discovered | Loss period end | `incident_end_date` |

### Notes on Timing
- NIBRS captures only the hour (00-23), not minutes. Map as `HH:00`.
- CargoNet provides the most precise timestamps, often from GPS/tracking systems.
- Insurance claims may only have a "period of loss" rather than a specific date.
- Carrier survey captures approximate time as a category (e.g., "overnight", "business hours") which must be converted to a time range or left as the midpoint.

---

## 2. Location

| Concept | NIBRS Field | CargoNet Field | Carrier Survey Q# | Insurance Field | Standardized Field |
|---|---|---|---|---|---|
| State | Derived from ORI (DE 1) | State | Q4: State | Loss state | `location.state` |
| State FIPS | Derived from ORI | Not collected | Not collected | Not collected | `location.state_fips` |
| County | Derived from ORI | County | Not collected | Not collected | `location.county_fips` |
| City | Derived from ORI | City | Q4: City | Loss city | `location.city` |
| ZIP code | Not collected | ZIP code | Q4: ZIP | Loss ZIP | `location.zip_code` |
| Latitude | Not collected | GPS lat | Not collected | Not collected | `location.latitude` |
| Longitude | Not collected | GPS lon | Not collected | Not collected | `location.longitude` |
| Location type | DE 9: Location Type (2-digit code) | Location category | Q5: Location type (enum) | Not collected | `location.location_type` |
| Highway/route | Not collected | Route | Q5b: Highway/route | Not collected | `location.highway_route` |

### NIBRS Location Code → Unified Location Type Mapping

| NIBRS DE 9 Code | NIBRS Description | Mapped `location_type` |
|---|---|---|
| 05 | Bar/Night Club | other |
| 08 | Commercial/Office Building | warehouse |
| 10 | Construction Site | other |
| 14 | Hotel/Motel/Etc. | other |
| 15 | Industrial Site | distribution_center |
| 18 | Parking/Drop Lot/Garage | parking_lot |
| 19 | Rental Storage Facility | warehouse |
| 20 | Residence/Home | other |
| 22 | Service/Gas Station | fuel_station |
| 24 | Specialty Store | other |
| 25 | Other/Unknown | other |
| 44 | Dock/Wharf/Freight Terminal | port_facility |
| 45 | Camp/Campground | rest_area |
| 50 | Cyberspace | other |
| 57 | Rest Area | rest_area |
| 58 | Highway/Road/Alley/Street/Sidewalk | en_route |

**Note:** NIBRS location codes are not cargo-theft-specific. Many incidents coded as "25 - Other/Unknown" may be truck stops, distribution centers, or staging areas. Manual review or supplementary data is needed for accurate location_type assignment.

---

## 3. Theft Classification

| Concept | NIBRS Field | CargoNet Field | Carrier Survey Q# | Insurance Field | Standardized Field |
|---|---|---|---|---|---|
| Theft type | Derived from offense code (see below) | Theft type category | Q6: Type of theft (enum) | Loss type | `theft_classification.theft_type` |
| Attempted/completed | DE 7: Offense Attempted/Completed (A/C) | Status | Q7: Was the theft completed? | Claim type | `theft_classification.attempted_vs_completed` |
| Transport mode | Not collected | Mode | Q8: Mode of transport | Shipment mode | `theft_classification.mode` |
| Supply chain stage | Not collected | Supply chain position | Q9: Where in supply chain? | Not collected | `theft_classification.supply_chain_stage` |
| Modus operandi | Narrative (free text) | MO description | Not collected | Not collected | `theft_classification.modus_operandi` |
| Force used | DE 13: Type Weapon/Force Involved | Violence flag | Q10: Was force used? | Not collected | `theft_classification.force_used` |

### NIBRS Offense Code → Unified Theft Type Mapping

| NIBRS Offense Code | NIBRS Description | Primary `theft_type` Mapping | Confidence |
|---|---|---|---|
| 120 | Robbery | hijacking | High — robbery of cargo in transit is hijacking |
| 220 | Burglary/Breaking & Entering | facility_burglary | High — forced entry to facility |
| 23D | Theft From Building | warehouse_theft | Medium — could be pilferage depending on context |
| 23F | Theft From Motor Vehicle | straight_theft or pilferage | Low — requires MO narrative to distinguish |
| 23H | All Other Larceny | straight_theft | Medium — most common code for cargo theft |
| 240 | Motor Vehicle Theft | straight_theft | High — vehicle and cargo taken |
| 26A | False Pretenses/Swindle | strategic_fraud | High — fraud-based theft |
| 26B | Credit Card/ATM Fraud | strategic_fraud | Medium — rarely primary offense for cargo theft |
| 26C | Impersonation | fictitious_pickup | High — impersonating a carrier |
| 26E | Wire Fraud | cyber_enabled or strategic_fraud | Medium — depends on method |
| 210 | Extortion/Blackmail | other | Low — uncommon for cargo theft |
| 270 | Embezzlement | warehouse_theft or pilferage | Medium — insider theft |
| 510 | Bribery | other | Low — usually a secondary offense |

**Key challenge:** NIBRS offense codes describe the *legal* offense, not the *operational* theft type. A single theft_type may correspond to multiple offense codes, and a single offense code may map to multiple theft_types depending on circumstances. The MO narrative (when available) should be used to refine the mapping.

---

## 4. Cargo/Property

| Concept | NIBRS Field | CargoNet Field | Carrier Survey Q# | Insurance Field | Standardized Field |
|---|---|---|---|---|---|
| Commodity code (STCC) | Not collected | STCC (when available) | Q12: STCC if known | Commodity code | `cargo_items[].commodity_type_stcc` |
| Commodity code (NMFC) | Not collected | Not collected | Q12a: NMFC if known | Freight class | `cargo_items[].commodity_type_nmfc` |
| Commodity description | Not collected (see property code) | Product description | Q11a: Describe cargo | Product description | `cargo_items[].commodity_description` |
| Commodity category | Not collected (see property code) | Commodity category | Q11: Product category (enum) | Product type | `cargo_items[].commodity_category` |
| NIBRS property code | DE 15: Property Description | Not collected | Not collected | Not collected | `cargo_items[].nibrs_property_code` |
| Declared value | Not collected | Declared value | Q13: Declared shipment value | Insured value | `cargo_items[].declared_value` |
| Stolen value | DE 16: Value of Property | Loss value | Q14: Estimated stolen value | Claim amount | `cargo_items[].estimated_stolen_value` |
| Valuation method | Not specified (LE estimate) | Method noted | Q14a: How was value determined? | Basis of claim | `cargo_items[].valuation_method` |
| Recovered value | DE 16 (recovered property) | Recovered value | Not collected | Recovery amount | `cargo_items[].estimated_recovered_value` |
| Unit of measure | Not collected | UOM | Q15: Units | Not collected | `cargo_items[].unit_of_measure` |
| Quantity stolen | Not collected | Quantity | Q15: Quantity | Quantity lost | `cargo_items[].quantity_stolen` |
| Hazmat | Not collected | Hazmat flag | Q16: Hazardous materials? | Hazmat | `cargo_items[].hazmat` |

### NIBRS Property Code → Commodity Category Approximate Mapping

| NIBRS DE 15 Code | NIBRS Property Description | Approximate `commodity_category` |
|---|---|---|
| 01 | Aircraft | industrial_equipment |
| 03 | Automobiles | automotive_parts |
| 04 | Bicycles | other |
| 09 | Clothes/Furs | clothing_textiles |
| 10 | Computer Hardware/Software | electronics |
| 12 | Drugs/Narcotics | pharmaceuticals |
| 17 | Consumable Goods | food_beverage |
| 21 | Firearms | other |
| 26 | Household Goods | household_goods |
| 28 | Livestock | agricultural_products |
| 35 | Merchandise | retail_mixed |
| 38 | Office Equipment | electronics |
| 46 | Tools | industrial_equipment |
| 59 | Trucks | automotive_parts |
| 66 | Chemicals | chemicals |
| 73 | Alcohol | alcohol_tobacco |
| 77 | Other | other |

**Note:** NIBRS property codes are general-purpose and not designed for cargo theft analysis. Multiple NIBRS codes may map to the same commodity_category, and many cargo-specific commodities (e.g., metals, building materials, medical devices) have no direct NIBRS code. The `commodity_description` free-text field should be used to refine categorization.

---

## 5. Vehicle/Equipment

| Concept | NIBRS Field | CargoNet Field | Carrier Survey Q# | Insurance Field | Standardized Field |
|---|---|---|---|---|---|
| Vehicle type | Not collected for cargo | Vehicle type | Q17: Vehicle/equipment type | Equipment type | `vehicle.vehicle_type` |
| Vehicle stolen | Offense 240 present = yes | Vehicle stolen flag | Q18: Was the vehicle also stolen? | Vehicle theft claim | `vehicle.vehicle_stolen` |
| Vehicle recovered | DE 17: Date Recovered (presence) | Vehicle recovery flag | Not collected | Recovery status | `vehicle.vehicle_recovered` |
| Trailer number | Not collected | Trailer ID | Q19: Trailer # | Equipment ID | `vehicle.trailer_number` |
| Trailer type | Not collected | Equipment detail | Q17a: Trailer type | Not collected | `vehicle.trailer_type` |
| Seal intact | Not collected | Seal status | Q20: Was the seal intact? | Not collected | `vehicle.seal_intact` |
| GPS equipped | Not collected | Technology flags | Q21: Was GPS tracking present? | Not collected | `vehicle.gps_equipped` |
| Security features | Not collected | Security features | Q22: Security features (multi) | Not collected | `vehicle.security_features` |

---

## 6. Victim

| Concept | NIBRS Field | CargoNet Field | Carrier Survey Q# | Insurance Field | Standardized Field |
|---|---|---|---|---|---|
| Victim type | DE 25: Type of Victim (I/B/etc.) | Victim type | Q23: Your role in supply chain | Policyholder type | `victim.victim_type` |
| USDOT number | Not collected | USDOT | Q24: USDOT number | Not collected | `victim.carrier_usdot` |
| MC number | Not collected | MC number | Q24a: MC number | Not collected | `victim.carrier_mc_number` |
| Carrier size | Not collected | Fleet size | Derived from Q24 via FMCSA | Not collected | `victim.carrier_size` |
| Industry (NAICS) | Not collected | Not collected | Q25: Industry NAICS | Policyholder SIC/NAICS | `victim.industry_naics` |
| Multiple victims | Multiple victim records | Not collected | Q26: Multiple parties affected? | Multiple claimants | `victim.multiple_victims` |

### NIBRS Victim Type → Unified Victim Type Mapping

| NIBRS DE 25 Code | NIBRS Description | Mapped `victim_type` |
|---|---|---|
| I | Individual | other (usually driver; map to carrier if context available) |
| B | Business | carrier, shipper, or warehouse (requires context) |
| G | Government | other |
| R | Religious Organization | other |
| S | Society/Public | other |

**Note:** NIBRS victim typing is not supply-chain-specific. Most cargo theft victims are coded as "B" (Business) without distinguishing carrier from shipper. Supplementary data or the MO narrative is needed to assign the correct victim_type.

---

## 7. Reporting & Filing

| Concept | NIBRS Field | CargoNet Field | Carrier Survey Q# | Insurance Field | Standardized Field |
|---|---|---|---|---|---|
| Reported to LE | Always true (by definition) | LE reported | Q27: Reported to law enforcement? | Police report filed | `reporting.reported_to_law_enforcement` |
| LE case number | DE 2: Incident Number | LE case # | Q27a: Case number | Police report # | `reporting.law_enforcement_case_number` |
| LE agency ORI | DE 1: ORI Number | Not collected | Not collected | Not collected | `reporting.law_enforcement_agency_ori` |
| LE agency name | Derived from ORI | Agency name | Q27b: Agency name | Not collected | `reporting.law_enforcement_agency_name` |
| NIBRS offense codes | Offense Segment: multiple codes | Not collected | Not collected | Not collected | `reporting.nibrs_offense_codes` |
| Cargo theft flag | DE 2A: Cargo Theft (Y/N) | Not collected | Not collected | Not collected | `reporting.nibrs_cargo_theft_flag` |
| Insurance claim filed | Not collected | Insurance flag | Q28: Insurance claim filed? | Always true | `reporting.insurance_claim_filed` |
| Claim amount | Not collected | Not collected | Not collected | Claim amount | `reporting.insurance_claim_amount` |
| Claim status | Not collected | Not collected | Not collected | Claim status | `reporting.insurance_claim_status` |
| Reported to CargoNet | Not collected | Always true | Q29: Reported to CargoNet? | Not collected | `reporting.reported_to_cargonet` |
| Reported to NICB | Not collected | NICB cross-ref | Q30: Reported to NICB? | NICB reported | `reporting.reported_to_nicb` |
| Reported to FMCSA | Not collected | Not collected | Q31: Reported to FMCSA? | Not collected | `reporting.reported_to_fmcsa` |

---

## 8. Outcomes

| Concept | NIBRS Field | CargoNet Field | Carrier Survey Q# | Insurance Field | Standardized Field |
|---|---|---|---|---|---|
| Cargo recovered | DE 14 Type=5 (Recovered) | Recovery flag | Not collected | Recovery status | `outcome.cargo_recovered` |
| Recovery percentage | Computed from DE 16 values | Recovery % | Not collected | Recovery % of claim | `outcome.recovery_percentage` |
| Recovery date | DE 17: Date Recovered | Recovery date | Not collected | Recovery date | `outcome.recovery_date` |
| Arrests made | Arrestee Segment present | Arrest flag | Not collected | Not collected | `outcome.arrests_made` |
| Number of arrests | Count of Arrestee records | Arrest count | Not collected | Not collected | `outcome.number_of_arrests` |
| Prosecution | Not directly collected | Prosecution flag | Not collected | Not collected | `outcome.prosecution_initiated` |
| Organized crime | Not collected | Org crime indicator | Not collected | Not collected | `outcome.organized_crime_suspected` |
| Cross-border | Not collected | Cross-border flag | Not collected | Not collected | `outcome.cross_border` |
| Insider involvement | Not collected | Insider flag | Not collected | Not collected | `outcome.insider_involvement` |
| Case clearance | DE 4: Cleared Exceptionally | Not collected | Not collected | Not collected | `outcome.nibrs_clearance_code` |

---

## 9. Data Quality & Metadata

| Concept | NIBRS Field | CargoNet Field | Carrier Survey Q# | Insurance Field | Standardized Field |
|---|---|---|---|---|---|
| Quality flag | N/A — assigned at integration | N/A | N/A | N/A | `metadata.data_quality_flag` |
| Confidence score | N/A — computed | N/A | N/A | N/A | `metadata.confidence_score` |
| Imputed fields | N/A — assigned at integration | N/A | N/A | N/A | `metadata.fields_imputed` |
| Record timestamps | N/A — system generated | N/A | N/A | N/A | `metadata.created_at`, `metadata.updated_at` |
| Batch ID | N/A — system assigned | N/A | N/A | N/A | `metadata.ingestion_batch_id` |
| Duplicate detection | N/A — computed | N/A | N/A | N/A | `metadata.duplicate_flag`, `metadata.duplicate_of` |
| Notes | N/A | N/A | N/A | N/A | `metadata.notes` |

---

## 10. Source Coverage Matrix

This matrix summarizes which data elements are **typically available** from each source. Availability does not guarantee completeness for any individual record.

| Data Element Group | NIBRS | CargoNet | Carrier Survey | Insurance | Voluntary |
|---|---|---|---|---|---|
| **Incident dates/times** | ● Date + Hour | ● Full datetime | ● Date + approx time | ◐ Date range | ◐ Date only |
| **Location — state** | ● Derived from ORI | ● Direct | ● Direct | ● Direct | ● Direct |
| **Location — sub-state** | ◐ County via ORI | ● City/ZIP/GPS | ● City/ZIP | ◐ City/ZIP | ○ Variable |
| **Theft classification** | ◐ Via offense code | ● Direct category | ● Direct category | ○ Basic type | ◐ Category |
| **Transport mode** | ○ Not collected | ● Direct | ● Direct | ◐ Shipment type | ○ Variable |
| **Supply chain stage** | ○ Not collected | ● Direct | ● Direct | ○ Not collected | ○ Variable |
| **Commodity detail** | ◐ Property code only | ● Category + description | ● Category + description | ◐ Product type | ○ Variable |
| **Dollar values** | ● LE estimated value | ● Loss value | ● Estimated value | ● Claim amount | ○ Estimated |
| **Vehicle/equipment** | ○ Motor veh theft only | ● Full detail | ● Full detail | ◐ Equipment type | ○ Variable |
| **Victim type** | ◐ Business/Individual | ● Supply chain role | ● Supply chain role | ◐ Policyholder | ○ Variable |
| **Carrier ID (USDOT)** | ○ Not collected | ● USDOT | ● USDOT | ○ Not collected | ○ Variable |
| **Recovery outcomes** | ● Recovered + value | ● Full recovery data | ○ Not collected | ◐ Recovery amount | ○ Variable |
| **Arrest/clearance** | ● Full detail | ◐ Arrest flag | ○ Not collected | ○ Not collected | ○ Not collected |
| **Multi-source reporting** | ○ LE only | ◐ Some cross-ref | ● Multi-channel Q's | ○ Claim only | ○ Variable |

**Legend:** ● = Typically available with good detail | ◐ = Partially available or limited detail | ○ = Not collected or rarely available

---

## 11. Key Integration Challenges

### Challenge 1: Theft Type Disambiguation
NIBRS encodes the legal offense (robbery, burglary, larceny) while CargoNet and the carrier survey encode the operational theft type (straight theft, pilferage, fictitious pickup). The mapping between these two taxonomies is many-to-many and context-dependent. **Recommendation:** Use NIBRS offense code as the primary mapping, supplemented by MO narrative text analysis for ambiguous cases.

### Challenge 2: Value Comparability
Each source uses different valuation methods. NIBRS values are law enforcement estimates (often conservative). CargoNet uses industry-reported values. Insurance claims use assessed/adjudicated values. Carrier surveys use self-reported estimates. **Recommendation:** Always populate `valuation_method` and apply source-specific adjustment factors during aggregate analysis.

### Challenge 3: Geographic Resolution
NIBRS provides county-level geography (via ORI) but not street-level. CargoNet provides GPS coordinates. Carrier surveys provide city/ZIP. Insurance provides variable detail. **Recommendation:** Geocode all records to at least county level for consistent spatial analysis. Use ZIP-to-county crosswalks for survey and insurance data.

### Challenge 4: Temporal Precision
NIBRS captures only hour-of-day. CargoNet has precise timestamps. Many thefts are discovered after the fact, making exact timing unknown. **Recommendation:** Use incident_time as a best estimate; flag imprecise times in `metadata.fields_imputed`.

### Challenge 5: Deduplication Across Sources
The same incident may appear in NIBRS, CargoNet, and an insurance claim. No universal incident ID exists across sources. **Recommendation:** Implement fuzzy matching on date + location + value, supplemented by cross-reference fields (LE case number, USDOT). Flag potential duplicates rather than auto-merging.
