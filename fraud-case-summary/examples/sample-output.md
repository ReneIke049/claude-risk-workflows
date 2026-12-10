# Fraud Case Summary — Case FC-20431

**Recommended disposition:** Confirmed fraud: file SAR (analyst / BSA officer to confirm)
**Typology:** Account takeover (ATO) through a smishing credential compromise
**Net loss:** $6,420.00
**Prepared:** 2026-12-09 · **Status:** Draft for analyst review

*Fictional example output.*

## Case snapshot
- Customer: Dana Whitfield, consumer checking + debit, opened 2023-05-18
- Alert source: customer complaint, 2026-11-04 09:12 CT (date of initial detection)
- Receiving account: "J. Morrell", external account ending 7781

## Timeline
| Date/time (CT) | Event | Detail | Source |
|---|---|---|---|
| 2026-11-03 (earlier) | Suspected smishing text | Customer reports a text "from the bank" asking to confirm her login | Customer call |
| 2026-11-03 21:04 | Password reset | New Android device, IP 203.0.113.45 (Atlanta, GA) | Login logs |
| 21:07 | Phone number changed | — | Account events |
| 21:09 | New payee added | J. Morrell, acct ending 7781 | Account events |
| 21:15 | P2P out | $2,500.00 (success) | Transactions |
| 21:41 | P2P out | $2,500.00 (success) | Transactions |
| 22:58 | P2P out | $1,420.00 (success) | Transactions |
| 23:30 | P2P out | $900.00 (declined, daily limit) | Transactions |
| 2026-11-04 09:12 | Customer disputes | Denies all activity | Customer call |
| 2026-11-04 | Recall requested | $0 recovered as of 2026-11-10 | Recovery notes |

## Typology assessment
The activity is consistent with **account takeover**. Credentials were reset from a device and location never seen on the account. Contact information was changed within 3 minutes, which would block the real customer's alerts. A new payee was added, and funds went out to that payee in quick succession up to the daily limit. The customer's report of a bank-impersonation text indicates the credentials were obtained by smishing.

## Red flags
| # | Red flag | Evidence |
|---|---|---|
| 1 | Password reset from a new device and an out-of-pattern location | Android, Atlanta IP vs. usual iPhone, Dallas |
| 2 | Phone number changed right after the reset | 21:04 → 21:07 |
| 3 | New payee, immediately paid | Added 21:09, first transfer 21:15 |
| 4 | Rapid transfers up to the limit | 4 attempts in about 2.5 hours, final one declined |
| 5 | Customer denies the activity and reports a smishing text | Call, 2026-11-04 |

## Financial impact
- Attempted: $2,500.00 + $2,500.00 + $1,420.00 + $900.00 = **$7,320.00**
- Successful: $2,500.00 + $2,500.00 + $1,420.00 = **$6,420.00**
- Blocked: $900.00 · Recovered: $0.00
- **Net loss: $6,420.00** (customer claim. Liability depends on Reg E review.)

## Recommended actions
- Restore the original phone number and reset credentials with step-up verification
- Block payee J. Morrell / account ending 7781 and add device and IP to the negative list
- Notify the receiving institution of the mule account and keep pursuing the recall
- Process the customer's Reg E claim within required timelines
- Review for other accounts linked to device, IP 203.0.113.45 or account ending 7781

## Draft SAR narrative — INTERNAL / CONFIDENTIAL
[Institution] is filing this SAR to report suspected account takeover fraud and unauthorized electronic funds transfers totaling $6,420.00 from the checking account of its customer, Dana Whitfield, on November 3, 2026.

On November 3, 2026 at 9:04 p.m. CT, an unknown person reset the online banking password for Ms. Whitfield's account using an Android device and IP address 203.0.113.45, which geolocates to Atlanta, Georgia. The customer's normal access is from an iOS device in Dallas, Texas. At 9:07 p.m. the phone number on the account was changed, and at 9:09 p.m. a new person-to-person payee, "J. Morrell," was added with an external account ending in 7781. Between 9:15 p.m. and 10:58 p.m., three transfers to this payee were completed: $2,500.00, $2,500.00 and $1,420.00, totaling $6,420.00. A fourth transfer of $900.00 at 11:30 p.m. was declined for exceeding the daily limit.

On November 4, 2026, Ms. Whitfield contacted [Institution], denied authorizing the activity, and reported receiving a text message the previous day, claiming to be from the bank, that asked her to confirm her login credentials. The activity is consistent with credential compromise through text-message phishing followed by account takeover. The recipient account ending in 7781 appears to have been used to receive the stolen funds.

[Institution] restricted access, reset credentials, blocked the payee, and requested a recall from the receiving institution; no funds had been recovered as of November 10, 2026. Supporting documentation is kept in case file FC-20431.

## Open questions
- Full name and institution of the receiving account holder (ending 7781)
- Whether other customers' accounts show the same device or IP
