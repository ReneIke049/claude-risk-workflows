# TM Alert Triage

**Problem:** Transaction monitoring queues are high volume and mostly false positives, but the real ones (structuring, pass-through, sanctions exposure) need fast attention. Analysts lose time re-reading profiles and writing close notes that are often too vague for QA or examiners.

**Approach:** The skill has Claude map each alert's rule to an AML typology, compare alert-period activity with the customer's expected profile (showing the math), assign P1–P3 priority with defined criteria, and draft a specific disposition note: Close, RFI (with questions) or Escalate. Sanctions hits are always P1, and nothing is closed without an evidence-based reason.

**Time saved (illustrative estimate, not measured):** About 30 minutes down to about 5 per batch of alerts for first-pass triage and note drafting.

**Example:** [sample input](examples/sample-input.md) → [sample output](examples/sample-output.md) (5 fictional alerts)
