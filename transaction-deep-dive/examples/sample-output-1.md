# Sample Output 1: Deep Dive, Held Wire to Golden Bay Trading Ltd (USD 52,000)

*All names, banks, accounts and figures are fictional. Research findings are written to show the format; they are not real search results. Prepared 2026-12-11 10:15 ET. **SOP applied: Fernway Bank TMI-SOP-001 v1.0** ([sample SOP](../../account-transaction-review/sop/sample-tm-investigations-sop.md)).*

> **TIME CONSTRAINT: decision needed before the 16:00 ET international wire cut-off today.**

## 1. Snapshot and life-cycle stage

| Field | Value |
|---|---|
| Rail | Cross-border wire (SWIFT, ISO 20022 customer credit transfer) |
| Amount / direction | USD 52,000.00, outbound |
| Customer | Northline Logistics LLC (C1001), freight broker, Elizabeth, NJ |
| Counterparty | Golden Bay Trading Ltd, Hong Kong |
| Requested | 2026-12-10 15:12 ET |
| **Status** | **Held, not released** |

**Where it is in the life cycle:** requested → **held** → (released → settled at the beneficiary bank). Once released, a cross-border wire is effectively final: only a recall request through the correspondent, which the beneficiary bank can refuse. **Holding or declining now is the only reliable control** (SOP 7).

## 2. Payment chain
`Northline Logistics LLC (Elizabeth, NJ) → Fernway Bank → Atlantic Clearing Bank (New York, correspondent) → Harbor Commercial Bank Ltd (Hong Kong) → Golden Bay Trading Ltd (Hong Kong, address not provided)`

Funding leg: `Northstar Supply LLC (Phoenix, AZ) → RTP $55,000 on 2026-12-09 → Northline account`

## 3. Data field check

| Field | Status | Note |
|---|---|---|
| Debtor name, address, account | Present | |
| Debtor and intermediary agents | Present | |
| Creditor agent | Present | |
| Creditor name and account | Present | |
| **Creditor address** | **Missing** | Blank. Needed for complete beneficiary information and screening |
| Purpose code | Present: GDDS (goods) | Conflicts with the customer's statement (Section 4) |
| Remittance information | Present: "Invoice GB-2240 electronics components" | Electronics, not freight |
| Travel Rule data ($3,000+) | Present for the originator; beneficiary address missing | |

## 4. Purpose vs. business

| Claim | Source | Status |
|---|---|---|
| Payment is for "electronic components," 500 units | Invoice GB-2240, uploaded by the customer | Asserted only. The invoice has no shipping terms, delivery address or company registration number |
| Payment is for "freight equipment for our trucks" | Customer phone call to the relationship manager | Asserted only, and **contradicts** the invoice |
| Northline buys equipment for trucks | KYB profile | **Inconsistent**: Northline is a broker and owns no fleet. Its only card is a fuel card for one company vehicle |

## 5. Counterparty research log
*Fictional findings, written to show the format.*

| Check | Source | Date | Finding | Result |
|---|---|---|---|---|
| Registration | Hong Kong Companies Registry | 2026-12-11 | Incorporated 2025-11; registered at a company-secretary address shared by many entities, including Pearl River Commerce Ltd (another beneficiary of this customer) | **Inconsistent** |
| Website / domain | Web search, WHOIS | 2026-12-11 | No website | Not found |
| Business match | Free B2B directory listing | 2026-12-11 | "Electronics, general trading"; nothing about vehicle or freight equipment | **Inconsistent** |
| Adverse media | News search: name + fraud, scam, laundering, sanctions | 2026-12-11 | No results | Not found |
| Funding party: Northstar Supply LLC | Arizona Corporation Commission; web search | 2026-12-11 | Formed 2026-09; registered-agent address; no website; no apparent link to freight | **Inconsistent** |
| Sanctions | Fernway screening system (not web research) | 2026-12-11 | No match on creditor, creditor agent or country | Clear |

## 6. Location
The customer is in New Jersey with a **US-only** expected profile. The beneficiary is in Hong Kong, the funding came from Arizona, and the beneficiary bank is in Hong Kong. None of these fit a US truckload broker. The request came from the customer's usual login and an Elizabeth, NJ IP address, so there's **no sign of account takeover**: the customer itself is sending the payment.

## 7. History and links
- **10th payment** to Golden Bay Trading Ltd since September; the previous 9 total $210,500.
- Funded by a $55,000 RTP from a new party the day before: $52,000 ÷ $55,000 = **95%** of the funding passes straight through. This is the same pattern as the 21 matches in the account review.
- Linked to open alert TM-ALT-88213, where the account review recommends a SAR.

## 8. Recommendation: **Decline the wire**, add it to the SAR review, and send customer outreach
Reason codes: TR-06, TR-07, TR-08.

- **Decline** before 16:00 ET today (approver: Senior Investigator; Payments Operations executes; BSA Officer informed, SOP 2.1). The purpose is contradicted by the customer's own statements, the beneficiary has no verifiable business that fits, the beneficiary address is missing, and the payment repeats the pass-through pattern under review. Releasing it would make it effectively unrecoverable. Under SOP 11.1, a suspicious pending payment is declined when the concern can't be resolved before the cut-off.
- **Customer outreach:** the business-purpose RFI already drafted in the account review, with one added question below. Approved by the Senior Investigator; sent by the relationship manager.
- **Add to the SAR review** for TM-ALT-88213: a new attempted transaction of $52,000 on 2026-12-10.
- **Decline notice to the customer** (SOP 12.4): "We were unable to process your wire of USD 52,000 requested on December 10. Please contact your relationship manager." No reason in monitoring terms.

**Added RFI question:** "Your wire request referenced invoice GB-2240 for electronic components, and we understand the payment is for truck equipment. Please describe the goods, how they relate to Northline's brokerage business, and provide the purchase order, shipping documents and delivery address."

**Why not hold and wait for the outreach answer?** The cut-off is today, structuring and pass-through indicators can't be cleared by a customer explanation alone (SOP 11.2), and the customer can resubmit if documents later support the payment.

## 9. SOP alignment table

| SOP section | Requirement | Status | Note |
|---|---|---|---|
| 6.1 | Rail, life-cycle stage, what can still be done | **Met** | Section 1 |
| 6.2 | Payment chain | **Met** | Section 2 |
| 6.3 | Data fields | **Met** | Creditor address missing |
| 6.4 | Purpose vs. business | **Met** | Section 4 |
| 6.5 / 8 | Counterparty research, logged | **Met** | Section 5 |
| 6.6 / 9 | Location | **Met** | Section 6 |
| 6.7 / 10 | Card authentication | **N/A** | Wire |
| 6.8 | History and links | **Met** | Section 7 |
| 11.1 / 11.2a | Decision; suspicious transaction acted on | **Met** | Decline, outreach, SAR review |
| 11.3 | Hard stops | **Met** | Sanctions screening clear; no other hard stop |
| 2.1 | Decline approved before cut-off | **Not yet evidenced** | Senior Investigator sign-off needed by 16:00 ET |
| 12.3–12.4 | Neutral outreach and decline notice | **Met** | Section 8 |

**Where the SOP is silent:** the SOP doesn't say whether a declined payment should be reported to the correspondent or beneficiary bank. I didn't recommend contacting them; the SOP owner should decide.

## 10. Decision log

```
DECISION LOG
Transaction: Pending outbound wire, USD 52,000, Northline Logistics LLC → Golden Bay Trading Ltd (HK)
Rail / life-cycle stage: Cross-border wire (SWIFT ISO 20022) / held, not released
Recommendation: Decline; customer outreach (RFI); add to SAR review for TM-ALT-88213
Reason codes: TR-06, TR-07, TR-08
Key evidence relied on: Wire message fields; invoice GB-2240; RM call note 2026-12-10; research log; account history (9 prior wires $210,500; $55,000 RTP funding 2026-12-09)
Evidence gaps: Creditor address (missing); purchase order and shipping documents (Not provided)
Hard stops checked: Sanctions [N] · Law enforcement / 314(a) [N] · Insider [N] · Altered documents [N]
SOP applied: Fernway Bank TMI-SOP-001 v1.0 (sample)
Time constraint: International wire cut-off 16:00 ET, 2026-12-11
Confidence: High. Contradictory purposes and a repeat of the documented pass-through pattern.
Human review required: Yes (approver: Senior Investigator; BSA Officer informed)
Prepared by: Claude (AI-assisted draft)    Date: 2026-12-11
Reviewed by: ________   Decision: Approve / Change to ______   Date: ______
```

---
© 2026 Rene Ike. All rights reserved. Shared for viewing and evaluation only; no reuse without written permission. See [LICENSE](../../LICENSE).
