# Client Compliance Program Review

**Problem:** When a business customer moves money through your platform, its own AML and sanctions program is part of your control environment. Walkthroughs often rely on questionnaire answers, gaps get described vaguely, and remediation requests lack owners and dates.

**Approach:** The skill has Claude assess thirteen control areas aligned with the [sample SOP](../sample-sops/b2b-onboarding-edd-sop.md) (governance, policies, licensing and operating footprint, geoblocking, their own customer KYC, sanctions and IP blocking, monitoring, blockchain analytics, Travel Rule, nested services, reporting, training, independent testing), mark each *Evidenced*, *Asserted only* or *Missing*, rate gaps by severity, prepare walkthrough questions that test how controls really work, and draft specific, dated remediation requests. A separate internal section covers what the gaps mean for the relationship.

**Time saved (illustrative estimate, not measured):** About 30 minutes down to about 5 to prepare for a walkthrough or write it up.

## Examples (fictional)
| # | Client | Assessment | Files |
|---|---|---|---|
| 1 | Crypto payments platform: no withdrawal screening, no transaction sanctions screening, alert backlog | Adequate with gaps | [input](examples/sample-input.md) → [output](examples/sample-output.md) |
| 2 | MiCA-authorized EU exchange: mature program, minor execution gaps | Adequate (close to Strong) | [input](examples/sample-input-2.md) → [output](examples/sample-output-2.md) |
