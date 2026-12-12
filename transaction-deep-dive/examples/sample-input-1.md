# Sample Input 1: Held outbound international wire

*All names, banks, accounts and figures are fictional.*

**SOP provided:** [Fernway Bank TMI-SOP-001 v1.0](../../account-transaction-review/sop/sample-tm-investigations-sop.md)
**Referred by:** Payments Operations, 2026-12-10 15:40 ET. Wire held by the outbound wire rule (new account pattern of international wires).
**Cut-off:** Fernway's international wire cut-off is 16:00 ET. The hold was carried overnight under SOP 3; a decision is needed before 16:00 ET on 2026-12-11.

## Payment details (ISO 20022 customer credit transfer, as entered)
| Field | Value |
|---|---|
| Status | **Held, not released** |
| Amount | USD 52,000.00 |
| Requested | 2026-12-10 15:12 ET, online banking, user `nl-admin` from IP 203.0.113.58 (Elizabeth, NJ) |
| Debtor | Northline Logistics LLC, 410 Industrial Ave, Elizabeth, NJ, US |
| Debtor account | Fernway Bank business checking ending 2231 |
| Debtor agent | Fernway Bank |
| Intermediary agent | Atlantic Clearing Bank, New York (correspondent) |
| Creditor agent | Harbor Commercial Bank Ltd, Hong Kong |
| Creditor | Golden Bay Trading Ltd |
| Creditor address | *(blank)* |
| Creditor account | HK account ending 7710 |
| Purpose code | GDDS (purchase of goods) |
| Remittance information | "Invoice GB-2240 electronics components" |

## Customer context
- Customer: Northline Logistics LLC (C1001), freight brokerage, Elizabeth, NJ. Expected activity: US-only ACH and a fuel card; no international payments.
- Open TM alert TM-ALT-88213; account review recommends SAR ([account review Example 1](../../account-transaction-review/examples/sample-output-1.md)).
- Prior payments to Golden Bay Trading Ltd: 9 wires, Sep–Nov 2026, totaling $210,500 (from platform records).
- Funding: RTP of $55,000 received 2026-12-09 from Northstar Supply LLC (Phoenix, AZ), first seen 2026-11.

## Documents and statements
1. Invoice GB-2240 from Golden Bay Trading Ltd, uploaded by the customer with the wire: "500 units electronic components, USD 52,000". No shipping terms, no delivery address, no company registration number.
2. Customer statement to the relationship manager by phone, 2026-12-10: "This is for freight equipment for our trucks."
