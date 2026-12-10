# Credit Limit Increase Review

**Problem:** Credit line increase requests mean reading bank statements, calculating deposits, balances and trends by hand, checking policy rules, and writing a memo with defensible reasons, especially for declines and counteroffers.

**Approach:** The skill has Claude calculate every metric with the formula shown (average deposits, revenue trend, average daily balance, utilization, NSFs, payment performance), test each policy rule pass/fail, size the maximum supportable limit, and recommend Approve, Counteroffer, Decline or Pend with specific principal reasons. The credit policy is a clearly marked sample you can swap for your own.

**Time saved (illustrative estimate, not measured):** About 30 minutes down to about 5 per review.

**Example:** [sample input](examples/sample-input.md) → [sample output](examples/sample-output.md) (fictional business, counteroffer)
