# KYC SLA & Case Volume Management

**Problem:** A KYC team runs several workflows at once (onboarding, EDD, periodic reviews, event-driven reviews), each with its own SLA. Breaches usually aren't caused by too much work overall. They come from cases sitting unassigned, one analyst holding all the hard cases, RFIs nobody chased, or a QA bottleneck. Managers often find out after the SLA has passed.

**Approach:** The skill has Claude read a queue export, calculate the SLA clock for every case (with pauses for customer RFIs), flag breached and at-risk cases, weight workload by case complexity, and compare it with each analyst's capacity and qualifications. It then produces a prioritized action plan for today, specific case reassignments, an escalation list with root causes for every breach, and a short report for management. It never recommends skipping QA or required steps to hit an SLA, and it applies your SOP's SLA rules when you provide them.

**Time saved (illustrative estimate, not measured):** The daily queue review and weekly SLA report go from a manual spreadsheet exercise to a first draft in minutes.

## Examples (fictional)
| # | Queue | Finding | Files |
|---|---|---|---|
| 1 | 14 open cases across onboarding, EDD, periodic and event-driven reviews; 5 analysts | 2 breached, 5 at risk; enough capacity, but work concentrated on one analyst and left unassigned | [input](examples/sample-input.md) → [output](examples/sample-output.md) |
