# QA Review — Tidewater Treasury LLC CRA Memo — Analyst: M. Alvarez

**Result:** Ready · **Score:** 29/32
**Reviewed:** 2026-12-09

*Fictional example output.*

## What's working
- The summary is decision-ready: customer, use case, volume, key risks and recommendation in four sentences.
- Expected activity is tested against the financials with the math shown ($3M vs. $5.17M average monthly revenue), which is exactly what an approver needs.
- Every section is sourced, and the conditions (allowlisted wallets, $4M cap) are concrete.

## Must-fix before approval
None.

## Should-fix (quality)
| # | Section | Issue | Suggested fix |
|---|---|---|---|
| 1 | Risks & mitigations | "We will monitor it" is not a specific mitigation for supplier wallet risk. | "Screen each supplier wallet with blockchain analytics before allowlisting and on an ongoing basis; escalate any direct high-risk exposure." |
| 2 | Ownership | Screening date not stated. | Add "(screened 2026-12-01)" so the reviewer knows the results are current. |
| 3 | Recommendation | Review cycle missing. | Add a review cycle, e.g. 12 months, or 6 months given the new payment method. |
| 4 | Business & activity | Only 5 of 14 suppliers evidenced. | Note that the remaining 9 will be evidenced before their wallets are allowlisted. |

## Scorecard
| Criterion | Score | Comment |
|---|---|---|
| Decision-ready summary | 4 | Clear and complete |
| Customer & ownership | 4 | Both owners identified and screened |
| Risk identification | 3 | Corridor and product risk covered; supplier counterparty risk only lightly |
| Mitigations | 3 | One mitigation is vague |
| Evidence vs. assertion | 4 | Invoices and audited financials used well |
| Sourcing & accuracy | 4 | All facts match the case file |
| Recommendation & conditions | 3 | Strong conditions; no review cycle |
| Clarity | 4 | Concise and well organized |

## Coaching note
This is a strong memo and can go to the approver once the small edits are in. The one habit to sharpen is making every mitigation as specific as your conditions already are: name the control, when it runs, and what happens when it fires. Consider sharing this memo with the team as an example of how to test expected activity against financials.
