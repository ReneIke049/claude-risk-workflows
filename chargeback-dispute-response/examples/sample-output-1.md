# Sample Output 1: Dispute Decision Package, DSP-2026-11-0412

*All names, businesses, cards and figures are fictional. Prepared 2026-12-11 using the sample defaults in SKILL.md (no SOP provided).*

## 1. Case snapshot

| Field | Value |
|---|---|
| Merchant | Glow Aesthetics Medspa (M002), medspa, MCC 8099 |
| Network / reason code | Visa 13.1 Merchandise/Services Not Received |
| Amount | $1,800.00 (full transaction) |
| Transaction date | 2026-08-14, card-present (chip), card ending 7731 |
| Dispute received | 2026-11-30 |
| Response due | 2026-12-18 |
| Days left | 2026-12-18 − 2026-12-11 = **7 days** |

## 2. Classification
- **Category:** Consumer dispute
- **Cardholder claim:** The laser hair removal package she paid for was never provided.
- **What the merchant must prove:** that the services were provided to the cardholder as purchased.
- **Fit check:** The merchant says the client attended all three sessions and later complained about results. If true, the real issue is satisfaction (closer to 13.3), not non-receipt. The response must still answer 13.1 as filed, by proving the services were delivered.

## 3. Evidence matrix

| Required evidence | Status | Source | Notes |
|---|---|---|---|
| Cardholder made the purchase | **Evidenced** | POS receipt #GA-58812 (Exhibit 1) | Chip read, signed receipt |
| What was purchased (3 sessions) | **Evidenced** | Package terms sheet (Exhibit 2) | Signed 2026-08-14 |
| Session 1 delivered | **Evidenced** | Appointment #A-10433 check-in/completion (Exhibit 3) | 2026-08-14, 10:02–10:41 |
| Session 2 delivered | **Evidenced** | Appointment #A-11207 (Exhibit 3) | 2026-09-18, 14:05–14:47 |
| Session 3 delivered | **Evidenced** | Appointment #A-12118 (Exhibit 3) | 2026-10-23, 11:00–11:38 |
| Cardholder attended (not just booked) | **Evidenced** | Consent form signature pages (Exhibit 4); SMS confirmations (Exhibit 5) | Signature pages only; see data minimization |
| Cardholder later complained about results | **Asserted only** | Merchant statement | Client's message not attached; not needed to win 13.1, but useful context |

All five required elements are Evidenced. The missing message is context only.

## 4. Strength: **Strong**
- Platform system records show check-in and completion times for all three sessions, matching the three sessions purchased.
- A signed consent form for each visit shows the cardholder was physically present.
- The purchase was chip-read and signed, so authorization isn't in question.

## 5. Economics
- Amount at stake: **$1,800.00**
- Dispute fee: **$15.00**
- Partial response: not needed; every session purchased was delivered (3 of 3 = 100% of $1,800).

## 6. Recommendation: **Fight** (full amount, $1,800.00)
System records prove each of the three purchased sessions was delivered and attended, which directly answers a 13.1 claim. The cardholder's later dissatisfaction with results does not make the services "not received." Optional: ask the merchant for the client's post-session message by **2026-12-16** to strengthen the case. Submit without it if it doesn't arrive.

**Data minimization:** The merchant supplied full treatment notes and before/after photos. These are **excluded** from the rebuttal. Exhibit 4 includes only the signature page of each consent form (client name, date, service name, signature).

## 7. Draft rebuttal

> **Re: Visa dispute, reason code 13.1. Case DSP-2026-11-0412. Card ending 7731. Transaction 2026-08-14, $1,800.00**
>
> The cardholder states that services were not provided. Our records show that all services purchased were provided to the cardholder in person, and we request that the dispute be reversed.
>
> 1. **Purchase.** On 2026-08-14 the cardholder bought a package of three laser hair removal sessions for $1,800.00. The card was chip-read and the receipt signed (Exhibit 1). The package terms, signed by the cardholder, describe three sessions (Exhibit 2).
> 2. **Services provided.** All three sessions were completed on 2026-08-14, 2026-09-18 and 2026-10-23. Appointment system records show check-in and completion times for each visit (Exhibit 3).
> 3. **Cardholder present.** The cardholder signed a consent form at each of the three visits (Exhibit 4, signature pages only) and confirmed each appointment by text message the day before (Exhibit 5).
>
> The services were fully provided as purchased.
>
> **Exhibits**
> 1. POS receipt #GA-58812, signed, chip read
> 2. Package terms sheet signed 2026-08-14
> 3. Appointment records #A-10433, #A-11207, #A-12118 with check-in and completion times
> 4. Consent form signature pages for each session (treatment details withheld)
> 5. SMS appointment confirmations from the cardholder

## 8. Merchant prevention note

> Hi Glow Aesthetics team, thanks for sending your records quickly. They made this case easy to respond to. A few changes could stop disputes like this before they start:
> - **Set expectations at sale.** Put "most clients need 6–8 sessions for full results" on the package terms and receipt, and have the client initial it.
> - **Check in after each session.** A short text after each visit gives clients an easy way to raise concerns with you before they call their bank.
> - **Keep a written record of complaints.** Save client messages about results with your notes on how you responded.

## 9. Decision log

```
DECISION LOG
Case ID: DSP-2026-11-0412
Recommendation: Fight
Decision reason codes: DR-01, DR-02
Key evidence relied on: Exhibits 1–5
Evidence gaps: Client's complaint message (context only, not required)
Hard stops checked: Case-level fraud signals [N] · Fabricated/altered evidence [N] · Sanctions/law enforcement [N] · Deadline passed [N]
Sensitive health data excluded from rebuttal: Yes (treatment notes and photos removed)
Risk referral: Yes. 8 disputes in November vs. 3 in the prior 5 months
  (3 ÷ 5 = 0.6 per month; 8 is more than double). Merchant also holds
  prepaid package balances. Refer to merchant risk monitoring.
SOP applied: Sample defaults
Confidence: High. All required elements are backed by system records, not merchant statements.
Human review required: Yes
Prepared by: Claude (AI-assisted draft)    Date: 2026-12-11
Reviewed by: ________   Decision: Approve / Change to ______   Date: ______
```
