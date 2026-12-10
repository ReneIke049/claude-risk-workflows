# How I Built These AI Workflows

**Rene Ike** · Risk & compliance professional, 9+ years in KYC/KYB, EDD, BSA/AML, fraud and card issuance risk

I build AI workflows that let compliance analysts do repeatable work (onboarding reviews, EDD memos, alert triage, case write-ups, periodic reviews, queue management) faster and more consistently, without giving up the controls that make the work defensible. I first built workflows like these for my own day-to-day work. The versions in this repo are rebuilt from scratch with fictional data, so they contain no employer or customer information.

## The approach, in five steps

**1. Turn SOPs into AI instructions.** SOPs are written for people, who fill gaps with experience. An AI needs every step made explicit: what to check, in what order, and what "done" looks like. Each workflow's `SKILL.md` is that rewrite. Example: the [KYB review](kyb-onboarding-review/SKILL.md) runs a fixed sequence: input inventory, then entity existence, ownership, business activity, red flags, rating and recommendation. The workflows can also [run against an institution's own SOP](sample-sops/), citing it and flagging gaps.

**2. Define the decision logic.** The AI doesn't know that a registered-agent address or a free-trial subscription model is a red flag, that structuring looks like deposits just under $10,000, or that a plausible-but-undocumented alert should be an RFI and not a close. I supplied that domain expertise: red flags, typologies, risk rating criteria, escalation triggers and disposition rules.

**3. Build in guardrails.** A person makes every decision. Missing data is flagged, never guessed. Every finding cites its source. Sanctions hits always escalate. SAR confidentiality is protected. No step, QA check or approval is skipped to save time. The full standard is in [GUARDRAILS.md](GUARDRAILS.md).

**4. Standardize the outputs.** Every workflow uses a fixed template, so a memo, case summary or disposition note looks the same no matter which analyst ran it. That makes QA, audit and handoffs easier, and makes quality measurable (see the [memo QA rubric](kyc-memo-qa-review/SKILL.md)).

**5. Test and refine.** I ran the workflows on cases, compared the output with how I would have handled them, and tightened the instructions wherever the AI got something wrong. When a run goes wrong, I fix the instruction rather than the output. The edge cases each workflow must pass are in [TESTING.md](TESTING.md).

## What this shows
- **Domain expertise made explicit:** KYC/KYB, EDD, digital assets, AML typologies, sanctions, fraud and credit decisioning
- **Responsible AI in a regulated setting:** human in the loop, traceable outputs, regulatory requirements intact
- **Operational thinking:** consistent outputs, QA, SLA management, and processes a team can run

## Results
In my own use, tasks like these have dropped from roughly 30 minutes to roughly 5, with the analyst's time shifting from writing to checking. *This is an illustrative estimate, not a measured benchmark.*

**Explore:** [all workflows](README.md) · [guardrails](GUARDRAILS.md) · [testing](TESTING.md) · [sample SOP](sample-sops/)

---
© 2026 Rene Ike. All rights reserved. Shared for viewing and evaluation only; no reuse without written permission. See [LICENSE](LICENSE).
