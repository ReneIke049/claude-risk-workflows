# Sample Output 2: Account Transaction Review, Bright Path Dental Supply Inc (C2002)

*All names, businesses, accounts, cards and figures are fictional. Research findings are written to show the format; they are not real search results. Prepared 2026-12-11. **SOP applied: Fernway Bank TMI-SOP-001 v1.0** ([sample SOP](../sop/sample-tm-investigations-sop.md)). Figures come from [sample-profile-report-C2002.md](sample-profile-report-C2002.md).*

## 1. Case summary

| Field | Value |
|---|---|
| Customer | Bright Path Dental Supply Inc, wholesale dental supplies, Columbus, OH; risk rating Low; customer since 2022-09 |
| Alert | TM-ALT-88407, monthly inbound volume above 150% of expected; alert date 2026-12-01 |
| Review period / baseline | Sep–Nov 2026 / Jun–Aug 2026 |
| Disposition due (SOP 3) | 2026-12-31 |
| Recommendation | **Close: update customer profile** for the volume alert, and **refer to Fraud Operations** for a separate card finding |

**Bottom line:** The November jump comes from one new customer, Evergreen Dental Partners, a dental group whose distribution agreement with Bright Path is on file. The matching larger order to Bright Path's long-time German supplier fits the same deal. Nothing else about the account changed. The review did find something the alert didn't: on November 24–25 the business debit card was used for two tiny online test charges and then a $3,960 keyed purchase in Miami, while the real card was being used with chip and PIN in Columbus the same day. That points to compromised card details, not to the customer.

## 2. Documents on file
| Document | Source | Status |
|---|---|---|
| Distribution agreement with Evergreen Dental Partners, dated 2026-10-15: Bright Path supplies instruments and consumables to Evergreen's 14 Ohio practices | Provided by the customer to the relationship manager on 2026-10-20 with a credit line request | **Evidenced** |
| Evergreen purchase orders EDP-series, November 2026 | ACH entry descriptions match the PO numbers | **Evidenced** |
| Kessler Dentalwerk invoice KD-4471, €57,800 / $62,400, referencing the "EDP order" | Wire memo on T00577; invoice copy on file | **Evidenced** |

## 3. Findings by SOP step

| SOP step | Finding (from the profile script) | Explained? |
|---|---|---|
| **5.1 Volume** | Sep and Oct were normal (91% and 98% of expected inbound). November inbound was $217,989 (242%) and outbound $127,386 (212%). Without Evergreen, November inbound was $83,097, in line with the baseline. | **Yes**: the Evergreen agreement (Evidenced) |
| **5.2 Rails** | ACH, card and wire only, all expected. | Yes |
| **5.3 Cash** | No cash. | N/A |
| **5.4 Pass-through** | No inbound wires, RTP or cash, so nothing to match. | N/A |
| **5.5 Counterparties** | One new inbound party: Evergreen Dental Partners, 9 ACH payments of $13,548–$17,158 between Nov 6 and Nov 25, totaling $134,892 (35% of review-period inbound). All other payers are established dental practices. | **Yes**: agreement and POs |
| **5.6 Location** | 80 of 87 US inbound payments come from Ohio, the customer's home state; Evergreen is in Columbus. Outbound wires go to Germany, an expected country. One card merchant in Miami, FL (see 5.8). | Yes, except the card |
| **5.7 Round amounts** | 2 wires, neither a round amount. | N/A |
| **5.8 Card authentication** | Baseline: every card-present purchase was in Ohio with chip and PIN or device verification; every online purchase used 3DS with AVS match. Review: 3 card-not-present transactions broke that pattern: $1.00 (T00590) and $4.99 (T00591) online on Nov 24, no 3DS, AVS no match; then **$3,960 keyed at TechZone Electronics Outlet, Miami, FL** (T00595) on Nov 25, no verification, no 3DS, AVS no match, CVV not provided. The same day the card was used with chip and PIN at a Columbus restaurant (T00594). | **No**: card compromise indicators |

## 4. Counterparty research log (SOP 8)
*Fictional findings, written to show the format.*

| Counterparty | Check | Source | Date | Finding | Result |
|---|---|---|---|---|---|
| Evergreen Dental Partners | Registration | Ohio Secretary of State | 2026-12-11 | Active LLC formed 2019, Columbus, OH | **Verified** |
| Evergreen Dental Partners | Business match / address | Company website; map imagery | 2026-12-11 | Website lists 14 Ohio dental offices; head office is a commercial building | **Verified** |
| Evergreen Dental Partners | Adverse media | News search | 2026-12-11 | No results | Not found |
| Kessler Dentalwerk GmbH (DE) | Registration / business match | German company register; company website | 2026-12-11 | Established instrument maker in Tuttlingen; paid by this customer since 2022 | **Verified** |
| TechZone Electronics Outlet (FL) | Business match / MCC | Web search; MCC 5732 (electronics stores) | 2026-12-11 | Florida electronics reseller; nothing to do with dental supplies | **Inconsistent** with the customer's business |

## 5. Typology assessment (SOP 5.10)

| Typology | For | Against |
|---|---|---|
| Unexplained volume / funnel | November spike | Fully explained by a verified customer, documents and matching supplier order; no new rails, cash or pass-through |
| **Compromised card (card testing, then cash-out)** | Two charges under $5 with no 3DS, then a large keyed purchase at an electronics store about 1,000 miles away; genuine card used in Columbus with chip and PIN the same day | None |

## 6. Recommendation
**A. Volume alert: Close and update the customer profile** (reason codes TR-02, TR-03). The spike is explained by Evidenced documents. Update expected inbound to about $225,000 a month and add Evergreen Dental Partners as an expected counterparty, approved with the close (SOP 11.1).

**B. Card activity: Refer to Fraud Operations today** (reason code TR-09; SOP 10.1, same business day). All three transactions have already settled, so they can't be declined; the action is outreach and a dispute. Recommend Fraud Operations:
- block card ending 4417 and reissue it
- **customer outreach**: a fraud verification call to the phone number on file (SOP 12.1) to confirm whether T00590, T00591 and T00595 were theirs
- **decline** any further keyed or no-3DS card-not-present authorizations on the card until the customer confirms (SOP 10.1)
- start a fraud dispute on T00595. The transaction cleared on 2026-11-26, so it's well within the dispute window. It was keyed with no 3DS, which matters for liability.

The card finding points to compromised card details, not to customer wrongdoing, so no SAR is recommended. Fraud Operations may report it under its own procedures.

## 7. SOP alignment table

| SOP section | Requirement | Status | Note |
|---|---|---|---|
| 4.1–4.4 | Expected activity, baseline, evidence labels | **Met** | |
| 5.1–5.8 | Profile steps | **Met** | Section 3 |
| 5.9 | Deep dive top 2 transactions | **Met** | T00577 wire ([deep dive Example 3](../../transaction-deep-dive/examples/sample-output-3.md)); T00595 card ([deep dive Example 2](../../transaction-deep-dive/examples/sample-output-2.md)) |
| 5.10 | Typology assessment | **Met** | Section 5 |
| 8 | Research logged | **Met** | Section 4 |
| 10.1 | Card anomaly to Fraud Ops same day | **Met (recommended)** | Fraud Operations Lead to act today |
| 11.2a | Every suspicious transaction acted on | **Met** | Outreach call, block and dispute; further similar authorizations declined |
| 11.1 | Profile update approved with the close | **Not yet evidenced** | Pending Senior Investigator sign-off |
| 11.3 | Hard stops | **Met** | None |

**Where the SOP is silent:** the SOP doesn't say whether a fraud referral found during a TM review needs its own case number. I suggest the SOP owner add a cross-reference rule.

## 8. Decision log

```
DECISION LOG
Customer / alert: Bright Path Dental Supply Inc (C2002) / TM-ALT-88407
Review period / baseline: 2026-09 to 2026-11 / 2026-06 to 2026-08
Recommendation: A) Close and update profile  B) Refer to Fraud Operations (card ending 4417)
Actions on suspicious transactions: Outreach: fraud verification call · Decline further keyed/no-3DS authorizations · Block, reissue and dispute T00595
Reason codes: TR-02, TR-03, TR-09
Key evidence relied on: Profile report sections 1, 5, 6, 8; Evergreen agreement and POs; Kessler invoice KD-4471; research log
Evidence gaps: None for the volume alert; customer confirmation of the card transactions (Fraud Ops to obtain)
Hard stops checked: Sanctions [N] · Law enforcement / 314(a) [N] · Insider [N] · Altered documents [N]
SOP applied: Fernway Bank TMI-SOP-001 v1.0 (sample)
Confidence: High. Volume explained by documents; card pattern is clear.
Deadlines: alert disposition due 2026-12-31; fraud referral today
Human review required: Yes (Senior Investigator; Fraud Operations Lead for the card)
Prepared by: Claude (AI-assisted draft)    Date: 2026-12-11
Reviewed by: ________   Decision: Approve / Change to ______   Date: ______
```
