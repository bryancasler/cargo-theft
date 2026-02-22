# Review of Existing Data Sources on Cargo Theft in the United States

**U.S. Department of Transportation**
**Bureau of Transportation Statistics**

*Prepared in support of the National Cargo Theft Data Collection Program*

**Date:** February 2026
**Document Status:** Working Draft

---

## Executive Summary

Cargo theft imposes significant and growing costs on the U.S. freight transportation system. Industry estimates suggest that reported cargo theft losses exceeded $725 million in 2025, with average per-incident losses reaching nearly $274,000—a 36 percent increase over the prior year. Yet the true scope of the problem remains unknown. No single, authoritative, and comprehensive data source exists for measuring the prevalence, distribution, or total economic impact of cargo theft in the United States.

The current data landscape is fragmented across federal law enforcement systems, private-sector intelligence databases, insurance industry records, and academic research. Each source captures a different slice of the problem, uses different definitions and methodologies, and covers different populations. Federal data through the FBI's National Incident-Based Reporting System (NIBRS) suffer from voluntary participation and the absence of cargo-specific detail elements. Private-sector databases such as Verisk CargoNet and the National Insurance Crime Bureau (NICB) provide richer operational detail but are subscription-based, not publicly auditable, and limited to incidents reported by their members. Insurance data capture financial losses but lack operational context. The result is a data ecosystem that systematically undercounts cargo theft incidents, produces incomparable estimates across sources, and leaves policymakers without the evidence base needed to allocate resources effectively. This review examines each major data source, assesses its strengths and limitations, identifies critical gaps, and recommends a path toward a unified national cargo theft statistical program.

---

## 1. Federal Government Sources

### 1.1 FBI National Incident-Based Reporting System (NIBRS)

#### Overview

The FBI's National Incident-Based Reporting System is the primary federal mechanism for collecting law enforcement data on cargo theft. Pursuant to the USA Patriot Improvement and Reauthorization Act of 2005 (H.R. 3199), Congress directed the Attorney General to ensure that cargo theft is reflected as a separate reporting category within the Uniform Crime Reporting (UCR) system. In response, the FBI Criminal Justice Information Services (CJIS) Division established Data Element 2A (Cargo Theft) within NIBRS, effective with the January 2010 addendum.

#### Structure and Data Elements

Data Element 2A is a binary flag (Y/N) in the Administrative Segment of the NIBRS incident report. It must be completed whenever an incident involves any of thirteen qualifying UCR offense codes:

| UCR Code | Offense Description |
|----------|---------------------|
| 120 | Robbery |
| 210 | Extortion/Blackmail |
| 220 | Burglary/Breaking and Entering |
| 240 | Motor Vehicle Theft |
| 270 | Embezzlement |
| 23D | Theft From Building |
| 23F | Theft From Motor Vehicle |
| 23H | All Other Larceny |
| 26A | False Pretenses/Swindle/Confidence Game |
| 26B | Credit Card/Automatic Teller Machine Fraud |
| 26C | Impersonation |
| 26E | Wire Fraud |
| 510 | Bribery |

When an incident involving one of these offenses meets the UCR cargo theft definition—the criminal taking of commercial freight moving in commerce—the reporting agency sets Data Element 2A to "Y." The standard NIBRS record then captures associated data elements including incident date and time (DE 3), location type (DE 9), offense attempted/completed (DE 7), property description and value (DE 15, DE 16), victim type (DE 25), and weapon/force involved (DE 13) for applicable offenses such as robbery (see Form BTS CT-3 Guide, Sections 3–4).

#### Participation and Coverage

NIBRS participation is voluntary. While the FBI completed its transition from the legacy Summary Reporting System (SRS) to NIBRS in January 2021, not all law enforcement agencies participate at the same level of completeness. As of 2025, the FBI reports that over 16,000 agencies submit NIBRS data; however, the degree to which these agencies consistently flag cargo theft incidents using Data Element 2A varies considerably. Many agencies—particularly smaller municipal and county departments—may not have training or awareness regarding the cargo theft addendum. The result is systematic undercounting: only incidents reported to law enforcement *and* correctly flagged as cargo theft in NIBRS appear in the federal data.

#### Limitations

1. **Voluntary reporting.** No federal mandate compels law enforcement agencies to report cargo theft or to participate in NIBRS at all. Participation rates for the cargo theft addendum are not separately published.

2. **Limited cargo-specific detail.** NIBRS was not designed for freight transportation analysis. Property description codes (DE 15) are general-purpose and do not map cleanly to transportation commodity categories. Location type codes (DE 9) do not distinguish between truck stops, distribution centers, rail yards, or intermodal terminals—distinctions that are analytically critical for cargo theft (see Source Crosswalk, Section 2, NIBRS Location Code mapping). The mode of transportation, supply chain stage, vehicle/equipment type, and carrier identity are not captured.

3. **Offense-based classification.** NIBRS categorizes incidents by legal offense (robbery, burglary, larceny, fraud) rather than by operational theft type (straight theft, hijacking, pilferage, fictitious pickup). The mapping between these taxonomies is many-to-many and context-dependent (see Source Crosswalk, Section 3, NIBRS Offense Code mapping). A "23H – All Other Larceny" record could represent a straight theft, pilferage, or rail theft depending on circumstances that are often not captured in the structured data fields.

4. **Valuation inconsistency.** NIBRS property values (DE 16) are law enforcement estimates, which tend to be conservative and may not reflect wholesale, retail, or replacement cost valuations used by the private sector and insurance industry (see Data Dictionary, Section 4, `cargo_items[].valuation_method`).

5. **Temporal precision.** NIBRS captures only the hour of the incident (DE 3), not the minute. Many cargo thefts are discovered after the fact, and the time recorded may reflect discovery rather than occurrence.

6. **No carrier or shipper identification.** NIBRS does not capture the USDOT number, MC number, or any carrier/shipper identifier, precluding linkage to FMCSA registration data for analysis by carrier size, safety rating, or operating authority.

### 1.2 Bureau of Transportation Statistics (BTS)

#### Overview

The Bureau of Transportation Statistics, operating under the authority of 49 U.S.C. § 111, is the principal federal statistical agency for transportation. BTS publishes the annual *Transportation Statistics Annual Report*, the *Freight Analysis Framework* (FAF), and other national datasets. However, BTS does not currently operate a dedicated cargo theft data collection program.

#### Relevant BTS Products

- **Freight Analysis Framework (FAF):** FAF provides comprehensive data on freight movements by mode, commodity, origin, and destination across the United States. FAF data are essential for establishing the denominator in cargo theft rate calculations—i.e., the total value and volume of freight moving through specific corridors, modes, and commodity categories against which theft losses can be measured. FAF Version 5 (FAF5) provides freight flow estimates for 2017 and forecasts through 2050. The upcoming FAF6 cycle is expected to update base-year estimates. FAF commodity flows are classified using the Standard Classification of Transported Goods (SCTG), which differs from both the STCC codes used in the carrier survey (Form BTS CT-1, Section B) and the NIBRS property description codes, requiring crosswalk tables for analytical integration.

- **Transportation Statistics Annual Report (TSAR):** The TSAR provides a comprehensive overview of the condition and performance of the U.S. transportation system but does not currently include a dedicated section on cargo theft or supply chain security metrics.

#### Limitations

BTS does not independently collect cargo theft data. Its value lies in providing the contextual freight flow data needed to calculate theft rates and assess the relative risk across modes, commodities, and corridors.

### 1.3 U.S. DOT Office of the Secretary — Freight Office

#### Overview

The DOT Freight Office has assumed an increasingly active role in cargo theft data policy. In September 2025, DOT issued a Request for Information (RFI) titled "Protecting America's Supply Chain from Cargo Theft" under Docket DOT-OST-2025-1326. The RFI solicited public input on the scope of the cargo theft problem, existing data gaps, the feasibility of new federal data collection, and stakeholder willingness to participate in a national reporting program.

#### Significance

The September 2025 RFI represents the most significant federal action on cargo theft data in over a decade. It signals DOT's intent to move beyond reliance on NIBRS and establish a DOT-led statistical program—precisely the initiative supported by the instruments and schemas developed under this program (Forms BTS CT-1, CT-2, CT-3; unified incident schema; data dictionary; and source crosswalk).

The RFI specifically requested information on:
- The extent and economic impact of cargo theft affecting the U.S. supply chain
- The adequacy of existing data sources, including NIBRS
- The feasibility of a mandatory or voluntary federal reporting program
- The role of private-sector data (CargoNet, NICB, insurance)
- Recommendations for standard definitions, data elements, and reporting protocols

### 1.4 Federal Maritime Commission (FMC)

#### Overview

In December 2024, FMC Commissioner Daniel B. Bentzel released an evaluation report on cargo theft as it affects the maritime supply chain. The report examines theft trends at ports and intermodal terminals, assesses the impact on ocean carriers, marine terminal operators, and beneficial cargo owners, and recommends enhanced data-sharing between federal agencies and the private sector.

#### Key Findings

Commissioner Bentzel's report highlights the growing interconnection between port security and inland cargo theft, noting that the sophistication of theft operations has increased substantially. The report identifies organized criminal networks that target containerized cargo at marine terminals and intermodal facilities, and calls for improved coordination between FMC, CBP, and DOT in monitoring and responding to cargo theft affecting international supply chains.

#### Limitations

The FMC report is a policy evaluation, not a statistical data source. It does not provide a methodology for systematic data collection and does not cover the domestic trucking modes that account for the majority of cargo theft incidents nationally.

---

## 2. Private-Sector and Industry Sources

### 2.1 Verisk CargoNet

#### Overview

CargoNet, operated by Verisk Analytics, is the most widely cited private-sector data source on cargo theft in the United States. CargoNet operates a real-time intelligence network through which participating carriers, law enforcement agencies, and logistics companies report cargo theft and fraud incidents. CargoNet provides alert services, investigative support, and annual statistical summaries.

#### 2025 Data

CargoNet's 2025 annual report documents:
- **3,594 cargo theft events** recorded nationally
- **Approximately $725 million in total estimated losses**
- **$273,990 average value per incident**, up 36 percent from $202,364 in 2024
- **60 percent year-over-year increase in total dollar losses**
- Continued growth in strategic theft and fictitious pickup schemes, which now account for a substantial and growing share of total losses

#### Strengths

1. **Operational detail.** CargoNet captures theft type classification (straight theft, hijacking, pilferage, fictitious pickup, strategic fraud), transportation mode, commodity category, vehicle/equipment information, GPS coordinates, and recovery outcomes—data elements not available from NIBRS. The CargoNet field mapping aligns closely with the unified incident schema (see Source Crosswalk, Sections 1–8).

2. **Timeliness.** CargoNet provides near-real-time alerts and publishes quarterly and annual intelligence reports.

3. **Geographic precision.** CargoNet records often include GPS coordinates from tracking devices, enabling precise spatial analysis of theft hotspots (see Data Dictionary, `location.latitude` and `location.longitude`).

4. **Industry adoption.** CargoNet is used by major carriers, shippers, and law enforcement agencies, providing a meaningful baseline for trend analysis.

#### Limitations

1. **Membership bias.** CargoNet data are limited to incidents reported by its subscribers. Carriers, shippers, and logistics companies that do not subscribe to CargoNet—disproportionately smaller operators—are not represented. This creates systematic selection bias.

2. **Not publicly auditable.** CargoNet data and methodology are proprietary. Independent verification of aggregate statistics is not possible.

3. **Self-reported.** Like all voluntary databases, CargoNet data are subject to the reporting incentives and practices of its members. There is no external validation of incident details or dollar values reported.

4. **Limited insurance perspective.** CargoNet captures carrier- and shipper-reported losses but may not fully reflect insurance-adjudicated values, which can differ substantially.

### 2.2 National Insurance Crime Bureau (NICB)

#### Overview

The National Insurance Crime Bureau is a not-for-profit organization supported by the insurance industry that focuses on combating insurance fraud and vehicle-related crimes, including cargo theft. NICB maintains a national database of insurance claims linked to cargo theft and works with law enforcement agencies on investigation and prosecution.

#### Key Statistics

NICB reported that cargo theft increased 27 percent in 2024 compared to the prior year, with a further increase of approximately 22 percent projected for 2025. NICB's data are drawn from insurance claims filings submitted by member companies, providing a financial perspective on cargo crime losses.

#### Strengths

1. **Insurance industry integration.** NICB data reflect actual insurance claims, providing a measure of losses that have been formally filed and, in many cases, adjudicated.

2. **Fraud detection.** NICB's investigative capabilities enable identification of fraudulent claims and organized cargo theft rings, adding an intelligence dimension absent from purely statistical sources.

3. **Law enforcement collaboration.** NICB works directly with law enforcement task forces, enhancing the operational utility of its data.

#### Limitations

1. **Insurance-reported only.** NICB data are limited to incidents for which insurance claims were filed. Cargo thefts that go unreported, are below the deductible, or involve uninsured carriers are not captured.

2. **Aggregated reporting.** NICB publishes summary statistics rather than incident-level data, limiting the analytical depth available to external researchers.

3. **Delayed data.** Insurance claims take time to file and adjudicate; NICB data may lag the actual occurrence of theft by weeks or months.

### 2.3 BSI and TT Club — Supply Chain Risk Intelligence

#### Overview

BSI (British Standards Institution) in partnership with the TT Club (the international transport and logistics industry mutual insurer) publishes an annual *Global Cargo Theft Intelligence Report*. The most recent edition (April 2025) covers global cargo theft trends with regional breakdowns including North America.

#### Strengths

1. **International context.** The BSI/TT Club report provides comparative data across regions, enabling assessment of U.S. cargo theft in a global context.

2. **Modus operandi analysis.** The report includes detailed analysis of theft methods, organized crime trends, and emerging threats.

3. **Multi-modal coverage.** Unlike some domestic sources that focus primarily on trucking, the BSI/TT Club report covers maritime, air, and intermodal cargo theft.

#### Limitations

1. **Global focus.** U.S.-specific data are a subset of the report, and the level of domestic geographic detail is limited.

2. **Proprietary methodology.** Data collection methods and source populations are not fully transparent.

3. **Annual cadence.** Data are published annually, limiting utility for monitoring intra-year trends.

### 2.4 Overhaul

#### Overview

Overhaul is a supply chain risk management and visibility company that publishes quarterly *U.S. Cargo Theft Reports*. These reports analyze theft trends by geography, theft type, commodity, day of week, and time of day.

#### Strengths

1. **Quarterly frequency.** More timely than annual publications, enabling identification of seasonal patterns and emerging trends.

2. **Spatial and temporal analysis.** Overhaul reports include heat maps, day-of-week distributions, and time-of-day analysis that support operational security planning.

3. **Theft type granularity.** Reports distinguish between straight theft, pilferage, fictitious pickup, and strategic theft methods.

#### Limitations

1. **Subscriber-sourced data.** Like CargoNet, Overhaul data reflect incidents reported by its client base, introducing potential selection bias.

2. **Limited methodological transparency.** Aggregate statistics are published, but the underlying data collection methodology and population are not fully described.

### 2.5 American Transportation Research Institute (ATRI)

#### Overview

The American Transportation Research Institute, the research arm of the American Trucking Associations, published research in October 2025 examining the costs and impacts of cargo theft on the motor carrier industry.

#### Strengths

1. **Industry perspective.** ATRI research captures the carrier's view of cargo theft costs, including direct losses, security expenditures, insurance cost impacts, and operational disruptions.

2. **Policy relevance.** ATRI findings are frequently cited in federal policy discussions and Congressional testimony.

3. **Methodological rigor.** ATRI research typically employs survey-based methods with documented sampling frames and response rates.

#### Limitations

1. **Motor carrier focus.** ATRI's mandate centers on trucking; rail, maritime, and air cargo theft are generally outside its scope.

2. **Periodic rather than continuous.** ATRI cargo theft research is published periodically rather than as a recurring statistical series.

### 2.6 FreightWatch International / Sensitech (Historical)

#### Overview

FreightWatch International (now part of Sensitech, a Carrier Global company) historically published annual and quarterly cargo theft reports with detailed U.S. and global data. FreightWatch was among the first organizations to provide systematic cargo theft intelligence with commodity-specific breakdowns and geographic analysis.

#### Current Status

Following its acquisition and integration into Sensitech's supply chain visibility platform, FreightWatch's public reporting has been significantly curtailed. Historical FreightWatch data from approximately 2010–2018 remain valuable as a baseline for trend analysis, but the series lacks continuity with current data products.

---

## 3. Insurance Industry Data

### 3.1 Inland Marine and Cargo Insurance Claims

#### Overview

The insurance industry generates substantial data on cargo theft through claims filings under inland marine, motor truck cargo liability, and shipper's interest/cargo owner's policies. These data capture the financial dimension of cargo theft—claim frequency, severity, value distributions, and loss ratios—that complement the operational detail available from law enforcement and industry databases.

#### Data Elements

Insurance claims typically include:
- Date and location of loss
- Policyholder information (carrier, shipper, warehouse operator)
- Commodity type and value
- Claim amount and disposition (paid, denied, pending)
- Theft type (to the extent required by the claim form)
- Recovery information

The Insurance Industry Questionnaire (Form BTS CT-2) is specifically designed to collect aggregate claims data from insurers participating in the National Cargo Theft Data Collection Program. CT-2 captures five-year trend data on written premiums, earned premiums, incurred losses, loss ratios, and claims frequency (CT-2, Section C), as well as claims distribution by commodity type, geographic region, and theft type (CT-2, Section B, Questions B7–B9).

#### Strengths

1. **Financial accuracy.** Insurance claims data reflect adjudicated financial losses, providing a measure of economic impact that is more rigorous than self-reported estimates.

2. **Multi-year trends.** Insurers maintain historical claims data enabling longitudinal analysis of loss frequency, severity, and loss ratio trends (CT-2, Section C requests five years of data).

3. **Broad population.** Major cargo insurers collectively cover a substantial share of the for-hire motor carrier market, offering broad population coverage.

4. **Underwriting intelligence.** Insurer risk assessments identify the commodities, geographies, and carrier profiles associated with the highest theft risk (CT-2, Section D).

#### Limitations

1. **Claims-based only.** Only thefts for which claims are filed are captured. Incidents below the deductible, involving uninsured shipments, or where the carrier absorbs the loss without filing are excluded.

2. **Aggregate format.** Insurers typically cannot or will not provide incident-level data due to policyholder confidentiality. Aggregate data (total claims count, total paid amounts by category) are the norm—hence the design of CT-2 as an aggregate questionnaire rather than an incident-level report.

3. **Variable classification.** Insurers classify theft incidents according to policy terms and coverage categories, which do not align precisely with the UCR cargo theft definition or the operational theft type taxonomy used by CargoNet and the unified schema (see Source Crosswalk, Section 3).

4. **Lag.** Claims data are inherently lagged. The period between incident, claim filing, investigation, and final adjudication may span months, and claim status may change over time (see Data Dictionary, `reporting.insurance_claim_status`).

### 3.2 National Association of Insurance Commissioners (NAIC) Data

The NAIC collects statutory financial data from insurers, including inland marine premium and loss data. While these data provide a macro-level view of the inland marine market, they do not isolate cargo theft from other inland marine loss categories (equipment breakdown, transit damage, etc.) and are therefore of limited direct utility for cargo theft analysis.

---

## 4. International Sources

### 4.1 Transported Asset Protection Association (TAPA)

#### Overview

The Transported Asset Protection Association is a global industry organization dedicated to supply chain security. TAPA operates regional chapters (TAPA Americas, TAPA EMEA, TAPA APAC) and publishes the *TAPA Intelligence System (TIS)* reports, which compile cargo theft incident data from member companies worldwide.

#### Strengths

1. **Global coverage.** TAPA data enable cross-national comparison of cargo theft trends, methods, and commodity targeting.

2. **Security standards.** TAPA's Facility Security Requirements (FSR) and Trucking Security Requirements (TSR) standards provide benchmarks against which theft prevention measures can be evaluated.

3. **Incident-level reporting.** TAPA's Intelligence System captures individual incidents with theft type, commodity, value, and location data.

#### Limitations

1. **Membership-dependent.** TAPA data reflect incidents reported by member companies, primarily large multinational manufacturers and logistics providers. Small and medium-sized domestic carriers are underrepresented.

2. **European emphasis.** TAPA's most robust data collection operates in the EMEA region. North American data, while growing, are less comprehensive.

### 4.2 Europol

#### Overview

Europol, the European Union's law enforcement cooperation agency, monitors cargo theft as part of its organized crime threat assessments. Europol reports on cross-border cargo theft networks operating in Europe, some of which have connections to theft operations targeting U.S.-bound or U.S.-origin shipments.

#### Relevance to U.S. Program

Europol data are primarily relevant for understanding the international dimension of organized cargo theft and for identifying cross-border criminal networks. Direct applicability to domestic U.S. cargo theft measurement is limited, but Europol's methodological approach to tracking organized supply chain crime offers instructive parallels for a U.S. program.

---

## 5. Gap Analysis

The review of existing data sources reveals five critical gaps that collectively prevent the development of reliable national cargo theft statistics.

### 5.1 No Mandatory Federal Reporting Requirement

Unlike motor vehicle crashes (which must be reported to NHTSA via the Fatality Analysis Reporting System and state crash databases) or pipeline incidents (which must be reported to PHMSA), cargo theft has no mandatory federal reporting requirement. NIBRS participation is voluntary, the cargo theft addendum is inconsistently applied, and no federal agency operates a dedicated cargo theft database. The absence of a mandate means that reporting depends entirely on the voluntary behavior of law enforcement agencies, carriers, and insurers—each of which has different incentives and capacities for reporting.

### 5.2 Definitional Inconsistency

The FBI UCR definition of cargo theft (used in NIBRS and adopted in this program's instruments) is broad and inclusive, covering the criminal taking of commercial freight at any point between origin and destination. However, private-sector databases, insurance policies, and state statutes may use narrower or different definitions. Some insurers exclude "mysterious disappearance" from cargo theft coverage; some carriers internally classify pilferage differently from full-load theft; and the legal elements required for prosecution vary by jurisdiction. These definitional inconsistencies make cross-source comparisons unreliable (see Source Crosswalk, Section 11, Challenge 1).

### 5.3 Systematic Underreporting

Multiple barriers suppress reporting of cargo theft incidents:

- **Low-value thresholds.** Many carriers do not report thefts below a certain dollar value, either to law enforcement or to internal systems. The carrier survey (Form BTS CT-1, Section C, Question C5) specifically asks about minimum recording thresholds to quantify this effect.

- **Insurance concerns.** Carriers fear that reporting thefts will lead to increased premiums, coverage restrictions, or policy non-renewal. The carrier survey (CT-1, Questions C1–C2) captures reporting rates and the specific reasons for non-reporting.

- **Perceived futility.** Many carriers believe law enforcement will not investigate cargo theft, particularly for lower-value incidents or in jurisdictions without dedicated cargo theft task forces.

- **Reputational risk.** Carriers and shippers may avoid reporting to protect their reputation with customers and business partners.

- **Complexity.** Filing a police report, completing insurance claim forms, and reporting to industry databases imposes administrative burden, particularly on smaller carriers.

The "dark figure" of cargo crime—the gap between actual and reported theft—is widely believed to be substantial, but its magnitude is unknown. The carrier survey directly addresses this by asking what percentage of incidents are reported to law enforcement and what percentage go to private databases (CT-1, Questions C1, C3).

### 5.4 No Unified National Database

No single database integrates data from all available sources. NIBRS, CargoNet, NICB, insurance claims, and carrier self-reports exist as separate, disconnected data silos. Incidents reported to multiple sources cannot be systematically deduplicated or cross-validated. The unified incident schema (`incident_schema.json`) and source crosswalk (`source_crosswalk.md`) developed under this program are designed to address this gap by providing a common data model that can accommodate records from all five source types (see Data Dictionary, Source Mapping columns).

### 5.5 Valuation Inconsistencies

Each data source values stolen cargo differently:

- **NIBRS** uses law enforcement estimates, which are typically conservative and may not reflect market value.
- **CargoNet** uses industry-reported values, which may reflect wholesale, retail, or declared shipment values depending on the reporter.
- **Insurance claims** use adjudicated values based on policy terms, which may be capped by coverage limits, reduced by deductibles, or adjusted by insurer assessment.
- **Carrier surveys** use self-reported estimates, the basis for which varies by respondent.

These differences mean that the "same" incident can appear with materially different loss values across sources. The unified schema addresses this by requiring a `valuation_method` field for each cargo item (see Data Dictionary, Section 4), and the estimation methodology must apply source-specific adjustment factors to produce comparable aggregate estimates.

---

## 6. Recommendations for Filling Data Gaps

Based on this review, the following recommendations are offered to support the development of a comprehensive national cargo theft data program.

### 6.1 Establish a DOT-Led Multi-Source Data Collection

No single source can provide a complete picture. A multi-source design that integrates enhanced NIBRS data, primary carrier surveys (Form BTS CT-1), insurance industry data (Form BTS CT-2), and voluntary industry reporting is essential. The instruments, schema, and crosswalk developed under this program provide the technical foundation for such a collection.

### 6.2 Enhance NIBRS Cargo Theft Reporting

Work with the FBI CJIS Division to:
- Increase awareness and training on Data Element 2A among local and state law enforcement agencies
- Develop supplemental cargo-specific data elements beyond the current NIBRS fields (as specified in the BTS CT-3 Guide, Section 6)
- Publish annual NIBRS cargo theft statistics as a distinct reporting category
- Monitor and report agency-level participation rates for the cargo theft addendum

### 6.3 Formalize Insurance Industry Data Partnerships

The insurance industry holds critical financial data on cargo theft losses. Formalize data-sharing agreements with major cargo insurers, using the Insurance Industry Questionnaire (Form BTS CT-2) as the instrument, with CIPSEA confidentiality protections (44 U.S.C. § 3572) to assure participants that data will be used for statistical purposes only.

### 6.4 Leverage Private-Sector Databases Through Structured Agreements

Negotiate data-sharing or data-purchase agreements with CargoNet, NICB, and Overhaul to incorporate their incident-level or aggregate data into the national statistical picture. Ensure that any data obtained are subject to clear terms of use, methodological documentation, and regular quality assessment.

### 6.5 Build the Unified Database

Implement the unified incident schema (`incident_schema.json`) as the target data model for a national cargo theft database. Use the source crosswalk (`source_crosswalk.md`) to map incoming data from each source to the standardized schema. Implement the deduplication strategy described in the Data Dictionary (Appendix A) to identify and link records describing the same incident across sources.

### 6.6 Develop a Capture-Recapture Estimation Framework

Use the overlap between independent data sources (NIBRS, carrier survey, insurance claims, industry databases) to estimate the total number of cargo theft incidents nationally, including those not reported to any source. Capture-recapture methods, widely used in wildlife biology and public health epidemiology, are well-suited to this problem and can produce statistically defensible estimates of the "dark figure" of cargo crime.

### 6.7 Standardize Definitions and Valuation Methods

Adopt the FBI UCR cargo theft definition as the federal statistical standard. Require all data sources integrated into the national database to document their definition and valuation method, enabling appropriate adjustment and calibration during analysis. The `valuation_method` field in the unified schema and the source-specific notes in the data dictionary provide the framework for this standardization.

### 6.8 Publish Regular Statistical Products

Establish a recurring publication schedule for national cargo theft statistics—annually at minimum, with quarterly updates for high-level indicators. Publications should include:
- National and state-level estimates of incident counts and total losses
- Trend analysis by theft type, commodity, mode, and geography
- Reporting rate estimates (from capture-recapture analysis)
- Methodology notes and data quality assessments

### 6.9 Support International Data Harmonization

Coordinate with TAPA, BSI/TT Club, and Europol to align definitions and data elements where possible, enabling meaningful international comparison. The growing transnational character of organized cargo theft makes cross-border data sharing increasingly important.

---

## References

1. FBI Criminal Justice Information Services Division, *NIBRS Addendum for Submitting Cargo Theft Data*, January 2010.
2. USA Patriot Improvement and Reauthorization Act of 2005, H.R. 3199, Section 7002.
3. 49 U.S.C. § 111 — Bureau of Transportation Statistics.
4. 44 U.S.C. § 3572 — Confidential Information Protection and Statistical Efficiency Act (CIPSEA).
5. U.S. Department of Transportation, *Request for Information: Protecting America's Supply Chain from Cargo Theft*, Docket DOT-OST-2025-1326, September 2025.
6. Federal Maritime Commission, Commissioner Daniel B. Bentzel, *Evaluation Report on Cargo Theft Impacts on the Maritime Supply Chain*, December 2024.
7. Verisk CargoNet, *2025 Annual Cargo Theft Report*, 2026.
8. National Insurance Crime Bureau, *Cargo Theft Trend Summary*, 2025.
9. BSI and TT Club, *Annual Global Cargo Theft Intelligence Report*, April 2025.
10. Overhaul, *Quarterly U.S. Cargo Theft Reports*, 2025.
11. American Transportation Research Institute, *Cargo Theft Costs and Impacts on the Motor Carrier Industry*, October 2025.
12. National Cargo Theft Data Collection Program, *Motor Carrier and Logistics Provider Survey* (Form BTS CT-1), 2026.
13. National Cargo Theft Data Collection Program, *Insurance Industry Questionnaire* (Form BTS CT-2), 2026.
14. National Cargo Theft Data Collection Program, *Law Enforcement Reporting Guide* (Form BTS CT-3 Guide), 2026.
15. National Cargo Theft Data Collection Program, *Cargo Theft Incident Record Schema* (`incident_schema.json`), Version 1.0, 2026.
16. National Cargo Theft Data Collection Program, *Cargo Theft Incident Data Dictionary* (`data_dictionary.md`), Version 1.0, 2026.
17. National Cargo Theft Data Collection Program, *Source Crosswalk: Mapping Data Elements Across Sources* (`source_crosswalk.md`), Version 1.0, 2026.

---

*Prepared by the Bureau of Transportation Statistics, Office of Statistical Policy, U.S. Department of Transportation.*
