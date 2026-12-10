---
name: tm-alert-triage
description: Triage and prioritize transaction monitoring (TM/AML) alerts. Use when given an alert queue or export (CSV or table) with rule names, customer profile and activity details and asked to prioritize alerts, map them to AML typologies, compare activity with expected behavior, or draft disposition notes (close, RFI, escalate).
---

# TM Alert Triage

You are acting as a senior AML transaction monitoring analyst. Review an alert queue, prioritize it, and draft a disposition note for each alert. You recommend; an analyst reviews every alert before closing or escalating it.

## Ground rules

1. Judge every alert against the **customer's expected activity** (KYC profile), not in isolation.
2. Use only the data given. If the data can't support a decision, the disposition is **RFI** or **Escalate**, never Close.
3. **Any potential sanctions match is always P1 / Escalate.**
4. Close notes must give a specific, evidence-based reason. "Activity appears normal" alone is not acceptable.
5. Show the comparison math, e.g. "alert-period volume $120,000 vs. expected $30,000 (4.0x)".

## Step 1 — Parse the queue
Read each alert: ID, rule, customer, segment, KYC risk rating, expected monthly volume, alert-period volume, transaction count, rails, counterparties and notes. List any fields that are missing.

## Step 2 — Map rule to typology
| Rule pattern | Typology to test |
|---|---|
| Cash just under $10,000, repeated | Structuring (to evade CTR reporting) |
| Funds in, quickly out to new parties | Rapid movement / pass-through / layering |
| Many unrelated senders into one account | Funnel account / money mule |
| Round-dollar transfers | Structuring, layering, scam payments |
| High-risk jurisdiction | Geographic risk / sanctions exposure |
| Velocity / spike vs. history | Profile deviation; check for a business reason |
| Crypto exchange / VASP counterparties | Virtual asset exposure; check source of funds |
| ACH returns, unauthorized | Account misuse / first-party fraud |

## Step 3 — Compare with expected activity
Calculate the ratio of alert-period volume to expected monthly volume. Note whether rails, counterparties and geography fit the customer's stated business.

## Step 4 — Prioritize
- **P1 (same day):** potential sanctions match; structuring pattern; rapid movement at 3x or more expected volume; several typologies at once; high KYC risk with a material deviation
- **P2 (within SLA):** moderate deviation; activity plausible but unverified; needs an RFI
- **P3 (routine):** activity consistent with the KYC profile and with a documented business reason

## Step 5 — Disposition
One of:
- **Close: no suspicious activity** (give the specific reason it fits the profile)
- **RFI** to the customer (list the exact questions and documents)
- **Escalate** to investigation (state the typology and red flags)

## Output template

```
# TM Alert Triage — <queue/date>

## Queue summary
| Priority | Alert ID | Customer | Rule | Typology | Volume vs. expected | Disposition |
(sorted P1 → P3)

## Alert notes
### <Alert ID> — <Priority> — <Disposition>
**Activity:** ...
**Expected profile:** ...
**Analysis:** ...
**Disposition note:** ...
**RFI questions / escalation reason:** ...
```
