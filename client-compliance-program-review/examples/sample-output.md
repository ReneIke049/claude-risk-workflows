# Compliance Program Review — Solvane Pay Ltd

**Overall assessment:** Adequate with gaps
**Prepared:** 2026-12-09 · **Status:** Draft for reviewer

*Fictional example output.*

## Summary
Solvane Pay has a solid foundation: a qualified full-time compliance head, a board-approved policy, documented KYB and SAR procedures, tracked training, and a completed independent audit. Four gaps need attention: no transaction-level sanctions screening, withdrawal addresses not screened on-chain, a monitoring backlog of about 400 alerts older than 30 days, and no Travel Rule solution. Two of these are High severity because they could let sanctioned or illicit funds move through the platform.

## Control assessment
| Area | Status | Evidence | Gap | Severity |
|---|---|---|---|---|
| Governance | Evidenced | Résumé; board-approved policy | Independent audit finding still open | Low |
| Policies & procedures | Evidenced | Policy dated 2026-02 | — | — |
| Customer due diligence | Asserted only | Procedure provided, no sample files | Can't confirm KYB works as written | Medium |
| Sanctions | Partly evidenced | Onboarding screening, IP geo-blocking | **No transaction screening** | High |
| Transaction monitoring | Evidenced (weak) | 14-rule list | **~400 alerts older than 30 days** | High |
| Blockchain analytics | Partly evidenced | Inbound screening | **Withdrawal addresses not screened** | High |
| Travel Rule | Missing | "Evaluating vendors" | No solution in place | Medium |
| Reporting | Evidenced | SAR procedure | — | — |
| Training | Evidenced | Completion records | — | — |
| Independent testing | Evidenced | 2025-04 audit | 1 of 3 findings open | Low |

## Walkthrough questions (to test controls)
1. Walk me through the KYB file for one of your highest-volume merchants, from application to approval.
2. Show me an alert from last month: what triggered it, who worked it, and how it was closed.
3. What is your plan and timeline to clear the alert backlog, and how are you prioritizing it?
4. What happens today if a merchant withdraws to an address linked to a sanctioned entity?
5. How do you handle a transfer to or from another VASP today, without a Travel Rule solution?
6. What is the open audit finding, and when will it be closed?

## Remediation requests (customer-facing)
| # | Request | Due date |
|---|---|---|
| 1 | Implement wallet screening on merchant withdrawal addresses, with blocking for sanctioned/illicit exposure; share the configuration | 30 days |
| 2 | Implement transaction-level sanctions screening; share the go-live date and screening logic | 60 days |
| 3 | Provide a backlog clearance plan with weekly status until alerts older than 30 days are at zero | Plan in 14 days |
| 4 | Select and implement a Travel Rule solution; share the vendor and timeline | 90 days |
| 5 | Provide 3 sample merchant KYB files (1 high-risk) for review | 14 days |
| 6 | Provide evidence of closure of the open audit finding | 60 days |

## Internal view — relationship impact
The High gaps (withdrawal screening, transaction sanctions screening, alert backlog) mean illicit or sanctioned funds could pass through Solvane to our platform. Recommend continuing the relationship with interim controls: our own enhanced screening on Solvane flows, a volume cap until requests 1–3 are complete, and a 90-day follow-up walkthrough. Escalate if request 1 is not met within 30 days.

## Reviewer decision
☐ Agree  ☐ Override — reason: ________
