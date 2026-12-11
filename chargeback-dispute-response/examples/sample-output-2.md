# Sample Output 2: Dispute Decision Package, DSP-2026-12-0057

*All names, businesses, cards and figures are fictional. Prepared 2026-12-11 using the sample defaults in SKILL.md (no SOP provided).*

> **URGENT: response due in 3 days**

## 1. Case snapshot

| Field | Value |
|---|---|
| Merchant | The Color Room (M012), hair salon, MCC 7230 |
| Network / reason code | Visa 13.6 Credit Not Processed |
| Amount | $185.00 (full transaction) |
| Transaction date | 2026-10-29, card-present (tap), card ending 2290 |
| Dispute received | 2026-12-02 |
| Response due | 2026-12-14 |
| Days left | 2026-12-14 − 2026-12-11 = **3 days** |

## 2. Classification
- **Category:** Consumer dispute
- **Cardholder claim:** The salon agreed to refund a color service and never did.
- **What the merchant must prove:** that the refund was issued, or that no refund was owed.
- **Fit check:** The code fits the facts.

## 3. Evidence matrix

| Required evidence | Status | Source | Notes |
|---|---|---|---|
| Refund was issued | **Missing** | Platform records | No refund on this card from 2026-10-29 to 2026-12-11 |
| No refund was owed | **Contradicted** | Merchant's own screenshot (Exhibit 2) | The owner promised a full refund in writing on 2026-10-30 |

## 4. Strength: **Weak**
- Platform records show no refund was ever processed.
- The merchant's own text message promises a full refund, which supports the cardholder.
- No evidence is available that could change this before the due date.

## 5. Economics
- Amount at stake: **$185.00**
- Dispute fee: **$15.00**, charged whether the case is fought or accepted
- Fighting would likely lose and use analyst and merchant time for no gain.

## 6. Recommendation: **Accept**
The merchant promised the refund in writing and never processed it, which is exactly what a 13.6 dispute covers. There is no evidence to support a rebuttal, and submitting the merchant's own message would confirm the cardholder's claim.

> ⚠️ **Do not issue a separate refund.** Accepting the chargeback already returns $185.00 to the cardholder. A refund on top would pay the client twice. Tell the merchant this directly, since they planned to refund.

## 7. Draft rebuttal
Not applicable (Accept).

## 8. Merchant prevention note

> Hi Color Room team, thanks for being upfront about what happened. Since the refund was promised and not processed, we recommend accepting this one. **Please don't issue a refund now.** The chargeback has already returned the $185 to your client, so a refund would pay them twice. The $15 dispute fee applies either way.
>
> To avoid this in the future:
> - **Refund at the time you promise it.** Process it from the platform right away, before sending the "we'll refund you" message.
> - **Send the confirmation.** Share the refund receipt with the client so they can see it's on its way. That alone stops most of these disputes.
> - **Check pending promises weekly.** A short list of promised refunds, checked every Friday, catches the ones that slip during busy weeks.

## 9. Decision log

```
DECISION LOG
Case ID: DSP-2026-12-0057
Recommendation: Accept
Decision reason codes: DR-06, DR-07
Key evidence relied on: Platform refund history (none found); Exhibit 2 (owner's refund promise)
Evidence gaps: Proof of refund (does not exist)
Hard stops checked: Case-level fraud signals [N] · Fabricated/altered evidence [N] · Sanctions/law enforcement [N] · Deadline passed [N]
Sensitive health data excluded from rebuttal: N/A
Risk referral: None. About one dispute a month, in line with the merchant's history.
SOP applied: Sample defaults
Confidence: High. The merchant's own record confirms the claim.
Human review required: Yes
Prepared by: Claude (AI-assisted draft)    Date: 2026-12-11
Reviewed by: ________   Decision: Approve / Change to ______   Date: ______
```
