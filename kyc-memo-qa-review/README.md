# KYC Memo QA Review

**Problem:** A KYC manager has to read every high-risk memo before it reaches an approver. Feedback tends to be inconsistent from reviewer to reviewer, the same issues come back memo after memo (risks with no mitigation, customer claims treated as facts, a rating that doesn't match the analysis), and coaching gets lost in the queue.

**Approach:** The skill has Claude score a draft memo against an 8-point rubric, check facts against the case file, split findings into must-fix vs. should-fix, and write respectful coaching feedback with example rewrites. The manager reviews and sends it. Over time the scorecards show which habits each analyst needs to work on, and where team training should focus.

**Time saved:** About 30 minutes down to about 5 per memo review, with more consistent feedback across the team.

**Example:** [sample input](examples/sample-input.md) → [sample output](examples/sample-output.md) (fictional draft memo with gaps)
