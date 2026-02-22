# Data Collection Methodology for Measuring Cargo Theft Prevalence and Total Value of Losses

**U.S. Department of Transportation**
**Bureau of Transportation Statistics**

*National Cargo Theft Data Collection Program*

**Date:** February 2026
**Document Status:** Working Draft
**Version:** 1.0

---

## I. Introduction and Purpose

### I.1 The Need for a DOT-Led Data Collection

Cargo theft is a significant and growing threat to the integrity, efficiency, and security of the U.S. freight transportation system. Industry estimates for 2025 indicate approximately 3,594 reported cargo theft events with total estimated losses of $725 million and an average per-incident loss of $273,990—representing a 60 percent year-over-year increase in total dollar losses and a 36 percent increase in average loss value. These figures, reported by Verisk CargoNet, almost certainly understate the true magnitude of the problem because they capture only incidents reported to CargoNet's subscriber network.

No federal agency currently operates a comprehensive, recurring data collection dedicated to cargo theft. The FBI's National Incident-Based Reporting System (NIBRS) includes a cargo theft flag (Data Element 2A), but participation is voluntary, the cargo-specific data elements are limited, and the system was not designed for freight transportation analysis. Private-sector databases provide richer operational detail but are proprietary, membership-dependent, and not publicly auditable. Insurance claims data capture financial losses but lack operational context. The result is a fragmented data landscape that leaves policymakers, law enforcement, and the freight industry without the evidence base needed to quantify the problem, allocate resources, and measure the effectiveness of countermeasures.

### I.2 Statutory Authority

The Bureau of Transportation Statistics is authorized under 49 U.S.C. § 111 to collect, compile, analyze, and publish information on the state of transportation in the United States. This statutory authority encompasses data on freight transportation, supply chain performance, and conditions affecting the movement of goods—including cargo theft.

In September 2025, the U.S. Department of Transportation issued a Request for Information (RFI) under Docket DOT-OST-2025-1326, titled "Protecting America's Supply Chain from Cargo Theft." The RFI solicited public input on the scope of the cargo theft problem, existing data gaps, and the feasibility of new federal data collection. This methodology responds to that initiative by providing the statistical design for a comprehensive, multi-source data collection program.

### I.3 Program Objectives

The National Cargo Theft Data Collection Program is designed to:

1. Produce nationally representative estimates of cargo theft incidence (number of events) and prevalence (rate per unit of freight activity) by mode, commodity, geography, and theft type
2. Estimate the total annual economic loss attributable to cargo theft, including direct losses, indirect costs, and the costs of prevention and response
3. Quantify the "dark figure" of cargo crime—the proportion of cargo theft incidents not reported to any existing data source
4. Establish a recurring statistical series that enables trend analysis over time
5. Provide an evidence base for federal policy, resource allocation, and enforcement strategy
6. Support the development of improved cargo theft prevention standards and best practices

---

## II. Definitions and Scope

### II.1 Cargo Theft Definition

This program adopts the FBI Uniform Crime Reporting definition of cargo theft:

> **Cargo Theft** is the criminal taking of any cargo including, but not limited to, goods, chattels, money, or baggage that constitutes, in whole or in part, a commercial shipment of freight moving in commerce, from any pipeline system, railroad car, motor truck, or other vehicle, or from any tank or storage facility, station house, platform, or depot, or from any vessel or wharf, or from any aircraft, air terminal, airport, or air navigation facility, or from any intermodal container, intermodal chassis, trailer, container freight station, warehouse, freight distribution facility, or freight consolidation facility. Cargo shall be deemed as moving in commerce at all points between the point of origin and the final destination, regardless of any temporary stop while awaiting transshipment or otherwise.

This definition is consistent with the one used in all program instruments (Form BTS CT-1, Key Definitions; Form BTS CT-3 Guide, Section 2) and encoded in the unified incident schema (`incident_schema.json`).

### II.2 Theft Type Classification

The program classifies cargo theft events into the following operational categories, aligned with industry-standard typology and the unified schema's `theft_classification.theft_type` field:

| Theft Type | Definition |
|------------|-----------|
| **Straight theft** | Theft of an unattended vehicle, trailer, or container, typically from a truck stop, parking facility, drop yard, or roadside location |
| **Hijacking** | Theft involving force, threat of force, or intimidation directed at the driver or other personnel |
| **Pilferage** | Theft of a portion of a shipment (partial load), often occurring during transit or at transfer points |
| **Fictitious pickup** | Fraudulent scheme using falsified documents or stolen carrier identities to take possession of cargo |
| **Strategic theft/fraud** | Deceptive methods involving identity fraud, document forgery, misdirection, or manipulation of logistics systems |
| **Warehouse/facility theft** | Theft from a warehouse, distribution center, freight yard, or other fixed facility |
| **Rail theft** | Theft from rail cars or intermodal yards |
| **Cyber-enabled theft** | Unauthorized access to logistics IT systems to redirect or divert cargo |

These categories map to the NIBRS offense codes through the crosswalk documented in `source_crosswalk.md`, Section 3.

### II.3 Transportation Modes

The program covers cargo theft affecting all surface and air freight transportation modes:

- **Truck** (truckload, less-than-truckload, private fleet)
- **Rail** (carload, intermodal)
- **Maritime** (containerized, break-bulk, port/terminal)
- **Air** (air cargo, air express)
- **Intermodal** (multi-modal shipments at transfer points)
- **Pipeline** (theft from pipeline systems, primarily petroleum products)

### II.4 Supply Chain Stages

Cargo theft is measured at all points in the supply chain, consistent with the schema's `theft_classification.supply_chain_stage` field:

- In transit (origin to destination movement)
- At rest at origin (shipper facility, staging area)
- At rest at destination (receiver facility, staging area)
- At rest at intermediate point (truck stop, rest area, drop lot)
- Warehouse or distribution center
- Intermodal transfer point (rail-truck, port-truck, air-truck)
- Last-mile delivery
- Cross-dock facility

### II.5 Geographic Scope

The program covers the 50 states, the District of Columbia, and U.S. territories. Cross-border incidents involving cargo originating in or destined for the United States are included to the extent that domestic reporting captures them.

### II.6 Temporal Scope

The initial data collection will cover a 12-month reference period. Subsequent collections will operate on an annual cycle with quarterly data releases for high-level indicators.

---

## III. Multi-Source Data Collection Design

The program employs a multi-source design that integrates data from four complementary channels. No single source can provide a complete picture of cargo theft; each source captures a different population, uses different methods, and has different strengths and biases. Combining multiple sources enables cross-validation, deduplication, and—critically—capture-recapture estimation of the total cargo theft population including unreported incidents.

### III.1 Source 1: Enhanced NIBRS Integration

#### Description

NIBRS is the primary federal law enforcement reporting system for crime data. Cargo theft incidents are flagged via Data Element 2A when the incident involves one of thirteen qualifying offense codes and meets the UCR cargo theft definition. The BTS CT-3 Guide provides law enforcement agencies with detailed instructions for correctly identifying and reporting cargo theft incidents through NIBRS, including classification scenarios for straight theft, hijacking, fictitious pickup, warehouse break-in, employee embezzlement, rail cargo theft, and cyber-enabled diversion (CT-3 Guide, Section 5).

#### Enhancement Strategy

The current NIBRS cargo theft implementation is limited by voluntary participation, inconsistent application of the cargo theft flag, and the absence of cargo-specific data elements (transportation mode, commodity detail, carrier identity, supply chain stage). The program will:

1. **Supplement NIBRS with BTS CT-3 data elements.** The CT-3 Guide (Section 6) specifies supplemental fields beyond standard NIBRS: specific commodity description, shipping mode, theft method detail, location subtype, recovery information, vehicle information, and cross-jurisdictional indicators. Agencies will submit these supplemental elements through the BTS Law Enforcement Reporting Portal.

2. **Increase participation.** Coordinate with FBI CJIS, the International Association of Chiefs of Police (IACP), and state UCR programs to increase awareness and training on the cargo theft addendum, with particular focus on agencies in the top cargo theft states (California, Texas, Florida, Illinois, Georgia).

3. **Monitor reporting quality.** Track agency-level completion rates for Data Element 2A and supplemental BTS elements. Publish annual participation reports.

#### Expected Coverage

NIBRS will capture incidents reported to law enforcement and correctly flagged as cargo theft. Based on current NIBRS participation, this source is expected to capture an estimated 20–30 percent of total cargo theft incidents, limited by the dual barriers of incident reporting to police and correct flagging within NIBRS.

### III.2 Source 2: Primary Carrier Survey

#### Description

The Motor Carrier and Logistics Provider Survey (Form BTS CT-1) is a probability-based survey administered directly to motor carriers, third-party logistics providers, freight brokers, and warehouse operators. The survey collects data on cargo theft incidence, severity, reporting behavior, security practices, and costs over the preceding 12-month period.

#### Instrument Design

Form BTS CT-1 comprises five sections:

- **Section A: Company Profile** (Questions A1–A9) — Carrier identification, USDOT number, business type, fleet size, revenue, commodity types, operating regions, employee count
- **Section B: Cargo Theft Incidence** (Questions B1–B6) — Total incidents, incidents by theft type, detailed incident records (up to five most significant), total estimated losses and recoveries
- **Section C: Reporting Practices** (Questions C1–C5) — Percentage of incidents reported to law enforcement, reasons for non-reporting, reporting to private databases, internal definition used, minimum value recording thresholds
- **Section D: Security Measures and Costs** (Questions D1–D5) — Security technologies and practices employed, annual security spending, insurance premiums and deductibles, dedicated security personnel
- **Section E: Impact Assessment** (Questions E1–E6) — Operational impacts, financial impacts beyond direct losses, effects on commodity and geographic willingness, trend assessment, open comments

The survey is designed for a 45-minute average completion burden and is protected under the Confidential Information Protection and Statistical Efficiency Act (CIPSEA), 44 U.S.C. § 3572, as stated in the instrument's confidentiality pledge.

#### Rationale for Survey Design Choices

The design of Form BTS CT-1 reflects deliberate methodological decisions intended to maximize the program's ability to measure the dark figure of cargo theft. The following subsections document the rationale for each major design choice.

**Why a probability sample, not a voluntary survey?**

Voluntary surveys systematically oversample large, security-conscious carriers that already report to CargoNet and similar industry databases. These carriers are the most visible segment of the freight industry but are the least representative of the broader population of carriers experiencing unreported theft. Probability sampling ensures representativeness of the approximately 475,000 small carriers (1–10 power units) that constitute 79 percent of the FMCSA Motor Carrier Census population and are the most likely to experience unreported theft due to limited security infrastructure, lack of awareness of reporting mechanisms, and reluctance to engage with law enforcement.

Without probability sampling, national estimates cannot be produced with known margins of error. The existing voluntary data ecosystem (CargoNet, NICB, insurer claims) already captures the “reported” segment of cargo theft; the unique value of this program lies in capturing what those voluntary sources miss. A probability-based design is the only approach that permits inference to the full population of motor carriers, including those that do not subscribe to industry databases and do not report to law enforcement.

**Why stratify by fleet size, commodity, and geography?**

- **Fleet size.** Cargo theft rates and reporting behavior vary dramatically by carrier size. Large carriers (251+ power units) maintain dedicated security teams, GPS tracking on all assets, and formal incident reporting protocols; their reporting rates to both law enforcement and industry databases are correspondingly higher. Small carriers (1–10 power units) lack these resources and are both more vulnerable to theft and less likely to report incidents. An unstratified random sample of the carrier population would produce a sample dominated by small carriers (who constitute 79 percent of the frame) but with insufficient representation of large carriers, whose disproportionate freight volumes make them critical for national loss estimation. Stratification by fleet size ensures that each size class is represented with adequate precision for stratum-level estimates.

- **Commodity.** High-value commodities (electronics, pharmaceuticals, consumer goods) face qualitatively different theft types than lower-value, high-volume commodities (food and beverage, building materials, agricultural products). Electronics and pharmaceuticals are targeted through strategic theft and fictitious pickup schemes involving falsified documentation; food and beverage products are more commonly stolen through straight theft and pilferage. Separate commodity strata ensure that the survey captures the full range of theft types with sufficient observations in each commodity category to produce reliable commodity-specific estimates. The commodity stratification aligns with the theft type classification in the unified incident schema (`incident_schema.json`, field `theft_classification.theft_type`).

- **Geography.** Cargo theft is geographically concentrated. California, Texas, and Florida account for approximately 48 percent of reported incidents nationally (CargoNet, 2025). Without geographic stratification, a simple random sample of carriers registered nationwide would produce too few observations in high-theft states for reliable state-level estimates and too many observations in low-incidence states. Geographic stratification ensures that each of the five program regions (West, Southwest, Southeast, Midwest, Northeast) is represented with adequate precision, enabling the small area estimation models described in Section V.3 to produce state-level estimates.

**Why a 12-month reference period?**

Shorter reference periods (quarterly collection) would increase respondent burden without improving recall accuracy for theft events, which are salient and relatively rare. Cargo theft is a low-frequency, high-salience event for most carriers: a carrier experiencing one or two thefts per year is likely to recall these incidents accurately over a 12-month window. Longer reference periods (multi-year) would introduce recall decay and survivor bias, as carriers that ceased operations partly due to theft losses would no longer be in the sampling frame.

The 12-month period aligns with carriers' fiscal year reporting cycles, maximizing the accuracy of financial estimates in CT-1 Sections D and E. It is also the standard reference period for BTS's Commodity Flow Survey, the Census Bureau's Annual Business Survey, and the Bureau of Justice Statistics' National Crime Victimization Survey—all of which face analogous trade-offs between recall quality and event capture.

**Why mixed-mode data collection (web, mail, and telephone)?**

A web-only approach would exclude an estimated 15–20 percent of small owner-operators without reliable internet access or familiarity with online survey instruments. Mail-only collection has higher unit costs ($8–$12 per unit vs. $1–$3 for web), slower response times, and higher data entry error rates. The mixed-mode design maximizes population coverage while controlling costs.

The contact protocol follows the Dillman Total Design Method, which has been used successfully in BTS surveys (Commodity Flow Survey) and Census Bureau economic surveys for decades. The sequence—pre-notification letter, initial web/mail survey, first follow-up, telephone follow-up, second mail follow-up—is designed to progressively reach different segments of the nonrespondent population. Telephone follow-up is particularly important for reaching owner-operators who may ignore web and mail contacts but respond to direct conversation.

**Why collect detailed data on up to five incidents (CT-1 Section B) rather than all incidents?**

Carriers experiencing high numbers of cargo thefts (10 or more per year) would face excessive respondent burden if required to provide the full incident detail module (location, commodity, value, theft type, recovery, investigation details) for every event. The five-most-significant-incidents design captures the highest-value incidents that drive total loss estimates while keeping respondent burden within the 45-minute target.

Total incident counts (CT-1 Question B1: total number of cargo theft incidents in the reference period) are still collected for all incidents, providing complete prevalence data. The detailed incident records for the top five events provide the data elements needed for cross-source record linkage and capture-recapture estimation. This approach follows the design of the National Crime Victimization Survey (NCVS), which similarly limits the number of detailed incident reports per respondent to control burden while collecting total victimization counts.

#### Sample Frame

The sample frame is the FMCSA Motor Carrier Census, which includes approximately 600,000 active motor carriers registered with USDOT numbers. This frame provides the most comprehensive listing of the target population and includes key stratification variables: fleet size (number of power units), carrier type, operating authority, and geographic scope.

#### Stratification Design

The sample is stratified by three dimensions to ensure adequate representation of key subpopulations:

**Dimension 1: Fleet Size** (based on number of power units)
| Stratum | Power Units | Approximate N in Frame | Description |
|---------|------------|----------------------|-------------|
| Small | 1–10 | ~475,000 | Owner-operators and micro-carriers |
| Medium | 11–250 | ~110,000 | Regional and mid-size carriers |
| Large | 251–1,000 | ~12,000 | Large regional carriers |
| Very Large | >1,000 | ~3,000 | National and mega-carriers |

**Dimension 2: Primary Commodity** (based on FMCSA registration data)
| Stratum | Commodity Group |
|---------|----------------|
| High-risk | Food/beverage, electronics, pharmaceuticals, metals |
| Medium-risk | Consumer goods, automotive, chemicals, textiles |
| Lower-risk | General freight, building materials, agricultural |

**Dimension 3: Geographic Region**
| Stratum | States |
|---------|--------|
| West | AK, CA, CO, HI, ID, MT, NV, OR, UT, WA, WY |
| Southwest | AZ, NM, OK, TX |
| Southeast | AL, AR, FL, GA, KY, LA, MS, NC, SC, TN, VA, WV |
| Midwest | IL, IN, IA, KS, MI, MN, MO, NE, ND, OH, SD, WI |
| Northeast | CT, ME, MA, NH, NJ, NY, PA, RI, VT |

This produces a stratification matrix of 4 × 3 × 5 = 60 cells. Very large carriers will be sampled with certainty (included in the sample with probability 1.0) due to their disproportionate share of freight activity.

#### Sample Size Determination

The target sample size is approximately **n = 2,400** carriers, calculated using the standard formula for estimating a proportion:

> **n = z² · p · (1 − p) / e²**

Where:
- z = 1.96 (95% confidence level)
- p = 0.15 (estimated proportion of carriers experiencing at least one cargo theft in 12 months, based on industry estimates)
- e = 0.03 (desired margin of error of ±3 percentage points for the national estimate)

This yields a base sample of approximately 545. Applying a design effect of 1.5 for stratification and an anticipated response rate of 35–45 percent (conservative for a voluntary federal survey of this population), the required initial sample is:

> n_initial = 545 × 1.5 / 0.40 ≈ 2,044

Rounding up and allocating additional sample to certainty strata (very large carriers) and oversampled high-risk commodity strata yields a total initial sample of approximately 2,400.

The allocation across strata uses Neyman optimal allocation, which allocates more sample to strata with higher variability. Strata expected to have higher theft rates (large carriers, high-risk commodities, high-theft states) receive proportionally more sample.

#### Data Collection Mode

- **Primary mode:** Web-based survey (https://survey.bts.gov/cargotheft)
- **Secondary mode:** Paper questionnaire by mail
- **Follow-up:** Telephone contact for nonrespondents after second mailing
- **Estimated response rate:** 35–45 percent, based on comparable BTS surveys and voluntary industry surveys

#### Response Rate Strategy

To maximize response rates, the program will employ:

1. **Pre-notification letter** from the BTS Director, explaining the survey purpose and CIPSEA protections
2. **Initial web/mail survey** with 30-day response window
3. **First follow-up** (email/mail) at 30 days for nonrespondents
4. **Telephone follow-up** at 45 days for remaining nonrespondents
5. **Second mail follow-up** at 60 days
6. **Incentive consideration** (prepaid postage, executive summary of results)
7. **Industry association endorsement** (ATA, TIA, IANA, NASSTRAC)

### III.3 Source 3: Insurance Industry Data Partnership

#### Description

The Insurance Industry Questionnaire (Form BTS CT-2) collects aggregate claims data from insurance companies that underwrite cargo-related lines, including motor truck cargo liability, inland marine, shipper's interest policies, and warehouse legal liability. CT-2 is designed as an aggregate instrument—it requests company-level totals and distributions, not individual policyholder or claim-level data, to minimize confidentiality concerns and respondent burden.

#### Instrument Design

Form BTS CT-2 comprises six sections:

- **Section A: Company Profile** (Questions A1–A7) — NAIC code, insurance business type, cargo-related lines underwritten, total written premium, geographic coverage, policyholder count
- **Section B: Cargo Theft Claims Data** (Questions B1–B10) — Total claims, claims by status, total paid value, average and median claim values, claims distribution by value range, commodity type, geographic region, and theft type; reasons for claim denials
- **Section C: Loss Ratio and Premium Trends** (Questions C1–C3) — Five-year history of written premium, earned premium, incurred losses, loss ratios, claim frequency, and active policies; trend assessments for frequency and severity
- **Section D: Underwriting and Risk Assessment** (Questions D1–D4) — Required security measures, coverage adjustments due to theft trends, highest-risk commodities, highest-risk geographic areas
- **Section E: Law Enforcement Coordination** (Questions E1–E5) — Police report requirements, reporting to NICB/CargoNet, SIU capabilities, willingness to participate in ongoing data sharing, conditions for recurring participation
- **Section F: Additional Comments**

The instrument carries a 60-minute estimated burden and is protected under CIPSEA.

#### Target Population

The target population is the set of insurance companies that underwrite cargo-related lines in the United States. BTS will work with the NAIC, the Inland Marine Underwriters Association (IMUA), and major insurance brokers to identify the approximately 50–100 companies that collectively underwrite the majority of cargo insurance premiums nationally. The program will aim for participation from companies representing at least 60 percent of total cargo-related written premium.

#### Data Collection Approach

Insurance data collection will be conducted through a census of major cargo insurers rather than a probability sample, given the concentrated nature of the market. BTS will:

1. Identify the target population through NAIC statutory data and industry consultations
2. Execute data-sharing agreements with CIPSEA confidentiality protections
3. Administer CT-2 annually with a 45-day response window
4. Provide participating insurers with aggregate statistical summaries as a reciprocal benefit (CT-2, Section E, Question E5)

### III.4 Source 4: Industry Reporting Network

#### Description

The fourth data source is a voluntary reporting mechanism that aggregates data from industry databases and direct voluntary submissions. This channel includes:

1. **Structured data agreements with CargoNet and Overhaul** to obtain incident-level or aggregate data feeds that can be mapped to the unified schema
2. **NICB data integration** for insurance fraud and organized theft indicators
3. **Voluntary direct reporting portal** (https://portal.bts.gov/cargotheft) for carriers, shippers, and logistics companies not reached by the probability survey
4. **Industry association partnerships** with organizations such as TAPA Americas for international incidents affecting U.S. supply chains

#### Data Integration

All data from this source are ingested into the unified incident schema (`incident_schema.json`) using the field mappings documented in the source crosswalk (`source_crosswalk.md`). Each record is assigned a `source` value of `industry_database` or `voluntary_report` and processed through the deduplication pipeline described in the Data Dictionary (Appendix A, Deduplication Strategy).

---

## IV. Sampling Design

### IV.1 Target Population

The primary target population for the carrier survey (Source 2) is the universe of active motor carriers registered with the Federal Motor Carrier Safety Administration (FMCSA). As of 2025, this population comprises approximately 600,000 entities with active USDOT numbers, ranging from single-truck owner-operators to carriers operating fleets of 10,000 or more power units.

### IV.2 Frame Construction

The sample frame is constructed from the FMCSA Motor Carrier Census file, which provides:
- USDOT number (unique identifier)
- Carrier name and address
- Number of power units (trucks and tractors)
- Number of drivers
- Carrier type (for-hire, private, exempt)
- Operating authority (interstate, intrastate)
- Cargo type classifications
- Geographic base of operations
- Safety rating (where available)

Frame cleaning procedures will remove:
- Inactive or revoked registrations
- Carriers with out-of-service orders
- Duplicate registrations for the same business entity
- Non-motor-carrier registrations (passenger carriers, hazmat-only registrations)

### IV.3 Sample Allocation

Using the Neyman optimal allocation approach with proportional adjustments for expected theft rates, the approximate sample allocation across fleet size strata is:

| Stratum | Approximate Frame Size | Sampling Rate | Approximate n |
|---------|----------------------|---------------|---------------|
| Small (1–10 units) | 475,000 | 0.17% | 800 |
| Medium (11–250 units) | 110,000 | 0.55% | 600 |
| Large (251–1,000 units) | 12,000 | 4.2% | 500 |
| Very Large (>1,000 units) | 3,000 | 100% (certainty) | 500 |
| **Total** | **600,000** | | **2,400** |

The certainty stratum (very large carriers) captures carriers that collectively handle a disproportionate share of freight tonnage and value. These carriers are included with probability 1.0 to ensure their experiences are directly represented rather than estimated.

### IV.4 Nonresponse Bias Analysis

Given the anticipated response rate of 35–45 percent, a comprehensive nonresponse bias analysis is required. The analysis will:

1. **Compare respondents to nonrespondents** on observable frame characteristics (fleet size, region, carrier type, commodity specialization) available from the FMCSA Census file
2. **Conduct targeted nonresponse follow-up** with a subsample of nonrespondents (approximately 200) using abbreviated telephone interviews to assess whether nonresponse is related to cargo theft experience
3. **Test for differential nonresponse** by theft experience: do carriers that have experienced theft respond at different rates than those that have not?
4. **Apply nonresponse adjustments** through weighting class adjustments and propensity score methods (see Section VI.3)

### IV.5 Longitudinal Design Considerations

While the initial collection is cross-sectional, the program is designed to support a longitudinal component in subsequent years. A rotating panel design—in which a portion of the sample is retained across years while new carriers are added—would enable direct measurement of within-carrier changes in theft experience, security investment, and reporting behavior. The recommended rotation rate is 50 percent annual replacement, with each panel carrier participating for two consecutive years.

---

## V. Data Collection Instruments

### V.1 Instrument Summary

The program employs three primary data collection instruments, each targeting a distinct respondent population:

| Instrument | Form Number | Target Population | Collection Mode | Estimated Burden | Reference Period |
|-----------|-------------|-------------------|----------------|-----------------|-----------------|
| Motor Carrier Survey | BTS CT-1 | Motor carriers, 3PLs, brokers, warehouse operators | Web/mail/phone | 45 minutes | Past 12 months |
| Insurance Industry Questionnaire | BTS CT-2 | Cargo insurance underwriters | Web/mail | 60 minutes | Past 12 months (Section B); Past 5 years (Section C) |
| Law Enforcement Reporting Guide | BTS CT-3 Guide | Law enforcement agencies | Electronic/email | 15 minutes per incident | Per-incident |

### V.2 Carrier Survey (Form BTS CT-1)

Form BTS CT-1 is the cornerstone instrument for measuring cargo theft incidence among carriers. Key design features include:

- **Skip logic:** Carriers reporting zero cargo theft incidents (B1 = "No") skip directly to Section C (Reporting Practices), which captures data on definitional practices and reporting thresholds relevant even for carriers without recent theft experience
- **Five-incident detail module:** Section B, Question B4 collects detailed data for up to five of the respondent's most significant incidents, including date, state, city, location type, theft type, commodity, stolen value, recovered value, recovery percentage, law enforcement reporting status and reasons for non-reporting, and insurance claim status. This provides incident-level data from a probability sample—enabling nationally representative incident-level estimates
- **Reporting behavior module:** Section C is critical for estimating the dark figure. Questions C1–C2 directly measure what proportion of thefts are reported to law enforcement and why not, while C3 measures reporting to private databases and C5 captures minimum recording thresholds

### V.3 Insurance Questionnaire (Form BTS CT-2)

Form BTS CT-2 collects aggregate financial data from insurers. Key design features include:

- **Value distribution tables:** Section B, Questions B6–B9 collect claims distributions by value range, commodity type, geographic region, and theft type—enabling construction of loss severity distributions and commodity/geographic risk profiles from insurance data
- **Five-year trend data:** Section C, Question C1 requests a five-year time series of premiums, losses, loss ratios, and claim counts, providing a historical baseline unavailable from any other source
- **Willingness to participate:** Section E, Questions E4–E5 assess insurer willingness to participate in ongoing data sharing—informing the feasibility of a recurring insurance data partnership

### V.4 Law Enforcement Guide (Form BTS CT-3 Guide)

The BTS CT-3 Guide is not a traditional survey instrument but rather a standardized reporting guide for law enforcement agencies. It provides:

- **NIBRS Data Element 2A guidance:** Detailed instructions on when and how to set the cargo theft flag (CT-3, Sections 3–4)
- **Classification scenarios:** Seven worked examples covering the most common cargo theft types (CT-3, Section 5)
- **Supplemental data elements:** Additional fields beyond NIBRS that law enforcement agencies may voluntarily submit to BTS, including commodity detail, shipping mode, theft method detail, location subtype, recovery information, and vehicle information (CT-3, Section 6)
- **Quick reference card:** A detachable one-page reference for posting at workstations (CT-3, Section 8)

### V.5 Unified Data Schema and Data Dictionary

All data from all sources are mapped to the unified Cargo Theft Incident Record schema (`incident_schema.json`), which defines the complete data model including required and optional fields, data types, enumerated values, and validation rules. The companion Data Dictionary (`data_dictionary.md`) documents every field with business definitions, valid values, source mappings, and data quality notes. The Source Crosswalk (`source_crosswalk.md`) provides field-by-field mapping from each source system to the unified schema, including confidence levels for derived mappings (e.g., NIBRS offense code to theft type).

---

## VI. Estimation Methodology

### VI.1 Overview

The estimation methodology produces three primary outputs:

1. **National and subnational estimates of cargo theft incidence and economic loss** from the carrier survey (Source 2)
2. **Insurance industry loss estimates** from the insurer questionnaire (Source 3)
3. **Total cargo theft estimates including unreported incidents** using capture-recapture methods applied across all four sources

### VI.2 Carrier Survey Estimates

#### Point Estimation

The carrier survey produces design-based estimates using Horvitz-Thompson estimators with survey weights. For any population total Y (e.g., total number of cargo theft incidents experienced by all U.S. carriers), the estimated total is:

> **Ŷ = Σᵢ wᵢ · yᵢ**

where wᵢ is the survey weight for carrier i and yᵢ is the reported value. The base weight for each sampled carrier is the inverse of its selection probability:

> **wᵢ = 1 / πᵢ**

where πᵢ is the inclusion probability determined by the sampling design (stratum-specific sampling rates from Section IV.3).

#### Ratio Estimation

For rate estimates (e.g., cargo theft incidents per million dollars of freight revenue), the program employs ratio estimation:

> **R̂ = Ŷ / X̂**

where X̂ is the estimated total of the auxiliary variable (e.g., total revenue from the survey or from administrative data). When the auxiliary total X is known from external sources (e.g., FMCSA Census, Economic Census), the ratio estimator is calibrated accordingly.

### VI.3 Weighting and Calibration

The weighting process involves four sequential steps:

**Step 1: Base weights.** Inverse of selection probability within each stratum.

**Step 2: Nonresponse adjustment.** Within each weighting class (defined by the cross-classification of fleet size, commodity, and region), base weights for respondents are multiplied by the inverse of the estimated response propensity:

> **w_adj = w_base / p̂_response**

where p̂_response is estimated from a logistic regression model using frame variables (fleet size, region, carrier type, commodity) as predictors.

**Step 3: Post-stratification calibration.** Adjusted weights are calibrated to known population totals from the FMCSA Census (total carriers by fleet size, region, carrier type) using iterative raking. This ensures that weighted survey totals match known control totals.

**Step 4: Weight trimming.** Extreme weights (exceeding 3.5 times the median weight within a stratum) are trimmed and redistributed to prevent individual carriers from exerting disproportionate influence on estimates.

### VI.4 Capture-Recapture for the Dark Figure

#### Conceptual Basis

Capture-recapture (CR) methods estimate the total size of a population (including unobserved members) by analyzing the overlap between two or more independent samples. In the cargo theft context, an "incident" that appears in multiple data sources (e.g., both NIBRS and the carrier survey) provides information about the probability of detection by each source. Incidents appearing in only one source, or in neither, can be estimated from this detection probability structure.

#### Implementation

The program implements a four-source capture-recapture model using data from:
- Source A: NIBRS (law enforcement-reported incidents)
- Source B: Carrier Survey (carrier-reported incidents matched to the unified schema)
- Source C: Insurance Claims (insurer-reported claims from CT-2 respondents, aggregated)
- Source D: Industry Databases (CargoNet, Overhaul, NICB-reported incidents)

For a two-source model, the classic Lincoln-Petersen estimator is:

> **N̂ = (n₁ · n₂) / m₁₂**

where n₁ is the count in source 1, n₂ is the count in source 2, and m₁₂ is the count appearing in both sources.

For the four-source case, log-linear models are used to accommodate source dependence:

> **log(m_S) = λ₀ + Σⱼ λⱼ · xⱼ + Σⱼ<k λⱼₖ · xⱼ · xₖ + ...**

where m_S is the expected count in cell S of the 2⁴ contingency table (each cell representing a combination of presence/absence in each of four sources), and the λ parameters capture main effects and interactions between sources.

#### Assumptions and Diagnostics

Capture-recapture estimation requires:

1. **Closed population.** The total number of incidents during the reference period is fixed. This is satisfied by defining a common reference period across all sources.

2. **Independence of sources** (relaxable via log-linear models). In practice, NIBRS and insurance data may be positively dependent (incidents reported to police are more likely to generate insurance claims). The log-linear model accommodates this by including interaction terms.

3. **Correct linkage.** Records in different sources describing the same incident must be correctly matched. The deduplication strategy (Data Dictionary, Appendix A) uses fuzzy matching on date, location, and value, supplemented by law enforcement case numbers and USDOT numbers when available.

4. **Homogeneous detection probability** (relaxable via stratification). Detection probabilities likely vary by incident characteristics (high-value thefts are more likely to be reported). The analysis will be stratified by theft type, value range, and geographic region.

Model selection among competing log-linear specifications will use the Akaike Information Criterion (AIC) and Bayesian Information Criterion (BIC), with bootstrap confidence intervals for the total population estimate.

### VI.5 Valuation Methodology

#### Replacement Cost Standard

All loss estimates will be standardized to a **replacement cost basis**—the cost to the shipper or cargo owner of replacing the stolen goods with equivalent items at current market prices. This standard is chosen because:

1. It reflects the actual economic impact on the supply chain
2. It is the basis most commonly used by carriers in self-reporting (Form BTS CT-1, Section B)
3. It avoids the downward bias of wholesale valuation and the upward bias of retail valuation for goods not yet at point of sale

#### Cross-Source Value Calibration

Different sources report values on different bases (see Data Dictionary, `cargo_items[].valuation_method` and Source Crosswalk, Section 11, Challenge 2). The following adjustment factors will be applied during estimation:

| Source | Typical Valuation Basis | Adjustment to Replacement Cost |
|--------|------------------------|-------------------------------|
| NIBRS | Law enforcement estimate (conservative) | Multiply by 1.15–1.30 (calibrated against matched carrier survey records) |
| Carrier Survey | Self-reported estimate (varies) | Accept as reported; flag valuation method |
| Insurance Claims | Adjudicated claim value (may be capped) | Multiply by 1.10–1.25 to account for deductibles and coverage limits |
| CargoNet / Industry DB | Industry-reported value (varies) | Accept as reported; flag valuation method |

Adjustment factors will be empirically estimated from incidents that appear in multiple sources (providing two or more independent valuations of the same theft), refined through actuarial review with insurance industry advisors.

### VI.6 Small Area Estimation

National estimates will be disaggregated to the state level using model-based small area estimation techniques. Direct survey estimates are unreliable for individual states due to small sample sizes within states. The program will employ:

1. **Fay-Herriot models** linking direct survey estimates to auxiliary data (state-level freight flow from FAF, FMCSA carrier population by state, CargoNet incident counts by state, NIBRS cargo theft counts by state)
2. **Empirical Bayes estimators** that borrow strength across states through the model while shrinking unreliable direct estimates toward the model prediction
3. **Benchmarking** to ensure state-level estimates sum to the national total

### VI.7 Variance Estimation and Confidence Intervals

Variance estimates for all survey-based statistics will be produced using the **balanced repeated replication (BRR)** method with Fay's modification (perturbation factor ρ = 0.5). BRR involves constructing R replicate weights (R = 80) by systematically perturbing the sample within variance strata. The variance of any estimate θ̂ is:

> **Var(θ̂) = (1 / R·(1-ρ)²) · Σᵣ (θ̂ᵣ - θ̂)²**

where θ̂ᵣ is the estimate computed using replicate weights r.

For capture-recapture estimates, bootstrap confidence intervals (B = 1,000 resamples) will be computed. The bootstrap resamples the observed data, re-estimates the log-linear model, and produces an empirical distribution of the total population estimate from which percentile-based confidence intervals are extracted.

All published estimates will be accompanied by:
- Standard errors
- 90% confidence intervals (consistent with federal statistical practice)
- Coefficients of variation (CV), with suppression of estimates where CV exceeds 30 percent

---

## VII. Data Quality and Validation

### VII.1 Edit Checks

All incoming data—regardless of source—will be subjected to automated edit checks based on the validation rules documented in the Data Dictionary (Appendix A, Business Rules):

1. **Range checks:** Dollar values within plausible bounds (e.g., single-incident loss values flagged above $10 million for manual review); dates within reference period; geographic coordinates within U.S. bounds (latitude 24.0–72.0, longitude -180.0 to -65.0 per schema specification)
2. **Consistency checks:** `incident_date` ≤ `report_date`; if `incident_end_date` is present, `incident_date` ≤ `incident_end_date`; if `outcome.cargo_recovered` = false, then `outcome.recovery_percentage` = 0 or null; if `vehicle.vehicle_stolen` = false, then `vehicle.vehicle_recovered` = null
3. **Skip pattern enforcement:** Survey respondents answering "No" to B1 (no theft experienced) should have no entries in B2–B6
4. **Cross-field logic:** NIBRS-specific fields (`nibrs_offense_codes`, `nibrs_cargo_theft_flag`, `nibrs_location_code`, `nibrs_clearance_code`) populated only when `source` = 'nibrs'
5. **Value consistency:** `total_estimated_loss` equals sum of `cargo_items[].estimated_stolen_value` when item-level data exist

### VII.2 Outlier Detection

Statistical outlier detection will be applied to continuous variables (loss values, recovery values, claim amounts):

1. **Univariate screening:** Values exceeding 3 standard deviations from the stratum mean (after log transformation for skewed distributions) are flagged for review
2. **Multivariate screening:** Mahalanobis distance computed on the joint distribution of loss value, fleet size, and commodity category to identify atypical combinations
3. **Expert review:** Flagged records reviewed by BTS analysts; confirmed outliers are retained with annotation, errors are corrected, and influential outliers are assessed for impact on estimates using robust estimation techniques

### VII.3 Imputation

Missing data will be imputed using the following hierarchy:

1. **Deterministic imputation:** Where a missing value can be derived from other fields (e.g., `location.state_fips` from `location.state`; `reporting.days_to_report` from `report_date` - `incident_date`)
2. **Hot-deck imputation:** For item-level missingness in the carrier survey, missing values are imputed from a randomly selected "donor" record within the same imputation class (defined by fleet size, commodity, and region)
3. **Model-based imputation:** For continuous variables (loss values), predictive mean matching using regression models with fleet size, commodity, theft type, and region as predictors

All imputed fields are recorded in the `metadata.fields_imputed` array to ensure analytical transparency.

### VII.4 Cross-Source Reconciliation

When the same incident is reported by multiple sources, the unified record is constructed by applying a source priority hierarchy:

| Data Element | Priority Order (highest to lowest) |
|-------------|-----------------------------------|
| Incident date/time | NIBRS > CargoNet > Carrier Survey > Insurance |
| Location detail | CargoNet (GPS) > Carrier Survey (address) > NIBRS (ORI-derived) > Insurance |
| Theft type | CargoNet > Carrier Survey > NIBRS (derived from offense code) |
| Loss value | Insurance (adjudicated) > Carrier Survey > CargoNet > NIBRS (LE estimate) |
| Recovery data | NIBRS (official) > CargoNet > Insurance |
| Victim/carrier ID | Carrier Survey (USDOT) > CargoNet > FMCSA cross-reference |

The source priority is documented in the Source Crosswalk (Section 10, Source Coverage Matrix) and is based on the expected completeness and reliability of each source for each data element.

---

## VIII. Timeline and Budget Framework

### VIII.1 Program Timeline

The program operates on an 18-month cycle:

**Phase 1: Design and Preparation (Months 1–6)**

| Month | Activity |
|-------|----------|
| 1–2 | Finalize instruments (CT-1, CT-2, CT-3), schema, and data dictionary |
| 1–2 | Initiate OMB Paperwork Reduction Act clearance process (60-day Federal Register notice) |
| 2–3 | Construct sample frame from FMCSA Census; draw sample |
| 2–3 | Negotiate data-sharing agreements with CargoNet, Overhaul, NICB |
| 3–4 | OMB review and 30-day Federal Register notice |
| 3–4 | Develop web survey platform and electronic reporting portal |
| 4–5 | Conduct cognitive testing of CT-1 and CT-2 with 15–20 respondents each |
| 5–6 | Pilot test with 200 carriers and 10 insurers; revise instruments as needed |
| 6 | OMB clearance obtained; finalize all instruments and systems |

**Phase 2: Data Collection (Months 7–14)**

| Month | Activity |
|-------|----------|
| 7 | Mail pre-notification letters to all sampled carriers and target insurers |
| 7–8 | Launch CT-1 web/mail survey; begin CT-2 distribution to insurers |
| 8 | Launch BTS Law Enforcement Reporting Portal for CT-3 supplemental data |
| 8–9 | Begin ingesting NIBRS cargo theft records from FBI CJIS for reference period |
| 9–10 | First follow-up for CT-1 and CT-2 nonrespondents |
| 10–11 | Telephone follow-up for remaining CT-1 nonrespondents |
| 11–12 | Second mail follow-up; begin ingesting CargoNet/Overhaul data feeds |
| 12–13 | Close CT-1 survey; close CT-2 data submission period |
| 13–14 | Close NIBRS extraction window; finalize industry database ingestion |

**Phase 3: Processing and Analysis (Months 15–18)**

| Month | Activity |
|-------|----------|
| 15 | Data cleaning, editing, and imputation across all sources |
| 15–16 | Deduplication and cross-source record linkage |
| 16 | Weight construction, calibration, and nonresponse adjustment |
| 16–17 | Estimation: survey-based estimates, capture-recapture models, small area estimates |
| 17 | Variance estimation, quality review, and disclosure avoidance |
| 17–18 | Report preparation and peer review |
| 18 | Publication of first National Cargo Theft Statistical Report |

### VIII.2 Budget Framework

The following framework presents a lean $750,000 program budget for the initial 18-month cycle. This budget achieves an approximately 70 percent reduction from the original $1.8M–$2.9M planning estimate by systematically leveraging existing BTS infrastructure, reducing sample sizes to levels that still support publishable national estimates, consolidating clearance processes, and relying on in-house statistical staff rather than contractor support. Section VIII.2a documents the rationale for each cost-reduction decision.

#### VIII.2a Cost Reduction Strategy: Achieving a $750,000 Program Budget

The original budget estimate of $1.8–$2.9 million assumed a greenfield program with custom technology builds, large contractor teams, and full-scale survey operations. The revised $750,000 budget achieves comparable analytical outcomes by making seven targeted reductions, each justified below.

**1. Eliminate custom technology builds—use existing BTS infrastructure.** (Original: $200K–$400K → Revised: $40K)

BTS already maintains FISMA-accredited server infrastructure, a licensed Qualtrics survey platform, and the Freight Analysis Framework (FAF) data processing pipeline. Building a custom web survey application ($75K–$150K) and a standalone law enforcement reporting portal ($50K–$100K) is unnecessary when these functions can be implemented on existing platforms. The BTS Law Enforcement Reporting Portal will be built as a lightweight web form on existing BTS servers using standard web technologies, not as a custom portal application. The data pipeline will leverage the existing FAF extract-transform-load (ETL) infrastructure. This approach is consistent with how BTS deploys data collection for the Commodity Flow Survey and other recurring programs—all of which operate on shared BTS infrastructure rather than program-specific builds.

**2. Reduce carrier survey sample size.** (Original: n=2,400 → Revised: n=1,200 at ±4.2% margin of error)

The original sample of n=2,400 targeted a ±3 percentage point margin of error for the national prevalence estimate. Reducing to n=1,200 increases the margin to ±4.2 percentage points, which remains well within publishable precision for a first-cycle estimate of a previously unmeasured quantity. The recalculation:

> n = 1.96² × 0.15 × 0.85 / 0.042² ≈ 290 (base sample)
> n_adjusted = 290 × 1.5 (design effect) / 0.40 (response rate) ≈ 1,090
> Round to n = 1,200 to accommodate certainty strata and oversampling

The marginal precision gain from 1,200 to 2,400 respondents is small relative to the cost: doubling the sample improves the margin of error by only 1.2 percentage points (from ±4.2% to ±3.0%) while nearly doubling survey administration costs. State-level estimates will rely primarily on the small area estimation models described in Section V.3 rather than on direct estimates from the survey sample alone. This reduction saves approximately $200K–$300K in survey administration costs (printing, postage, telephone follow-up, data entry).

**3. Consolidate OMB clearance with existing BTS collections.** (Original: $50K–$75K → Revised: $15K)

Rather than pursuing a standalone OMB Information Collection Request (ICR), the cargo theft survey instruments will be submitted as a supplement to BTS's next Commodity Flow Survey OMB renewal cycle. BTS regularly renews OMB clearance for multiple survey instruments; adding the CT-1, CT-2, and CT-3 instruments as an incremental addition to an existing ICR is far cheaper than a de novo submission. The incremental cost covers instrument documentation, supporting statement preparation, and Federal Register notice publication.

**4. Leverage industry data agreements instead of purchasing full data feeds.** (Original: $150K–$250K → Revised: $50K)

The original estimate assumed purchasing full incident-level data feeds from CargoNet and Overhaul and establishing a formal data partnership with NICB. The revised approach negotiates data-access agreements with CargoNet and Overhaul that provide aggregate statistics and cross-tabulations sufficient for capture-recapture estimation, rather than purchasing complete proprietary databases. NICB's publicly available annual cargo theft trend summaries provide adequate aggregate data for the program's capture-recapture models without requiring a formal paid partnership. Summary statistics and aggregate distributions meet the program's needs for overlap estimation; individual incident records from these sources are needed only for the deduplication pipeline, which can operate on a limited data extract under a research agreement.

**5. Use in-house BTS staff for analysis instead of contractors.** (Original: $300K–$500K → Revised: $120K)

BTS employs statistical staff experienced in survey estimation, capture-recapture methods, small area estimation, and record linkage—the same techniques used in the Commodity Flow Survey, the National Household Travel Survey, and the Airline Origin-Destination Survey. The analysis pipeline (`analysis/data_loader.py`, `analysis/prevalence_estimation.py`, `analysis/loss_valuation.py`) is written in Python and designed for in-house execution. Contractor support is limited to two specialized tasks: (a) development and validation of the fuzzy matching algorithm for cross-source record linkage, and (b) external peer review of the estimation methodology and results. This approach reduces labor costs from $300K–$500K to approximately $120K (0.75 FTE senior statistician, 0.5 FTE data analyst, plus $30K in contractor support).

**6. Streamline cognitive testing.** (Original: $100K–$150K → Revised: $20K)

The original estimate assumed a full cognitive testing laboratory protocol with 20–30 recruited participants, professional moderators, and a formal pilot test of 200 carriers. The revised approach conducts cognitive interviews with 8–10 industry contacts (carriers, logistics managers, and security directors identified through industry associations) and a pilot test with 50 carriers. This reduced scope is appropriate because the CT-1 and CT-2 survey instruments are closely modeled on existing validated instruments—the Commodity Flow Survey (company profile and commodity sections), the National Crime Victimization Survey (incident detail module), and the Annual Business Survey (financial impact questions). Full cognitive testing protocol is appropriate for novel instruments with untested question constructs; it is less critical for adaptations of established instruments where the primary risk is industry-specific terminology, which can be addressed through targeted expert review.

**7. Minimize reporting and dissemination costs.** (Original: $100K–$150K → Revised: $30K)

The program will produce a digital-only report (no print production or physical distribution), use BTS in-house publication and editorial staff, and generate all statistical tables programmatically from the analysis pipeline (`analysis/generate_report_tables.py`). This eliminates print production costs, reduces editorial labor, and ensures that tables are reproducible and updatable without manual typesetting.

#### Revised Budget Table

| Cost Category | Original Estimate | Revised ($750K) | Savings Mechanism |
|---|---|---|---|
| Design and instruments | $200K–$350K | $80,000 | In-house development, streamlined cognitive testing |
| OMB clearance | $50K–$75K | $15,000 | Consolidated with existing BTS OMB cycle |
| Cognitive and pilot testing | $100K–$150K | $20,000 | Reduced scope, industry volunteer testers |
| Survey administration (CT-1) | $400K–$600K | $175,000 | Reduced sample (n=1,200), existing Qualtrics platform |
| CT-2 insurer outreach | $100K–$150K | $40,000 | Targeted census of top 30 insurers, in-house staff |
| LE portal and CT-3 support | $100K–$200K | $25,000 | Lightweight web form on existing BTS servers |
| Industry data agreements | $150K–$250K | $50,000 | Access agreements vs. data purchase; public aggregates |
| Frame construction | $50K–$75K | $15,000 | Automated extract from FMCSA Census (existing agreement) |
| Data processing and analysis | $300K–$500K | $120,000 | In-house BTS statistical staff, Python pipeline |
| Technology | $200K–$400K | $40,000 | Existing BTS survey and server infrastructure |
| Deduplication and record linkage | $50K–$100K | $30,000 | Automated fuzzy matching pipeline (`analysis/data_loader.py`) |
| Reporting and dissemination | $100K–$150K | $30,000 | Digital-only, in-house writing, automated tables |
| Program management | $200K–$300K | $65,000 | 0.5 FTE program manager + 0.25 FTE analyst |
| Contingency (7%) | — | $45,000 | — |
| **Total** | **$1.8M–$2.9M** | **$750,000** | **~70% reduction** |

### VIII.3 Recurring Annual Cost

After the initial 18-month cycle, the recurring annual cost is estimated at $500,000–$600,000, reflecting the elimination of one-time design and instrument development costs, the amortization of OMB clearance across multiple collection cycles, and continued reliance on existing BTS infrastructure and in-house staff. The principal recurring costs are survey administration (~$150K), data processing and analysis (~$100K), industry data agreements (~$40K), program management (~$65K), technology maintenance (~$20K), and reporting (~$25K), with a contingency reserve of approximately $50K.

---

## IX. Privacy and Confidentiality

### IX.1 Statutory Protection: CIPSEA

All data collected under this program are protected under the Confidential Information Protection and Statistical Efficiency Act of 2018 (CIPSEA), codified at 44 U.S.C. § 3572. CIPSEA provides that:

1. Information acquired under a pledge of confidentiality for exclusively statistical purposes **shall not be disclosed** in identifiable form for any purpose other than the statistical purpose for which it was collected
2. The data **cannot be used** for law enforcement, regulation, taxation, or any action that directly affects the rights, privileges, or benefits of any respondent
3. Violations are subject to penalties including **fines up to $250,000, imprisonment for up to five years, or both** (44 U.S.C. § 3572(f))

These protections are stated in the confidentiality pledges of both CT-1 and CT-2 and are essential for securing respondent cooperation—particularly from carriers and insurers who may fear that disclosed data could be used for enforcement, regulatory, or competitive purposes.

#### IX.1a Justification for CIPSEA Designation

CIPSEA designation is not merely a procedural formality for this program—it is a substantive prerequisite for data quality. The cargo theft data collection presents unusually acute confidentiality challenges because the program explicitly asks respondents to disclose information about criminal victimization, non-reporting behavior, financial losses, and security vulnerabilities. Without the legal force of CIPSEA protection, rational respondents would withhold the most sensitive and analytically valuable information, rendering the program unable to achieve its core objective of measuring the dark figure of cargo crime.

The following analysis details why CIPSEA protection is essential for each data stream.

**1. Respondent candor on underreporting behavior.** The carrier survey (Form BTS CT-1, Section C) directly asks carriers what percentage of cargo theft incidents they do not report to law enforcement and why (Questions C1–C3). This is the single most important data element in the program—it is the empirical foundation for estimating the dark figure. Without CIPSEA protection, carriers would rationally refuse to disclose non-reporting behavior because:

- Admitting to unreported theft could trigger regulatory scrutiny from the Federal Motor Carrier Safety Administration (FMCSA), including safety investigations, compliance reviews, or adverse Safety Measurement System scores
- Insurance companies could use non-reporting data to deny future claims on the grounds that the carrier failed to report incidents in a timely manner, or to increase premiums based on revealed loss history
- Law enforcement agencies could interpret systematic non-reporting as evidence of complicity, negligence, or obstruction
- Shippers and freight brokers could use non-reporting data to exclude carriers from bid processes or renegotiate contract terms

**2. Accurate financial loss and security expenditure data.** CT-1 Section D asks carriers to disclose their annual cargo theft losses, security spending, insurance premiums, and deductibles (Questions D1–D5). Without CIPSEA:

- Financial loss data could be subpoenaed in civil litigation by cargo owners, insurers, or their attorneys to establish patterns of negligence or inadequate security
- Competitors could use loss and spending data for competitive intelligence—identifying which carriers have higher theft rates or lower security investment
- Tax authorities could compare reported theft losses against values declared in tax filings, creating audit risk for respondents

**3. Insurance industry participation.** Form BTS CT-2 collects aggregate claims data, loss ratios, premium volumes, and denial rates from cargo and inland marine insurers (Questions B1–B8, C1–C6). Without CIPSEA:

- Antitrust concerns would prevent insurers from sharing pricing, loss ratio, and claims data—even in aggregate form. The Department of Justice has historically scrutinized insurance industry data sharing arrangements, and insurers' legal counsel would advise against participation absent statutory protection
- State insurance regulators could use claims and premium data to challenge rate filings or initiate market conduct examinations
- Plaintiff attorneys in cargo damage cases could subpoena insurer-specific claims data, including denial rates and settlement patterns

**4. Law enforcement cooperation on supplemental data.** The BTS CT-3 supplemental data elements include investigation details beyond standard NIBRS: specific commodity descriptions, theft method detail, recovery circumstances, cross-jurisdictional indicators, and suspect information (CT-3 Guide, Section 6). Without CIPSEA:

- Active investigation details submitted through the BTS Law Enforcement Reporting Portal could be discoverable in criminal proceedings, potentially compromising ongoing cases
- Defense attorneys could use aggregate clearance rates and investigation outcome data to challenge prosecutions or argue systemic enforcement failures

**5. Cross-source record linkage and re-identification risk.** The deduplication and capture-recapture methodology (Section V) links records across sources using USDOT numbers, law enforcement case numbers, GPS coordinates, dates, and commodity descriptions. Without CIPSEA, respondents would know that their survey responses could be linked to public NIBRS records, insurance filings, or CargoNet reports—destroying the functional anonymity necessary for honest self-reporting. A carrier that reports a 40 percent non-reporting rate in CT-1 could be identified by matching its USDOT number against NIBRS records showing the incidents it did report, revealing exactly which incidents went unreported.

**6. Precedent from other BTS programs.** BTS's Commodity Flow Survey (CFS), Airline Origin-Destination Survey (DB1B), and other statistical programs operate under CIPSEA precisely because respondent trust in confidentiality is the foundation of data quality. The CFS collects shipment-level data from manufacturers and shippers who would not participate without assurance that competitors, regulators, and litigants cannot access their data. The cargo theft program faces even greater sensitivity because it explicitly asks about criminal victimization, non-reporting behavior, and security vulnerabilities—topics that carry direct legal, regulatory, and commercial risk for respondents.

Without CIPSEA designation, the expected response rate for CT-1 would likely fall below 15 percent (compared to the 35–45 percent targeted with CIPSEA protection), and the responses received would be systematically biased toward carriers with lower theft rates and higher reporting compliance—exactly the population least representative of the dark figure this program is designed to measure.

### IX.2 Data Security

The program implements the following security measures:

1. **Access control.** Microdata access is restricted to authorized BTS employees and sworn agents with CIPSEA clearances
2. **Encryption.** All data in transit are encrypted via TLS 1.3; all data at rest are encrypted using AES-256
3. **Physical security.** Servers hosting microdata are located in FISMA-accredited facilities
4. **Audit trail.** All data access is logged with user identity, timestamp, and purpose
5. **Personnel clearance.** All staff with access to identifiable data undergo background checks and sign CIPSEA nondisclosure agreements

### IX.3 Disclosure Avoidance

Published statistics will be reviewed for disclosure risk before release. Disclosure avoidance procedures include:

1. **Suppression.** Cell values in tabulations representing fewer than three contributing units (carriers, insurers) are suppressed
2. **Complementary suppression.** Additional cells are suppressed as needed to prevent derivation of suppressed values
3. **Rounding.** Published counts are rounded to the nearest 10; dollar values to the nearest $1,000
4. **Top-coding.** Individual incident values exceeding $5 million are top-coded in public-use files
5. **Synthetic data.** For research purposes, synthetic microdata files may be produced using differential privacy techniques to enable analysis without disclosure risk

### IX.4 Identifiable Data Elements

The following data elements are classified as identifiable and require special handling:
- Carrier name, USDOT number, MC number (Form BTS CT-1, Questions A1–A3; schema fields `victim.carrier_usdot`, `victim.carrier_mc_number`)
- Insurer name, NAIC code (Form BTS CT-2, Questions A1–A2)
- Law enforcement case numbers (schema field `reporting.law_enforcement_case_number`)
- Trailer numbers, vehicle identifiers (schema field `vehicle.trailer_number`)
- GPS coordinates (schema fields `location.latitude`, `location.longitude`)

These elements are used for record linkage and deduplication during processing but are **never published** in public-facing data products. Published data use aggregated geographic identifiers (state, region) and anonymized carrier size categories.

---

## X. Limitations and Mitigations

### X.1 Survey Nonresponse

**Limitation:** A response rate of 35–45 percent means that more than half of sampled carriers will not respond. Nonresponse may be differential—carriers that have experienced theft may respond at different rates than those that have not.

**Mitigation:** Aggressive follow-up protocol (pre-notification, two mailings, telephone follow-up); nonresponse bias analysis comparing respondents and nonrespondents on frame variables; nonresponse weight adjustment using propensity scoring; industry association endorsement to boost participation.

### X.2 Self-Reporting Bias

**Limitation:** Carrier survey and voluntary report data are self-reported, introducing the potential for recall error, social desirability bias, and strategic misreporting (under-reporting to protect reputation; over-reporting to emphasize the problem).

**Mitigation:** Cross-validation with NIBRS and insurance data; bounding questions (e.g., asking for ranges when exact values are unavailable, as in CT-1 Questions B5–B6); five-incident detail module provides verifiable data points against other sources.

### X.3 Underreporting Across All Sources

**Limitation:** Even with four data sources, some cargo theft incidents will not be reported to any source. The capture-recapture methodology estimates these unreported incidents, but the estimate is model-dependent.

**Mitigation:** Multi-model approach using multiple log-linear specifications and model averaging; sensitivity analysis to assess the impact of assumption violations; explicit reporting of model uncertainty in published estimates; ongoing monitoring as the program matures and reporting rates potentially improve.

### X.4 Cross-Source Linkage Errors

**Limitation:** Matching records across sources (for deduplication and capture-recapture) is imperfect. False positives (incorrectly matching two different incidents) and false negatives (failing to match two reports of the same incident) will occur.

**Mitigation:** Multi-criterion matching (date, location, value, carrier ID, case number); probabilistic record linkage with estimated match probabilities; clerical review of borderline matches; sensitivity analysis on match thresholds.

### X.5 Coverage Gaps

**Limitation:** The carrier survey frame (FMCSA Census) covers registered motor carriers but may miss unregistered operators, private fleets not subject to FMCSA registration, and non-motor-carrier modes (rail, maritime, air).

**Mitigation:** Rail, maritime, and air cargo theft are captured through NIBRS (which covers all crime types), industry databases (CargoNet covers rail and intermodal), and FMC/FAA coordination. Private fleets are included in the FMCSA frame to the extent they hold USDOT numbers.

### X.6 Temporal Limitations

**Limitation:** The initial collection captures a single 12-month period. Trend analysis requires multiple collection cycles.

**Mitigation:** The program is designed for recurring annual collection. Industry database data (CargoNet, NICB) provide historical baselines for comparison. NIBRS data are available historically for trend context.

---

## Appendix A: Key Statistical Formulas

### Sample Size for Proportion Estimation

> n = z² · p · (1 − p) / e²

Where: z = critical value (1.96 for 95% CI); p = expected proportion; e = desired margin of error

### Horvitz-Thompson Estimator

> Ŷ_HT = Σᵢ∈s (yᵢ / πᵢ)

Where: s = sample; yᵢ = observed value; πᵢ = inclusion probability

### Lincoln-Petersen Capture-Recapture

> N̂ = (n₁ · n₂) / m₁₂

Where: n₁, n₂ = counts in each source; m₁₂ = overlap count

### Chapman Estimator (Bias-Corrected)

> N̂_c = ((n₁ + 1)(n₂ + 1) / (m₁₂ + 1)) − 1

### BRR Variance with Fay Modification

> Var(θ̂) = [1 / (R · (1 − ρ)²)] · Σᵣ (θ̂ᵣ − θ̂)²

Where: R = number of replicates; ρ = perturbation factor; θ̂ᵣ = replicate estimate

---

## Appendix B: Glossary of Abbreviations

| Abbreviation | Full Name |
|-------------|-----------|
| ATRI | American Transportation Research Institute |
| BLS | Bureau of Labor Statistics |
| BRR | Balanced Repeated Replication |
| BTS | Bureau of Transportation Statistics |
| CIPSEA | Confidential Information Protection and Statistical Efficiency Act |
| CJIS | Criminal Justice Information Services |
| CR | Capture-Recapture |
| CV | Coefficient of Variation |
| DOT | Department of Transportation |
| FAF | Freight Analysis Framework |
| FIPS | Federal Information Processing Standards |
| FISMA | Federal Information Security Management Act |
| FMC | Federal Maritime Commission |
| FMCSA | Federal Motor Carrier Safety Administration |
| IACP | International Association of Chiefs of Police |
| IMUA | Inland Marine Underwriters Association |
| NAIC | National Association of Insurance Commissioners |
| NAICS | North American Industry Classification System |
| NIBRS | National Incident-Based Reporting System |
| NICB | National Insurance Crime Bureau |
| NMFC | National Motor Freight Classification |
| NHTSA | National Highway Traffic Safety Administration |
| OMB | Office of Management and Budget |
| ORI | Originating Agency Identifier |
| PHMSA | Pipeline and Hazardous Materials Safety Administration |
| RFI | Request for Information |
| SCTG | Standard Classification of Transported Goods |
| SRS | Summary Reporting System |
| STCC | Standard Transportation Commodity Code |
| TAPA | Transported Asset Protection Association |
| TLS | Transport Layer Security |
| UCR | Uniform Crime Reporting |
| USDOT | U.S. Department of Transportation Number |

---

## References

1. 49 U.S.C. § 111 — Bureau of Transportation Statistics.
2. 44 U.S.C. § 3572 — Confidential Information Protection and Statistical Efficiency Act (CIPSEA).
3. U.S. Department of Transportation, *Request for Information: Protecting America's Supply Chain from Cargo Theft*, Docket DOT-OST-2025-1326, September 2025.
4. FBI Criminal Justice Information Services Division, *NIBRS Addendum for Submitting Cargo Theft Data*, January 2010.
5. USA Patriot Improvement and Reauthorization Act of 2005, H.R. 3199, Section 7002.
6. Verisk CargoNet, *2025 Annual Cargo Theft Report*, 2026.
7. National Insurance Crime Bureau, *Cargo Theft Trend Summary*, 2025.
8. Federal Maritime Commission, Commissioner Daniel B. Bentzel, *Evaluation Report on Cargo Theft Impacts on the Maritime Supply Chain*, December 2024.
9. American Transportation Research Institute, *Cargo Theft Costs and Impacts on the Motor Carrier Industry*, October 2025.
10. National Cargo Theft Data Collection Program, *Motor Carrier and Logistics Provider Survey* (Form BTS CT-1, Rev. 2026).
11. National Cargo Theft Data Collection Program, *Insurance Industry Questionnaire* (Form BTS CT-2, Rev. 2026).
12. National Cargo Theft Data Collection Program, *Law Enforcement Reporting Guide* (Form BTS CT-3 Guide, Rev. 2026).
13. National Cargo Theft Data Collection Program, *Cargo Theft Incident Record Schema* (`incident_schema.json`, v1.0).
14. National Cargo Theft Data Collection Program, *Cargo Theft Incident Data Dictionary* (`data_dictionary.md`, v1.0).
15. National Cargo Theft Data Collection Program, *Source Crosswalk: Mapping Data Elements Across Sources* (`source_crosswalk.md`, v1.0).
16. Cochran, W.G., *Sampling Techniques*, 3rd ed., Wiley, 1977.
17. Fay, R.E., and R.A. Herriot, "Estimates of Income for Small Places: An Application of James-Stein Procedures to Census Data," *Journal of the American Statistical Association*, 74(366), 1979.
18. International Working Group for Disease Monitoring and Forecasting, "Capture-Recapture and Multiple-Record Systems Estimation," *American Journal of Epidemiology*, 142(10), 1995.

---

*Prepared by the Bureau of Transportation Statistics, Office of Statistical Policy, U.S. Department of Transportation.*
