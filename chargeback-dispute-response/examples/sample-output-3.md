# Sample Output 3: Dispute Decision Package, DSP-2026-12-0031 (run against SOP)

*All names, businesses, cards, devices, IP addresses and figures are fictional. Prepared 2026-12-11. **SOP applied: Fernway Payments DSP-SOP-001 v1.0.** Where the SOP differs from the skill's sample defaults, the SOP is followed.*

## 1. Case snapshot

| Field | Value |
|---|---|
| Merchant | Luxe Hair Studio (M001), hair salon, MCC 7230 |
| Network / reason code | Visa 10.4 Other Fraud: Card-Absent Environment |
| Amount | $320.00 (full transaction) |
| Transaction | 2026-11-07, card-not-present (card on file in booking app), card ending 5148 |
| Dispute date | 2026-12-03 |
| Working deadline (SOP 3.2) | 2026-12-23 |
| Days left | 2026-12-23 − 2026-12-11 = **12 days** (not urgent under SOP 3.4) |
| Package approval due (SOP 3.3) | 2026-12-21 |
| Submission due (SOP 3.3) | 2026-12-22 |

## 2. Classification
- **Category:** Fraud
- **Cardholder claim:** She did not make the purchase.
- **What the merchant must prove (SOP 5.3):** that the cardholder made or authorized the transaction, through either **(a)** Visa Compelling Evidence 3.0 or **(b)** proof she received the service plus proof of identity at the visit.
- **Fit check:** The appointment record shows the service was delivered to someone logged in as the cardholder's long-standing account. Facts fit a 10.4 response.

## 3. Hard stops (SOP 4.3)
| Check | Result | Source |
|---|---|---|
| a) Matching booking or service record | Found: booking #LX-77120, check-in and completion | Exhibits 1–2 |
| b) 2+ disputes from this card at this merchant in 90 days | No: this is the only dispute on card ending 5148 | Platform history |
| c) Service matches registered business | Yes: hair service at a hair salon | Booking record |
| d) Signs of altered or late-created evidence | None: records are platform system records, timestamps consistent | Exhibits 1–3 |
| e) Sanctions or law-enforcement reference | None | All inputs |

No hard stop applies.

## 4. Compelling Evidence 3.0 test (SOP 5.4)
Day counts are from the dispute date, 2026-12-03.

| Prior transaction | Days before dispute | In 120–365 window? | Fraud dispute/report? | Counts? |
|---|---|---|---|---|
| 2026-05-15, $210.00 | 2026-12-03 − 2026-05-15 = 202 | Yes | No | **Yes** |
| 2026-08-01, $95.00 | 2026-12-03 − 2026-08-01 = 124 | Yes | No | **Yes** |
| 2026-10-10, $60.00 | 2026-12-03 − 2026-10-10 = 54 | **No** (under 120) | No | No, excluded |

**Data element match** (disputed transaction vs. both qualifying transactions):

| Element | 2026-11-07 (disputed) | 2026-05-15 | 2026-08-01 | Matches all three? |
|---|---|---|---|---|
| Login ID | client-88412 | client-88412 | client-88412 | **Yes** |
| Device ID | dvc-7f3a91c2 | dvc-7f3a91c2 | dvc-7f3a91c2 | **Yes** |
| IP address | 203.0.113.24 | 203.0.113.24 | 198.51.100.77 | No |
| Delivery address | Not applicable (in-person service) | — | — | — |

| CE 3.0 condition (SOP 5.4) | Status |
|---|---|
| Two prior transactions, same card, same merchant | **Evidenced** (May 15 and Aug 1) |
| Each 120–365 days before the dispute date | **Evidenced** (202 and 124 days) |
| No fraud dispute or report on either | **Evidenced** (platform history) |
| At least two matching elements | **Evidenced** (login ID and device ID) |
| One of them is device ID or IP | **Evidenced** (device ID) |
| Service description for all three transactions | **Evidenced** (platform records) |

**Result: CE 3.0 qualifies.** The IP address does not match the August transaction, so IP can't be used, but login ID plus device ID meets the rule on its own. The October transaction is too recent to count and is not used.

## 5. Evidence matrix

| Required evidence (SOP 5.3, Visa 10.4) | Status | Source | Notes |
|---|---|---|---|
| **Option (a): CE 3.0** | **Evidenced** | Platform transaction history | All conditions met (Section 4) |
| Option (b): service received | Evidenced | Check-in/completion record (Exhibit 2) | 13:02–15:41 on 2026-11-07 |
| Option (b): identity at the visit | **Missing** | None | Salon takes no ID or signature at check-in |
| Signed merchant attestation (SOP 5.2) | **Evidenced** | Form DSP-F2, signed 2026-12-08 | On file; not sent to issuer (SOP 8.5) |
| Client confirmed the appointment | Evidenced | SMS reminder and reply (Exhibit 3) | Supporting, not required |
| Client is a regular since May | Asserted only | Merchant statement | Supported in substance by the transaction history |

Option (b) is not complete because there is no identity check at the visit. That doesn't matter here because option (a) is fully Evidenced.

## 6. Strength: **Strong**
- Every CE 3.0 condition is met using platform system records, not merchant statements.
- The same login and the same device were used for six months of undisputed visits.
- The service was delivered in person to the account holder's booking, with an SMS confirmation the day before.

## 7. Economics
- Amount at stake: **$320.00**, above the $25 minimum (SOP 6.4)
- Dispute fee: **$15.00**
- Partial response: not needed; one service, fully supported.

## 8. Recommendation: **Fight** (full amount, $320.00)
CE 3.0 is fully met with the login ID and device ID, and the service record shows the booking was fulfilled. Under SOP 6.1 every required element is Evidenced, the signed attestation is on file and no hard stop applies.

**Approval required (SOP 2.4):** $320.00 is over $250, so the **Disputes Lead** must approve before submission. Approve by **2026-12-21**.

**Monitoring note (SOP 6.6):** Even if this case is won, the fraud dispute still counts toward network monitoring for the merchant and the Fernway portfolio.

## 9. Draft response

> **Re: Visa dispute, reason code 10.4. Case DSP-2026-12-0031. Card ending 5148. Transaction 2026-11-07, $320.00**
>
> The cardholder states she did not make this purchase. The transaction meets Visa Compelling Evidence 3.0 and the service was delivered in person, so we request that the dispute be reversed.
>
> 1. **Compelling Evidence 3.0.** The same card was used at this merchant for two prior undisputed transactions: 2026-05-15 ($210.00, cut and gloss) and 2026-08-01 ($95.00, blowout). Both are within 120 to 365 days of the dispute date, and neither has a fraud dispute or fraud report. The disputed transaction and both prior transactions share the same customer login ID and the same device ID (Exhibit 4).
> 2. **Service delivered.** The disputed booking (#LX-77120, balayage and cut) was made from the same customer account on 2026-11-02 (Exhibit 1). The client checked in at 13:02 on 2026-11-07 and the service was completed at 15:41 (Exhibit 2).
> 3. **Appointment confirmed by the client.** The client replied to the appointment reminder the day before the visit (Exhibit 3).
>
> **Exhibits**
> 1. Booking confirmation #LX-77120 with customer account ID and booking timestamp
> 2. Check-in and completion record, 2026-11-07
> 3. Appointment reminder SMS and the client's reply
> 4. CE 3.0 data table: disputed and two prior transactions with dates, amounts, service descriptions, login ID and device ID

*The signed attestation stays on file and is not sent (SOP 8.5). No internal risk information is included (SOP 8.4).*

## 10. Merchant notice (SOP 9)

> Hi Luxe Hair Studio team, thanks for sending your records so quickly. Your booking app history is a big help on this one, and we're responding to the dispute on your behalf. You don't need to do anything else right now.
>
> A few steps that make cases like this easier to win, or stop them from happening:
> - **Keep clients booking through the app.** Logged-in bookings on the same device build the history that card networks accept as proof.
> - **Add a quick check at the chair for large prepaid services.** A tap-to-sign confirmation on a tablet gives you proof the client was there.
> - **Use a clear billing descriptor.** Make sure the name on the card statement matches "Luxe Hair Studio" so clients recognize the charge.

## 11. SOP alignment table

| SOP section | Requirement | Status | Note |
|---|---|---|---|
| 3.3 | Intake and triage within 1 business day | **Met** | Received and triaged 2026-12-04 |
| 3.3 | Evidence request within 1 business day | **Met** | Sent Mon 2026-12-07, the next business day after Fri 2026-12-04 |
| 3.3 | Merchant evidence by due date | **Met** | Due 2026-12-12 (request + 5 days); received 2026-12-08 |
| 3.4 | Urgent flag if ≤3 days left | **N/A** | 12 days left |
| 4.2 / 4.3 | Matching service record; hard stops | **Met** | Record found; no hard stop |
| 5.1 | Evidence matrix | **Met** | Section 5 |
| 5.2 | Signed merchant attestation | **Met** | DSP-F2 signed 2026-12-08 |
| 5.3 | Visa 10.4 requirement, option (a) or (b) | **Met** | Option (a) fully Evidenced; option (b) incomplete (no identity check) |
| 5.4 | All CE 3.0 conditions | **Met** | Section 4 |
| 6.1 | Fight criteria | **Met** | |
| 6.4 | Minimum amount | **Met** | $320 ≥ $25 |
| 7 | Health data minimization | **N/A** | Hair salon; no health information |
| 8.1–8.5 | Response quality checklist | **Met** | Section 9 |
| 2.4 | Approval by Disputes Lead (over $250) | **Not yet evidenced** | Pending sign-off below; due 2026-12-21 |
| 9 | Merchant notice with prevention steps | **Met** | Section 10 |
| 10.1 | Risk referral check | **Met (no referral)** | See decision log |

**Where the SOP is silent:** SOP 5.3 option (b) asks for "proof of identity at the visit" but doesn't say whether a logged-in booking counts. I treated it as not counting and relied on option (a). The SOP owner should clarify this.

## 12. Decision log

```
DECISION LOG
Case ID: DSP-2026-12-0031
Recommendation: Fight
Decision reason codes: DR-01, DR-02, DR-04 (CE 3.0)
Key evidence relied on: Exhibits 1–4; signed attestation DSP-F2 (on file)
Evidence gaps: Identity check at the visit (not needed: CE 3.0 met)
Hard stops checked: Case-level fraud signals [N] · Fabricated/altered evidence [N] · Sanctions/law enforcement [N] · Deadline passed [N]
Sensitive health data excluded from rebuttal: N/A
Risk referral: None. 3 disputes in Nov vs. prior 6-month average of
  (1 + 2 + 1 + 2 + 2 + 2) ÷ 6 = 1.67 per month; 2 × 1.67 = 3.33, and 3 is
  below that (SOP 10.1a). No other 10.1 trigger applies.
SOP applied: Fernway Payments DSP-SOP-001 v1.0
Confidence: High. Every CE 3.0 condition is backed by platform system records.
Human review required: Yes. Disputes Lead approval (SOP 2.4, amount over $250)
Prepared by: Claude (AI-assisted draft)    Date: 2026-12-11
Reviewed by: ________ (Disputes Lead)   Decision: Approve / Change to ______   Date: ______
```
