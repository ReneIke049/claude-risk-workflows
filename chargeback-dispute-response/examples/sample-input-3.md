# Sample Input 3: Salon, card-absent fraud claim, run against an SOP

*All names, businesses, cards, devices, IP addresses and figures are fictional.*

**SOP provided:** [Fernway Payments Card Dispute Management SOP, DSP-SOP-001 v1.0](../sop/sample-disputes-sop.md). Apply it and include an SOP alignment table.

## Dispute record
- Case ID: DSP-2026-12-0031
- Network: Visa
- Reason code: 10.4 Other Fraud: Card-Absent Environment
- Transaction: $320.00 on 2026-11-07, card-not-present (card on file in the merchant's booking app), card ending 5148
- Dispute date (processing date): 2026-12-03
- Dispute received by Fernway: 2026-12-04
- Working deadline (acquirer due date): 2026-12-23
- Dispute fee: $15.00
- Cardholder claim: "I did not make this purchase."

## Merchant profile
- Merchant: Luxe Hair Studio (M001), hair salon, MCC 7230, on platform since 2023-04
- Disputes by month: May 1, Jun 2, Jul 1, Aug 2, Sep 2, Oct 2, Nov 3

## Booking record for the disputed transaction
- Booking #LX-77120 made 2026-11-02 in the booking app, logged in as account `client-88412`
- Service: Balayage + cut, prepaid in full in the app: $320.00
- Appointment 2026-11-07: checked in 13:02, completed 15:41 (stylist: J. Moreno)
- No photo ID check or signature is taken at check-in

## Transaction history on card ending 5148 at Luxe Hair Studio (from platform records)
| Date | Amount | Service | Login ID | Device ID | IP address | Disputed? |
|---|---|---|---|---|---|---|
| 2026-05-15 | $210.00 | Cut + gloss | client-88412 | dvc-7f3a91c2 | 203.0.113.24 | No |
| 2026-08-01 | $95.00 | Blowout | client-88412 | dvc-7f3a91c2 | 198.51.100.77 | No |
| 2026-10-10 | $60.00 | Fringe trim | client-88412 | dvc-7f3a91c2 | 203.0.113.24 | No |
| **2026-11-07** | **$320.00** | **Balayage + cut (disputed)** | client-88412 | dvc-7f3a91c2 | 203.0.113.24 | **Yes, 10.4** |

No fraud reports on any of the earlier transactions.

## Evidence supplied by the merchant
1. Booking confirmation #LX-77120 with account ID and timestamp
2. Check-in and completion record for 2026-11-07
3. Appointment reminder SMS (sent 2026-11-06) and the client's reply "See you tomorrow!"
4. Merchant attestation form DSP-F2, signed by the owner on 2026-12-08
5. Merchant statement: "She's been a regular since May. She sat in our chair for over two and a half hours that day."

## Case timeline so far
- 2026-12-04 (Fri): received and triaged
- 2026-12-07 (Mon): evidence request sent to merchant
- 2026-12-08: merchant evidence received
