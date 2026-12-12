# Claude Risk Workflows

> 📄 **New here? Start with [How I Built These AI Workflows](HOW-I-BUILT-THESE.md)**, a one-page overview of the approach. See also the [Guardrails Standard](GUARDRAILS.md) and [Testing & Refinement](TESTING.md).

AI workflows for fintech, digital asset and banking risk and compliance, built as [Claude](https://claude.ai) skills.

Built by **Rene Ike**, a Senior Risk Analyst with 9+ years in BSA/AML, KYC/KYB, fraud operations and card issuance risk. These workflows take repeatable analyst and manager tasks (onboarding and EDD, risk acceptance memos, memo QA, periodic reviews, alert triage, case write-ups, credit decisions) and turn them into structured, consistent and auditable outputs. A person still makes every decision.

> **On time savings:** in the author's own use, tasks like these have dropped from lengthy manual work to a quick review. Results will vary by case complexity, data quality and reviewer.

> All names, businesses, accounts, wallets and figures in this repo are **fictional**. No employer or customer data, internal policies or detection logic are included.

## Workflows

### KYC, EDD & compliance operations
| Workflow | What it does | Output |
|---|---|---|
| [Digital Asset EDD — Customer Risk Acceptance](digital-asset-edd-risk-acceptance/) | Enhanced due diligence on high-risk B2B customers (exchanges, OTC desks, VASPs, stablecoin users) | Decision-ready risk acceptance memo with an inherent → residual risk matrix, open risks and conditions. 3 examples: approve with conditions, decline, and a run against an SOP |
| [KYC Memo QA Review](kyc-memo-qa-review/) | Quality-reviews an analyst's memo before it goes to the approver | Rubric scorecard, must-fix vs. should-fix findings, coaching note |
| [KYC Periodic Review](kyc-periodic-review/) | Refreshes an existing customer's file | Then-vs-now comparison, activity vs. expected, prior conditions check, re-rating |
| [Client Compliance Program Review](client-compliance-program-review/) | Assesses a business customer's own AML/sanctions program | Control-by-control gap assessment, walkthrough questions, dated remediation requests |
| [KYC SLA & Case Volume Management](kyc-sla-case-management/) | Manages case volumes across onboarding, EDD and review workflows so SLAs are met | SLA status for every case, today's prioritized action plan, workload rebalancing, breach root causes and a management report |
| [KYB Onboarding Review](kyb-onboarding-review/) | Reviews a business applying for card, payment or stablecoin products, using a playbook for each entity type: fintechs and wallet apps, payment processors, banks, remittance companies, institutional investors, custodians, Web3 apps and corporates | Low / Medium / High / Unacceptable rating with the matching outcome. 9 examples, including 8 case studies across entity types |

### Transaction monitoring
| Workflow | What it does | Output |
|---|---|---|
| [TM Alert Triage](tm-alert-triage/) | Prioritizes a transaction monitoring alert queue | P1–P3 queue plus a disposition note for each alert |
| [Fraud Case Summary](fraud-case-summary/) | Turns raw case data into an investigation summary | Timeline, typology, loss, disposition and a draft SAR narrative |
| [Credit Limit Increase Review](credit-limit-increase-review/) | Reviews a business's request for a higher credit line | Credit memo with metrics, a policy check and a decision |
| [Account Transaction Review](account-transaction-review/) | Investigates a TM alert on a business account. A Python script profiles activity against expected (volume, rails, structuring, pass-through, counterparties, location, card authentication); Claude researches counterparties online and drafts the decision | Findings by SOP step, research log, typology assessment, decline/outreach/SAR recommendation and draft SAR narrative. 2 examples: a funnel account with structured cash (SAR), and an explained spike with a card-testing catch |
| [Transaction Deep Dive](transaction-deep-dive/) | Reviews one transaction end to end: payment life cycle stage, payment chain, data fields, purpose, merchant research, location and card authentication (PIN, 3DS, AVS/CVV) | Release / decline / outreach / fraud referral / SAR input, with what can still be done on the rail. 3 examples: a held wire to decline, a compromised-card purchase, and a clean supplier wire |

### Payments risk: disputes & merchant monitoring
| Workflow | What it does | Output |
|---|---|---|
| [Chargeback & Dispute Response](chargeback-dispute-response/) | Reviews a card chargeback for a merchant on a payments platform: reason code, evidence against what the code requires, fight-or-accept decision | Evidence matrix (Evidenced / Asserted only / Missing), Fight / Accept / Escalate recommendation with decision reason codes, draft rebuttal with exhibits, merchant prevention note and audit log. 3 examples: a medspa case to fight, a salon case to accept, and a Visa Compelling Evidence 3.0 case run against an SOP |
| [Merchant Risk Monitoring](merchant-risk-monitoring/) | Monthly review of a payments platform's merchants. A Python script calculates dispute, fraud, refund, approval, loss, growth and prepaid-exposure metrics against thresholds; Claude explains the patterns behind them | Leadership risk posture summary with emerging risks, recommended actions and owners, plus a metrics report with the math shown. 2 examples: sample thresholds, and a run against a monitoring policy with a portfolio limit breach |

The two workflows connect: the dispute workflow decides each case on its own evidence and sends merchant-level warning signs (such as a spike in disputes) to merchant risk monitoring as a Risk referral.

## Runs on your SOPs

Every workflow is built to follow **your institution's procedures**, not just its own sample defaults. Give a workflow your SOP, desk guide or policy along with the case, and it will:

- Use your steps, thresholds, required documents, risk-rating criteria, escalation paths, SLAs and approval authorities
- Follow your SOP where it differs from the skill, and note the difference
- Cite the SOP section behind each decision, e.g. `(SOP 6.D3)`
- Check the case against every required step and produce an **SOP alignment** table: Met / Not met / Not evidenced / N/A
- Flag where the SOP is silent, ambiguous or conflicts with BSA/AML, OFAC or other requirements, instead of guessing

See the [sample SOP](sample-sops/), a fictional B2B onboarding, EDD and ongoing due diligence SOP for a payment stablecoin issuer, mapped to the BSA, CDD Rule, MSB SAR rules, Travel Rule, OFAC virtual currency guidance, FATF R.15/16 and the GENIUS Act proposed rules. [Example 3 of the Digital Asset EDD workflow](digital-asset-edd-risk-acceptance/examples/sample-output-3.md) shows a full run against it.

The payments workflows have their own fictional sample procedures, mapped to public Visa and Mastercard rules:
- [Card Dispute Management SOP](chargeback-dispute-response/sop/sample-disputes-sop.md): response timeframes, evidence by reason code, Visa Compelling Evidence 3.0, approval limits, health-data minimization and Risk referral triggers. Example 3 of the dispute workflow runs against it.
- [Merchant Risk Monitoring Policy](merchant-risk-monitoring/policy/sample-monitoring-policy.md): Visa VAMP and Mastercard ECP obligations, internal thresholds below network levels, portfolio limits, required responses and approval authority. Example 2 of the merchant risk workflow runs against it.
- [Transaction Monitoring & Investigations SOP](account-transaction-review/sop/sample-tm-investigations-sop.md): alert and single-transaction review steps, payment life cycles by rail (ACH, Fedwire, SWIFT, RTP/FedNow, card, cash), counterparty and merchant research rules, location and card authentication review, decline and customer outreach rules, and SAR deadlines. Both transaction workflows' examples run against it.

## Responsible AI: how these workflows stay defensible

Using AI in compliance only works if the output holds up to QA, audit and examiners. Every workflow is built around the same controls:

- **Human decision, always.** Each workflow ends with a *recommendation* and a sign-off block. Nothing is auto-approved, auto-closed or auto-filed.
- **No invented facts.** Missing data is labeled `Not provided`, never guessed. A gap leads to an RFI or escalation, never an approval.
- **Evidence vs. assertion.** Customer claims are kept separate from what was actually proven (*Evidenced / Asserted only / Missing*).
- **Sourced and traceable.** Every finding points to the input document it came from, so a reviewer or auditor can check it.
- **Math shown.** Volumes, ratios, losses and limits are calculated with the formula visible.
- **Hard stops.** Potential sanctions matches or direct illicit on-chain exposure can never get a better outcome than Escalate.
- **Confidentiality built in.** SAR content is kept in internal-only sections and out of anything customer-facing.
- **Your SOP governs.** Sample thresholds and lists are clearly marked; when an SOP is provided, its requirements replace them and every step is checked against it.

## How to use

Each folder is a self-contained Claude skill:

```
workflow-name/
├── SKILL.md          # instructions Claude follows
├── README.md         # problem, approach, time saved
└── examples/
    ├── sample-input.md
    └── sample-output.md   # several workflows have 2–3 example sets
```

- **With your SOP:** provide your SOP or policy alongside the case data; the workflow applies it and adds an SOP alignment table.

- **As a skill:** add the folder to Claude as a skill. Claude then uses it whenever you ask for that kind of review.
- **Without skills:** paste the contents of `SKILL.md` into a Claude Project's instructions, then paste in your case data.

## Disclaimer

These workflows support analyst judgment. They don't replace it, and they aren't legal or compliance advice. Check every output against source documents and your institution's policies before acting on it.

---
© 2026 Rene Ike. All rights reserved. Shared for viewing and evaluation only; no reuse without written permission. See [LICENSE](LICENSE).
