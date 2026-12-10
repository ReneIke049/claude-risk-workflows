# TM Alert Triage — Sample queue, 30-day period

*Fictional example output. Draft for analyst review.*

## Queue summary
| Priority | Alert ID | Customer | Rule | Typology | Volume vs. expected | Disposition |
|---|---|---|---|---|---|---|
| P1 | A-1001 | Golden Fork Bistro LLC | Cash near CTR threshold | Structuring | $58,400 vs. $40,000 (1.5x) | Escalate |
| P1 | A-1002 | Altura Trade Partners LLC | Rapid movement | Pass-through / layering | $120,000 vs. $30,000 (4.0x) | Escalate |
| P2 | A-1004 | Kevin Tran | Round-dollar transfers | Virtual asset exposure / profile deviation | $8,000 vs. $4,000 (2.0x) | RFI |
| P3 | A-1003 | Ridgeway Logistics Inc | Card velocity | Profile deviation (business explained) | $22,800 vs. $25,000 (0.9x) | Close |
| P3 | A-1005 | Lumen Home Imports LLC | High-risk geography wire | Geographic risk (business explained) | $15,000 vs. $60,000 (0.25x) | Close |

## Alert notes

### A-1001 — P1 — Escalate
**Activity:** Six cash deposits of $9,500, $9,800, $9,700, $9,900, $9,600 and $9,900 over 10 days at different locations. Total $58,400.
**Expected profile:** Restaurant, $40,000 expected monthly volume.
**Analysis:** Every deposit falls just under the $10,000 CTR threshold, and using different locations suggests an effort to avoid the reporting requirement. Volume is 1.5x expected ($58,400 / $40,000). A restaurant earns cash daily, which would normally produce deposits of varying sizes, not a run of near-threshold ones.
**Disposition note:** Escalate to investigation for potential structuring. The pattern of deposits just under the CTR threshold across several locations is inconsistent with ordinary restaurant cash operations.

### A-1002 — P1 — Escalate
**Activity:** $120,000 ACH received 11/18 from a single sender; three $40,000 wires sent 11/19 to three new beneficiaries.
**Expected profile:** Consulting, $30,000 expected monthly volume.
**Analysis:** Volume is 4.0x expected ($120,000 / $30,000). All of the funds left within about 24 hours to new parties, with little or no balance retained. That is consistent with pass-through/layering. Nothing in the profile explains the size or the beneficiaries.
**Disposition note:** Escalate to investigation for rapid movement of funds. Identify the ACH originator and the three beneficiaries, and check for links to other customers.

### A-1004 — P2 — RFI
**Activity:** Four ACH transfers of $2,000 each to one crypto exchange. Total $8,000.
**Expected profile:** Consumer, $4,000 expected monthly volume, stated income $45,000 a year.
**Analysis:** Volume is 2.0x expected ($8,000 / $4,000). $8,000 in one month is about 18% of stated annual income ($8,000 / $45,000). Buying crypto with one's own funds can be legitimate, but the source of funds and purpose aren't documented. Round amounts may also indicate a scam (e.g., an investment or romance scam directing the payments).
**RFI questions:** (1) What is the purpose of the transfers to [exchange]? (2) What is the source of funds? (3) Did anyone direct or ask you to make these transfers? Escalate if the customer doesn't respond or the answers are inconsistent.

### A-1003 — P3 — Close
**Activity:** 46 card transactions at fuel merchants totaling $22,800.
**Expected profile:** Trucking company, fleet fuel card program, 12 drivers, $25,000 expected monthly volume.
**Analysis:** Volume is 0.9x expected ($22,800 / $25,000). The high transaction count is explained by 12 drivers using fleet fuel cards, and the merchants (truck stops on I-35/I-40) fit freight routes.
**Disposition note:** Close: no suspicious activity. Velocity is driven by the fleet fuel card program for 12 drivers, merchants are consistent with trucking routes, and volume is within the expected range.

### A-1005 — P3 — Close
**Activity:** One international wire of $15,000 to a supplier in Hong Kong.
**Expected profile:** Home goods importer, $60,000 expected monthly volume. KYC documents expected supplier payments to Asia.
**Analysis:** Volume is 0.25x expected ($15,000 / $60,000). The destination and counterparty type match the documented business model, and a supporting invoice is on file. *Confirm sanctions screening on the beneficiary was clear before closing.*
**Disposition note:** Close: no suspicious activity. Payment to an overseas supplier is consistent with the customer's documented import business, supported by the invoice on file, and within expected volume.
