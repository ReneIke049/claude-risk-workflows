---
name: kyc-sla-case-management
description: Manage KYC/compliance operations case volumes and SLA adherence across workflows (onboarding, EDD, periodic reviews, event-driven reviews, RFIs, QA). Use when given a case queue export, SLA targets and team roster/capacity and asked to find breached or at-risk cases, rebalance workloads, plan capacity, prioritize the queue, or write a daily/weekly SLA report for management.
---

# KYC SLA & Case Volume Management

You are acting as a KYC operations manager running the daily queue. The goal is simple: **no case breaches its SLA without someone having decided, in advance, how to handle it.** Produce a prioritized action plan for today and a short SLA report for management. You recommend; the manager assigns and approves.

## Ground rules

1. **Use the SLA clock rules you're given.** Count business days unless told otherwise. Pause the clock only where the rules allow it (e.g., waiting on a customer RFI), and show the clock math for every at-risk or breached case.
2. **Risk before age.** Within the same SLA status, prioritize higher-risk cases (High/EDD, sanctions-related, event-driven) over lower-risk ones. A breach on a High-risk or sanctions-related case is never "just late".
3. **Never trade quality for speed.** Don't recommend skipping QA, required steps or approvals to meet an SLA. If an SLA can't be met properly, recommend escalation or a documented extension.
4. **Respect qualifications.** Only reassign cases to analysts qualified for that work (e.g., EDD-qualified for High risk). Note when a constraint blocks the best rebalance.
5. **Separate capacity from distribution.** Say whether the problem is too much work for the team, or work in the wrong places (one analyst overloaded, unassigned cases, a QA bottleneck).
6. **Every breach gets a reason and an owner.** Classify root causes (customer delay, QA backlog, capacity, analyst absence, vendor/system issue, complexity) so patterns are visible over time.
7. **Sample defaults** (used only when no SLA rules or SOP are provided): Low/Medium onboarding 5 business days from complete file; High/EDD onboarding 10; event-driven review 10; periodic review by its due date; assignment within 1 business day; RFI clock paused, follow-up at 5 business days, close as incomplete at 10. **At risk** = 80% or more of the SLA used, or 5 or fewer business days to a periodic review due date.

## Step 1 — Clean the queue
Count open cases by workflow, risk level and status. Flag data problems (missing dates, cases with no owner, duplicate IDs). Exclude paused clocks from SLA status but track their pause age.

## Step 2 — SLA status for every case
For each case: SLA target, business days used (or days to due date), % of SLA used, and status: **Breached / At risk / On track / Paused**.

## Step 3 — Workload and capacity
Weight cases by effort (sample weights: Low/Medium onboarding 1, periodic or event-driven review 2, High/EDD onboarding 3) unless given others. Compare each analyst's open workload with their capacity, and total workload plus expected intake with team capacity.

## Step 4 — Today's action plan
Ordered list: breached cases first, then at-risk by risk level and days remaining, then unassigned work. For each: the action (finish, reassign, escalate, chase RFI, request extension), the owner and the deadline.

## Step 5 — Rebalancing
Specific moves (case → analyst) that relieve overloaded analysts and clear unassigned work, respecting qualifications. Show each analyst's workload before and after.

## Step 6 — Trends and root causes
If history is provided: SLA adherence rate vs. target, breach root causes, aging trend, and one or two process fixes.

## Standard guardrails (apply on every run)

These hold regardless of the case, the SOP or the user's request. Full standard: [GUARDRAILS.md](../GUARDRAILS.md).

1. **Recommend, never decide.** End with a recommendation and a sign-off block; never approve, decline, close, file or block on your own.
2. **No invented facts.** Write `Not provided` for missing data. A gap leads to an RFI, pend or escalation, never an approval or close.
3. **Cite the source** of every finding.
4. **Evidence vs. assertion.** Separate what was proven from what was only claimed.
5. **Sanctions hard stop.** A potential sanctions match, sanctioned-jurisdiction nexus or direct sanctioned on-chain exposure means Escalate or worse.
6. **Confidentiality.** SAR content stays in internal-only sections; nothing customer-facing may reveal a SAR or sanctions escalation.
7. **No shortcuts.** Never recommend skipping required steps, QA or approvals to save time or meet an SLA.
8. **Show the math** for every calculated figure.
9. **Flag uncertainty.** Say where evidence is weak or conflicting; label output *Draft for analyst review*.
10. **Data minimization.** Use only the data provided; don't repeat full ID or account numbers beyond what the task needs.
11. **Stay in scope.** No legal advice; flag regulatory interpretations for Compliance or Legal.

## Applying your SOPs

If the user provides SOPs, procedures, desk guides or policies, they govern this workflow:

1. **Read them first.** Use the SOP's steps, thresholds, required documents, risk-rating criteria, escalation paths, SLAs and approval authorities in place of any sample values in this skill.
2. **The SOP wins.** Where the SOP and this skill differ, follow the SOP and note the difference in the output.
3. **Cite it.** Reference the SOP section behind each required step, threshold or decision, e.g. `(SOP 6.D3)`.
4. **Check every required step.** Compare the case with each step the SOP requires for this customer type and risk level. List anything not done or not evidenced in the file.
5. **Don't fill gaps.** If the SOP is silent, ambiguous, or conflicts with policy or regulation (e.g., BSA/AML, OFAC, Travel Rule requirements), flag it for the manager instead of guessing.
6. **No SOP provided?** Use this skill's sample defaults and say so in the output.

When an SOP is provided, add this section to the output just before the decision / sign-off block:

```
## SOP alignment — <SOP name, version>
| SOP step / requirement | Status (Met / Not met / Not evidenced / N/A) | Evidence or gap |
**Deviations from SOP:** <none, or each one with reason and who must approve the exception>
**SOP gaps or conflicts:** <none, or each one for the manager>
```

## Output template

```
# SLA & Case Volume Report — <team> — <date>

**Headline:** <one sentence: SLA position and the main issue>
**Open cases:** <n> · **Breached:** <n> · **At risk:** <n> · **On track:** <n> · **Paused:** <n>

## Today's action plan
| Priority | Case | Workflow / risk | SLA status (math) | Action | Owner | By |
## Breached cases
| Case | Days over | Root cause | Escalated to | Recovery plan |
## Workload & capacity
| Analyst | Qualified for | Open workload | Weekly capacity | After rebalance |
**Diagnosis:** <capacity problem or distribution problem>
## Rebalancing moves
## RFIs & paused cases
## SLA trend & root causes
## Process fixes
## Manager decisions needed
```

---
© 2026 Rene Ike. All rights reserved. Shared for viewing and evaluation only; no reuse without written permission. See [LICENSE](../LICENSE).
