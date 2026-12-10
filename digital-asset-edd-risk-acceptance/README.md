# Digital Asset EDD — Customer Risk Acceptance Memo

**Problem:** Onboarding a high-risk B2B customer (an exchange, OTC desk, VASP or fintech using stablecoins) means pulling together corporate documents, UBO checks, licenses, the customer's own AML program and blockchain analytics into one memo an approver can sign. Memos often bury the key risks, list risks without mitigations, or treat a questionnaire answer as proof of a working control.

**Approach:** The skill has Claude build a decision-ready Customer Risk Acceptance memo: executive summary first, every fact sourced, each control in the customer's program marked *Evidenced*, *Asserted only* or *Missing*, an inherent → mitigation → residual risk matrix, and open risks kept separate from accepted ones. Sanctions or illicit on-chain exposure blocks anything better than Escalate.

**Time saved (illustrative estimate, not measured):** A first draft in minutes instead of hours, so the analyst spends their time on judgment and follow-up RFIs.

## Examples (fictional)
| # | Customer | Outcome | Files |
|---|---|---|---|
| 1 | OTC desk requesting stablecoin mint/redeem; young AML program, US licensing question | Approve with conditions | [input](examples/sample-input.md) → [output](examples/sample-output.md) |
| 2 | Offshore wallet app with direct sanctioned-entity and mixer exposure, undisclosed owners | Decline | [input](examples/sample-input-2.md) → [output](examples/sample-output-2.md) |
| 3 | U.S. payouts platform with nested exposure, **run against the [sample SOP](../sample-sops/b2b-onboarding-edd-sop.md)**: SOP v1.1 alignment table: wallet ownership proof, walkthrough and source of wealth outstanding; 2 SOP gaps flagged | Approve with conditions | [input](examples/sample-input-3.md) → [output](examples/sample-output-3.md) |
