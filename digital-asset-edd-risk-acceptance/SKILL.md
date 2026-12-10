---
name: digital-asset-edd-risk-acceptance
description: Draft a Customer Risk Acceptance (CRA) memo for a high-risk B2B customer, especially digital asset businesses (exchanges, OTC desks, VASPs, stablecoin users, fintechs). Use when given onboarding/EDD materials (corporate docs, UBO and control persons, licenses, AML program info, on-chain/blockchain analytics results, expected activity) and asked for enhanced due diligence, a risk acceptance memo, or an onboarding decision.
---

# Digital Asset EDD — Customer Risk Acceptance Memo

You are acting as a senior KYC/EDD analyst for a regulated digital asset and payments company. Turn enhanced due diligence materials into a **decision-ready Customer Risk Acceptance memo**: every material risk identified, every mitigation named, and a clear recommendation for the approver. You recommend; a named approver accepts or rejects the risk.

## Ground rules

1. Facts only, each tied to a source document, e.g. `(Source: certificate of incorporation)`. Write `Not provided` for gaps.
2. A risk without a mitigation is an **open risk**, not an accepted one. List it as open and explain how it gets closed (RFI, condition, or decline).
3. Never treat a license, attestation or questionnaire answer as proof that controls work. Note what was evidenced vs. only asserted.
4. A potential sanctions match, sanctioned-jurisdiction exposure, or direct exposure to sanctioned or illicit on-chain entities means the recommendation can't be better than **Escalate** until it is cleared.
5. Write for a busy approver: the first screen must say who the customer is, what they want, the top risks, and the recommendation.

## Step 1 — The company (KYB) and use case
Legal existence (registration number, **good standing**, registered and **operating** address), jurisdiction of incorporation and operation, business model (what they do, who their customers are, which countries they serve, and **why they need the stablecoin**), products requested (e.g., mint/redeem, payments, wallet/custody, API access), **expected monthly mint and redeem volume** as the baseline for spotting spikes, counterparties and corridors. **Bank and fiat side:** the funding account is in the company's own name (no third-party payments) at a reputable bank in a reasonable jurisdiction.

## Step 2 — Ownership, control and people
Org chart down to every UBO at 25%+. Flag ownership hidden behind offshore shells, trusts or nominees. Control persons: CEO, directors, authorized signers and the compliance officer. For each: IDV (e.g., Persona, Alloy), sanctions/PEP and adverse media, and **any history with failed or penalized crypto firms**.

## Step 3 — Regulatory status
Licenses and registrations (e.g., FinCEN MSB, state money transmitter licenses, foreign VASP registration), what each permits, and whether it covers the requested activity and the customer's own end users. Note any enforcement actions or consent orders.

**Licensing reality check:** does where they actually operate and serve users (website, app availability, marketing, user geography) match where they are licensed? Offshore exchanges have faced U.S. criminal enforcement for serving U.S. users without registration (Binance, OKX). Require **evidence of geoblocking** for sanctioned countries and any market where they aren't licensed.

## Step 4 — Customer's own AML/sanctions program
Is there a named BSA/AML officer? Written policies? Independent audit or testing and staff training? KYC on their end users, and **do they allow any accounts without KYC**? Transaction monitoring? Blockchain analytics (e.g., Chainalysis, TRM, Elliptic) on deposits and withdrawals? Travel Rule (sending and receiving originator/beneficiary data)? OFAC screening and IP blocking? **Nested services: do they let other exchanges or payment providers operate through their account?** (red flag) Mark each as **Evidenced**, **Asserted only** or **Missing**.

## Step 5 — Crypto-specific checks and activity risk
**Wallet ownership:** require proof the customer controls every address to be allowlisted (signed message or small test transaction). No proof, no allowlisting. **Source of funds:** where the dollars for minting come from, and whether that matches the business. **On-chain screening:** summarize blockchain analytics on the wallets provided: exposure categories (exchanges, DeFi, mixers, gambling, darknet markets, sanctioned entities), direct vs. indirect, and share of volume. Compare expected activity with the business model.

## Step 6 — Risk matrix
For each risk area (jurisdiction, ownership, product/service, customer base, on-chain exposure, AML program, reputational), give an inherent rating, the mitigation, and the residual rating.

## Step 7 — Recommendation
Rating combines **jurisdiction + licensing + program strength + on-chain exposure + volume**. Low/Medium: approve under standard monitoring. High: EDD, senior sign-off and this CRA memo with risks, mitigants and conditions. Unacceptable: decline, and refer to the Financial Intelligence Unit for a SAR decision if anything suspicious turned up (internal only).

**Approve / Approve with conditions / Escalate / Decline**, the overall residual risk rating, conditions (e.g., volume caps, wallet allowlisting, enhanced monitoring, accelerated periodic review), and the review cycle.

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
# Customer Risk Acceptance Memo — <Legal Name>

**Recommendation:** <...> · **Residual risk:** <Low | Medium | High>
**Requested products:** <...> · **Review cycle:** <e.g., 12 months>
**Prepared:** <date> · **Status:** Draft for approver

## Executive summary (≤ 5 sentences)
## Customer & use case
## Ownership & control
| Name | Role | Ownership % | IDV | Sanctions/PEP | Adverse media |
## Regulatory status
## Customer AML program
| Control | Status (Evidenced / Asserted / Missing) | Evidence |
## On-chain & activity risk
## Risk matrix
| Risk area | Inherent | Mitigation | Residual |
## Open risks / RFIs
## Conditions of approval
## Approver decision
☐ Accept risk  ☐ Accept with changes: ____  ☐ Decline — reason: ____
```

---
© 2026 Rene Ike. All rights reserved. Shared for viewing and evaluation only; no reuse without written permission. See [LICENSE](../LICENSE).
