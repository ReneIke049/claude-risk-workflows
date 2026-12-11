# Sample Output 2: Payments Risk Posture, November 2026 (run against policy)

*All names, businesses, cards and figures are fictional. **Policy applied: Fernway Payments Merchant Portfolio Monitoring Policy PMP-001 v1.0.** Built from [sample-metrics-report-policy.md](sample-metrics-report-policy.md), produced by `scripts/portfolio_metrics.py` with `scripts/thresholds-policy.json` (the values in PMP-001 Section 3.1). Prepared Friday 2026-12-11; due to the Head of Payments Risk by 2026-12-14, the 10th business day of December (PMP-001 6.1).*

## 1. Headline
**The portfolio is in breach of its internal limit.** The portfolio fraud + dispute ratio rose from 0.16% to **0.45%**, above the 0.40% limit in PMP-001 3.3. This starts the required notice to the Head of Payments Risk and the acquirer relationship owner. Five merchants are at Action and one at Watch. Two medspas account for the growth and almost all of the new prepaid exposure, and a nail salon is very likely being hit by card testing.

## 2. Portfolio vs. policy limits

| Metric | Oct | Nov | Policy level (PMP-001 3.3) |
|---|---|---|---|
| Fraud + dispute ratio | 0.16% | **0.45%** | Oct: Normal (< 0.30%) → Nov: **Limit breach (≥ 0.40%)** |
| Dispute ratio | 0.15% | 0.34% | — |
| Approval rate | 98.17% | 86.16% | — (98.0% excluding M006: 8,993 ÷ 9,172) |
| Loss rate | 4.6 bps | 24.7 bps | — |
| Volume | $984,000 | $1,175,600 | — (+19.5%, all from M002 and M005) |
| Net prepaid exposure | $191,700 | $430,700 | — (+$239,000; M002 and M005 = $230,000 of it) |

**Required response to the breach (PMP-001 3.3):**
- Notify the Head of Payments Risk by **2026-12-15** (2 business days)
- Inform the acquirer relationship owner by **2026-12-18** (5 business days)
- Written reduction plan by **2026-12-28** (10 business days, treating 2026-12-25 as a holiday)

**Network fee exposure (PMP-001 2.1 and 2.3):** Five merchants have a fraud + dispute ratio of 0.50% or higher: M002 (1.92%), M006 (1.15%), M011 (0.98%), M008 (0.76%) and M004 (0.56%). If the acquirer's own portfolio reaches Above Standard, these merchants could be charged per-count VAMP fees even though none is near the merchant Excessive level.

## 3. Merchants at Action and Watch, with policy-required responses

| Merchant | Status | Signals | Policy requirements triggered | Recommended action | Approver (PMP-001 4.4) | Due |
|---|---|---|---|---|---|---|
| **M006 Polished Nail Bar** | ACTION | Approval 42.2% (1,046 ÷ 2,480); 9 fraud reports vs. none in Oct | **5.3 card testing:** same-day Fraud Ops response; treat the merchant as a victim | Velocity limits and CAPTCHA (or equivalent) on online booking and card-on-file flows today; find the attack channel; contact the merchant with neutral wording | Fraud Ops Lead | **Today, 2026-12-11** |
| **M005 Elite Aesthetics Lab** (3 months, new) | ACTION | Volume +178.6%; avg ticket +50%; net prepaid exposure 82.8%; **no reserve** | **3.2** new-merchant rule; **5.1** reserve review with a 10-sale package sample; **5.2** business verification refresh before any limit increase | Reserve review; sample 10 package sales against booked appointments; refresh licensing, ownership and medical director verification | Risk Manager (reserve up to $25,000); Head of Payments Risk if more | 2026-12-18 |
| **M002 Glow Aesthetics Medspa** | ACTION | 8 disputes (1.54%); fraud + dispute 1.92%; net prepaid exposure 76.1% with a $10,000 reserve against $204,000 net exposure | **4.2** Action review and merchant contact | Review whether the $10,000 reserve is enough; send package-terms guidance (Dispute Risk referral DSP-2026-11-0412 points to an expectations problem at sale) | Risk Manager up to $25,000; Head of Payments Risk if more | 2026-12-18 |
| **M011 Bella Salon & Spa** (58 months) | ACTION | Volume −30.4%; refunds 44 (7.2%); 6 disputes (0.98%); $2,900 loss (453 bps) | **5.4 business distress:** contact within 5 business days; refer any negative balance to Collections | Contact the merchant to understand the business situation; confirm whether a negative balance remains and refer to Collections if so | Risk Manager | 2026-12-18 |
| **M008 Radiance Skin Clinic** | ACTION | 3 disputes ÷ 395 txns = 0.76% | **4.2** Action review and merchant contact | Light-touch review: exactly at the 3-dispute minimum and just over the 0.75% line, with clean refunds, approvals and exposure. Contact the merchant and review dispute reasons; no controls recommended now | Risk Manager | 2026-12-18 |
| M004 Serenity Day Spa | WATCH | Disputes 0.56%; refunds 8.1% | **4.1** analyst review and file note | Review refund reasons; re-check next month | Analyst | 2026-12-28 |

*Under the skill's sample thresholds, M008 was at Watch. PMP-001's lower dispute threshold (0.75% vs. 0.90%) moves it to Action, and its stricter prepaid threshold moves M002's exposure from Watch to Action.*

## 4. What's not known (data gaps)
- **Not provided:** card-present vs. card-not-present split. The VAMP-style ratio uses all transactions, so it is a proxy for the network measure.
- **Not provided:** separate Visa and Mastercard counts, and prior-month sales by network. Mastercard's ratio uses last month's sales (PMP-001 2.2), which this data can't calculate.
- **Not provided:** whether M011's $2,900 loss left a negative balance (needed for PMP-001 5.4).
- **Not provided:** the channel used for M006's declined attempts.

## 5. Policy alignment table

| Policy section | Requirement | Status | Note |
|---|---|---|---|
| 3.1 | Thresholds match the policy table | **Met** | `thresholds-policy.json` matches PMP-001 3.1 |
| 3.2 | New-merchant rule applied | **Met** | M005 growth and exposure flags raised to Action |
| 3.3 | Portfolio limit checked and response triggered | **Met** | 0.45% ≥ 0.40%; notices and plan dates in Section 2 |
| 4.1 / 4.2 | Required response, owner and due date for every Watch and Action merchant | **Met** | Section 3 |
| 4.4 | Approver named for every recommended control | **Met** | Section 3 |
| 5.1 | Reserve review for Action prepaid exposure with no reserve | **Met** | M005 |
| 5.2 | Verification refresh for new merchant at Action on volume and ticket | **Met** | M005 |
| 5.3 | Same-day card-testing response | **Met (recommended)** | M006; Fraud Ops Lead to action today |
| 5.4 | Business distress contact and Collections referral | **Partly met** | Contact recommended; negative balance **Not provided** |
| 6.1 | Report contents and timing | **Met** | Prepared 2026-12-11, due 2026-12-14 |
| 6.2 / 7.2 | Figures traceable; data checks passed | **Met** | All figures from the script report or shown calculations; data checks passed |
| 7.3 | Risk Manager hand spot-check of 3 flagged merchants | **Not evidenced** | Human step; must be done before the report is issued |

**Where the policy is silent:**
- PMP-001 5.1 requires a reserve review only when there is **no** reserve. M002 has a reserve, but it covers only about 5% of its net exposure ($10,000 ÷ $204,000 = 4.9%). The policy doesn't say when a reserve counts as inadequate. I recommended a review under 4.2 anyway; the policy owner should add a minimum reserve coverage rule.
- PMP-001 doesn't say how to treat a merchant that just reaches the minimum dispute count (M008). I recommended a light-touch review instead of controls.

## 6. Decision log

```
DECISION LOG
Report: Portfolio risk posture, 2026-11
Data: sample-portfolio.csv (12 merchants, 2026-10 and 2026-11); data quality: passed
Thresholds: Fernway Payments PMP-001 v1.0, Section 3.1 (thresholds-policy.json)
Portfolio: fraud + dispute ratio 0.45%, limit breach (PMP-001 3.3)
Merchants at ACTION: M006, M005, M002, M011, M008
Merchants at WATCH: M004
Rules applied: minimum count of 3; new-merchant rule (3.2); pattern rules 5.1–5.4
Recommendations are proposals only: no reserve, limit, hold or termination applied
Open items: 7.3 hand spot-check (Risk Manager); M011 negative balance status
Confidence: Medium. Clear signals and all policy steps mapped, but two months of data and no CP/CNP or network split
Human review required: Yes
Prepared by: Claude (AI-assisted draft)    Date: 2026-12-11
Reviewed by: ________ (Head of Payments Risk)   Decision: Approve / Change to ______   Date: ______
```
