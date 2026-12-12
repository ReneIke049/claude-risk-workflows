# Sample Input 2: Business debit card transaction flagged by fraud rules

*All names, businesses, cards, devices and figures are fictional.*

**SOP provided:** [Fernway Bank TMI-SOP-001 v1.0](../../account-transaction-review/sop/sample-tm-investigations-sop.md)
**Referred by:** Account review of Bright Path Dental Supply Inc (TM-ALT-88407), 2026-12-11.

## The transaction (T00595)
| Field | Value |
|---|---|
| Card | Business debit card ending 4417, Bright Path Dental Supply Inc |
| Amount | USD 3,960.00 |
| Merchant | TechZone Electronics Outlet, Miami, FL |
| MCC | 5732 (electronics stores) |
| Acquirer | Coastal Merchant Services |
| Authorized | 2026-11-25 13:42 ET |
| Cleared / settled | 2026-11-26 |
| Card present | N |
| Entry mode | Keyed (manual entry) |
| Cardholder verification | None |
| 3DS | Not used |
| AVS | No match (billing ZIP entered: 33139; card on file: 43215) |
| CVV | Not provided |

## Related card activity (from platform records)
| Txn | Date / time (ET) | Merchant | Location | Amount | Present? | Entry | Verification | 3DS | AVS |
|---|---|---|---|---|---|---|---|---|---|
| T00590 | 2026-11-24 22:05 | QuickDonate Online | Wilmington, DE | $1.00 | N | e-commerce | none | not used | no match |
| T00591 | 2026-11-24 22:11 | StreamBox Media | Wilmington, DE | $4.99 | N | e-commerce | none | not used | no match |
| T00594 | 2026-11-25 12:31 | Panera Bread | Columbus, OH | $174.81 | Y | chip | PIN | N/A | N/A |
| **T00595** | **2026-11-25 13:42** | **TechZone Electronics Outlet** | **Miami, FL** | **$3,960.00** | **N** | **keyed** | **none** | **not used** | **no match** |

## Customer's usual card pattern (Jun–Nov 2026)
- All 36 card-present purchases in Ohio, chip or contactless with PIN or device verification
- Online purchases only at two known suppliers (Uline, Amazon Business), all with 3DS authenticated and AVS match
- Card ending 4417 is held by the office manager in Columbus, OH
