# Account Transaction Review

## The problem
When a transaction monitoring alert fires on a business account, an investigator has to pull months of transactions, compare them with what the customer said they would do, spot patterns like structuring or money passing straight through, research unfamiliar counterparties, and write it all up as a close, an escalation or a SAR. Done by hand in spreadsheets it's slow, the math is hard to check, and the write-up quality depends on who did it.

## The approach
| Step | Done by | Why |
|---|---|---|
| Profile the account: volume vs. expected, rails, cash, pass-through, counterparties, location, round amounts, card authentication | **Python script** (`scripts/txn_profile.py`) | Repeatable math with every formula shown |
| Research counterparties, trace key payments through their life cycle, assess typologies, draft the decision, RFI and SAR narrative | **Claude** (SKILL.md) | Judgment and writing, held to the SOP |
| Close, file, contact, restrict | **A person** | Decisions stay with people |

**What the script checks**
- Volume against expected activity, month by month
- Rails the customer didn't say they would use (wire, RTP, cash)
- Cash deposits just under $10,000, deposits that add up past it, and deposits spread across branches or states
- Pass-through: inbound money that leaves again within days
- New counterparties, and whether they look like individuals or businesses
- Where counterparties, merchants and branches are vs. where the customer is
- Round-dollar wires and instant payments
- Card authentication: card present or not, chip or keyed, PIN, 3DS, AVS/CVV, small test charges

## Runs on an SOP
The workflow follows your transaction monitoring SOP: its steps, thresholds, decision rules, approval authorities and deadlines. Each decision cites the SOP section, and every review ends with an SOP alignment table. A fictional sample SOP is included: [sop/sample-tm-investigations-sop.md](sop/sample-tm-investigations-sop.md). It covers:
- review steps and time frames, including SAR deadlines
- a payment life cycle reference for ACH, Fedwire, SWIFT, RTP/FedNow, card and cash
- rules for researching counterparties and merchants online
- location analysis and card authentication review
- decision rules, hard stops and no-tipping-off rules for customer contact

## Controls
- A person approves every decision; nothing is closed, filed or sent automatically.
- Every figure traces to the script or a shown calculation.
- Customer explanations stay "Asserted only" until documents support them; structuring is never closed on an explanation alone.
- Internet research uses public sources only, searches counterparties (never customer personal data), and is logged with source and date.
- Every suspicious transaction gets an action: decline (if still pending), customer outreach (fraud verification call or RFI), fraud referral or SAR recommendation.
- Outreach uses contact details on file and never mentions alerts or SARs; SAR content stays in an internal-only section.

## Time saved
In the author's own use, an alert review like this drops from lengthy manual work to a quick review.

## Examples
| Example | Scenario | Recommendation |
|---|---|---|
| [Profile](examples/sample-profile-report-C1001.md) → [Example 1](examples/sample-output-1.md) | Freight broker receiving wires from 23 new parties and structured cash, then wiring most of it to Hong Kong and the UAE within days | **Recommend SAR** with a draft narrative; **decline** the pending wire; customer outreach |
| [Profile](examples/sample-profile-report-C2002.md) → [Example 2](examples/sample-output-2.md) | Dental supplier volume spike explained by a documented new customer, plus a card-testing pattern the alert didn't catch | **Close and update profile**; **refer card to Fraud Ops** |

Input files: [sample-transactions.csv](examples/sample-transactions.csv) and [sample-customer-profiles.json](examples/sample-customer-profiles.json). Single transactions from both cases are analyzed in the [transaction-deep-dive](../transaction-deep-dive/) workflow.

## How to run
```
cd scripts
python3 txn_profile.py --transactions ../examples/sample-transactions.csv \
    --profiles ../examples/sample-customer-profiles.json \
    --thresholds thresholds.json --customer C1001 \
    --report ../examples/sample-profile-report-C1001.md
```
Python 3.8+, standard library only.

All names, businesses, accounts and figures are fictional.

---
© 2026 Rene Ike. All rights reserved. Shared for viewing and evaluation only; no reuse without written permission. See [LICENSE](../LICENSE).
