# Cargo Theft in America: Prevalence, Economic Impact, and the Case for a National Data Collection Program

## A Report to Congress and the Secretary of Transportation

---

**Bureau of Transportation Statistics**
**U.S. Department of Transportation**

**[Report Year]**

**Document Number:** BTS-[YY]-[NNN]

---

*Prepared under the authority of 49 U.S.C. Section 111*
*In response to DOT RFI Docket DOT-OST-2025-1326*

*This report contains confidential statistical data protected under the Confidential Information Protection and Statistical Efficiency Act of 2018 (CIPSEA), 44 U.S.C. Section 3572. Individual respondent data have been aggregated and are not disclosed in identifiable form.*

---

## About the Bureau of Transportation Statistics

The Bureau of Transportation Statistics (BTS) was established by Congress in 1992 as part of the Intermodal Surface Transportation Efficiency Act (ISTEA). Operating under the authority of 49 U.S.C. Section 111, BTS serves as the principal federal statistical agency for transportation, responsible for collecting, compiling, analyzing, and publishing comprehensive data on the state of transportation in the United States.

BTS is a component of the U.S. Department of Transportation's Office of the Assistant Secretary for Research and Technology. Its mission is to provide objective, comprehensive, and relevant data and analytical research that informs transportation decision-making by policymakers, industry, researchers, and the public.

---

## Acknowledgments

The Bureau of Transportation Statistics gratefully acknowledges the contributions of the following organizations to this report:

- The Federal Bureau of Investigation, Criminal Justice Information Services Division, for NIBRS data and collaborative development of enhanced cargo theft reporting
- Verisk CargoNet, for providing industry intelligence that informed the cargo theft landscape analysis
- The National Insurance Crime Bureau, for sharing trend data and strategic theft intelligence
- The American Transportation Research Institute, for research on the economic costs of cargo theft
- The Transportation Intermediaries Association, for facilitating carrier and broker survey distribution
- Participating motor carriers, insurance companies, and law enforcement agencies whose voluntary data submissions made this analysis possible

---

## Table of Contents

- Executive Summary
- Chapter 1: The Cargo Theft Problem
  - 1.1 Definition and Scope
  - 1.2 Historical Context
  - 1.3 The Current Threat Landscape (2024-2025)
  - 1.4 Economic Impact Beyond Direct Losses
  - 1.5 National Security Implications
- Chapter 2: The State of Data on Cargo Theft
  - 2.1 Existing Federal Data (NIBRS)
  - 2.2 Private Sector Intelligence (CargoNet, NICB, and Others)
  - 2.3 Insurance Industry Data
  - 2.4 International Data Sources
  - 2.5 Critical Data Gaps
- Chapter 3: The National Cargo Theft Data Collection Program
  - 3.1 Program Design Overview
  - 3.2 Multi-Source Data Architecture
  - 3.3 Data Collection Instruments
  - 3.4 The Unified Incident Schema
  - 3.5 Sampling and Estimation Methodology
- Chapter 4: Preliminary Findings
  - 4.1 National Summary Statistics
  - 4.2 Cargo Theft by Type
  - 4.3 Cargo Theft by Commodity
  - 4.4 Geographic Distribution
  - 4.5 The Dark Figure: Estimating Unreported Theft
  - 4.6 Total Economic Impact
- Chapter 5: Recommendations
  - 5.1 Establish a Permanent National Cargo Theft Statistical Program
  - 5.2 Enhance NIBRS Cargo Theft Reporting
  - 5.3 Formalize Public-Private Data Partnerships
  - 5.4 Build the Unified National Cargo Theft Database
  - 5.5 Support International Data Harmonization
  - 5.6 Authorize Mandatory Cargo Theft Reporting
  - 5.7 Fund State and Local Cargo Theft Task Forces
- Appendices
  - Appendix A: Methodology Technical Notes
  - Appendix B: Data Collection Instruments
  - Appendix C: Data Schema and Dictionary
  - Appendix D: Glossary
  - Appendix E: References

---

## List of Tables

- Table ES-1. National Cargo Theft Summary Statistics, [Reference Year]
- Table 1-1. Cargo Theft Trends, 2019-[Reference Year]
- Table 1-2. Estimated Total Economic Cost of Cargo Theft, by Component
- Table 2-1. Comparison of Major Cargo Theft Data Sources
- Table 2-2. NIBRS Cargo Theft Data Elements and Limitations
- Table 3-1. Data Collection Instruments Overview
- Table 3-2. Target Sample Sizes by Industry Segment
- Table 4-1. National Cargo Theft Incident Counts and Loss Estimates, by Source
- Table 4-2. Cargo Theft by Type: Frequency and Mean Loss
- Table 4-3. Cargo Theft by Commodity Category: Frequency and Total Loss
- Table 4-4. Cargo Theft by State: Incident Counts and Rates per Million Ton-Miles
- Table 4-5. Dark Figure Estimates by Reporting Source and Industry Segment
- Table 4-6. Total Economic Impact: Direct, Indirect, and Systemic Costs
- Table 5-1. Proposed Program Budget, Initial 18-Month Cycle

---

## List of Figures

- Figure ES-1. Growth in Reported Cargo Theft Losses, 2019-[Reference Year]
- Figure 1-1. Cargo Theft Incident Trends, 2010-[Reference Year]
- Figure 1-2. Average Per-Incident Loss, 2019-[Reference Year]
- Figure 2-1. Data Source Coverage and Overlap (Venn Diagram)
- Figure 3-1. Multi-Source Data Architecture (Flow Diagram)
- Figure 3-2. Source Crosswalk Process
- Figure 4-1. Cargo Theft by Type (Pie Chart)
- Figure 4-2. Top 10 Commodities Targeted (Horizontal Bar)
- Figure 4-3. Geographic Distribution of Cargo Theft (Choropleth Map)
- Figure 4-4. Estimated Reporting Rates by Industry Segment

---

## Executive Summary

### The Problem

Cargo theft imposes a significant and escalating cost on the American freight transportation system. In 2025, Verisk CargoNet recorded 3,594 cargo theft events with combined estimated losses of approximately $725 million and an average per-incident loss of $273,990. These figures represent a 60 percent year-over-year increase in total dollar losses and a 36 percent increase in average loss value compared to 2024. The National Insurance Crime Bureau (NICB) reported that cargo theft incidents rose 27 percent in 2024 alone, with a projected further increase of 22 percent in 2025.

Yet these figures almost certainly understate the true scale of the problem. The reported data capture only incidents known to a single private-sector database with a membership-dependent reporting base. The actual prevalence of cargo theft in the United States is unknown because no single, comprehensive, publicly accountable data source exists. Federal data through the FBI's National Incident-Based Reporting System (NIBRS) are incomplete due to voluntary participation, limited cargo-specific detail, and inconsistent application of the cargo theft data element. Private-sector intelligence databases are proprietary, not publicly auditable, and limited to their subscriber networks. Insurance industry data capture financial losses but lack operational context.

The result is a fragmented data ecosystem in which each source captures a different slice of the problem using different definitions, methodologies, and populations. Policymakers, law enforcement officials, and industry stakeholders lack the evidence base needed to understand the true scope of cargo theft, allocate prevention resources effectively, or measure the impact of countermeasures.

### What DOT Proposes

The Bureau of Transportation Statistics, operating under the authority of 49 U.S.C. Section 111 and in response to DOT RFI Docket DOT-OST-2025-1326, has designed the National Cargo Theft Data Collection Program to address this critical data gap. The program deploys a multi-source data architecture that integrates:

- **Motor carrier and logistics provider surveys** (Form BTS CT-1) to capture industry-reported theft incidents, security expenditures, and the extent of underreporting
- **Insurance industry questionnaires** (Form BTS CT-2) to quantify financial losses from an independent vantage point
- **Enhanced law enforcement reporting** (Form BTS CT-3 Guide) in coordination with the FBI CJIS Division to improve NIBRS cargo theft data quality
- **A unified incident schema** standardizing data elements across all sources into a single analytical framework

The program employs statistically rigorous sampling, estimation, and weighting methodologies to produce nationally representative estimates of cargo theft prevalence, total economic loss, and the dark figure of unreported crime.

### Key Findings

[DATA TABLE -- to be populated from analysis/generate_report_tables.py]

*Table ES-1. National Cargo Theft Summary Statistics, [Reference Year]*

| Metric | Estimate | 90% Confidence Interval |
|--------|----------|------------------------|
| Total reported incidents (all sources) | [VALUE] | [RANGE] |
| Estimated true incidents (including unreported) | [VALUE] | [RANGE] |
| Total direct losses (reported) | [VALUE] | [RANGE] |
| Estimated total direct losses (including unreported) | [VALUE] | [RANGE] |
| Estimated total economic impact (direct + indirect) | [VALUE] | [RANGE] |
| Average per-incident loss | [VALUE] | [RANGE] |
| Estimated reporting rate | [VALUE] | [RANGE] |

### Key Recommendations

1. **Establish a permanent National Cargo Theft Statistical Program** within BTS, with a dedicated budget of $1.8 million to $2.9 million for the initial 18-month data collection cycle, transitioning to annual collections thereafter.

2. **Enhance NIBRS cargo theft reporting** by working with the FBI CJIS Division to expand cargo-specific data elements, implement mandatory training for the cargo theft flag, and publish cargo theft participation rates separately.

3. **Formalize public-private data partnerships** with Verisk CargoNet, the National Insurance Crime Bureau, and other industry intelligence providers to create a governed data-sharing framework that preserves proprietary protections while enabling comprehensive national analysis.

4. **Build the Unified National Cargo Theft Database** as a persistent analytical infrastructure integrating federal, carrier, insurance, and industry data through the standardized incident schema developed under this program.

5. **Authorize mandatory cargo theft reporting** through legislative action to require motor carriers, brokers, and freight forwarders to report theft incidents above a de minimis threshold to DOT within defined timeframes.

### Budget Summary

| Phase | Timeline | Estimated Cost |
|-------|----------|---------------|
| Program Design and OMB Clearance | Months 1-6 | $350,000 - $550,000 |
| Data Collection (Initial Cycle) | Months 7-18 | $900,000 - $1,400,000 |
| Analysis, Integration, and Reporting | Months 12-18 | $550,000 - $950,000 |
| **Total (Initial 18-Month Cycle)** | **Months 1-18** | **$1,800,000 - $2,900,000** |
| Annual Recurring Operations | Ongoing | $1,200,000 - $1,800,000 |

---

## Chapter 1: The Cargo Theft Problem

### 1.1 Definition and Scope

Cargo theft, as defined by the FBI Uniform Crime Reporting Program, is the criminal taking of any cargo including, but not limited to, goods, chattels, money, or baggage that constitutes, in whole or in part, a commercial shipment of freight moving in commerce, from any pipeline system, railroad car, motor truck, or other vehicle, or from any tank or storage facility, station house, platform, or depot, or from any vessel or wharf, or from any aircraft, air terminal, airport, or air navigation facility, or from any intermodal container, intermodal chassis, trailer, container freight station, warehouse, freight distribution facility, or freight consolidation facility. Cargo shall be deemed as moving in commerce at all points between the point of origin and the final destination, regardless of any temporary stop while awaiting transshipment or otherwise.

This definition encompasses a wide range of criminal activities that target freight in the commercial supply chain. The operational forms of cargo theft include straight theft of unattended vehicles or trailers, armed hijackings, pilferage of partial loads, fictitious pickups using falsified documentation, strategic thefts involving cyber-enabled diversion, facility thefts from warehouses and distribution centers, rail yard theft, and emerging methods such as cyber-enabled supply chain manipulation.

For purposes of this report, "cargo theft" refers to all acts meeting the above definition regardless of the mode of transportation, value of goods, or point in the supply chain at which the theft occurs. This scope is consistent with the data collection instruments developed under this program (Forms BTS CT-1, CT-2, and CT-3 Guide) and the unified incident schema (`incident_schema.json`, v1.0).

### 1.2 Historical Context

Congressional concern about cargo theft dates at least to the early 2000s. The USA Patriot Improvement and Reauthorization Act of 2005 (H.R. 3199) directed the Attorney General to ensure that reports of cargo theft are reflected as a distinct category within the Uniform Crime Reporting system. In response, the FBI Criminal Justice Information Services Division established Data Element 2A (Cargo Theft) within NIBRS, effective with the January 2010 addendum.

Despite this legislative mandate, progress toward comprehensive national cargo theft measurement has been limited. NIBRS participation is voluntary, and the cargo theft data element has been inconsistently adopted across the approximately 16,000 law enforcement agencies that submit NIBRS data. Private-sector efforts to track cargo theft have grown substantially over the past two decades, with databases such as Verisk CargoNet and intelligence from organizations such as the National Insurance Crime Bureau becoming the de facto primary sources of cargo theft intelligence. However, these private sources are membership-dependent, proprietary, and do not constitute a public statistical program.

The Department of Transportation's issuance of RFI Docket DOT-OST-2025-1326 in September 2025, titled "Protecting America's Supply Chain from Cargo Theft," represents the most significant federal action on cargo theft data policy in over a decade and signals the Department's intent to establish a DOT-led statistical program.

### 1.3 The Current Threat Landscape (2024-2025)

The cargo theft environment in the United States has deteriorated markedly in recent years. Industry data indicate both rising frequency and rising severity of incidents.

[DATA TABLE -- to be populated from analysis/generate_report_tables.py]

*Table 1-1. Cargo Theft Trends, 2019-[Reference Year]*

| Year | Reported Incidents | Total Losses ($M) | Avg. Loss per Incident | YoY Change (Incidents) | YoY Change (Losses) |
|------|-------------------|--------------------|----------------------|----------------------|---------------------|
| 2019 | [VALUE] | [VALUE] | [VALUE] | -- | -- |
| 2020 | [VALUE] | [VALUE] | [VALUE] | [VALUE] | [VALUE] |
| 2021 | [VALUE] | [VALUE] | [VALUE] | [VALUE] | [VALUE] |
| 2022 | [VALUE] | [VALUE] | [VALUE] | [VALUE] | [VALUE] |
| 2023 | [VALUE] | [VALUE] | [VALUE] | [VALUE] | [VALUE] |
| 2024 | [VALUE] | [VALUE] | $202,364 | [VALUE] | [VALUE] |
| 2025 | 3,594 | $725 | $273,990 | [VALUE] | +60% |

Key developments characterizing the current threat landscape include:

**Rising sophistication.** Cargo theft operations have evolved from opportunistic trailer thefts to complex, organized criminal enterprises employing fictitious pickups using stolen carrier identities, cyber-enabled supply chain manipulation, and coordinated multi-state operations. Strategic theft and fraud now represent a growing share of total incidents.

**Commodity targeting.** Theft groups increasingly target high-value, easily resold commodities including consumer electronics, pharmaceuticals, food and beverages, and automotive parts. The average loss per incident has increased substantially, reflecting both commodity price inflation and deliberate targeting of higher-value loads.

**Geographic concentration.** Cargo theft incidents cluster disproportionately in major freight corridors and logistics hubs. California, Texas, Florida, Illinois, and Georgia consistently account for the majority of reported incidents, reflecting the concentration of freight distribution infrastructure in these states.

**Seasonal and temporal patterns.** Cargo theft peaks during holiday shipping seasons and around major consumer spending periods when higher-value shipments move in greater volume and supply chain capacity constraints create security vulnerabilities.

### 1.4 Economic Impact Beyond Direct Losses

The economic cost of cargo theft extends substantially beyond the replacement value of stolen goods. A comprehensive accounting of cargo theft's economic impact must include:

**Direct losses.** The wholesale or replacement value of stolen cargo. Industry estimates suggest direct reported losses of at least $725 million in 2025, with the true figure likely several times higher when unreported theft is included.

**Insurance costs.** Cargo insurance premiums reflect aggregate theft risk across the industry. Rising theft losses drive premium increases that affect all shippers and carriers, not only those directly victimized. Insurance deductibles, co-insurance provisions, and valuation disputes further increase the effective cost borne by the industry.

**Security expenditures.** Motor carriers and shippers invest in theft prevention measures including GPS tracking systems, trailer locks and seals, surveillance equipment, driver training, route planning, and escort services. These expenditures are estimated to constitute a substantial share of total motor carrier operating costs.

**Operational disruption.** Cargo theft causes shipment delays, production interruptions for just-in-time supply chains, emergency replacement shipments, and loss of customer confidence. These disruption costs are often multiples of the direct cargo loss.

**Investigation and prosecution costs.** Federal, state, and local law enforcement agencies expend resources investigating cargo theft, pursuing prosecution, and supporting multi-jurisdictional task forces. The freight industry also invests in private investigations and recovery operations.

**Public health and safety costs.** Theft of regulated commodities such as pharmaceuticals, food products, and hazardous materials creates public health risks when stolen goods re-enter the marketplace without proper handling, cold chain integrity, or regulatory oversight.

[DATA TABLE -- to be populated from analysis/generate_report_tables.py]

*Table 1-2. Estimated Total Economic Cost of Cargo Theft, by Component*

| Cost Component | Low Estimate ($M) | High Estimate ($M) | Methodology |
|----------------|-------------------|---------------------|-------------|
| Direct cargo losses (reported) | [VALUE] | [VALUE] | Source aggregation |
| Direct cargo losses (unreported) | [VALUE] | [VALUE] | Dark figure estimation |
| Insurance premium impact | [VALUE] | [VALUE] | Loss ratio analysis |
| Security and prevention costs | [VALUE] | [VALUE] | Carrier survey |
| Operational disruption | [VALUE] | [VALUE] | Supply chain modeling |
| Investigation and prosecution | [VALUE] | [VALUE] | LE survey + budget data |
| **Total Economic Impact** | **[VALUE]** | **[VALUE]** | |

### 1.5 National Security Implications

Cargo theft intersects with national security in several dimensions. Organized cargo theft rings are frequently linked to broader criminal networks involved in drug trafficking, human smuggling, weapons trafficking, and money laundering. The proceeds from cargo theft operations finance other criminal activity and, in some cases, have been linked to transnational organized crime organizations.

The vulnerability of the freight transportation system to cargo theft also constitutes a supply chain security concern. The same gaps in visibility, tracking, and access control that enable cargo theft also create potential vectors for the introduction of contraband, counterfeit goods, or dangerous materials into the commercial supply chain. Strengthening cargo theft data collection and prevention simultaneously improves the security posture of the freight transportation system against a broader range of threats.

---

## Chapter 2: The State of Data on Cargo Theft

*This chapter draws substantially on the comprehensive review presented in the companion document, "Review of Existing Data Sources on Cargo Theft in the United States" (`docs/data_sources_review.md`).*

### 2.1 Existing Federal Data (NIBRS)

The FBI's National Incident-Based Reporting System is the primary federal mechanism for collecting law enforcement data on cargo theft. NIBRS includes Data Element 2A (Cargo Theft), a binary flag in the Administrative Segment that identifies incidents involving the criminal taking of commercial freight. When activated, the standard NIBRS record captures associated data elements including incident date and time, location type, offense type, property description and value, victim type, and weapon or force involved.

NIBRS participation is voluntary and, as of 2025, encompasses over 16,000 law enforcement agencies. However, the degree to which these agencies consistently flag cargo theft incidents using Data Element 2A varies considerably. Many agencies, particularly smaller departments, lack training or awareness regarding the cargo theft addendum. The result is systematic undercounting.

NIBRS was not designed for freight transportation analysis. Its limitations include: property description codes that do not map to transportation commodity categories; location type codes that do not distinguish between truck stops, distribution centers, rail yards, and intermodal terminals; offense-based classification that obscures operational theft types; inconsistent property valuation methods; limited temporal precision; and no capture of carrier or shipper identifiers that would enable linkage to FMCSA registration data.

A detailed assessment of NIBRS coverage, data elements, and limitations is provided in `docs/data_sources_review.md`, Section 1.1. The mapping of NIBRS data elements to the unified schema is documented in `schemas/source_crosswalk.md`, Section 2.

### 2.2 Private Sector Intelligence (CargoNet, NICB, and Others)

Private-sector cargo theft intelligence has become the de facto primary source of operational data on cargo theft in the United States, filling the gap left by incomplete federal reporting.

**Verisk CargoNet** operates the largest industry cargo theft database in North America. CargoNet collects incident reports from subscribing carriers, brokers, law enforcement agencies, and insurers. For 2025, CargoNet reported 3,594 theft events with $725 million in total losses and an average per-incident loss of $273,990. CargoNet data are considered the most detailed operational source, capturing theft type, commodity, location, modus operandi, and recovery outcomes. However, CargoNet data are subscription-based, not publicly auditable, and limited to incidents reported by members of its network.

**The National Insurance Crime Bureau (NICB)** maintains a database of insurance-reported cargo thefts and publishes periodic analytical reports. NICB reported a 27 percent increase in cargo theft in 2024 and projected a further 22 percent increase for 2025. NICB data provide a complementary perspective to CargoNet, particularly for insurance-reported incidents, but are similarly membership-dependent.

**Other industry sources** include Overhaul (quarterly U.S. cargo theft reports with spatial and temporal analysis), BSI and TT Club (annual global cargo theft intelligence), the American Transportation Research Institute (ATRI; published cost research in October 2025), and various third-party logistics security providers.

A comprehensive review of each private-sector source, including data elements, coverage, and limitations, is provided in `docs/data_sources_review.md`, Sections 2 and 3.

### 2.3 Insurance Industry Data

The cargo insurance industry collects substantial data on theft losses through claims filings. Insurance data provide an independent measure of financial losses and are particularly valuable for commodities with high insurance penetration. However, insurance data are limited by: underinsurance (many carriers self-insure below certain thresholds); deductible structures that suppress small claims; limited operational detail in claims records; and lags between incident occurrence and claims settlement.

The program's Insurance Industry Questionnaire (Form BTS CT-2) is designed to capture aggregate claims data from major cargo and inland marine insurers, providing a systematic third stream of loss data that can be triangulated against carrier-reported and law enforcement-reported figures. See `instruments/insurer_questionnaire.md` for the full instrument.

### 2.4 International Data Sources

Cargo theft is a global problem, and international data sources provide useful context for benchmarking the U.S. experience. Key international sources include the European Union's Transport Security Observatory, the Transported Asset Protection Association (TAPA), and the BSI/TT Club Annual Cargo Theft Report. These sources provide incident data, trend analysis, and best practice recommendations, though definitional and methodological differences limit direct comparability.

The program's unified incident schema (`schemas/incident_schema.json`) is designed for compatibility with international data standards to support future cross-border analysis and harmonization.

### 2.5 Critical Data Gaps

The review of existing data sources reveals five critical gaps that the National Cargo Theft Data Collection Program is designed to address:

1. **No single authoritative source.** Each existing source captures a different subset of cargo theft incidents using different definitions, methodologies, and populations. No mechanism exists to produce a unified national estimate.

2. **Unknown denominator.** Without a comprehensive count of all cargo theft incidents (reported and unreported), it is impossible to calculate meaningful rates, assess geographic risk, or measure the effectiveness of prevention efforts.

3. **The dark figure.** An unknown but likely substantial proportion of cargo theft incidents are never reported to any data source. Carriers may not report thefts due to insurance concerns, reputational risk, deductible levels, or lack of awareness about reporting mechanisms. The magnitude of this underreporting has never been systematically measured.

4. **Inadequate detail for policy analysis.** NIBRS captures insufficient detail for freight transportation analysis. Private sources are richer but not publicly available. No source captures all the data elements needed to analyze cargo theft by mode, commodity, supply chain stage, carrier characteristics, and theft method simultaneously.

5. **No trend baseline.** Without a consistent, recurring statistical program using stable definitions and methods, there is no reliable baseline against which to measure trends or evaluate the impact of policy interventions.

---

## Chapter 3: The National Cargo Theft Data Collection Program

### 3.1 Program Design Overview

The National Cargo Theft Data Collection Program is a multi-source statistical data collection designed to produce nationally representative estimates of cargo theft prevalence, total economic loss, and the dark figure of unreported crime. The program is authorized under 49 U.S.C. Section 111 and developed in response to DOT RFI Docket DOT-OST-2025-1326.

The program deploys three complementary data collection instruments targeting distinct populations:

| Instrument | Form Number | Target Population | Reporting Period |
|-----------|-------------|-------------------|-----------------|
| Motor Carrier and Logistics Provider Survey | Form BTS CT-1 | Motor carriers, brokers, 3PLs, freight forwarders | 12 months |
| Insurance Industry Questionnaire | Form BTS CT-2 | Cargo and inland marine insurers | 12 months |
| Law Enforcement Reporting Guide | Form BTS CT-3 Guide | State, local, and federal LE agencies | Incident-based |

All instruments are designed to feed into a unified analytical framework through the standardized incident schema. The full methodology is documented in `docs/methodology.md`.

### 3.2 Multi-Source Data Architecture

The program employs a multi-source data architecture that integrates data from five distinct source types:

1. **FBI NIBRS** -- Federal law enforcement incident records flagged with Data Element 2A
2. **Carrier surveys** (Form BTS CT-1) -- Industry-reported theft incidents with operational detail
3. **Insurance claims** (Form BTS CT-2) -- Financial loss data from the insurance industry
4. **Voluntary industry reports** -- Direct submissions from carriers, shippers, and logistics providers
5. **Industry databases** -- Structured data sharing agreements with CargoNet, NICB, and similar providers

Each source provides different coverage, detail, and perspective. The architecture is designed to exploit the complementarity of these sources: law enforcement data provide the legal and jurisdictional context; carrier data provide operational detail and the carrier's perspective on underreporting; insurance data provide independent financial loss measures; voluntary reports capture incidents not reaching other channels; and industry databases provide the broadest operational intelligence.

The source crosswalk (`schemas/source_crosswalk.md`) documents the mapping of source-specific data elements to the unified schema, identifying where sources overlap, where they provide unique information, and where gaps exist.

### 3.3 Data Collection Instruments

**Form BTS CT-1: Motor Carrier and Logistics Provider Survey.** This survey instrument collects detailed information from motor carriers, freight brokers, third-party logistics providers, and freight forwarders on cargo theft incidents experienced during the reference period. The survey captures incident counts by theft type, commodity-specific losses, security expenditures, reporting behavior (to law enforcement, insurance, and industry databases), and the carrier's assessment of underreporting within their industry segment. The estimated respondent burden is 45 minutes. See `instruments/carrier_survey.md` for the full instrument.

**Form BTS CT-2: Insurance Industry Questionnaire.** This questionnaire collects aggregate cargo theft claims data from insurance companies writing cargo and inland marine policies. The questionnaire captures claims counts by commodity category, total and average loss amounts, recovery rates, loss ratio trends, and the insurer's perspective on claims frequency relative to actual theft incidence. The estimated respondent burden is 60 minutes. See `instruments/insurer_questionnaire.md` for the full instrument.

**Form BTS CT-3 Guide: Law Enforcement Reporting Guide.** This guide provides law enforcement agencies with instructions for enhanced reporting of cargo theft incidents through NIBRS and the supplemental BTS data collection. The guide specifies supplemental data elements beyond the standard NIBRS record, including transportation mode, supply chain stage, theft type classification, carrier identifiers, and commodity detail. The estimated burden is 15 minutes per incident report. See `instruments/law_enforcement_reporting_guide.md` for the full instrument.

All instruments are governed by the Paperwork Reduction Act (44 U.S.C. Chapter 35) and require OMB clearance prior to deployment. All respondent data are protected under CIPSEA (44 U.S.C. Section 3572).

### 3.4 The Unified Incident Schema

The program centers on a unified incident schema that standardizes data elements across all sources into a single analytical framework. The schema (`schemas/incident_schema.json`, v1.0, JSON Schema Draft 2020-12) defines the structure, data types, validation rules, and allowed values for every field in the normalized incident record.

Key design principles of the schema include:

- **Source-agnostic structure.** The same schema accommodates records from NIBRS, carrier surveys, insurance claims, voluntary reports, and industry databases.
- **Nullable fields.** Fields not available from a given source are explicitly nullable, preserving data fidelity without requiring imputation of missing values.
- **Enumerated classifications.** Theft types, commodity categories, location types, transportation modes, and supply chain stages use standardized enumerated values that map to each source's native taxonomy through the source crosswalk.
- **Provenance tracking.** Every record carries metadata identifying the originating source, ingestion timestamp, and data quality indicators.

The complete field-by-field documentation is provided in the data dictionary (`schemas/data_dictionary.md`). The mapping from each source's native data elements to the unified schema is documented in the source crosswalk (`schemas/source_crosswalk.md`).

### 3.5 Sampling and Estimation Methodology

The program employs a stratified probability sampling design for the carrier survey (Form BTS CT-1), with strata defined by carrier size (fleet size or revenue), operating authority type, and primary commodity carried. The sampling frame is derived from the FMCSA Motor Carrier Census. Insurance industry data collection (Form BTS CT-2) targets the universe of major cargo and inland marine insurers representing the majority of industry premium volume. Law enforcement reporting through Form BTS CT-3 Guide is incident-based rather than sample-based.

Estimation procedures incorporate design-based weighting, nonresponse adjustment, and model-assisted estimation techniques. The dark figure of unreported cargo theft is estimated using capture-recapture methods applied to the overlap between independently reported sources, supplemented by the direct underreporting assessment from the carrier survey.

The full sampling design, weighting methodology, variance estimation procedures, and dark figure estimation approach are documented in `docs/methodology.md`.

---

## Chapter 4: Preliminary Findings

*Note: All data tables in this chapter are placeholders. Final values will be generated from the analysis pipeline (`analysis/generate_report_tables.py`) upon completion of data collection and processing.*

### 4.1 National Summary Statistics

[DATA TABLE -- to be populated from analysis/generate_report_tables.py]

*Table 4-1. National Cargo Theft Incident Counts and Loss Estimates, by Source*

| Source | Incident Count | Total Losses ($M) | Avg. Loss per Incident | Coverage Notes |
|--------|---------------|--------------------|-----------------------|----------------|
| NIBRS (cargo theft flag) | [VALUE] | [VALUE] | [VALUE] | LE-reported, voluntarily flagged |
| CargoNet | [VALUE] | [VALUE] | [VALUE] | Subscriber-reported |
| Carrier Survey (BTS CT-1) | [VALUE] | [VALUE] | [VALUE] | Weighted population estimate |
| Insurance Claims (BTS CT-2) | [VALUE] | [VALUE] | [VALUE] | Major insurers |
| Voluntary Reports | [VALUE] | [VALUE] | [VALUE] | Direct submissions |
| **Integrated Estimate** | **[VALUE]** | **[VALUE]** | **[VALUE]** | **De-duplicated, weighted** |

### 4.2 Cargo Theft by Type

[DATA TABLE -- to be populated from analysis/generate_report_tables.py]

*Table 4-2. Cargo Theft by Type: Frequency and Mean Loss*

| Theft Type | Estimated Incidents | Percent of Total | Mean Loss per Incident | Total Losses ($M) |
|-----------|--------------------|-----------------|-----------------------|-------------------|
| Straight theft | [VALUE] | [VALUE] | [VALUE] | [VALUE] |
| Hijacking | [VALUE] | [VALUE] | [VALUE] | [VALUE] |
| Pilferage | [VALUE] | [VALUE] | [VALUE] | [VALUE] |
| Fictitious pickup | [VALUE] | [VALUE] | [VALUE] | [VALUE] |
| Strategic theft/fraud | [VALUE] | [VALUE] | [VALUE] | [VALUE] |
| Warehouse/facility theft | [VALUE] | [VALUE] | [VALUE] | [VALUE] |
| Rail theft | [VALUE] | [VALUE] | [VALUE] | [VALUE] |
| Cyber-enabled theft | [VALUE] | [VALUE] | [VALUE] | [VALUE] |
| Other/unknown | [VALUE] | [VALUE] | [VALUE] | [VALUE] |
| **Total** | **[VALUE]** | **100%** | **[VALUE]** | **[VALUE]** |

### 4.3 Cargo Theft by Commodity

[DATA TABLE -- to be populated from analysis/generate_report_tables.py]

*Table 4-3. Cargo Theft by Commodity Category: Frequency and Total Loss*

| Commodity Category | Incidents | Percent of Incidents | Total Losses ($M) | Percent of Losses | Avg. Loss |
|-------------------|----------|---------------------|-------------------|------------------|-----------|
| Food and beverages | [VALUE] | [VALUE] | [VALUE] | [VALUE] | [VALUE] |
| Electronics and appliances | [VALUE] | [VALUE] | [VALUE] | [VALUE] | [VALUE] |
| Metals and building materials | [VALUE] | [VALUE] | [VALUE] | [VALUE] | [VALUE] |
| Pharmaceuticals | [VALUE] | [VALUE] | [VALUE] | [VALUE] | [VALUE] |
| Automotive parts | [VALUE] | [VALUE] | [VALUE] | [VALUE] | [VALUE] |
| Clothing and textiles | [VALUE] | [VALUE] | [VALUE] | [VALUE] | [VALUE] |
| Tobacco and alcohol | [VALUE] | [VALUE] | [VALUE] | [VALUE] | [VALUE] |
| Household goods | [VALUE] | [VALUE] | [VALUE] | [VALUE] | [VALUE] |
| Industrial equipment | [VALUE] | [VALUE] | [VALUE] | [VALUE] | [VALUE] |
| Other/mixed loads | [VALUE] | [VALUE] | [VALUE] | [VALUE] | [VALUE] |
| **Total** | **[VALUE]** | **100%** | **[VALUE]** | **100%** | **[VALUE]** |

### 4.4 Geographic Distribution

[DATA TABLE -- to be populated from analysis/generate_report_tables.py]

*Table 4-4. Cargo Theft by State: Incident Counts and Rates per Million Ton-Miles (Top 15 States)*

| Rank | State | Incidents | Percent of National Total | Total Losses ($M) | Rate per Million Ton-Miles |
|------|-------|----------|--------------------------|-------------------|---------------------------|
| 1 | California | [VALUE] | [VALUE] | [VALUE] | [VALUE] |
| 2 | Texas | [VALUE] | [VALUE] | [VALUE] | [VALUE] |
| 3 | Florida | [VALUE] | [VALUE] | [VALUE] | [VALUE] |
| 4 | Illinois | [VALUE] | [VALUE] | [VALUE] | [VALUE] |
| 5 | Georgia | [VALUE] | [VALUE] | [VALUE] | [VALUE] |
| 6 | [STATE] | [VALUE] | [VALUE] | [VALUE] | [VALUE] |
| 7 | [STATE] | [VALUE] | [VALUE] | [VALUE] | [VALUE] |
| 8 | [STATE] | [VALUE] | [VALUE] | [VALUE] | [VALUE] |
| 9 | [STATE] | [VALUE] | [VALUE] | [VALUE] | [VALUE] |
| 10 | [STATE] | [VALUE] | [VALUE] | [VALUE] | [VALUE] |
| 11 | [STATE] | [VALUE] | [VALUE] | [VALUE] | [VALUE] |
| 12 | [STATE] | [VALUE] | [VALUE] | [VALUE] | [VALUE] |
| 13 | [STATE] | [VALUE] | [VALUE] | [VALUE] | [VALUE] |
| 14 | [STATE] | [VALUE] | [VALUE] | [VALUE] | [VALUE] |
| 15 | [STATE] | [VALUE] | [VALUE] | [VALUE] | [VALUE] |
| -- | All other states | [VALUE] | [VALUE] | [VALUE] | [VALUE] |
| -- | **United States Total** | **[VALUE]** | **100%** | **[VALUE]** | **[VALUE]** |

*Note: Ton-mile denominators derived from BTS Freight Analysis Framework (FAF5). Rates enable comparison across states with different freight volumes.*

### 4.5 The Dark Figure: Estimating Unreported Theft

One of the program's primary contributions is the systematic estimation of unreported cargo theft -- the "dark figure" of cargo crime. Using capture-recapture methods applied to the overlap between independently reported sources, supplemented by direct underreporting assessments from the carrier survey, the program produces the first statistically rigorous estimates of the proportion of cargo theft incidents that go unreported to any existing data system.

[DATA TABLE -- to be populated from analysis/generate_report_tables.py]

*Table 4-5. Dark Figure Estimates by Reporting Source and Industry Segment*

| Segment | Estimated Reporting Rate to LE | Reporting Rate to Insurance | Reporting Rate to Any Source | Implied Dark Figure |
|---------|-------------------------------|---------------------------|-----------------------------|--------------------|
| Large TL carriers (>500 trucks) | [VALUE] | [VALUE] | [VALUE] | [VALUE] |
| Medium TL carriers (50-500) | [VALUE] | [VALUE] | [VALUE] | [VALUE] |
| Small TL carriers (<50) | [VALUE] | [VALUE] | [VALUE] | [VALUE] |
| LTL carriers | [VALUE] | [VALUE] | [VALUE] | [VALUE] |
| Freight brokers/3PLs | [VALUE] | [VALUE] | [VALUE] | [VALUE] |
| Rail carriers | [VALUE] | [VALUE] | [VALUE] | [VALUE] |
| **All segments (weighted)** | **[VALUE]** | **[VALUE]** | **[VALUE]** | **[VALUE]** |

### 4.6 Total Economic Impact

Combining direct loss estimates with indirect cost components, the program produces the most comprehensive estimate to date of the total economic impact of cargo theft on the U.S. transportation system.

[DATA TABLE -- to be populated from analysis/generate_report_tables.py]

*Table 4-6. Total Economic Impact: Direct, Indirect, and Systemic Costs*

| Cost Category | Low Estimate ($M) | Central Estimate ($M) | High Estimate ($M) |
|---------------|-------------------|-----------------------|---------------------|
| Direct cargo losses (reported) | [VALUE] | [VALUE] | [VALUE] |
| Direct cargo losses (dark figure) | [VALUE] | [VALUE] | [VALUE] |
| Insurance premium impact | [VALUE] | [VALUE] | [VALUE] |
| Security and prevention expenditures | [VALUE] | [VALUE] | [VALUE] |
| Operational disruption costs | [VALUE] | [VALUE] | [VALUE] |
| Investigation and prosecution | [VALUE] | [VALUE] | [VALUE] |
| Public health and safety costs | [VALUE] | [VALUE] | [VALUE] |
| **Total Economic Impact** | **[VALUE]** | **[VALUE]** | **[VALUE]** |

---

## Chapter 5: Recommendations

Based on the findings of this report and the experience gained through the design and initial deployment of the National Cargo Theft Data Collection Program, the Bureau of Transportation Statistics makes the following recommendations.

### 5.1 Establish a Permanent National Cargo Theft Statistical Program

**Recommendation:** Congress should authorize and fund a permanent National Cargo Theft Statistical Program within the Bureau of Transportation Statistics, with an initial appropriation of $1.8 million to $2.9 million for the first 18-month data collection cycle and annual recurring funding of $1.2 million to $1.8 million for sustained operations.

**Rationale:** The current reliance on fragmented, voluntary, and proprietary data sources is insufficient for evidence-based policymaking. A permanent federal statistical program would provide the recurring, methodologically consistent, and publicly accountable data series needed to measure cargo theft prevalence, track trends, allocate prevention resources, and evaluate the effectiveness of federal, state, and local countermeasures.

**Implementation:** The program should be authorized under 49 U.S.C. Section 111, with CIPSEA protections extended to all respondent data. The data collection instruments (Forms BTS CT-1, CT-2, and CT-3 Guide), the unified incident schema, and the sampling and estimation methodology developed under this initiative provide the operational foundation for a permanent program.

### 5.2 Enhance NIBRS Cargo Theft Reporting

**Recommendation:** The FBI and BTS should collaborate to (a) expand the cargo-specific data elements available in NIBRS beyond the current binary flag, (b) implement mandatory training for the cargo theft data element as part of NIBRS onboarding for new agencies, (c) publish annual cargo theft participation rates as a separate metric, and (d) develop technical assistance programs for agencies with low cargo theft flagging rates.

**Rationale:** NIBRS is the only federal law enforcement data system that captures cargo theft, but its current design limits analytical utility. Expanding cargo-specific data elements (transportation mode, commodity type, supply chain stage, carrier identifiers) within NIBRS would significantly improve the quality of federal cargo theft data while leveraging existing reporting infrastructure.

### 5.3 Formalize Public-Private Data Partnerships

**Recommendation:** DOT should establish formal data-sharing agreements with Verisk CargoNet, the National Insurance Crime Bureau, and other qualified industry intelligence providers under a governed framework that preserves proprietary protections while enabling comprehensive national analysis.

**Rationale:** Private-sector cargo theft databases contain the most operationally detailed data available. A formal partnership framework would enable BTS to integrate private data into the national estimation process, validate findings across independent sources, and produce richer analysis than any single source could support.

**Implementation:** Agreements should be structured under CIPSEA to protect proprietary data, with aggregated statistical outputs approved for public release. The source crosswalk (`schemas/source_crosswalk.md`) developed under this program provides the technical foundation for data integration.

### 5.4 Build the Unified National Cargo Theft Database

**Recommendation:** BTS should develop and maintain a persistent Unified National Cargo Theft Database that integrates federal, carrier, insurance, and industry data through the standardized incident schema.

**Rationale:** The unified incident schema (`schemas/incident_schema.json`) and data dictionary (`schemas/data_dictionary.md`) provide the technical infrastructure for integrating disparate data sources into a single analytical repository. A persistent database would enable longitudinal analysis, support recurring reporting, and serve as the authoritative national reference for cargo theft statistics.

### 5.5 Support International Data Harmonization

**Recommendation:** BTS should engage with international counterparts, including the European Union Transport Security Observatory and the Transported Asset Protection Association (TAPA), to develop harmonized cargo theft definitions, data elements, and reporting protocols.

**Rationale:** Cargo theft is a global problem that crosses national boundaries. International data harmonization would enable comparative analysis, support bilateral and multilateral enforcement cooperation, and improve the U.S. understanding of emerging threat patterns originating abroad. The unified incident schema was designed with international compatibility as a design principle.

### 5.6 Authorize Mandatory Cargo Theft Reporting

**Recommendation:** Congress should enact legislation requiring motor carriers, property brokers, and freight forwarders holding FMCSA operating authority to report cargo theft incidents exceeding a de minimis dollar threshold (e.g., $5,000) to DOT within 30 calendar days of discovery.

**Rationale:** Voluntary reporting produces an unknown and likely substantial undercount of cargo theft incidents. Mandatory reporting, modeled on analogous requirements in other regulated industries (e.g., hazardous materials incident reporting under 49 CFR 171.16), would dramatically improve the completeness and reliability of national cargo theft data.

**Implementation considerations:** A mandatory reporting requirement should include CIPSEA protections to ensure that reported data cannot be used for enforcement or regulatory action against the reporting carrier. Reporting should be structured to minimize burden, using standardized electronic forms aligned with the unified incident schema. A phase-in period and small carrier exemptions may be appropriate.

### 5.7 Fund State and Local Cargo Theft Task Forces

**Recommendation:** The Department of Justice and DOT should jointly fund and support state and local cargo theft task forces, with a data-sharing requirement tied to the national statistical program.

**Rationale:** Effective cargo theft enforcement requires local presence and intelligence. State and local task forces operating in major freight corridors provide the investigative capacity needed to address cargo theft at the operational level. Linking task force funding to participation in the national data program would simultaneously strengthen enforcement and improve data coverage.

---

## Appendix A: Methodology Technical Notes

This appendix provides supplemental technical detail on the statistical methods used in this report. The full methodology is documented in the companion document, "Data Collection Methodology for Measuring Cargo Theft Prevalence and Total Value of Losses" (`docs/methodology.md`).

### A.1 Sampling Design

The carrier survey (Form BTS CT-1) employs a stratified simple random sample drawn from the FMCSA Motor Carrier Census. Strata are defined by:
- Carrier size (number of power units): 1-9, 10-49, 50-249, 250-999, 1000+
- Operating authority type: for-hire (TL, LTL), private, broker/3PL
- Primary commodity carried: general freight, household goods, hazardous materials, refrigerated, other specialized

Larger carriers are oversampled to ensure adequate representation of the subset most likely to experience and report cargo theft. See `docs/methodology.md`, Section III for complete sampling specifications.

### A.2 Estimation and Weighting

Population estimates are produced using Horvitz-Thompson estimators with design weights adjusted for nonresponse. Nonresponse adjustments employ response propensity models estimated using carrier characteristics available from the FMCSA census. Variance estimates use balanced repeated replication (BRR) or jackknife replication methods. See `docs/methodology.md`, Section VI for detailed estimation procedures.

### A.3 Dark Figure Estimation

The dark figure (unreported theft) is estimated using two independent approaches:
1. **Capture-recapture analysis** applied to the overlap between NIBRS, CargoNet, carrier survey, and insurance data
2. **Direct survey estimation** from the carrier survey's underreporting assessment module

Point estimates and confidence intervals are produced for the reporting rate (proportion of incidents captured by each source) and the dark figure (proportion not captured by any source). See `docs/methodology.md`, Section VII.

### A.4 Total Economic Impact Estimation

Total economic impact estimates combine direct loss valuations with modeled indirect costs. Direct losses are valued at the commodity-specific wholesale price level. Indirect costs are estimated using industry survey data (security expenditures, operational disruption) and published government data (law enforcement budgets, insurance loss ratios). See `docs/methodology.md`, Section VIII.

---

## Appendix B: Data Collection Instruments

The following data collection instruments were developed for the National Cargo Theft Data Collection Program. Complete instruments are maintained in the `instruments/` directory of the program repository.

### B.1 Form BTS CT-1: Motor Carrier and Logistics Provider Survey

- **Target population:** Motor carriers, freight brokers, 3PLs, and freight forwarders with FMCSA operating authority
- **Respondent burden:** Estimated 45 minutes per response
- **Reference period:** 12 months
- **OMB control number:** XXXX-XXXX (pending clearance)
- **Full instrument:** `instruments/carrier_survey.md`

### B.2 Form BTS CT-2: Insurance Industry Questionnaire

- **Target population:** Insurance companies writing cargo and inland marine policies
- **Respondent burden:** Estimated 60 minutes per response
- **Reference period:** 12 months
- **OMB control number:** XXXX-XXXX (pending clearance)
- **Full instrument:** `instruments/insurer_questionnaire.md`

### B.3 Form BTS CT-3 Guide: Law Enforcement Reporting Guide

- **Target population:** State, local, and federal law enforcement agencies
- **Respondent burden:** Estimated 15 minutes per incident report
- **Reference period:** Incident-based (ongoing)
- **OMB control number:** XXXX-XXXX (pending clearance)
- **Full instrument:** `instruments/law_enforcement_reporting_guide.md`

---

## Appendix C: Data Schema and Dictionary

The unified incident schema and data dictionary standardize cargo theft data elements across all program sources. Complete technical documentation is maintained in the `schemas/` directory.

- **Incident Schema:** `schemas/incident_schema.json` (JSON Schema Draft 2020-12, v1.0)
- **Data Dictionary:** `schemas/data_dictionary.md` (v1.0)
- **Source Crosswalk:** `schemas/source_crosswalk.md` (v1.0)

The schema defines 17 top-level required fields and over 120 total data elements covering incident identification, source provenance, temporal and geographic information, theft classification, cargo details, victim and offender information, law enforcement response, recovery outcomes, financial impact, and data quality metadata.

---

## Appendix D: Glossary

| Term | Definition |
|------|-----------|
| **BTS** | Bureau of Transportation Statistics, U.S. Department of Transportation |
| **Capture-recapture** | Statistical method for estimating population size from overlapping samples, used here to estimate total cargo theft from multiple independent reporting sources |
| **Cargo theft** | The criminal taking of any cargo that constitutes a commercial shipment of freight moving in commerce (FBI UCR definition; see Section 1.1) |
| **CargoNet** | Verisk CargoNet, a private-sector cargo theft intelligence and prevention service |
| **CIPSEA** | Confidential Information Protection and Statistical Efficiency Act of 2018, 44 U.S.C. Section 3572 |
| **Dark figure** | The proportion of cargo theft incidents not reported to any data collection system |
| **Data Element 2A** | The NIBRS field that flags an incident as involving cargo theft |
| **FAF** | Freight Analysis Framework, a BTS product providing comprehensive freight flow data |
| **FMCSA** | Federal Motor Carrier Safety Administration |
| **Fictitious pickup** | A theft method using falsified documents or stolen carrier identities to fraudulently take possession of cargo |
| **Hijacking** | Theft involving force, threat of force, or intimidation directed at the driver or personnel |
| **NIBRS** | National Incident-Based Reporting System, operated by the FBI CJIS Division |
| **NICB** | National Insurance Crime Bureau |
| **Pilferage** | Theft of a portion of a shipment (partial load) |
| **Straight theft** | Theft of an unattended vehicle, trailer, or container |
| **Strategic theft** | Deceptive methods involving identity fraud, document forgery, or logistics system manipulation |
| **TAPA** | Transported Asset Protection Association |
| **UCR** | Uniform Crime Reporting, the FBI's national crime statistics program |

---

## Appendix E: References

1. Bureau of Transportation Statistics. *Transportation Statistics Annual Report*. U.S. Department of Transportation, Washington, DC.

2. Bureau of Transportation Statistics. *Freight Analysis Framework, Version 5 (FAF5)*. U.S. Department of Transportation, Washington, DC.

3. Federal Bureau of Investigation. *National Incident-Based Reporting System (NIBRS) User Manual*. Criminal Justice Information Services Division, Clarksburg, WV.

4. Federal Bureau of Investigation. *NIBRS Addendum for Submitting Cargo Theft Data*. Criminal Justice Information Services Division, January 2010.

5. National Insurance Crime Bureau. *Cargo Theft Annual Report, 2024*. Des Plaines, IL.

6. U.S. Congress. *USA Patriot Improvement and Reauthorization Act of 2005* (H.R. 3199), Section 7201.

7. U.S. Department of Transportation. "Protecting America's Supply Chain from Cargo Theft." *Request for Information*, Docket DOT-OST-2025-1326. Federal Register, September 2025.

8. U.S. Government Accountability Office. *Supply Chain Security: Actions Needed to Address Gaps and Redundancies in the Assessment of Cargo Vulnerabilities*. GAO Report.

9. Verisk CargoNet. *Annual Cargo Theft Intelligence Report, 2025*. Jersey City, NJ.

10. American Transportation Research Institute. *The Costs of Cargo Theft*. Arlington, VA, October 2025.

11. BSI and TT Club. *Annual Cargo Theft Report: Global Supply Chain Intelligence*. London, UK.

12. Federal Maritime Commission. Commissioner Carl W. Bentzel. *Evaluation of Cargo Theft and Supply Chain Security*. December 2024.

13. Overhaul. *U.S. Cargo Theft Quarterly Report*. Austin, TX.

14. Confidential Information Protection and Statistical Efficiency Act of 2018. 44 U.S.C. Section 3572.

15. 49 U.S.C. Section 111 -- Bureau of Transportation Statistics.

---

*This report was prepared by the Bureau of Transportation Statistics, U.S. Department of Transportation. For questions regarding this report, contact BTS at (202) XXX-XXXX or cargotheft@dot.gov.*

*BTS-[YY]-[NNN]*
