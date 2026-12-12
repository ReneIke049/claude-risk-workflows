# Sample Output 3: Deep Dive, Settled Wire to Kessler Dentalwerk GmbH (USD 62,400)

*All names, banks, accounts and figures are fictional. Research findings are written to show the format; they are not real search results. Prepared 2026-12-11. **SOP applied: Fernway Bank TMI-SOP-001 v1.0** ([sample SOP](../../account-transaction-review/sop/sample-tm-investigations-sop.md)).*

## 1. Snapshot and life-cycle stage

| Field | Value |
|---|---|
| Transaction | T00577, cross-border wire (SWIFT, ISO 20022) |
| Customer | Bright Path Dental Supply Inc (C2002), Columbus, OH |
| Counterparty | Kessler Dentalwerk GmbH, Tuttlingen, Germany |
| Amount | USD 62,400.00 (EUR 57,800.00) |
| **Status** | **Released and settled 2026-11-18** |

**Where it is in the life cycle:** settled and final. Nothing can be declined. This review decides whether the payment fits the customer's business or needs further action.

## 2. Payment chain
`Bright Path Dental Supply Inc (Columbus, OH) → Fernway Bank → Atlantic Clearing Bank (New York) → Baden Handelsbank AG (Stuttgart, DE) → Kessler Dentalwerk GmbH (Tuttlingen, DE)`

## 3. Data field check
| Field | Status |
|---|---|
| Debtor and creditor names, addresses, accounts | Present |
| All agents | Present |
| Purpose code (GDDS) and remittance information | Present, consistent with the invoice |
| Travel Rule data | Present |

No missing or inconsistent fields.

## 4. Purpose vs. business
| Claim | Source | Status |
|---|---|---|
| Payment for 1,200 instrument kits for the Evergreen order | Kessler invoice KD-4471 | **Evidenced** |
| Bright Path supplies Evergreen's practices | Distribution agreement dated 2026-10-15 | **Evidenced** |
| Evergreen is paying Bright Path for these orders | November ACH from Evergreen referencing EDP purchase orders | **Evidenced** |
| Goods delivered to Bright Path's Columbus warehouse | Invoice delivery terms (DAP Columbus) | **Evidenced** (shipping record not reviewed) |

The payment is about 3.5 times Bright Path's usual Kessler wire ($62,400 ÷ $17,595.58 = 3.5). That's explained by the new Evergreen agreement, and the ratio is consistent with the jump in Evergreen-driven sales.

## 5. Counterparty research log
*Fictional findings, written to show the format.*

| Check | Source | Date | Finding | Result |
|---|---|---|---|---|
| Registration | German company register | 2026-12-11 | GmbH registered since 1998, Tuttlingen | **Verified** |
| Website / business match | Company website | 2026-12-11 | Manufactures dental and surgical instruments; lists US distributors | **Verified** |
| Address | Map imagery | 2026-12-11 | Industrial manufacturing site at the invoice address | **Verified** |
| Adverse media | News search | 2026-12-11 | No results | Not found |
| Sanctions | Fernway screening system | 2026-12-11 | No match | Clear |

## 6. Location
Customer in Ohio; counterparty in Germany, which is an **expected country** in the customer's profile. Tuttlingen is a known center for surgical and dental instrument manufacturing, which fits the payment.

## 7. History and links
- Long-standing supplier: paid since 2022, most recently on 2026-07-28 ($18,535.34) and 2026-10-06 ($17,595.58).
- Linked to Evergreen's November inbound payments ($134,892), which fund the larger order.
- No pass-through: the wire went to a known supplier for documented goods, not on to a new party.

## 8. Recommendation: **No concern**
Reason codes: TR-01, TR-02. The wire goes to a verified, long-standing supplier in an expected country, for goods documented by invoice and tied to a documented new customer contract. All payment fields are complete. No decline, outreach or referral is needed, because the transaction isn't suspicious (SOP 11.2a applies only to suspicious transactions). The account review's recommended profile update covers the higher volume.

## 9. SOP alignment table

| SOP section | Requirement | Status | Note |
|---|---|---|---|
| 6.1 | Life-cycle stage | **Met** | Settled; nothing to decline |
| 6.2–6.3 | Payment chain and data fields | **Met** | Complete |
| 6.4 | Purpose vs. business | **Met** | All Evidenced |
| 6.5 / 8 | Counterparty research | **Met** | |
| 6.6 / 9 | Location | **Met** | Expected country |
| 6.7 / 10 | Card authentication | **N/A** | Wire |
| 6.8 | History and links | **Met** | |
| 11.1 | Decision | **Met** | No concern |
| 11.3 | Hard stops | **Met** | None |

## 10. Decision log

```
DECISION LOG
Transaction: T00577, USD 62,400.00, Bright Path Dental Supply Inc → Kessler Dentalwerk GmbH (DE)
Rail / life-cycle stage: Cross-border wire (SWIFT ISO 20022) / settled 2026-11-18
Recommendation: No concern
Actions: None needed (not suspicious)
Reason codes: TR-01, TR-02
Key evidence relied on: Invoice KD-4471; Evergreen distribution agreement; Evergreen ACH with EDP references; payment history since 2022; research log
Evidence gaps: Shipping/customs record not reviewed (not required for this outcome)
Hard stops checked: Sanctions [N] · Law enforcement / 314(a) [N] · Insider [N] · Altered documents [N]
SOP applied: Fernway Bank TMI-SOP-001 v1.0 (sample)
Time constraint: None
Confidence: High
Human review required: Yes (approver: Senior Investigator, with the account review)
Prepared by: Claude (AI-assisted draft)    Date: 2026-12-11
Reviewed by: ________   Decision: Approve / Change to ______   Date: ______
```

---
© 2026 Rene Ike. All rights reserved. Shared for viewing and evaluation only; no reuse without written permission. See [LICENSE](../../LICENSE).
