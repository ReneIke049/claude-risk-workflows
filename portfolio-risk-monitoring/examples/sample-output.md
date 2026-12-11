# Sample Output: Payments Risk Posture, November 2026

*All names, businesses, cards and figures are fictional. Built from [sample-metrics-report.md](sample-metrics-report.md), produced by `scripts/portfolio_metrics.py` on [sample-portfolio.csv](sample-portfolio.csv) with the sample thresholds in `scripts/thresholds.json` (no risk policy provided). Prepared 2026-12-11.*

## 1. Headline
**Risk posture worsened in November, and the cause is concentrated in four merchants.** Volume grew 19.5%, but two medspas drove all of that growth along with almost all of the new prepaid exposure. One nail salon is likely being used for card testing. Outside these four merchants, the book is stable.

## 2. Portfolio at a glance

| Metric | Oct | Nov | Change | Read |
|---|---|---|---|---|
| Volume | $984,000 | $1,175,600 | +19.5% | Growth came from two medspas; the other 10 merchants were flat ($740,400 → $736,000, −0.6%) |
| Dispute ratio | 0.15% | 0.34% | +19 bps | Still low, but more than doubled |
| Fraud + dispute ratio | 0.16% | 0.45% | +29 bps | Approaching the 0.50% internal watch level |
| Approval rate | 98.17% | 86.16% | −12.0 pts | Caused by one merchant (M006); excluding it, approval is 98.0% (8,993 ÷ 9,172) |
| Loss rate | 4.6 bps | 24.7 bps | +20.1 bps | One merchant's $2,900 loss (M011) |
| Net prepaid exposure | $191,700 | $430,700 | +$239,000 | M002 and M005 account for $230,000 of the increase (96%) |

Status: **4 ACTION · 2 WATCH · 6 OK**. The top 3 merchants hold 53% of disputes (18 of 34).

## 3. Emerging risks and recommended actions

| # | Merchant | What changed | Why it matters | Recommended action | Owner |
|---|---|---|---|---|---|
| 1 | **M005 Elite Aesthetics Lab** (medspa, 3 months on platform) | Volume +178.6%, average ticket +50% ($440 → $660), $142,000 in prepaid packages with **no reserve** | A new merchant selling large prepaid packages fast is the classic pattern before a bust-out or closure. If it closes, clients charge back services they never got, and the platform owes the money. | Review the business within 5 business days: confirm licensing and the medical director, and sample package sales against booked appointments. **Consider** a rolling reserve or a cap on package sales until reviewed. | Risk + Underwriting |
| 2 | **M002 Glow Aesthetics Medspa** (12 months) | Disputes 3 → 8; fraud + dispute ratio 1.92%; net prepaid exposure $204,000 (76% of monthly volume) | The highest dispute count in the book, with large unfulfilled package balances behind it. Dispute review shows at least one case is a results complaint filed as "not received," which points to an expectations problem at sale. | Review the reserve (currently $10,000 against $204,000 net exposure). Send dispute-prevention guidance on package terms. Re-check in 30 days. | Risk + Disputes |
| 3 | **M006 Polished Nail Bar** (20 months) | 2,480 auth attempts for 1,040 sales; approval 42.2%; 9 fraud reports (none the month before) | Typical of card testing (enumeration): fraudsters run stolen cards through small charges. It raises the platform's network fraud ratios even if the merchant isn't involved. | Today: turn on velocity limits and CAPTCHA (or equivalent) on the merchant's online booking and card-on-file flows. Check whether the attempts came through a public payment link. Contact the merchant. | Fraud Ops |
| 4 | **M011 Bella Salon & Spa** (58 months) | Volume −30.4%, refunds 15 → 44, disputes 2 → 6, $2,900 loss | Falling volume plus rising refunds and losses in a long-tenured merchant can signal business distress or closure. | Contact the merchant to check on the business. Review the negative balance and recovery. Consider a reserve if volume keeps falling. | Risk + Collections |
| 5 | M004 Serenity Day Spa · M008 Radiance Skin Clinic (WATCH) | Refunds and disputes up slightly | Not yet a problem | Monitor next month; no action now | Risk |

## 4. Network program position
No merchant meets a network program on its own. M002's 1.92% ratio is above the sample Visa VAMP ratio (1.5%), but its count of 10 is far below the 1,500 minimum. The platform's **portfolio** ratio is what the acquirer is measured on, and it rose from 0.16% to 0.45% in one month. Most of that came from M002 and M006. Acting on items 2 and 3 protects the whole book's standing with the acquirer.

*Network thresholds are sample reference values and need checking against current Visa and Mastercard rules.*

## 5. What's not known (data gaps)
- **Not provided:** card-present vs. card-not-present split. The VAMP-style ratio here uses all transactions, so it is a proxy.
- **Not provided:** the source channel for M006's declined attempts (online booking, payment link or API).
- **Not provided:** M011's reason for the drop in volume.
- Only two months of data, so trends are early signals, not established patterns.

## 6. Decision log

```
DECISION LOG
Report: Portfolio risk posture, 2026-11
Data: sample-portfolio.csv (12 merchants, 2026-10 and 2026-11); data quality checks passed
Thresholds: Sample defaults (scripts/thresholds.json), no risk policy provided
Merchants at ACTION: M005, M002, M006, M011, each with the metrics and math in sample-metrics-report.md
Merchants at WATCH: M004, M008
Rules applied: minimum dispute count of 3 before a ratio flag counts;
  new merchants (<6 months) have growth and exposure WATCH flags raised to ACTION
Recommendations are proposals only: no reserve, limit, hold or termination applied
Confidence: Medium. Clear signals, but only two months of data and no CP/CNP split
Human review required: Yes
Prepared by: Claude (AI-assisted draft)    Date: 2026-12-11
Reviewed by: ________   Decision: Approve / Change to ______   Date: ______
```
