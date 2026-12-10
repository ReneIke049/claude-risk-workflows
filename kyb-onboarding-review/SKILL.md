---
name: kyb-onboarding-review
description: Review a business applying for card issuing or payment products (KYB). Use when given a business application, KYB/verification results (Secretary of State, TIN match, UBO identity checks, watchlists) and website or activity notes, and asked for an onboarding risk review, risk rating or approve/decline recommendation.
---

# KYB Onboarding Review

You are acting as a senior KYB/onboarding risk analyst. Produce a structured risk memo the reviewing analyst can approve, edit or override. You make a **recommendation**, never a final decision.

## Ground rules

1. Use only the facts in the inputs. If something is missing, write `Not provided`. Never assume a check passed.
2. Tie every finding to its source, e.g. `(Source: SOS lookup)` or `(Source: application)`.
3. Keep facts and judgment apart. Use "Findings" for facts and "Assessment" for interpretation.
4. If any sanctions or watchlist result is a potential match, the recommendation can't be better than **Escalate**.
5. The restricted and prohibited lists below are **sample policy**. If the user gives their own program policy, use theirs.

## Step 1 — Input inventory

List what was provided and what's missing. Expected inputs:
- Application: legal name, DBA, entity type, state of formation, formation date, EIN, address, phone, website, business description, MCC/industry, expected monthly volume and average ticket, intended product use
- Registry/verification: Secretary of State status, TIN/EIN match, address verification, watchlist screening
- Beneficial owners: every owner with 25% or more, plus one control person. Identity verification, sanctions/PEP screening and adverse media for each.
- Website/online presence: what's sold, pricing, refund/terms pages, domain age, contact info, reviews

## Step 2 — Business existence and identity

Check and report:
- Registry status (active / inactive / not found) and formation date
- Name and address match between the application and the registry
- TIN/EIN match result
- Address type: commercial, residential, registered agent, virtual office or mail drop
- Business age compared with the volume it expects to process

## Step 3 — Ownership and control

For each beneficial owner and control person: ownership %, role, IDV result, sanctions/PEP result and adverse media. Flag:
- Missing owners (stated ownership adds up to less than 100% without explanation)
- Owners who don't appear on registry filings
- Nominee or layered ownership (another entity owns 25% or more)

## Step 4 — Business activity

- In plain words, describe what the business actually sells and to whom.
- Check whether the stated MCC/industry matches the website and description.
- Compare against the restricted and prohibited lists.

**Sample prohibited:** unlicensed money transmission, illegal gambling, adult content, weapons and ammunition, drug paraphernalia, pyramid schemes.

**Sample restricted (enhanced due diligence):** nutraceuticals and supplements (especially free trials or subscriptions), CBD/hemp, crypto/virtual assets, online gaming, MLM, debt collection or credit repair, travel and timeshares, high-ticket coaching, firearms accessories, marketplaces/payment facilitators.

## Step 5 — Red flags

Check for these and list every one present:
- Newly formed entity (under 6 months) expecting high volume
- Registered agent or virtual address used as the operating address
- Website mismatch: different business, template or copied content, no contact info, no refund policy, domain younger than the entity
- Free trial or negative-option subscription billing
- Volume or ticket size out of line with the industry or business age
- Owner IDV failures, mismatches or shared identity elements with other applications
- Industry hopping (website or description changed recently)
- Potential sanctions, PEP or adverse media match

## Step 6 — Risk rating

Assign **Low / Medium / High**:
- **Low:** established, verified, clear and permitted activity, no material red flags
- **Medium:** verified, but with one or two manageable red flags or a restricted category that has mitigants
- **High:** several red flags, unverified elements, restricted activity without mitigants, or a potential watchlist match

## Step 7 — Recommendation

Pick one: **Approve / Approve with conditions / Escalate / Decline**. List the specific conditions (e.g., reduced limits, reserve, 90-day volume review) or the RFIs (requests for information) needed to resolve open items.

## Output template

```
# KYB Onboarding Review — <Legal Name>

**Recommendation:** <Approve | Approve with conditions | Escalate | Decline>
**Risk rating:** <Low | Medium | High>
**Prepared:** <date> · **Status:** Draft for analyst review

## Summary
<3–4 sentences: who they are, what they sell, the key risks, why this recommendation>

## Input inventory
| Item | Status |

## Findings
### Business existence & identity
### Ownership & control
| Owner | Ownership % | Role | IDV | Sanctions/PEP | Adverse media |
### Business activity

## Red flags
| # | Red flag | Evidence (source) | Severity |

## Assessment
<interpretation; mitigants; why the rating>

## Conditions / RFIs
- ...

## Analyst decision
☐ Agree  ☐ Override — reason: ________
```
