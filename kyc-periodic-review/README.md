# KYC Periodic Review

**Problem:** Periodic reviews often turn into re-running screening and re-saving documents. The real questions get missed: has the business changed, does actual activity still match what was approved, and were the conditions of the last approval met?

**Approach:** The skill has Claude compare *then vs. now* across ownership, licenses, business model, activity and on-chain exposure, showing the math on every activity change. It checks each prior condition as Met / Not met / Not verifiable, re-rates the customer with reasons, refreshes the expected-activity profile, and keeps SAR history in an internal-only section.

**Time saved:** About 30 minutes down to about 5 for the first draft, with a consistent structure across the review cycle.

**Example:** [sample input](examples/sample-input.md) → [sample output](examples/sample-output.md) (fictional payments company with activity drift)
