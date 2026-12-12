# Fernway Bank: Transaction Monitoring & Investigations SOP

**Document:** TMI-SOP-001 · **Version:** 1.0 · **Effective:** 2026-12-01 · **Owner:** BSA/AML Officer · **Approved by:** BSA/AML Committee

> *Fictional sample SOP for a fictional bank, written to show how the account-transaction-review and transaction-deep-dive workflows apply a real procedure. It summarizes publicly available US requirements and payment-network rules as of December 2026. Rules, limits and time frames change: verify against current FinCEN regulations and guidance, the Nacha Operating Rules, Fedwire, RTP, FedNow and card-network rules, and your own institution's policies before relying on any of it.*

---

## 1. Purpose and scope
**1.1** This SOP sets how Fernway Bank ("Fernway") investigates transaction monitoring (TM) alerts and reviews individual transactions on **business deposit accounts and business debit cards**.
**1.2** It covers two kinds of work:
- **Account transaction review** (Sections 5, 8–11): an alert on a customer's activity over a period.
- **Single-transaction deep dive** (Sections 6–11): one payment held, referred or questioned, for example an outbound wire held before release, a card transaction flagged by fraud rules, or a transaction picked out during an account review.
**1.3** Out of scope: sanctions screening alerts (handled under the OFAC SOP), consumer accounts and loan products.

## 2. Roles and approval authority
| Role | Responsibilities |
|---|---|
| TM Analyst | Prepares the review, runs the profile, completes research, drafts the decision and any RFI |
| Senior Investigator | Approves closes and escalations; reviews every SAR recommendation before it goes to the BSA Officer |
| BSA/AML Officer | Makes every SAR filing decision; approves account restrictions and exits |
| Payments Operations | Holds, releases, returns or recalls payments, only on an approved instruction |
| Fraud Operations | Blocks and reissues cards and handles card fraud claims |

**2.1 Approval authority**
| Decision | Approver |
|---|---|
| Close: no further action / close and update the customer profile | Senior Investigator |
| Release a held payment | Senior Investigator (Payments Operations executes) |
| **Decline** (reject) a pending payment | Senior Investigator before the rail's cut-off (Payments Operations executes); BSA Officer informed |
| Keep a payment on hold, return it or request a recall | Senior Investigator same business day; BSA Officer informed |
| **Customer outreach**: fraud verification call or RFI | Senior Investigator approves the questions; Fraud Operations or the relationship owner makes contact (Section 12) |
| Block or reissue a card | Fraud Operations Lead |
| Recommend SAR | Senior Investigator, then BSA Officer decides |
| Restrict or exit the relationship | BSA Officer |

**2.2** No AI tool may file a SAR, close an alert, release, hold or decline a payment, block a card, contact a customer or change a customer profile. AI-prepared work is a draft until approved under 2.1.

## 3. Time frames
| Item | Deadline |
|---|---|
| TM alert disposition | 30 calendar days from the alert date |
| Held outbound payment | Decision before the payment rail's cut-off on the business day of the hold; if more time is needed, Senior Investigator approves an extended hold the same day |
| Card fraud referral | Same business day |
| SAR filing | No later than 30 calendar days after the initial determination that activity is suspicious; up to 60 days if no suspect is identified (31 CFR 1020.320) |
| Continuing activity review | Every 90 days after a SAR is filed; a continuing SAR is due within 120 days of the previous filing |
| Records | Keep all review files, research logs and SAR supporting documents for 5 years |

## 4. Review standard
**4.1** Compare activity to the customer's **expected activity** recorded at onboarding (KYB) and the last periodic review: business type, volumes, rails, counterparties, countries, cash use and card use.
**4.2** Use a **baseline** of the 3 months before the review period, unless the SOP owner sets a different window.
**4.3** Every finding is marked **Evidenced** (supported by bank records or documents), **Asserted only** (the customer says so, but nothing proves it) or **Missing**. A customer statement alone is never Evidenced.
**4.4** Missing data is labeled **Not provided**. A gap leads to an RFI or an escalation, never to a close.

## 5. Account transaction review: required steps
| Step | Requirement | Method |
|---|---|---|
| 5.1 | Volume vs. expected activity, by month and direction | Profile script; flag at ≥150% of expected |
| 5.2 | Rail mix vs. expected rails | Profile script; any unexpected rail ≥ $10,000 in the period is a finding |
| 5.3 | Cash: deposits just under $10,000, deposits that add up past $10,000 within a few days, deposits spread across branches | Profile script; 3+ deposits between $8,000 and $9,999.99 is a structuring indicator |
| 5.4 | Pass-through: inbound funds that leave again within 3 days | Profile script; ≥50% of inbound wire/RTP/cash value is a finding |
| 5.5 | Counterparties: new parties, individuals vs. businesses, share of value | Profile script, then research (Section 8) on the largest new parties |
| 5.6 | Location: counterparties, merchants and branches vs. the customer's location | Profile script and Section 9 |
| 5.7 | Round-dollar amounts on wires and instant payments | Profile script; ≥60% exact multiples of $1,000 is an indicator |
| 5.8 | Card authentication on the customer's own cards | Profile script and Section 10 |
| 5.9 | Deep dive on the largest or most unusual transactions | Section 6, at least the top 2 by value among flagged activity |
| 5.10 | Typology assessment | Name the typology the findings point to (for example funnel account, structuring, rapid movement of funds, trade-based money laundering indicators, compromised card) or state that none fits |

## 6. Single-transaction deep dive: required steps
| Step | Requirement |
|---|---|
| 6.1 | Identify the rail and **where the payment is in its life cycle** (Section 7), and state what can still be done: stop, return, recall, dispute or nothing |
| 6.2 | Reconstruct the payment chain: originator, originating bank, any intermediary banks, beneficiary bank, beneficiary; for cards, cardholder, merchant, acquirer and network |
| 6.3 | Check the payment data against the rail's required fields (Section 7) and note anything missing, truncated or inconsistent |
| 6.4 | Compare the stated purpose with the customer's business and documents (invoice, contract, purchase order, shipping records) |
| 6.5 | Research the counterparty or merchant (Section 8) |
| 6.6 | Compare counterparty or merchant location with the customer's location (Section 9) |
| 6.7 | For card transactions, review authentication (Section 10) |
| 6.8 | Place the transaction in the customer's history: first time, part of a pattern, linked to a funding transaction |
| 6.9 | Decide under Section 11 and record the reason codes |

## 7. Payment life cycle reference
*Summary of public rules for orientation only; confirm the current rule before acting.*

| Rail | Life cycle | Key data to check | What can still be done |
|---|---|---|---|
| **ACH** (Nacha) | Originator → ODFI → ACH Operator → RDFI → settlement (same day or next days); returns flow back RDFI → ODFI | SEC code (CCD/CTX for business, PPD/WEB for consumer), company name and ID, entry description, addenda (remittance), IAT fields for international | Most returns within **2 banking days** of settlement (for example R01, R02, R03); unauthorized consumer debits up to **60 days** (R05, R07, R10, R11); unauthorized corporate debit R29 within 2 banking days; reversals only for specific errors within 5 banking days |
| **Domestic wire** (Fedwire) | Originator → originating bank → Fedwire → beneficiary bank → beneficiary; settles in real time | ISO 20022 message (Fedwire moved to ISO 20022 on July 14, 2025): debtor and creditor names, addresses, accounts, agents, purpose and remittance information; Travel Rule data for transfers of $3,000 or more | **Final and irrevocable** once sent; only a recall request to the beneficiary bank, which it may refuse. The real control point is **before release** |
| **Cross-border wire** (SWIFT) | Originator → ordering bank → correspondent/intermediary bank(s) → beneficiary bank → beneficiary | ISO 20022 (SWIFT ended MT/MX coexistence for payments on November 22, 2025): full ordering-customer and beneficiary details, intermediary agents, purpose and remittance information; watch for stripped or vague fields | Effectively irrevocable once sent; recall request through correspondents, rarely successful after credit. Control point is **before release** |
| **RTP / FedNow** | Sender's bank → network → receiver's bank → receiver, in seconds, 24/7 | Sender and receiver names and accounts, remittance information; network limit is $10 million on both (RTP from February 2025, FedNow from November 2025), and banks can set lower limits | **Irrevocable** once settled; only a request for return of funds, which the receiver's bank may decline. Control point is **before submission** |
| **Card** (Visa/Mastercard) | Authorization (issuer approves or declines in real time) → clearing → settlement → dispute window | Card present or not, entry mode (chip, contactless, swipe, keyed, e-commerce, card on file), cardholder verification (PIN, device, signature, none), 3DS result, AVS and CVV results, MCC, merchant location, device and IP for card-not-present | Block the card at any time; disputes generally up to 120 days from the transaction for most reason codes; the network decides liability (3DS and chip shift some fraud liability to the issuer or merchant) |
| **Cash** | Deposited at a branch or ATM; available as soon as it is posted | Branch or ATM location, conductor identity at the branch, amount, time | Currency Transaction Report required when cash in or out is **more than $10,000** in a business day (multiple transactions aggregated); structuring to avoid it is a federal crime (31 USC 5324) regardless of the source of funds |

## 8. Counterparty and merchant internet research
**8.1 When required.** For every deep dive (6.5), and in account reviews for the largest new counterparties covering at least 50% of new-counterparty value.
**8.2 Sources (public only).**
| Check | Source | What it can show |
|---|---|---|
| Registration | State Secretary of State business registry; for foreign entities the national company registry | Exists, active, formation date, registered agent, officers |
| Website and domain | Company website; domain registration date (WHOIS) | Real business presence; a new domain or template site is a weak signal |
| Address | Map and street-level imagery | Office, warehouse or storefront vs. residence, virtual office or mailbox |
| Business match | Website, reviews, trade directories, LinkedIn company page | Whether the business sells what the payment says it does |
| Adverse media | News search for the name plus terms like fraud, scam, indicted, sanctions, money laundering | Public allegations; note date and outlet |
| Card merchants | Merchant website, MCC vs. what the merchant actually sells | MCC mismatch, merchants known for fraud complaints |
| Trade (for goods payments) | Public import/export records where available | Whether the counterparty actually trades the goods named |

**8.3 Record every check** in a research log: source, URL or registry ID, date accessed, finding, and result (**Verified**, **Inconsistent** or **Not found**).
**8.4 Rules.**
- Use public sources and bank-approved databases only. No pretexting, no creating accounts, no contacting the counterparty.
- Search the counterparty's name, never the customer's personal identifiers (SSN, DOB, account numbers) in public tools.
- "Not found" is not proof of wrongdoing, and a website is not proof of legitimacy. Weigh research alongside bank records.
- Internet research does not replace sanctions screening; any possible sanctions match goes to the OFAC process (11.3).

## 9. Location analysis
**9.1** Compare the customer's location with each counterparty's, merchant's and branch's location.
**9.2** Findings that need explanation:
- Cash deposits at several branches, or outside the customer's home state, with no business reason
- Card-present transactions far from the customer's usual area, especially on the same day as local card-present use (impossible travel)
- Card-not-present purchases shipped or billed to a location that doesn't match the customer (AVS mismatch)
- Inbound payers spread across many states or countries for a business that serves a local market
- Beneficiaries in countries not in the expected activity
**9.3** A location difference is a question, not a conclusion: national shippers and online suppliers are normal for some businesses.

## 10. Card authentication review
| Signal | Stronger | Weaker |
|---|---|---|
| Card present | Chip or contactless with PIN or device verification | Swipe; keyed (manual) entry at a card-present merchant |
| Card not present | 3DS authenticated, AVS and CVV match, known device | No 3DS, AVS mismatch, CVV not provided, new device or IP |
| Pattern | Matches the customer's usual merchants, amounts and locations | Small charges under $10 just before a large one (card testing); new merchant category; distant location |
**10.1** A keyed or card-not-present transaction without 3DS, outside the customer's usual pattern, is referred to Fraud Operations the same business day for a verification call to the customer (12.1). Until the customer confirms, further authorizations with the same pattern should be declined.

## 11. Decision rules
**11.1 Outcomes**
| Outcome | Use when |
|---|---|
| **Close: no further action** | All findings are explained by Evidenced information |
| **Close: update customer profile** | Activity is legitimate but no longer matches the expected activity; the profile update is approved with the close |
| **Release payment** (deep dive) | The payment is consistent with the customer's business and Evidenced by documents and research |
| **Decline payment** (deep dive, pending payments only) | The payment is suspicious and the concern can't be resolved before the cut-off, or outreach didn't resolve it. Declining is the default for a suspicious pending payment: wires, RTP and FedNow can't be pulled back once sent |
| **Customer outreach** | A conversation with the customer could resolve the concern: a fraud verification call ("did you make this payment?") or a business-purpose RFI. A pending payment stays on hold until the answer comes back or the cut-off forces a decline |
| **Escalate** | Findings are unexplained, an RFI is needed, or the payment should stay on hold pending review |
| **Recommend SAR** | Facts support a reasonable suspicion of money laundering, structuring, fraud or other suspicious activity; the BSA Officer decides |
| **Refer to Fraud Operations** | Likely card or account compromise affecting the customer |
**11.2** Structuring indicators (5.3) are never closed on a customer explanation alone.
**11.2a Suspicious transactions are never left unaddressed.** Every suspicious transaction ends in at least one of: decline (if still pending), customer outreach, fraud referral, or escalation with a SAR recommendation. Decline and outreach can go together: decline the payment and send an RFI. Neither replaces a SAR when the facts support one.
**11.3 Hard stops: escalate the same day, never close or release.**
- Possible sanctions match on any party or country (OFAC process)
- Subpoena, law-enforcement request or 314(a) match
- Employee or insider involvement
- Evidence that documents provided by the customer were altered

## 12. Customer outreach
**12.1 Two kinds of outreach**
| Type | Purpose | Who contacts | How |
|---|---|---|---|
| **Fraud verification** | Confirm whether the customer made or authorized a transaction (card, ACH debit, wire request) | Fraud Operations | Call the phone number **on file**, never a number from the payment, invoice, email or caller; use the bank's verification script |
| **Business-purpose RFI** | Understand the purpose of activity and get documents | Relationship owner | Written request through known contact details |
**12.2** Analysts draft outreach; a Senior Investigator approves the questions before contact.
**12.3** Outreach asks neutral questions only (did you make this payment; purpose; relationship with the counterparty; documents). It never mentions alerts, monitoring, investigations or SARs. Disclosing a SAR, or information that would reveal one, is prohibited (31 USC 5318(g)(2)).
**12.4** When a payment is declined, the customer is told only that it could not be processed and who to contact; the reason is not described in monitoring terms.
**12.5** A customer's answer is **Asserted only** until documents or bank records support it, and it never resolves structuring indicators on its own (11.2).

## 13. Documentation
**13.1** Every review ends with: findings with sources, typology assessment, decision with reason codes, and an approval block.
**13.2** SAR recommendations include a draft narrative that answers who, what, when, where, why and how, in chronological order, with amounts and dates. SAR content stays in a section marked **Internal: SAR confidential**.
**13.3 Reason codes**
TR-01 Activity matches expected profile · TR-02 Explained by Evidenced documents · TR-03 Profile update required · TR-04 Unexplained volume or rail change · TR-05 Structuring indicators · TR-06 Rapid movement / pass-through · TR-07 Unverified or inconsistent counterparties · TR-08 Geography outside expected activity · TR-09 Card compromise indicators · TR-10 Hard stop

## 14. Quality assurance
**14.1** The Senior Investigator QA-reviews 10% of closed alerts each month, all SAR recommendations, and all AI-prepared reviews in the first 90 days after a workflow change.
**14.2** Profile-script thresholds are changed only by updating this SOP and the matching thresholds file together.

## 15. Use of AI tools
**15.1** AI tools may draft reviews, research logs, RFIs and SAR narratives under this SOP. Every figure must come from the profile script or a shown calculation.
**15.2** AI tools may not decide, file, contact, hold, release, decline or block (2.2), and may not search customer personal identifiers in public tools (8.4).

## Revision history
| Version | Date | Change |
|---|---|---|
| 1.0 | 2026-12-01 | Initial version |
