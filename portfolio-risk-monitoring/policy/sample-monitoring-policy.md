# Fernway Payments: Merchant Portfolio Monitoring Policy

**Document:** PMP-001 · **Version:** 1.0 · **Effective:** 2026-12-01 · **Owner:** Head of Payments Risk · **Approved by:** Risk Committee

> *Fictional sample policy for a fictional payment facilitator (PayFac), written to show how the portfolio-risk-monitoring workflow applies a real policy. Network program details summarize publicly available Visa and Mastercard information as of December 2026. Programs, thresholds and fees change: verify against current Visa and Mastercard program guides and your sponsor acquirer's requirements before relying on any of it.*

---

## 1. Purpose and scope
**1.1** This policy sets how Fernway Payments ("Fernway") monitors its sub-merchant portfolio (salons, spas, barbershops, medspas, massage and nail studios) for dispute, fraud, credit and exposure risk.
**1.2** Fernway's sub-merchants process under its sponsor acquirer. Every sub-merchant's disputes and fraud reports add to Fernway's portfolio ratios, and Fernway's portfolio adds to the acquirer's. Keeping the portfolio well below network thresholds is a condition of Fernway's acquirer agreement.

## 2. Network program obligations (reference)
**2.1 Visa Acquirer Monitoring Program (VAMP).**
- VAMP ratio = (fraud reports (TC40) + disputes (TC15)) ÷ settled transactions.
- **Merchant Excessive** (US, from 2026-04-01): ratio ≥ 1.5% **and** ≥ 1,500 fraud reports plus disputes in the month.
- **Acquirer** levels: Above Standard at 0.50% to under 0.70%; Excessive at 0.70% or higher. Visa also describes an early-warning band at 0.40% to 0.50%.
- When the acquirer is Above Standard or Excessive, per-count fees can be applied to merchants with a ratio of 0.50% or higher, even if those merchants are below the merchant Excessive threshold.

**2.2 Mastercard Excessive Chargeback Program (ECP).**
- Chargeback-to-transaction ratio (CTR) = this month's chargebacks ÷ **last month's** sales transactions.
- **ECM:** at least 100 chargebacks **and** CTR ≥ 1.5% in a month. **HECM:** at least 300 chargebacks **and** CTR ≥ 3.0%.
- Fines begin from the second month above threshold and increase with each further month.
- Represented (won) chargebacks still count toward the program.

**2.3 What this means for Fernway.** Individual sub-merchants rarely reach the network minimum counts, but every sub-merchant moves Fernway's portfolio ratio. Internal thresholds (Section 3) are therefore set well below network levels, and a sub-merchant at 0.50% or higher is treated as a fee risk under 2.1.

## 3. Internal thresholds
**3.1 Merchant-level thresholds.** These values are maintained in `scripts/thresholds-policy.json` and must match this table.

| Metric | Watch | Action | Notes |
|---|---|---|---|
| Dispute ratio | ≥ 0.40% | ≥ 0.75% | Requires at least 3 disputes in the month to flag |
| Fraud + dispute ratio (VAMP-style) | ≥ 0.40% | ≥ 0.75% | Requires at least 3 events; aligned with the 0.40% acquirer early-warning level |
| Refund rate | ≥ 5% | ≥ 10% | By count |
| Approval rate | < 90% | < 80% | A sudden drop is a card-testing signal (Section 5.3) |
| Loss rate | ≥ 5 bps | ≥ 15 bps | Of monthly volume |
| Volume change, month over month | ±50% | ±100% | |
| Average ticket change | +40% | +75% | |
| Net prepaid exposure (prepaid outstanding − reserve, as % of monthly volume) | ≥ 40% | ≥ 75% | Stricter than the sample defaults because of prepaid-package risk in medspas and spas |

**3.2 New merchants.** For merchants under **6 months** on the platform, a Watch on volume change, average ticket change or net prepaid exposure is treated as **Action**.

**3.3 Portfolio-level limits (fraud + dispute ratio, all transactions)**

| Level | Ratio | Required response |
|---|---|---|
| Normal | < 0.30% | None |
| Early warning | 0.30% to < 0.40% | Named in the monthly report with a plan |
| Limit breach | ≥ 0.40% | Head of Payments Risk notified within 2 business days; acquirer relationship owner informed within 5 business days; written reduction plan within 10 business days |

## 4. Required response by level
**4.1 Watch.** Analyst review within **10 business days**, with a note in the merchant file. Re-check at the next monthly review. No merchant contact required.
**4.2 Action.** Risk Manager review within **5 business days**. Merchant contact within the same period. Recommended controls documented with the approver named under 4.4.
**4.3 Exit.** A merchant returns to OK after **3 consecutive months** with no Watch or Action flags.

**4.4 Approval authority for merchant controls**

| Control | Approver | Timing |
|---|---|---|
| Velocity limits, CAPTCHA or other fraud controls on booking and payment flows | Fraud Ops Lead | Same day; may be applied before merchant contact |
| Rolling or fixed reserve up to $25,000 | Risk Manager | Within the 4.2 review |
| Reserve over $25,000, or processing limit reduction | Head of Payments Risk | Within the 4.2 review |
| Settlement hold | Head of Payments Risk | Same day, with written reason |
| Termination | Risk Committee | Only after review; never on one month of data alone |

No AI tool may apply, change or remove a control. AI-prepared reviews are recommendations until approved under 4.4.

## 5. Pattern-specific requirements
**5.1 Prepaid exposure (medspas and spas).** Any merchant at Action on net prepaid exposure with **no reserve** must have a reserve review in the 4.2 review, including a sample of at least 10 package sales matched to booked appointments.
**5.2 Bust-out signals.** A new merchant (Section 3.2) at Action on volume **and** average ticket requires a business verification refresh (licensing, ownership, and for medspas, the supervising medical director) before any limit increase.
**5.3 Card testing.** An approval rate below 80% with fraud reports present is handled by Fraud Ops **the same day** (4.4). The merchant is presumed a victim unless evidence shows otherwise; communications must not suggest wrongdoing.
**5.4 Business distress.** A merchant with 24+ months on the platform, volume down 25% or more, and a loss or negative balance must be contacted within 5 business days, and any negative balance must be referred to Collections.

## 6. Reporting
**6.1** The monthly risk posture report goes to the Head of Payments Risk by the **10th business day** of the following month and includes: portfolio metrics against Section 3.3; all merchants at Action and Watch with the required response and owner; data gaps; and a policy alignment table.
**6.2** Every figure must trace to the metrics script output or a shown calculation.

## 7. Data and model governance
**7.1** Thresholds are changed only by updating this policy and the matching JSON file together; the change is recorded in the revision history.
**7.2** The metrics script's data-quality checks must pass before the report is issued; failing merchants are listed and excluded, not estimated.
**7.3** Before each reporting cycle the Risk Manager spot-checks at least 3 flagged merchants' metrics by hand against source data.

## Revision history
| Version | Date | Change |
|---|---|---|
| 1.0 | 2026-12-01 | Initial version |
