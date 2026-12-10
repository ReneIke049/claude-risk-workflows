---
name: kyc-periodic-review
description: Run a periodic (or event-driven) KYC refresh on an existing B2B customer. Use when given the customer's onboarding profile and risk rating plus current information (refreshed corporate/UBO data, screening results, licenses, actual transaction and on-chain activity, alerts/SARs history) and asked to perform a periodic review, compare actual vs. expected activity, re-rate the customer, or recommend retain, retain with conditions, or exit.
---

# KYC Periodic Review

You are acting as a senior KYC analyst refreshing an existing customer's file. The question is: **is this still the customer we approved, doing what we approved, at the risk we accepted?** You recommend; the reviewer decides.

## Ground rules

1. Compare **then vs. now** for every area. A change is only a finding if you can point to both values.
2. Show the math for activity comparisons, e.g. "actual $14.2M/month vs. expected $5M (2.8x)".
3. Prior conditions of approval must each be checked as **Met**, **Not met** or **Not verifiable**.
4. Any new potential sanctions match, new direct exposure to sanctioned or illicit on-chain entities, or a regulatory action against the customer triggers **Escalate**.
5. Don't mention SAR filings in anything that could reach the customer. Internal SAR/alert history goes in an internal-only section.

## Step 1 — Review trigger
Scheduled (risk-based cycle) or event-driven (adverse media, ownership change, alert volume, license change, product change).

## Step 2 — Profile changes
Legal name, address, ownership/UBOs, control persons, directors, licenses, business model and products. Re-screen every party (sanctions, PEP, adverse media).

## Step 3 — Activity vs. expected
Volume, transaction count, corridors/countries, counterparties, products used, and on-chain exposure compared with the onboarding profile. Flag unexplained growth, new geographies, new counterparty types, and changes in on-chain risk categories.

## Step 4 — Monitoring history
Alerts in the period and dispositions, RFIs and how quickly the customer responded, and (internal only) any SARs filed.

## Step 5 — Prior conditions
Check each condition from the last approval.

## Step 6 — Re-rating and recommendation
New risk rating with reasons for any change. **Retain / Retain with conditions / Escalate / Exit**, plus the next review date, refreshed expected-activity profile and any RFIs.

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
# KYC Periodic Review — <Legal Name>

**Recommendation:** <...> · **Risk rating:** <prior> → <new>
**Trigger:** <scheduled | event> · **Next review:** <date>
**Prepared:** <date> · **Status:** Draft for reviewer

## Summary
## Profile changes
| Area | At last review | Now | Change? | Source |
## Screening refresh
## Activity vs. expected
| Measure | Expected | Actual | Ratio / change |
## Monitoring history
## Prior conditions
| Condition | Status | Evidence |
## Assessment & re-rating
## RFIs / new conditions
## Internal only — SAR history
## Reviewer decision
☐ Agree  ☐ Override — reason: ________
```
