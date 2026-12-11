# Chargeback & Dispute Response

## The problem
Disputes teams at payments platforms work every chargeback against a deadline. For each one an analyst has to work out what the reason code actually requires, chase the merchant for evidence, decide whether the case is worth fighting, write a rebuttal and explain the outcome to the merchant. Done by hand, quality varies from analyst to analyst, decisions are hard to audit and merchants rarely get advice that stops the next dispute.

For appointment-based businesses (salons, spas, medspas) the evidence is specific: booking records, check-in logs, cancellation policies accepted at booking and package terms. Medspa evidence also brings a data-minimization problem, because treatment records can hold health information that should never go into a rebuttal.

## The approach
The workflow turns one chargeback into a decision package a reviewer can approve in minutes:

1. **Case snapshot** with the days left to respond calculated and urgent cases flagged
2. **Classification**: reason code → category → what the merchant has to prove
3. **Evidence matrix**: each required element marked Evidenced / Asserted only / Missing, with its source
4. **Strength rating** (Strong / Moderate / Weak) based on the evidence, not a made-up win percentage
5. **Recommendation**: Fight, Fight (partial), Accept or Escalate, with decision reason codes
6. **Draft rebuttal** with numbered exhibits (when fighting)
7. **Merchant prevention note**: specific changes to stop the next dispute
8. **Decision log** for audit and QA, with a human sign-off block

## Controls
- A person approves every response; nothing is submitted automatically.
- Evidence is cited, never created or edited.
- Hard stops send merchant fraud signals and altered evidence to Risk instead of fighting.
- Medspa evidence is limited to the minimum necessary (no treatment notes or photos).
- An Accept reminds the reviewer not to refund on top of the chargeback.
- When a disputes SOP is provided, it replaces the sample defaults and every step is checked against it.

## Time saved
In the author's own use, building a dispute package like this by hand takes roughly 30 minutes; with the workflow, review takes roughly 5. That is an illustrative estimate, not a measured benchmark.

## Examples
| Example | Scenario | Recommendation |
|---|---|---|
| [Example 1](examples/sample-input-1.md) → [output](examples/sample-output-1.md) | Medspa, Visa 13.1: client says a prepaid 3-session laser package was never provided | **Fight** |
| [Example 2](examples/sample-input-2.md) → [output](examples/sample-output-2.md) | Salon, Visa 13.6: owner promised a refund by text and never processed it | **Accept** |
| [Example 3](examples/sample-input-3.md) → [output](examples/sample-output-3.md) | Salon, Visa 10.4 card-absent fraud, **run against the sample SOP**: Compelling Evidence 3.0 test, approval routing and SOP alignment table | **Fight** (pending Disputes Lead approval) |

## Sample SOP
[sop/sample-disputes-sop.md](sop/sample-disputes-sop.md) is a fictional PayFac's dispute procedure, mapped to public Visa and Mastercard rules: response timeframes, evidence requirements by reason code, Visa Compelling Evidence 3.0, fight/accept rules, approval limits by amount, health-data minimization, Risk referral triggers and QA. Give the workflow your own SOP and it will follow yours instead.

All names, businesses, cards and figures are fictional.
