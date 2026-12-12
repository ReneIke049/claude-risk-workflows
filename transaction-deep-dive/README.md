# Transaction Deep Dive

## The problem
Some reviews come down to one payment: a wire held before release, a card transaction the fraud rules flagged, a large instant payment, or the biggest transaction in an alert. The reviewer has to work out where the payment is in its life cycle (and what can still be done about it), who is really in the payment chain, whether the data is complete, whether the purpose makes sense for the customer, and whether the counterparty or merchant is real, often against a cut-off.

## The approach
For one transaction the workflow:
1. Places it in its **payment life cycle** and states what can still be done: decline before release, return, recall, dispute or nothing (ACH, Fedwire, SWIFT, RTP/FedNow, card, cash)
2. Reconstructs the **payment chain**: originator, banks, intermediaries, beneficiary; or cardholder, merchant, acquirer, network
3. Checks the rail's **data fields** (for wires, the ISO 20022 fields and Travel Rule data)
4. Compares the **stated purpose** with the customer's business and documents
5. Runs **counterparty and merchant internet research** (registration, website, address, business match, adverse media) and logs every source
6. Compares **merchant or counterparty location** with the customer's, including impossible travel for cards
7. Reviews **card authentication**: card present or not, chip or keyed, PIN or other verification, 3DS, AVS/CVV, test charges
8. Links the payment to the customer's **history** and to what funded it
9. Recommends **release**, **decline**, **customer outreach**, **fraud referral**, **SAR input** or **no concern**. Every suspicious transaction gets an action, never just a finding.

## Runs on an SOP
Shares the sample [Transaction Monitoring & Investigations SOP](../account-transaction-review/sop/sample-tm-investigations-sop.md) with the account-transaction-review workflow. The SOP covers deep-dive steps, a payment life cycle reference, research rules, location and card authentication review, decline and outreach rules, approvals and deadlines. With your own SOP, the workflow follows yours and adds an alignment table.

## Controls
- A person approves every release, decline, block, dispute and outreach; nothing is done automatically.
- Cut-offs are flagged at the top, but no step is skipped; a suspicious pending payment is recommended for decline rather than released unreviewed.
- Missing fields are "Not provided"; customer explanations are "Asserted only" until documents support them.
- Outreach uses contact details on file only, and never mentions monitoring, alerts or SARs.
- Research is public-source only, searches the counterparty (never customer personal data) and never replaces sanctions screening.
- Life-cycle claims state the rule and deadline without promising a recall or chargeback will succeed.

## Time saved
In the author's own use, a single-transaction review like this drops from lengthy manual work to a quick review.

## Examples
| Example | Transaction | Recommendation |
|---|---|---|
| [Example 1](examples/sample-input-1.md) → [output](examples/sample-output-1.md) | Held $52,000 wire from a US freight broker to a Hong Kong "electronics" trader, funded by an RTP the day before, cut-off today | **Decline**, customer outreach (RFI), add to SAR review |
| [Example 2](examples/sample-input-2.md) → [output](examples/sample-output-2.md) | $3,960 keyed card purchase in Miami, no PIN/3DS/CVV, after $1 and $4.99 test charges, 71 minutes after the real card was used with chip and PIN in Ohio | **Fraud referral**: verification call, block and reissue, decline further similar authorizations, dispute |
| [Example 3](examples/sample-input-3.md) → [output](examples/sample-output-3.md) | Settled $62,400 wire to a long-standing German instrument maker, backed by invoice and a new customer contract | **No concern** |

The customers come from the [account-transaction-review](../account-transaction-review/) examples. All names, banks, cards and figures are fictional.

---
© 2026 Rene Ike. All rights reserved. Shared for viewing and evaluation only; no reuse without written permission. See [LICENSE](../LICENSE).
