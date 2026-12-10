# KYC/KYB SOP Builder

**Problem:** KYC procedures are often out of date, written as policy restatements instead of steps, or so vague that two analysts do the same review differently. Auditors and examiners test whether each step can be evidenced in the file, and vague SOPs fail that test.

**Approach:** The skill has Claude turn a policy and process notes into an audit-ready SOP: document control, scope, a RACI table, numbered steps where each names the role, action, system and record, a decision matrix, escalation SLAs, QA sampling, recordkeeping, an exceptions process, and a human-in-the-loop section for any AI used in the process. Missing thresholds become marked placeholders and are listed as open items instead of being made up.

**Time saved:** A complete first draft in minutes instead of days, leaving the manager to review, tune and approve.

## Examples (fictional)
| # | SOP | Files |
|---|---|---|
| 1 | B2B onboarding & EDD for a stablecoin payments company | [input](examples/sample-input.md) → [output](examples/sample-output.md) |
