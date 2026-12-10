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
