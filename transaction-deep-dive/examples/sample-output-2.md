# Sample Output 2: Deep Dive, Keyed Card Purchase at TechZone Electronics Outlet (USD 3,960)

*All names, businesses, cards, devices and figures are fictional. Research findings are written to show the format; they are not real search results. Prepared 2026-12-11. **SOP applied: Fernway Bank TMI-SOP-001 v1.0** ([sample SOP](../../account-transaction-review/sop/sample-tm-investigations-sop.md)).*

> **SAME-DAY ACTION: card fraud referral (SOP 3 and 10.1).**

## 1. Snapshot and life-cycle stage

| Field | Value |
|---|---|
| Transaction | T00595, business debit card ending 4417 |
| Customer | Bright Path Dental Supply Inc (C2002), Columbus, OH |
| Merchant | TechZone Electronics Outlet, Miami, FL (MCC 5732) |
| Amount | USD 3,960.00 |
| **Status** | Authorized 2026-11-25, **cleared and settled 2026-11-26** |

**Where it is in the life cycle:** authorized → cleared → settled → **dispute window open**. It's too late to decline this transaction. What can still be done: **block the card**, **decline any further authorizations with the same pattern**, **verify with the customer**, and **file a fraud dispute** within network time frames (generally up to 120 days from the transaction for most reason codes; Fraud Operations to confirm the exact code and deadline). The card is still open, so the risk of more fraudulent charges is live.

## 2. Payment chain
`Card ending 4417 (cardholder: Bright Path office manager, Columbus, OH) → TechZone Electronics Outlet (Miami, FL, MCC 5732) → Coastal Merchant Services (acquirer) → Visa → Fernway Bank (issuer)`

## 3. Card authentication

| Field | T00595 | Customer's usual pattern |
|---|---|---|
| Card present? | **No** | Card present for all in-store purchases |
| Entry mode | **Keyed** (manual) | Chip or contactless |
| Cardholder verification | **None** | PIN or device (36 of 36) |
| 3DS | **Not used** | Online: 3DS authenticated every time |
| AVS | **No match** (ZIP 33139 vs. 43215 on file) | Match |
| CVV | **Not provided** | Match |

**Test charges before it:** $1.00 (QuickDonate Online, MCC 8398) and $4.99 (StreamBox Media) late on 2026-11-24, both card-not-present, no 3DS, AVS no match. Tiny charges at low-friction merchants just before a large purchase are a classic **card-testing** pattern: confirming the stolen card details work.

**What it means for liability:** the transaction had no chip, PIN, 3DS or CVV. That weakens the merchant's position in a fraud dispute. Fraud Operations decides the dispute under network rules.

## 4. Location: merchant vs. customer
- Customer, cardholder and every card-present purchase for six months: **Columbus, OH**.
- **Impossible travel:** at 12:31 ET on 2026-11-25 the physical card was used with chip and PIN at Panera Bread in Columbus (T00594, $174.81). At 13:42 ET, 71 minutes later, it was keyed in at a merchant in Miami, about 1,000 miles away. The card was in Ohio, so the Miami transaction used **card details**, not the card.
- The test charges billed through Wilmington, DE merchants with a Miami billing ZIP, which also doesn't match the customer.

## 5. Merchant research log
*Fictional findings, written to show the format.*

| Check | Source | Date | Finding | Result |
|---|---|---|---|---|
| Registration | Florida Division of Corporations | 2026-12-11 | Active LLC formed 2021, Miami | Verified (exists) |
| Business match / MCC | Merchant website; MCC 5732 | 2026-12-11 | Sells phones, laptops and gaming consoles; MCC fits the merchant but not the customer's business | **Inconsistent with the customer** |
| Reviews / complaints | Online reviews | 2026-12-11 | Several reviews mention phone orders paid by card for pickup by a third party | Noted: fits a keyed, card-not-present pattern |
| Adverse media | News search | 2026-12-11 | No results | Not found |

The merchant appears to be a real store. The concern is the use of Bright Path's card details there, not the merchant.

## 6. History and links
- First ever transaction with this merchant, in this state and with this MCC.
- Preceded by two first-time test charges about 15 hours earlier.
- No other keyed or no-3DS transactions on the card in six months.

## 7. Recommendation: **Refer to Fraud Operations today**, with customer outreach, card block and dispute
Reason code: TR-09. The authentication data, test charges and impossible travel all point to **compromised card details**, not customer wrongdoing. No SAR is recommended from this review; Fraud Operations can report under its own procedures if needed.

Actions, all for Fraud Operations Lead approval (SOP 2.1):
1. **Customer outreach: fraud verification call** today to Bright Path's phone number **on file** (SOP 12.1), never a number from any transaction. Suggested script below.
2. **Block card ending 4417 and reissue it.**
3. **Decline** any further keyed or no-3DS card-not-present authorizations on the card until the block is in place (SOP 10.1).
4. **File a fraud dispute** on T00595 ($3,960), and on T00590 and T00591 ($5.99) if the customer confirms they weren't theirs.
5. Ask the customer where the card details may have been exposed (recent online orders, shared card numbers), without speculating.

**Verification call script (neutral):**
> "This is Fernway Bank calling about your business debit card ending 4417. We'd like to confirm some recent transactions. Did you or anyone at your business make these purchases: $1.00 at QuickDonate Online and $4.99 at StreamBox Media on November 24, and $3,960 at TechZone Electronics Outlet in Miami on November 25?"

## 8. SOP alignment table

| SOP section | Requirement | Status | Note |
|---|---|---|---|
| 6.1 | Rail, life-cycle stage, what can still be done | **Met** | Settled; block, decline future, dispute |
| 6.2 | Payment chain | **Met** | |
| 6.3 | Data fields | **Met** | Card authentication fields complete |
| 6.5 / 8 | Merchant research logged | **Met** | |
| 6.6 / 9 | Location, including impossible travel | **Met** | 71 minutes, about 1,000 miles |
| 6.7 / 10 | Card authentication review | **Met** | Section 3 |
| 6.8 | History and links | **Met** | |
| 10.1 / 3 | Fraud referral same business day | **Not yet evidenced** | Fraud Operations Lead to act today |
| 11.2a | Suspicious transaction acted on | **Met** | Outreach, block, decline future, dispute |
| 12.1 | Verification call to number on file | **Met** | Script in Section 7 |

**Where the SOP is silent:** the SOP doesn't set a deadline for filing the fraud dispute after a referral. I suggest the SOP owner add one, inside the network time frame.

## 9. Decision log

```
DECISION LOG
Transaction: T00595, USD 3,960.00, card ending 4417 → TechZone Electronics Outlet (Miami, FL)
Rail / life-cycle stage: Card (Visa debit) / settled 2026-11-26, dispute window open
Recommendation: Refer to Fraud Operations
Actions: Outreach (fraud verification call) · Block and reissue card · Decline further keyed/no-3DS CNP authorizations · Dispute T00595 (and T00590, T00591 if confirmed)
Reason codes: TR-09
Key evidence relied on: Authorization data (keyed, no CVM, no 3DS, AVS no match, CVV not provided); test charges T00590, T00591; chip-and-PIN use in Columbus 71 minutes earlier (T00594); six-month card pattern
Evidence gaps: Customer confirmation (pending call)
Hard stops checked: Sanctions [N] · Law enforcement / 314(a) [N] · Insider [N] · Altered documents [N]
SOP applied: Fernway Bank TMI-SOP-001 v1.0 (sample)
Time constraint: Same-day fraud referral; dispute within network time frame
Confidence: High. Authentication data and impossible travel are unambiguous.
Human review required: Yes (approver: Fraud Operations Lead)
Prepared by: Claude (AI-assisted draft)    Date: 2026-12-11
Reviewed by: ________   Decision: Approve / Change to ______   Date: ______
```

---
© 2026 Rene Ike. All rights reserved. Shared for viewing and evaluation only; no reuse without written permission. See [LICENSE](../../LICENSE).
