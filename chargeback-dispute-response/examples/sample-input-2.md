# Sample Input 2: Salon, refund promised but not processed

*All names, businesses, cards and figures are fictional.*

## Dispute record
- Case ID: DSP-2026-12-0057
- Network: Visa
- Reason code: 13.6 Credit Not Processed
- Transaction: $185.00 on 2026-10-29, card-present (tap), card ending 2290
- Dispute amount: $185.00
- Dispute received: 2026-12-02
- Response due (per acquirer): 2026-12-14
- Dispute fee: $15.00
- Cardholder claim: "Salon agreed to refund me for a color service that went wrong. Never received the refund."

## Merchant profile
- Merchant: The Color Room (M012)
- Vertical: Hair salon, MCC 7230
- On platform since: 2023-07
- Disputes in the last 6 months: 4 (about one a month)

## Transaction data (from platform records)
| Date | Event | Record |
|---|---|---|
| 2026-10-29 | Color service, $185.00 | Receipt #CR-30117, tap |
| 2026-10-29 → 2026-12-11 | Refunds on this card | **None found** |

## Evidence supplied by the merchant
1. Receipt #CR-30117
2. Screenshot of a text from the owner to the client on 2026-10-30: "So sorry about how this turned out. We'll refund the full amount, you should see it in a few days."
3. Merchant statement: "The owner meant to process it but it got missed during a busy week. We'd rather not lose the fee too. Can we fight it?"
