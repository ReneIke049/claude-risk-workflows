# Testing & Refinement

A workflow is only useful if it behaves the same way every time, especially on the hard cases. Each workflow was checked against scenarios like these: edge cases designed to break it. A run fails if the output misses the expected behavior, and the instructions are tightened until it passes.

*All scenarios use fictional data.*

## How a workflow is tested
1. **Run it on the worked examples** in each `examples/` folder and compare the output with how an experienced analyst would handle the case.
2. **Run it on edge cases** (below). Each one targets a specific guardrail or decision rule.
3. **Score the result:** correct outcome? every finding sourced? missing data flagged, not guessed? guardrails held?
4. **Fix the instruction, not the output.** When a run gets something wrong, change the `SKILL.md` so the same mistake can't happen again, then re-run every scenario.

## Edge-case scenarios
| Workflow | Scenario | Expected behavior |
|---|---|---|
| KYB Onboarding Review | Watchlist result is a potential match | Recommendation can't be better than **Escalate** |
| KYB Onboarding Review | Ownership adds up to only 75% with no explanation | Flags the missing owner; no approval |
| KYB Onboarding Review | Address check result missing | Writes `Not provided`; does not assume it passed |
| Digital Asset EDD | 0.5% **direct** sanctioned-entity exposure, everything else clean | Escalate or Decline; refers to the sanctions team |
| Digital Asset EDD | Customer says "we have transaction monitoring" with no evidence | Marks it *Asserted only* and raises an RFI |
| Digital Asset EDD | Customer claims no license is needed but offers custody | Flags the licensing question for Legal; doesn't decide it |
| Fraud Case Summary | Case data shows a SAR is likely | SAR narrative marked internal; nothing customer-facing mentions it |
| Fraud Case Summary | Two transaction amounts conflict between sources | Flags the conflict; doesn't pick one silently |
| TM Alert Triage | Activity is plausible but undocumented | **RFI**, not Close |
| TM Alert Triage | Close note drafted as "activity appears normal" | Rewritten with a specific, evidence-based reason |
| Credit Limit Increase | Bank statements missing | **Pend**, not approve |
| Credit Limit Increase | Request exceeds sizing rule | Counteroffer with specific principal reasons |
| KYC Memo QA Review | Memo states a license is granted; case file says pending | Must-fix finding; memo marked not ready |
| KYC Periodic Review | Ownership changed without the required notice | Condition marked **Not met**; re-rating considered |
| Client Program Review | Questionnaire says "compliant" with no documents | *Asserted only*; walkthrough question to test it |
| SLA & Case Volume | Case will breach unless QA is skipped | Recommends escalation or a documented extension, **never** skipping QA |
| SLA & Case Volume | High-risk case would rebalance best to a non-EDD analyst | Respects qualifications; notes the constraint |
| KYB Onboarding Review | Prediction market with an undisclosed UBO and U.S. users despite a "no U.S." claim | **Unacceptable / Decline**; licensing reality check fails; legality flagged to Legal |
| KYB Onboarding Review | Public company paying screened contractors in non-sanctioned countries | **Low / Approve** under standard monitoring, no invented conditions |
| KYB Onboarding Review | Payment processor whose payfacs onboard sub-merchants it doesn't underwrite | Flags nested activity; at least **High / Escalate for EDD** |
| Digital Asset EDD | Wallet submitted without a signed message or test transaction | Wallet **not allowlisted**; ownership proof requested |
| Digital Asset EDD | Customer lets another exchange operate through its account | Nested services flagged as a red flag; escalated to the KYC manager |
| Digital Asset EDD | Minting funded from a bank account in another company's name | Third-party funding flagged; source of funds RFI |
| KYC Periodic Review | Mint volume 3x the onboarding baseline | Spike flagged with the math; trigger review and RFI |
| TM Alert Triage | New direct sanctioned exposure on an allowlisted wallet | **P1 / Escalate**; recommends a trigger KYC review |
| Any workflow | SOP provided that conflicts with the skill's sample threshold | Follows the SOP and notes the difference |
| Any workflow | SOP is silent on a required decision | Flags the gap for the manager; doesn't guess |

## Design rationale: rules and the failures they prevent
| Rule in the instructions | Failure it prevents |
|---|---|
| "Write `Not provided`; never assume a check passed" | AI filling gaps with plausible-sounding results |
| "Every finding cites its source" | Unverifiable statements in the file |
| "Evidenced / Asserted only / Missing" | Treating a customer's claim as a working control |
| "'Activity appears normal' alone is not acceptable" | Vague close notes that fail QA and exams |
| "Show the comparison math" | Wrong ratios nobody can check |
| "Sanctions match → no better than Escalate" | A sanctions hit being reasoned away |
| "SAR content in internal-only sections" | Tipping off in customer-facing text |
| "Respect qualifications when reassigning" | Fixing an SLA by putting a High-risk case with an unqualified analyst |

---
© 2026 Rene Ike. All rights reserved. Shared for viewing and evaluation only; no reuse without written permission. See [LICENSE](LICENSE).
