# Fernway Payments: Card Dispute Management SOP

**Document:** DSP-SOP-001 · **Version:** 1.0 · **Effective:** 2026-12-01 · **Owner:** Head of Payments Risk · **Approved by:** Risk Committee

> *Fictional sample SOP for a fictional payment facilitator (PayFac), written to show how the chargeback-dispute-response workflow applies a real procedure. It summarizes publicly available Visa and Mastercard dispute rules as of December 2026. Network rules change and the full rulebooks contain detail not reflected here: verify against the current Visa Core Rules, Visa Dispute Management Guidelines, the Mastercard Chargeback Guide and your acquirer's instructions before relying on any of it.*

---

## 1. Purpose and scope
**1.1** This SOP sets how Fernway Payments ("Fernway") handles card disputes on transactions processed for its sub-merchants: salons, spas, barbershops, medspas, massage and nail studios.
**1.2** It covers Visa and Mastercard first-cycle disputes (chargebacks), representment, and the decision to escalate to pre-arbitration. Arbitration filings are handled by the Head of Payments Risk with Legal and are out of scope.
**1.3** Fernway is liable to its sponsor acquirer for every dispute on its sub-merchants' transactions. A sub-merchant's inability to cover a lost dispute becomes a Fernway loss.

## 2. Roles and approval authority
**2.1 Disputes Analyst:** prepares the decision package, requests evidence, drafts the response.
**2.2 Disputes Lead:** approves decisions per the table below and performs QA.
**2.3 Payments Risk:** receives Risk referrals (Section 10) and owns any merchant-level action (reserves, limits, holds).

**2.4 Approval authority**

| Decision | Amount | Approver |
|---|---|---|
| Accept | Any amount | Disputes Analyst, recorded in the decision log |
| Fight | Up to $250 | Disputes Analyst |
| Fight | Over $250 up to $5,000 | Disputes Lead |
| Fight | Over $5,000 | Head of Payments Risk |
| Escalate (Section 4.3 hard stop) | Any amount | Disputes Lead, same business day |
| Escalate to pre-arbitration / arbitration | Any amount | Head of Payments Risk |

No AI tool may submit, accept or close a dispute. AI-prepared packages are drafts until approved under 2.4.

## 3. Timeframes
**3.1 Network timeframes (reference).** Visa generally gives the acquirer 30 days from the dispute processing date to respond, with a further 30 days at pre-arbitration. Mastercard generally gives 45 days for a second presentment. Cardholders generally have up to 120 days to file most dispute types. Exceptions apply by reason code.
**3.2 Working deadline.** Fernway's sponsor acquirer requires our response **10 calendar days before** the network deadline. The acquirer's due date on the dispute notice is the working deadline. All dates below count back from it.
**3.3 Internal schedule**

| Step | Deadline |
|---|---|
| Intake and triage (Section 4) | Within 1 business day of receipt |
| Evidence request sent to merchant | Within 1 business day of receipt |
| Merchant evidence due | 5 calendar days after the request, and never later than 4 days before the working deadline |
| Decision package approved | 2 days before the working deadline |
| Response submitted | 1 day before the working deadline |

**3.4** If 3 or fewer days remain at intake, mark the case **URGENT** and route it to the Disputes Lead immediately.
**3.5** If the working deadline has passed, the case is **Accepted**. Record reason DR-09 and notify the Disputes Lead.

## 4. Intake and triage
**4.1** Confirm: network, reason code, amount, transaction date, dispute date, working deadline, card-present or card-not-present, ARN.
**4.2** Match the disputed transaction to a booking or service record in the platform. **A transaction with no matching appointment, check-in or service record is a hard stop (4.3a).**
**4.3 Hard stops (Escalate, never Fight):**
- a) No matching booking or service record for the transaction
- b) Two or more disputes from the same card or cardholder at the same merchant within 90 days
- c) Goods or services that don't match the merchant's registered business (possible transaction laundering)
- d) Evidence that appears altered or created after the dispute date
- e) Any sanctions, law-enforcement or subpoena reference

## 5. Evidence requirements by reason code
**5.1** The analyst builds an evidence matrix marking each requirement **Evidenced**, **Asserted only** or **Missing**. A merchant statement alone is never Evidenced.
**5.2** Every Fight response must include a **signed merchant attestation** (Fernway form DSP-F2) confirming the evidence is genuine and unaltered.

**5.3 Requirements**

| Network / code | Merchant must show | Required evidence |
|---|---|---|
| Visa 10.4 Other Fraud, Card-Absent | The cardholder made or authorized the transaction | Either **(a)** Visa Compelling Evidence 3.0 (5.4), or **(b)** proof the cardholder received the service: a check-in or completion record **plus** proof of identity at the visit (signed service record, photo ID check or card-present payment on the same visit) |
| Visa 13.1 Services Not Received | The service was provided | Check-in and completion records for each service purchased; signed service record (minimum necessary, Section 7) |
| Visa 13.2 Cancelled Recurring | No valid cancellation before the charge | Membership terms accepted at sign-up (timestamped), cancellation method in the terms, no cancellation request on record before the charge date |
| Visa 13.3 Not as Described | The service matched what was sold | Service description at booking, client communications, any offer to correct the service and the client's response |
| Visa 13.6 Credit Not Processed | A refund was issued, or none was owed | Refund record, or the refund policy accepted at purchase and no refund promise on record |
| Visa 13.7 Cancelled Services | The charge followed a disclosed policy | Cancellation or no-show policy accepted at booking with a timestamp, reminder messages sent, appointment log showing no cancellation within the policy window |
| Visa 12.6.1 Duplicate Processing | The charges are separate, or one was reversed | Itemized records for each charge, or the reversal record |
| Mastercard 4837 No Cardholder Authorization | The cardholder authorized the transaction | Card-on-file consent, authentication data (for example 3DS), proof of the client's visit and relationship history |
| Mastercard 4853 Cardholder Dispute | Same as the matching Visa 13.x scenario | Same evidence as the matching Visa row |
| Mastercard 4834 Point-of-Interaction Error | Correct amount or separate charges | Itemized transaction records |

**5.4 Visa Compelling Evidence 3.0 (10.4 only).** CE 3.0 qualifies only when **all** of these are met:
- At least **two prior transactions** on the **same card** at the **same merchant**
- Each prior transaction is **120 to 365 days** before the dispute date
- Neither prior transaction has a fraud dispute or fraud report against it
- At least **two** of these data elements match across the disputed and both prior transactions: customer account/login ID, delivery address, device ID or fingerprint, IP address. **One of the two must be the device ID/fingerprint or the IP address.**
- An item or service description is provided for all three transactions

If any condition is not met, CE 3.0 does not apply; use option (b) in 5.3 instead. Never describe a case as CE 3.0-qualified unless every condition is Evidenced.

## 6. Decision rules
**6.1 Fight** when every required element in 5.3 is Evidenced, the signed attestation (5.2) is on file, and no hard stop applies.
**6.2 Fight (partial)** when the evidence supports only part of the amount (for example, 2 of 3 package sessions delivered). Contest the supported part; accept the rest.
**6.3 Accept** when a required element is Missing and cannot be obtained by the merchant evidence deadline (3.3), the merchant was at fault, or the deadline has passed.
**6.4 Minimum amount.** Disputes **under $25** are accepted unless they are part of a pattern under Section 10, because the cost of preparing a response exceeds the amount.
**6.5 No double refunds.** When a dispute is accepted, the merchant must not also refund the cardholder. The analyst states this in the merchant notice.
**6.6** A won dispute still counts toward network monitoring. Prevention guidance (Section 9) is required on every case, won or lost.

## 7. Data minimization: health information
**7.1** Medspa records can contain health information. Responses include only: client name, date and time of visit, service name, amount and the signature page of a consent or service form.
**7.2** Never include diagnoses, medical history, treatment notes, prescriptions or before/after photos. If a merchant supplies them, exclude them, record the exclusion in the decision log and remind the merchant not to send them.

## 8. Response quality checklist
Every response must have:
- **8.1** A one-paragraph summary addressing the reason code as filed
- **8.2** A point-by-point answer to each requirement in 5.3, each pointing to a numbered exhibit
- **8.3** An exhibit list, and exhibits limited per Section 7
- **8.4** No internal risk ratings, monitoring status or fraud suspicions
- **8.5** The signed merchant attestation (5.2) on file (not sent to the issuer)

## 9. Merchant communication
**9.1** Every case closes with a merchant notice: the outcome, what the merchant must or must not do (Section 6.5), and 2 to 4 specific prevention steps for their business.
**9.2** Notices never mention monitoring status, risk ratings or referrals.

## 10. Risk referral (merchant-level signals)
**10.1** Decide the case on its own evidence, then refer the merchant to Payments Risk when any of these apply:
- a) Disputes this month exceed **2×** the merchant's prior 6-month monthly average **and** total at least 3
- b) The merchant's monthly dispute ratio is at or above the Watch level in the Merchant Risk Monitoring Policy (PMP-001)
- c) The merchant has been on the platform under 6 months and sells prepaid packages or memberships
- d) Three or more disputes of the same reason code in 30 days
**10.2** A referral does not change the case decision and is not mentioned to the merchant.

## 11. Records and QA
**11.1** Keep every decision package, including the decision log and attestation, for 5 years.
**11.2** The Disputes Lead QA-reviews **10%** of closed cases each month, plus **all** AI-prepared packages in the first 90 days after a workflow change.
**11.3** QA findings and win rates by reason code are reported monthly to Payments Risk.

## 12. Decision reason codes
DR-01 All required evidence present · DR-02 Service delivery proven · DR-03 Policy disclosed and accepted · DR-04 Cardholder authorization proven (incl. CE 3.0) · DR-05 Refund already issued · DR-06 Merchant error · DR-07 Required evidence missing and not obtainable · DR-08 Below minimum amount (6.4) · DR-09 Deadline passed · DR-10 Hard stop: escalated

## Revision history
| Version | Date | Change |
|---|---|---|
| 1.0 | 2026-12-01 | Initial version |
