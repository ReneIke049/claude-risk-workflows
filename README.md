# Claude Risk Workflows

AI workflows for fintech, digital asset and banking risk and compliance, built as [Claude](https://claude.ai) skills.

Built by **Rene Ike**, a Senior Risk Analyst with 9+ years in BSA/AML, KYC/KYB, fraud operations and card issuance risk. These workflows take repeatable analyst and manager tasks (onboarding and EDD, risk acceptance memos, memo QA, periodic reviews, alert triage, case write-ups, credit decisions) and turn them into structured, consistent and auditable outputs. Tasks that take about 30 minutes by hand take about 5 with the workflow, and a person still makes every decision.

> All names, businesses, accounts, wallets and figures in this repo are **fictional**. No employer or customer data, internal policies or detection logic are included.

## Workflows

### KYC, EDD & compliance operations
| Workflow | What it does | Output |
|---|---|---|
| [Digital Asset EDD — Customer Risk Acceptance](digital-asset-edd-risk-acceptance/) | Enhanced due diligence on high-risk B2B customers (exchanges, OTC desks, VASPs, stablecoin users) | Decision-ready risk acceptance memo with an inherent → residual risk matrix, open risks and conditions |
| [KYC Memo QA Review](kyc-memo-qa-review/) | Quality-reviews an analyst's memo before it goes to the approver | Rubric scorecard, must-fix vs. should-fix findings, coaching note |
| [KYC Periodic Review](kyc-periodic-review/) | Refreshes an existing customer's file | Then-vs-now comparison, activity vs. expected, prior conditions check, re-rating |
| [Client Compliance Program Review](client-compliance-program-review/) | Assesses a business customer's own AML/sanctions program | Control-by-control gap assessment, walkthrough questions, dated remediation requests |
| [KYB Onboarding Review](kyb-onboarding-review/) | Reviews a business applying for card or payment products | Risk memo with a rating and an approve, conditional, escalate or decline recommendation |

### Monitoring, fraud & credit
| Workflow | What it does | Output |
|---|---|---|
| [TM Alert Triage](tm-alert-triage/) | Prioritizes a transaction monitoring alert queue | P1–P3 queue plus a disposition note for each alert |
| [Fraud Case Summary](fraud-case-summary/) | Turns raw case data into an investigation summary | Timeline, typology, loss, disposition and a draft SAR narrative |
| [Credit Limit Increase Review](credit-limit-increase-review/) | Reviews a business's request for a higher credit line | Credit memo with metrics, a policy check and a decision |

## Responsible AI: how these workflows stay defensible

Using AI in compliance only works if the output holds up to QA, audit and examiners. Every workflow is built around the same controls:

- **Human decision, always.** Each workflow ends with a *recommendation* and a sign-off block. Nothing is auto-approved, auto-closed or auto-filed.
- **No invented facts.** Missing data is labeled `Not provided`, never guessed. A gap leads to an RFI or escalation, never an approval.
- **Evidence vs. assertion.** Customer claims are kept separate from what was actually proven (*Evidenced / Asserted only / Missing*).
- **Sourced and traceable.** Every finding points to the input document it came from, so a reviewer or auditor can check it.
- **Math shown.** Volumes, ratios, losses and limits are calculated with the formula visible.
- **Hard stops.** Potential sanctions matches or direct illicit on-chain exposure can never get a better outcome than Escalate.
- **Confidentiality built in.** SAR content is kept in internal-only sections and out of anything customer-facing.
- **Configurable policy.** Thresholds and restricted lists are clearly marked samples, to be replaced by the institution's approved policy.

## How to use

Each folder is a self-contained Claude skill:

```
workflow-name/
├── SKILL.md          # instructions Claude follows
├── README.md         # problem, approach, time saved
└── examples/
    ├── sample-input.md
    └── sample-output.md
```

- **As a skill:** add the folder to Claude as a skill. Claude then uses it whenever you ask for that kind of review.
- **Without skills:** paste the contents of `SKILL.md` into a Claude Project's instructions, then paste in your case data.

## Disclaimer

These workflows support analyst judgment. They don't replace it, and they aren't legal or compliance advice. Check every output against source documents and your institution's policies before acting on it.
