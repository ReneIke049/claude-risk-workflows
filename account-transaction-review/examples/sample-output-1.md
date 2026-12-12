# Sample Output 1: Account Transaction Review, Northline Logistics LLC (C1001)

*All names, businesses, accounts, devices and figures are fictional. Research findings are written to show the format; they are not real search results. Prepared 2026-12-11. **SOP applied: Fernway Bank TMI-SOP-001 v1.0** ([sample SOP](../sop/sample-tm-investigations-sop.md)). Figures come from [sample-profile-report-C1001.md](sample-profile-report-C1001.md).*

## 1. Case summary

| Field | Value |
|---|---|
| Customer | Northline Logistics LLC, freight brokerage, Elizabeth, NJ; risk rating Medium; customer since 2024-03 |
| Alert | TM-ALT-88213, rapid movement of funds; alert date 2026-12-01 |
| Review period / baseline | Sep–Nov 2026 / Jun–Aug 2026 |
| Disposition due (SOP 3) | 2026-12-31 (30 days from alert date) |
| Recommendation | **Recommend SAR**; **decline** the pending $52,000 outbound wire; **customer outreach** (RFI) |

**Bottom line:** Since September, a freight broker that expected only ACH and fuel-card activity has received $548,000 by wire and RTP from 23 parties it had never dealt with, plus $113,900 in cash, all 12 deposits just under $10,000 and spread across six branches. It sent most of the money abroad within days to trading companies in Hong Kong and the UAE that don't fit a US-only freight business. The activity matches funnel-account and structuring indicators, and nothing on file explains it.

## 2. Findings by SOP step

| SOP step | Finding (from the profile script) | Explained? |
|---|---|---|
| **5.1 Volume** | Inbound rose from 86–98% of expected in the baseline to 171%, 239% and 297% in Sep, Oct and Nov ($474,673 in Nov vs. $160,000 expected). Outbound followed: 161%, 222%, 276%. | No |
| **5.2 Rails** | Wires ($373,000 in, $517,500 out), RTP ($175,000 in) and cash ($113,900) are all new. The profile expects only ACH and a fuel card. | No |
| **5.3 Cash** | 12 deposits, **12 of 12 between $9,050 and $9,850**, none at or above $10,000. Two pairs within 3 days add up past $10,000 ($19,500 on Oct 19–21; $18,550 on Nov 26–27). Six branches used, 4 of 12 deposits outside NJ (Brooklyn, NY and Bethlehem, PA). A freight broker paid by ACH has no stated reason to handle cash. | No |
| **5.4 Pass-through** | 21 inbound wires/RTP matched to an outbound wire of 85–100% of the amount within 3 days: $488,000 ÷ $661,900 = **74%** of inbound wire/RTP/cash value. | No |
| **5.5 Counterparties** | 23 new inbound parties sent $548,000, which is **54%** of inbound value. 17 appear to be individuals, not shippers. Legitimate shipper ACH continued alongside at baseline levels. | No |
| **5.6 Location** | Customer is in NJ with a US-only profile. New payers are spread across 11 states (TX, AZ, NV, CA, FL and others). Outbound: 17 wires to Hong Kong ($372,500) and 7 to the UAE ($145,000), neither an expected country. | No |
| **5.7 Round amounts** | 47 of 48 wires and RTP are exact multiples of $1,000 (98%). Freight invoices in the baseline are odd amounts. | No |
| **5.8 Card authentication** | Fuel card used card-present with chip and PIN throughout; no change. | Yes: normal |

## 3. Counterparty research log (SOP 8)
*Fictional findings, written to show the format.*

| Counterparty | Check | Source | Date | Finding | Result |
|---|---|---|---|---|---|
| Golden Bay Trading Ltd (HK), 9 wires | Registration | Hong Kong Companies Registry | 2026-12-11 | Incorporated 2025-11; registered address is a company-secretary address shared by many entities | **Inconsistent** |
| Golden Bay Trading Ltd | Website / business match | Web search | 2026-12-11 | No website; listed only in a free B2B directory as "electronics, general trading" | **Inconsistent** (electronics, not freight) |
| Golden Bay Trading Ltd | Adverse media | News search: name + fraud, scam, laundering | 2026-12-11 | No results | Not found |
| Pearl River Commerce Ltd (HK), 8 wires | Registration | Hong Kong Companies Registry | 2026-12-11 | Active; same company-secretary address as Golden Bay | **Inconsistent** |
| Al Noor General Trading LLC (UAE), 7 wires | Registration / website | Dubai trade license search; WHOIS | 2026-12-11 | General trading license; website domain registered 2026-08 with a template site and no product list | **Inconsistent** |
| Harbor Point Ventures (NV), 2 wires, $68,000 | Registration / address | Nevada Secretary of State; map imagery | 2026-12-11 | Formed 2026-07; address is a registered-agent office; no website | **Inconsistent** |
| Oakmont Consulting LLC (CA), $30,000 | Business match | Web search | 2026-12-11 | No website or listings found | Not found |
| Northline Logistics LLC (customer) | Business match | Company website; FMCSA broker lookup | 2026-12-11 | Active broker authority; website describes US truckload brokerage only, with no international or electronics business | **Verified** (confirms the expected profile) |

The research supports the profile: Northline is a real US freight broker. None of the new parties fit that business, and the overseas beneficiaries share an address and describe themselves as electronics or general traders.

## 4. Key transactions traced (SOP 5.9)

| Transaction | Life cycle and parties | What can still be done |
|---|---|---|
| **T00306 → T00312**: $48,000 wire in from Harbor Point Ventures (NV) on 2026-11-20, then $46,500 wire out to Golden Bay Trading Ltd (HK) on 2026-11-23, memo "Invoice GB-2211 electronics" | Domestic Fedwire in, then cross-border SWIFT wire out through a correspondent bank. 97% of the inbound amount left in 3 days. The memo describes electronics, which a freight broker doesn't buy. | Both settled and final. A recall request would rarely succeed. Record for the SAR. |
| **Pending**: $52,000 outbound wire to Golden Bay Trading Ltd requested 2026-12-10, held by Payments Operations | Not yet released. This is the last point where the bank can stop the payment. | Analyzed in [transaction-deep-dive Example 1](../../transaction-deep-dive/examples/sample-output-1.md): recommend **declining** it before the cut-off. |

## 5. Typology assessment (SOP 5.10)

| Typology | For | Against |
|---|---|---|
| **Funnel account / rapid movement of funds** | 23 unrelated new payers in 11 states; 74% of value out within 3 days; round amounts; beneficiaries with shared addresses | None on file |
| **Structuring** | 12 of 12 cash deposits between $9,050 and $9,850; six branches; two 3-day windows over $10,000 | None on file. Under SOP 11.2 this can't be closed on a customer explanation alone. |
| **Trade-based money laundering indicators** | Wires described as electronics purchases from general traders; no goods fit the customer's business | No shipping or customs records reviewed (Not provided) |

Legitimate shipper and carrier ACH continued at baseline levels, which fits a real business being used to move third-party funds.

## 6. Recommendation: **Recommend SAR** (reason codes TR-04, TR-05, TR-06, TR-07, TR-08)
The activity in Sections 2–5 is unexplained, sharply inconsistent with the customer's verified business, and matches funnel-account and structuring indicators. Under SOP 11.1 the facts support a reasonable suspicion. The BSA Officer makes the filing decision.

Every suspicious transaction is acted on (SOP 11.2a). Also recommended, each for the approver named in SOP 2.1:
- **Decline the pending $52,000 wire** to Golden Bay Trading Ltd before the 16:00 ET cut-off (Senior Investigator; Payments Operations executes). The customer is told only that the payment couldn't be processed (SOP 12.4). See the deep dive.
- **Customer outreach: send the RFI below** through the relationship manager (SOP 12). It doesn't change the SAR recommendation, but the answers inform whether to restrict or exit the relationship.
- The 24 settled outbound wires can't be declined or reliably recalled; they are covered by the SAR.
- **Consider restricting outbound international wires** pending review (BSA Officer)
- **Start a 90-day continuing activity review** if a SAR is filed (SOP 3)

## 7. Customer outreach: RFI draft (SOP 12; neutral, no mention of monitoring)

> Hello, as part of keeping your business profile current, could you help us understand some recent account activity?
> 1. Your account has started receiving wire and instant payments from new senders, including Harbor Point Ventures and Oakmont Consulting LLC. What services did Northline provide to these senders? Please share invoices or contracts.
> 2. Please describe your business relationship with Golden Bay Trading Ltd, Pearl River Commerce Ltd and Al Noor General Trading LLC, and send supporting invoices and shipping documents.
> 3. Please explain the source of the cash deposited to the account since September.

## 8. Internal: SAR confidential. Draft narrative

> Fernway Bank is reporting suspicious activity by Northline Logistics LLC (account ending [xxxx]), a freight brokerage in Elizabeth, New Jersey, customer since March 2024, between September 3, 2026 and November 27, 2026.
>
> At account opening the customer described its business as US truckload brokerage, with expected activity of about $160,000 a month in ACH payments from US shippers and $140,000 a month in ACH payments to US carriers, no cash and no international activity. That pattern held from June through August 2026.
>
> From September 3 to November 27, 2026, the account received $548,000 through 16 wires and 8 real-time payments from 23 parties with no prior history with the customer, 17 of whom appear to be individuals, located in 11 states. 47 of 48 wire and real-time payments were exact multiples of $1,000. In the same period the customer sent $517,500 in 24 outbound international wires to Golden Bay Trading Ltd and Pearl River Commerce Ltd in Hong Kong ($372,500) and Al Noor General Trading LLC in Dubai, UAE ($145,000). Twenty-one inbound payments were followed within one to three days by an outbound wire of 85–100% of the amount. For example, a $48,000 wire from Harbor Point Ventures on November 20 was followed on November 23 by a $46,500 wire to Golden Bay Trading Ltd referencing "electronics." The two Hong Kong beneficiaries share a registered address, and none of the beneficiaries' public descriptions relate to freight brokerage.
>
> During the same period, 12 cash deposits totaling $113,900 were made, each between $9,050 and $9,850, at six branches in New Jersey, New York and Pennsylvania. No deposit reached $10,000, and on two occasions deposits within three days added up to more than $10,000 ($19,500 on October 19–21 and $18,550 on November 26–27). The customer's business does not involve cash.
>
> The activity is inconsistent with the customer's stated business and may indicate the use of the account to receive and move third-party funds abroad (funnel account) and structuring of cash deposits to avoid currency transaction reporting. A further $52,000 outbound wire to Golden Bay Trading Ltd, requested December 10, 2026, was held and recommended for decline. Supporting documentation is retained by Fernway Bank.

## 9. SOP alignment table

| SOP section | Requirement | Status | Note |
|---|---|---|---|
| 4.1–4.2 | Compare with expected activity and a 3-month baseline | **Met** | Jun–Aug baseline |
| 4.3–4.4 | Evidenced / Asserted / Missing; gaps labeled | **Met** | No customer explanation yet (RFI drafted) |
| 5.1–5.8 | Profile steps | **Met** | Section 2 |
| 5.9 | Deep dive top 2 transactions | **Met** | Section 4 |
| 5.10 | Typology assessment | **Met** | Section 5 |
| 8.1–8.4 | Research on new counterparties covering ≥50% of new value, logged | **Met** | Logged parties cover $615,500 of the $1,065,500 new-counterparty flow in and out ($548,000 in + $517,500 out) = 58% |
| 11.2 | Structuring not closed on explanation alone | **Met** | Not closed |
| 11.3 | Hard stops | **Met** | None found: no sanctions hits on screening, no subpoena, no insider |
| 11.2a | Every suspicious transaction acted on | **Met** | Pending wire: decline; settled wires: SAR; customer: RFI |
| 12 | Outreach neutral, approved before sending | **Not yet evidenced** | Draft awaits Senior Investigator approval |
| 13.2 | SAR narrative with 5 Ws, internal-only section | **Met** | Section 8 |
| 3 | Disposition by 2026-12-31 | **Met** (on track) | |

**Where the SOP is silent:** SOP 8.1 measures research coverage by "new-counterparty value" but doesn't say whether outbound beneficiaries count. I counted both inbound payers and outbound beneficiaries; the SOP owner should clarify.

## 10. Decision log

```
DECISION LOG
Customer / alert: Northline Logistics LLC (C1001) / TM-ALT-88213
Review period / baseline: 2026-09 to 2026-11 / 2026-06 to 2026-08
Recommendation: Recommend SAR
Actions on suspicious transactions: Decline pending $52,000 wire (before 16:00 ET cut-off) · Outreach: RFI to customer · Settled wires: covered by SAR
Reason codes: TR-04, TR-05, TR-06, TR-07, TR-08
Key evidence relied on: Profile report sections 1–7; research log rows 1–8; transactions T00306, T00312
Evidence gaps: Customer explanation (RFI drafted); shipping/customs records (Not provided)
Hard stops checked: Sanctions [N] · Law enforcement / 314(a) [N] · Insider [N] · Altered documents [N]
SOP applied: Fernway Bank TMI-SOP-001 v1.0 (sample)
Confidence: High. Every finding comes from bank records; research is consistent with them.
Deadlines: alert disposition due 2026-12-31; SAR due 30 days after the BSA Officer's determination
Human review required: Yes (Senior Investigator, then BSA Officer)
Prepared by: Claude (AI-assisted draft)    Date: 2026-12-11
Reviewed by: ________   Decision: Approve / Change to ______   Date: ______
```
