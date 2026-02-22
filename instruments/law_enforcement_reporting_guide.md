# National Cargo Theft Data Collection Program

## Law Enforcement Reporting Guide

---

**U.S. Department of Transportation**
**Bureau of Transportation Statistics**

*In coordination with the Federal Bureau of Investigation, Criminal Justice Information Services Division*

**OMB Control No. XXXX-XXXX**
**Expiration Date: XX/XX/XXXX**

---

### Paperwork Reduction Act Statement

Public reporting burden for this collection of information is estimated to average 15 minutes per incident report, including the time for reviewing instructions and entering data elements into the reporting system. An agency may not conduct or sponsor, and a person is not required to respond to, a collection of information unless it displays a currently valid Office of Management and Budget (OMB) control number. Send comments regarding this burden estimate or any other aspect of this collection of information, including suggestions for reducing this burden, to: Bureau of Transportation Statistics, Office of Statistical Policy, U.S. Department of Transportation, 1200 New Jersey Avenue SE, Washington, DC 20590, ATTN: Paperwork Reduction Act (OMB No. XXXX-XXXX).

---

## 1. Purpose and Authority

### 1.1 Purpose

This guide provides law enforcement agencies with instructions for reporting cargo theft incidents through the National Incident-Based Reporting System (NIBRS) and the supplemental BTS Cargo Theft Data Collection Program. Accurate and complete reporting of cargo theft is essential for:

- Meeting the Congressional mandate under the USA Patriot Improvement and Reauthorization Act of 2005 (H.R. 3199) to collect cargo theft data as a separate UCR category
- Developing national estimates of cargo theft frequency and economic impact
- Identifying geographic and temporal patterns to support enforcement operations
- Informing federal, state, and local resource allocation for cargo theft task forces
- Supporting prosecution and intelligence efforts across jurisdictions

### 1.2 Authority

- **Federal**: The USA Patriot Improvement and Reauthorization Act of 2005 requires the Attorney General to ensure that reports of cargo theft are reflected as a separate category in the FBI Uniform Crime Reporting system.
- **FBI UCR Program**: The NIBRS Addendum for Submitting Cargo Theft Data (January 2010) establishes Data Element 2A (Cargo Theft) as a mandatory flag for applicable offenses.
- **DOT/BTS**: 49 U.S.C. § 111 authorizes BTS to collect, compile, analyze, and publish transportation statistics, including data on cargo theft.

### 1.3 Reporting Is Voluntary but Critical

While reporting cargo theft data to the national UCR Program is voluntary, the FBI relies upon the good-faith reporting efforts of its contributors to produce meaningful cargo theft statistics. Agencies that report through NIBRS are strongly encouraged to implement the cargo theft data element. Agencies not yet reporting through NIBRS may submit supplemental data to BTS directly using the procedures described in Section 6.

---

## 2. Cargo Theft Definition

For Uniform Crime Reporting purposes, cargo theft is defined as:

> **Cargo Theft** is the criminal taking of any cargo including, but not limited to, goods, chattels, money, or baggage that constitutes, in whole or in part, a commercial shipment of freight moving in commerce, from any pipeline system, railroad car, motortruck, or other vehicle, or from any tank or storage facility, station house, platform, or depot, or from any vessel or wharf, or from any aircraft, air terminal, airport, aircraft terminal or air navigation facility, or from any intermodal container, intermodal chassis, trailer, container freight station, warehouse, freight distribution facility, or freight consolidation facility. For purposes of this definition, cargo shall be deemed as moving in commerce at all points between the point of origin and the final destination, regardless of any temporary stop while awaiting transshipment or otherwise.

*(Source: FBI Criminal Justice Information Services Advisory Policy Board, December 2006)*

### 2.1 Key Interpretive Points

- **"Moving in commerce"** includes cargo at any point between origin and destination, including temporary stops at truck stops, rest areas, distribution centers, warehouses, intermodal yards, port facilities, and staging areas.
- **The definition is not a legal definition for prosecutorial purposes.** It was designed to capture the essence of the cargo theft problem for statistical measurement. The legal elements of knowledge and intent were intentionally omitted.
- **Personal property is excluded.** Theft of a driver's personal belongings from a truck cab is not cargo theft. Theft of the commercial freight being transported is cargo theft.
- **The vehicle itself may or may not be taken.** If a tractor-trailer is stolen primarily to obtain the cargo, the incident is cargo theft (with motor vehicle theft as an additional offense). If a vehicle is stolen for the vehicle itself and happens to contain cargo, use judgment based on the circumstances.

---

## 3. NIBRS Data Element 2A: Cargo Theft

### 3.1 Overview

Data Element 2A is located in the **Administrative Segment** of the NIBRS incident report. It is a single-character field (Y/N) that flags whether an incident involved cargo theft.

### 3.2 When Data Element 2A Must Be Entered

Data Element 2A **must** be entered (Y = Yes or N = No) whenever the incident contains **any** of the following UCR Offense Codes:

| UCR Code | Offense Description |
|---|---|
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

If the incident involves one of these offenses **and** meets the cargo theft definition, enter **Y = Yes**.

If the incident involves one of these offenses but does **not** meet the cargo theft definition, enter **N = No**.

If the incident does **not** involve any of the above offenses, leave Data Element 2A **blank** (do not enter N).

### 3.3 Multiple-Offense Incidents

If an incident involves multiple offenses and **any one** of the offenses is associated with a cargo theft, then Y = Yes must be entered for Data Element 2A. For example, if an armed hijacking involves both Robbery (120) and Kidnapping (100), the cargo theft flag applies because Robbery is among the qualifying offenses.

---

## 4. Required Data Elements for Cargo Theft Incidents

When reporting a cargo theft incident, the following NIBRS data elements must be completed. This section describes each element and provides cargo-theft-specific guidance.

### 4.1 Administrative Segment

| Data Element | Description | Cargo Theft Guidance |
|---|---|---|
| **1 — ORI Number** | Originating Agency Identifier. 9-character NCIC ORI assigned to the reporting agency. | Enter your agency's assigned ORI. |
| **2 — Incident Number** | Unique case number assigned by the reporting agency. | Use your agency's standard case numbering system. |
| **2A — Cargo Theft** | Flag indicating whether the incident involved cargo theft. Y = Yes, N = No. | Enter **Y** if the incident meets the cargo theft definition and involves a qualifying offense code (see Section 3.2). |
| **3 — Incident Date/Hour** | Date and time the incident occurred or was discovered. Format: YYYYMMDD, hour in military time. | If the theft was discovered (e.g., driver returned to find cargo missing), enter the date/hour of discovery. Note the estimated time of occurrence in the narrative if different from discovery time. |

### 4.2 Offense Segment

| Data Element | Description | Cargo Theft Guidance |
|---|---|---|
| **6 — UCR Offense Code** | The applicable offense code(s) from the qualifying list. | Select the offense code that best describes the criminal act. Multiple offenses may be reported for a single incident. See Section 5 for classification guidance. |
| **7 — Offense Attempted/Completed** | A = Attempted, C = Completed. | Enter C if any cargo was actually taken. Enter A if the theft was interrupted before cargo was removed. |
| **8 — Offender(s) Suspected of Using** | Bias motivation. | Enter as applicable per standard NIBRS guidelines. |
| **9 — Location Type** | Code for the type of location where the offense occurred. | Common cargo theft location codes: **05** = Commercial/Office Building; **08** = Parking/Drop Lot/Garage; **14** = Hotel/Motel/Etc.; **18** = Highway/Road/Alley/Street/Sidewalk; **19** = Rental Storage Facility; **25** = Other/Unknown; **44** = Dock/Wharf/Freight/Modal Terminal; **57** = Rest Area. Use the code that best describes the specific location. |
| **12 — Type Criminal Activity/Gang Information** | Applicable for drug/gambling offenses. | Generally not applicable to cargo theft unless drugs are involved. |
| **13 — Type Weapon/Force Involved** | Weapon or force used. | **Required** for Robbery (120) and Extortion/Blackmail (210). For hijackings, enter the specific weapon code (e.g., 11 = Firearm, 40 = Personal Weapons). For non-violent thefts, this element is typically not applicable. |

### 4.3 Property Segment

| Data Element | Description | Cargo Theft Guidance |
|---|---|---|
| **14 — Type Property Loss/Etc.** | Status of the property. Codes: 1 = None, 5 = Recovered, 7 = Stolen/Etc., 8 = Unknown. | Enter **7** for stolen cargo. If some cargo was recovered, enter a separate property record with code **5**. |
| **15 — Property Description** | Two-digit code describing the type of property. | Use the code that best describes the stolen cargo. Common codes for cargo theft include: **04** = Alcohol; **07** = Clothing/Furs; **10** = Consumable Goods; **11** = Computer Hardware/Software; **17** = Drugs/Narcotics; **23** = Household Goods; **26** = Merchandise; **36** = Recordings (Audio/Visual); **77** = Other. For full-load thefts involving the trailer or vehicle, also report the vehicle under property code **03** (Automobiles), **05** (Buses), **24** (Other Motor Vehicles), **28** (Trucks), or **37** (Vehicle Parts/Accessories). |
| **16 — Value of Property** | Dollar value of the stolen or recovered property. | Enter the **total fair market value** of the stolen cargo based on the victim's estimate, shipping manifest, or invoice value. For recovered property, enter the value at the time of recovery. |
| **17 — Date Recovered** | Date property was recovered. Format: YYYYMMDD. | Required if Type Property Loss = 5 (Recovered). |
| **18 — Number of Stolen Motor Vehicles** | Count of stolen motor vehicles. | Required if the tractor, trailer, or other motor vehicle was stolen. |
| **19 — Number of Recovered Motor Vehicles** | Count of recovered motor vehicles. | Required if a stolen motor vehicle was recovered. |

### 4.4 Victim Segment

| Data Element | Description | Cargo Theft Guidance |
|---|---|---|
| **25 — Type of Victim** | I = Individual, B = Business, S = Society/Public, etc. | For cargo theft, the victim is typically **B = Business** (the carrier, shipper, or consignee). If the driver was assaulted during a hijacking, also report the driver as **I = Individual** victim. |
| **33 — Type Injury** | Injury to individual victim. | Required if the victim type is Individual (I) and physical injury occurred (e.g., during a hijacking). |

### 4.5 Offender Segment

| Data Element | Description | Cargo Theft Guidance |
|---|---|---|
| **36 — Offender Sequence Number** | Sequential number identifying each offender. | If offender is unknown, enter 00. Report each known or partially described offender separately. |
| **37 — Age of Offender** | Exact age, estimated age range, or 00 = Unknown. | Enter if known or estimated. |
| **38 — Sex of Offender** | M = Male, F = Female, U = Unknown. | Enter if known. |
| **39 — Race of Offender** | Race code per NIBRS standards. | Enter if known. |

---

## 5. Classification Scenarios

The following scenarios illustrate how to classify common cargo theft incidents. In each scenario, Data Element 2A (Cargo Theft) = **Y (Yes)**.

### Scenario 1: Straight Theft From Truck Stop

**Incident:** A delivery driver parks a loaded tractor-trailer at a truck stop for a rest break. When the driver returns, the entire tractor-trailer and cargo are gone.

**Classification:**
- UCR Offense Code: **240** (Motor Vehicle Theft) and **23F** (Theft From Motor Vehicle)
- Location Type: **08** (Parking/Drop Lot/Garage) or **57** (Rest Area)
- Property: Report the truck/trailer under code **28** (Trucks) and the cargo under the appropriate property description code
- Data Element 2A: **Y**

### Scenario 2: Hijacking

**Incident:** Two armed suspects approach a truck driver at a red light, pull the driver from the cab at gunpoint, and drive away with the loaded truck.

**Classification:**
- UCR Offense Code: **120** (Robbery)
- Location Type: **18** (Highway/Road/Alley/Street/Sidewalk)
- Weapon/Force: **12** (Handgun) or appropriate firearm code
- Victim Type: **I** (Individual — driver) and **B** (Business — carrier/shipper)
- Type Injury: As applicable for the driver
- Data Element 2A: **Y**

### Scenario 3: Fictitious Pickup

**Incident:** A suspect impersonates a legitimate carrier driver using falsified identification and forged bill of lading documents. The suspect picks up a load of electronics from a shipper's warehouse and disappears.

**Classification:**
- UCR Offense Code: **26C** (Impersonation) and/or **26A** (False Pretenses/Swindle/Confidence Game)
- Location Type: **05** (Commercial/Office Building) or **44** (Dock/Wharf/Freight/Modal Terminal)
- Property: Report the stolen cargo under appropriate property code
- Data Element 2A: **Y**

### Scenario 4: Warehouse Break-in

**Incident:** Unknown suspects cut through the fence at a freight distribution center overnight, break into a loaded trailer in the yard, and remove approximately half the cargo.

**Classification:**
- UCR Offense Code: **220** (Burglary/Breaking and Entering) and **23H** (All Other Larceny)
- Location Type: **44** (Dock/Wharf/Freight/Modal Terminal) or **19** (Rental Storage Facility)
- Method of Entry: **F** (Force)
- Property: Report the stolen cargo (pilferage — partial load)
- Data Element 2A: **Y**

### Scenario 5: Employee Embezzlement

**Incident:** A warehouse employee diverts shipments to a personal storage unit over a six-month period. The total value of diverted cargo is $150,000.

**Classification:**
- UCR Offense Code: **270** (Embezzlement)
- Location Type: **44** (Dock/Wharf/Freight/Modal Terminal) or **05** (Commercial/Office Building)
- Property: Report total value of embezzled cargo
- Data Element 2A: **Y**

### Scenario 6: Rail Cargo Theft

**Incident:** Suspects board a slow-moving freight train, use tools to break into intermodal containers, and throw merchandise off the train to accomplices on the ground.

**Classification:**
- UCR Offense Code: **23H** (All Other Larceny) and/or **220** (Burglary/Breaking and Entering)
- Location Type: **44** (Dock/Wharf/Freight/Modal Terminal)
- Property: Report stolen cargo under appropriate codes
- Data Element 2A: **Y**

### Scenario 7: Cyber-Enabled Diversion

**Incident:** An offender gains unauthorized access to a logistics company's transportation management system and redirects a shipment of pharmaceutical products to a fraudulent delivery address.

**Classification:**
- UCR Offense Code: **26E** (Wire Fraud) and/or **26A** (False Pretenses/Swindle/Confidence Game)
- Location Type: Use the location where the cargo was diverted from its intended route
- Property: Report the value of the diverted shipment
- Data Element 2A: **Y**

---

## 6. Supplemental Reporting to BTS

### 6.1 BTS Supplemental Cargo Theft Form

In addition to NIBRS reporting, law enforcement agencies may submit supplemental data elements to BTS that are not captured by standard NIBRS fields. The BTS supplemental form (BTS CT-3) collects:

- **Cargo-specific details**: Specific commodity description (beyond NIBRS property codes), shipping mode (truckload, LTL, rail, air, intermodal), and bill of lading or manifest reference
- **Theft method detail**: Expanded theft type classification (straight theft, hijacking, pilferage, fictitious pickup, strategic theft, facility theft) aligned with industry-standard categories
- **Location detail**: Specific location subtype (truck stop, rest area, drop yard, distribution center, port facility, rail yard, staging area, roadside)
- **Recovery information**: Whether cargo was recovered, percentage recovered, time between theft and recovery, condition of recovered goods
- **Vehicle information**: Vehicle type (tractor-trailer, box truck, rail car, container), vehicle identification number(s) if taken, trailer/container number
- **Cross-jurisdictional indicators**: Whether the theft or recovery involved multiple jurisdictions or states

### 6.2 How to Submit

- **Electronically**: Through the BTS Law Enforcement Reporting Portal at https://portal.bts.gov/cargotheft
- **Email**: lawenforcement@bts.gov
- **Phone**: Contact the BTS Law Enforcement Liaison at 1-800-XXX-XXXX

### 6.3 Agencies Not Reporting Through NIBRS

Agencies that have not yet transitioned to NIBRS may still submit cargo theft data to BTS using the supplemental form (BTS CT-3). Minimum required fields for non-NIBRS submissions are:

1. Agency ORI
2. Incident/case number
3. Incident date
4. Location (state, city, location type)
5. Offense type (closest UCR offense code)
6. Property description and value
7. Cargo theft indicator (Y)

---

## 7. Common Reporting Errors

The following are common errors in cargo theft reporting. Review these to ensure data quality.

| Error | Correction |
|---|---|
| Failing to set Data Element 2A = Y when the incident involves cargo theft and a qualifying offense code | Always check the cargo theft flag when the incident meets the definition and involves an offense listed in Section 3.2 |
| Setting Data Element 2A for non-qualifying offenses | The cargo theft flag can only be entered for the 13 qualifying offense codes. If the offense code is not listed in Section 3.2, leave 2A blank |
| Reporting theft of a driver's personal property as cargo theft | Only commercial freight moving in commerce qualifies. Personal belongings are standard larceny |
| Reporting the vehicle value as the cargo value | Report the vehicle and cargo as separate property items with separate values |
| Omitting the cargo theft flag for fraud-based thefts (26A, 26B, 26C, 26E) | Fictitious pickups and diversion schemes are cargo theft. Always set 2A = Y for these offenses when cargo is involved |
| Inconsistent administrative segment length | Once your agency begins submitting the 88-byte administrative segment (with Data Element 2A), all subsequent submissions must use 88 bytes |

---

## 8. Quick Reference Card

*Detach and post near your reporting workstation.*

---

### CARGO THEFT — QUICK REFERENCE

**Definition:** Criminal taking of commercial freight moving in commerce — from any vehicle, facility, rail car, vessel, aircraft, or intermodal container, at any point between origin and final destination.

**NIBRS Data Element 2A:** Set to **Y** when incident meets the definition AND involves one of these offense codes:

| Code | Offense | Code | Offense |
|---|---|---|---|
| 120 | Robbery | 26A | False Pretenses/Swindle |
| 210 | Extortion/Blackmail | 26B | Credit Card/ATM Fraud |
| 220 | Burglary/B&E | 26C | Impersonation |
| 240 | Motor Vehicle Theft | 26E | Wire Fraud |
| 270 | Embezzlement | 510 | Bribery |
| 23D | Theft From Building | | |
| 23F | Theft From Motor Vehicle | | |
| 23H | All Other Larceny | | |

**Common Location Types:**

| Code | Location |
|---|---|
| 05 | Commercial/Office Building |
| 08 | Parking/Drop Lot/Garage |
| 18 | Highway/Road/Alley/Street |
| 19 | Rental Storage Facility |
| 44 | Dock/Wharf/Freight/Modal Terminal |
| 57 | Rest Area |

**Theft Type Quick Guide:**

| Type | Description | Typical UCR Code |
|---|---|---|
| Straight Theft | Unattended vehicle/trailer/container stolen | 240, 23F, 23H |
| Hijacking | Driver present, force or threat used | 120 |
| Pilferage | Partial load stolen | 23H, 220 |
| Fictitious Pickup | Fraudulent carrier identity used | 26A, 26C |
| Strategic/Fraud | Deception, ID fraud, diversion | 26A, 26C, 26E |
| Facility Theft | From warehouse, yard, or terminal | 220, 23D, 23H |

**Checklist — Before Submitting:**

- [ ] Data Element 2A set to Y (if cargo theft) or N (if not)
- [ ] Correct UCR Offense Code(s) entered
- [ ] Location Type code entered
- [ ] Property Description code(s) entered for stolen cargo
- [ ] Property Value entered (separate entries for vehicle and cargo)
- [ ] Victim Type = B (Business) and/or I (Individual if driver injured)
- [ ] Weapon/Force entered (required for Robbery and Extortion)
- [ ] Recovery data entered if applicable (Type Property Loss = 5)

**Contact for Assistance:**

- FBI CJIS Help Desk: 1-888-827-6427
- BTS Law Enforcement Liaison: 1-800-XXX-XXXX
- Email: lawenforcement@bts.gov
- Web: https://portal.bts.gov/cargotheft

---

*Form BTS CT-3 Guide (Rev. 2026)*
