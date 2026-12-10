# KYC Periodic Review

**Problem:** Periodic reviews often turn into re-running screening and re-saving documents. The real questions get missed: has the business changed, does actual activity still match what was approved, and were the conditions of the last approval met?

**Approach:** The skill has Claude follow a then-vs-now checklist aligned with the [sample SOP](../sample-sops/b2b-onboarding-edd-sop.md): legal existence, ownership and control persons, licensing and a licensing reality check, geoblocking, bank account, allowlisted wallet ownership and on-chain exposure, mint/redeem activity against the baseline, and the customer's compliance program, including nested services. It applies risk-based review cycles (yearly for High, 2–3 years for others) and trigger reviews such as mint/redeem spikes. It compares *then vs. now* across ownership, licenses, business model, activity and on-chain exposure, showing the math on every activity change. It checks each prior condition as Met / Not met / Not verifiable, re-rates the customer with reasons, refreshes the expected-activity profile, and keeps SAR history in an internal-only section.

**Time saved (illustrative estimate, not measured):** About 30 minutes down to about 5 for the first draft, with a consistent structure across the review cycle.

## Examples (fictional)
| # | Customer | Trigger | Outcome | Files |
|---|---|---|---|---|
| 1 | Cross-border payments company: undisclosed new owner, 2.8x volume, new corridors | Scheduled | Escalate, Medium → High | [input](examples/sample-input.md) → [output](examples/sample-output.md) |
| 2 | Investment adviser settling a tokenized fund: adverse media on a former CFO | Event-driven | Retain, Low → Low | [input](examples/sample-input-2.md) → [output](examples/sample-output-2.md) |
