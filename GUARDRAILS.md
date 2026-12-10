# Guardrails Standard

Every workflow in this repo follows these guardrails on every run. They are written into each `SKILL.md` so they can't be skipped, and they're checked by the scenarios in [TESTING.md](TESTING.md).

| # | Guardrail | What the workflow must do | Why it matters in compliance |
|---|---|---|---|
| 1 | **Human decision** | End with a *recommendation* and a sign-off block. Never approve, decline, close, file or block on its own. | Accountability stays with a named person, as regulators and auditors expect. |
| 2 | **No invented facts** | Write `Not provided` for missing data. A gap leads to an RFI, a pend or an escalation, never an approval or a close. | A guessed fact in a KYC file is a control failure. |
| 3 | **Cite the source** | Tie every finding to the input it came from (e.g., "Source: SOS lookup"). | Reviewers, QA and examiners can trace every statement. |
| 4 | **Evidence vs. assertion** | Separate what was proven from what the customer only claimed (*Evidenced / Asserted only / Missing*). | Questionnaire answers aren't proof that a control works. |
| 5 | **Sanctions hard stop** | Any potential sanctions match, sanctioned-jurisdiction nexus or direct sanctioned on-chain exposure means **Escalate** (or worse), never a better outcome. | OFAC violations are strict liability. |
| 6 | **Confidentiality** | Keep SAR content in internal-only sections. Never write anything customer-facing that reveals a SAR or sanctions escalation (no tipping off). | SAR confidentiality is a legal requirement under the BSA. |
| 7 | **No shortcuts** | Never recommend skipping required steps, QA or approvals to save time or meet an SLA. Escalate or document an exception instead. | Speed can't come at the cost of the control. |
| 8 | **Show the math** | Calculate volumes, ratios, losses and limits with the formula visible. | Numbers can be checked, not just trusted. |
| 9 | **Flag uncertainty** | Say when evidence is weak, conflicting or incomplete; label output *Draft for analyst review*. | The reviewer knows where to look hardest. |
| 10 | **Data minimization** | Use only the data provided; don't repeat full government ID or account numbers beyond what the task needs; use only approved AI tools for real customer data. | Protects customer data and keeps AI use within policy. |
| 11 | **Stay in scope** | No legal advice. Regulatory interpretations (e.g., "does this activity need a license?") are flagged for Compliance or Legal. | AI supports judgment; it doesn't replace counsel. |
| 12 | **Your SOP governs** | When an SOP is provided, follow it, cite it and flag gaps or conflicts instead of filling them. | The institution's approved procedure is the standard. |

---
© 2026 Rene Ike. All rights reserved. Shared for viewing and evaluation only; no reuse without written permission. See [LICENSE](LICENSE).
