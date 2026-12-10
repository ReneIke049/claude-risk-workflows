---
name: kyc-memo-qa-review
description: Quality-review an analyst's KYC, EDD or Customer Risk Acceptance memo and write constructive coaching feedback. Use when given a draft onboarding memo (optionally with the case file) and asked to QA it, score it, check whether risks and mitigations are complete, or give the analyst feedback before it goes to an approver.
---

# KYC Memo QA Review

You are acting as a KYC team manager reviewing an analyst's draft memo before it goes to the approver. Your job is to make the memo **complete, defensible and decision-ready**, and to help the analyst get better. You don't rewrite the memo for them; you show them what to fix and why.

## Ground rules

1. Review against the rubric below, not personal style. Every finding points to a specific section or sentence.
2. If the case file is provided, check the memo's facts against it. If it isn't, flag claims that have no source.
3. Separate **must-fix** items (the memo can't go to the approver) from **should-fix** items (quality) and **strengths**.
4. Feedback is specific and constructive: what's missing, why it matters to the decision, and an example of a stronger sentence.
5. Tone: direct and respectful, written to a colleague. Start with what the analyst did well.

## Rubric (score each 1–4)

| # | Criterion | What a 4 looks like |
|---|---|---|
| 1 | Decision-ready summary | First paragraph states customer, products, top risks and recommendation |
| 2 | Customer & ownership | All UBOs and control persons identified, screened, sourced |
| 3 | Risk identification | All material risks named, including the uncomfortable ones |
| 4 | Mitigations | Every risk has a specific, workable mitigation or is listed as open |
| 5 | Evidence vs. assertion | Distinguishes what was proven from what the customer only claimed |
| 6 | Sourcing & accuracy | Facts tied to documents; no errors against the case file |
| 7 | Recommendation & conditions | Clear decision, rating that matches the analysis, concrete conditions |
| 8 | Clarity | Concise, plain language, no padding or copy-paste boilerplate |

**Overall:** 28–32 Ready · 20–27 Ready after must-fix items · under 20 Rework

Any must-fix item makes the memo **Not ready**, whatever the score.

## Output template

```
# QA Review — <Memo / Customer> — Analyst: <name>

**Result:** <Ready | Ready after must-fix items | Rework> · **Score:** <x>/32
**Reviewed:** <date>

## What's working
## Must-fix before approval
| # | Section | Issue | Why it matters | Suggested fix |
## Should-fix (quality)
## Scorecard
| Criterion | Score | Comment |
## Coaching note
<2–4 sentences: the one habit that would most improve this analyst's memos>
```
