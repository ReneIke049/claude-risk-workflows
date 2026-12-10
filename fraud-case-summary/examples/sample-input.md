# Sample input — Fraud Case Summary

*All data is fictional.*

**Alert:** Case FC-20431 · Source: customer complaint received 2026-11-04 09:12 CT

**Customer profile**
- Dana Whitfield, consumer checking + debit card, account opened 2023-05-18
- Normal pattern: payroll ACH every two weeks, debit card spend, about 2 P2P transfers a month to 1 known payee
- Usual login: iOS device "iPhone-DW", IPs in Dallas, TX

**Login / account events**
- 2026-11-03 21:04 CT: password reset via email link, new Android device, IP 203.0.113.45 (geolocates to Atlanta, GA)
- 21:07: phone number on file changed
- 21:09: new P2P payee added: "J. Morrell", external account ending 7781
- 21:15: P2P transfer $2,500.00 to J. Morrell (success)
- 21:41: P2P transfer $2,500.00 to J. Morrell (success)
- 22:58: P2P transfer $1,420.00 to J. Morrell (success)
- 23:30: P2P transfer $900.00 to J. Morrell (declined, daily limit)

**Customer contact**
- 2026-11-04 09:12: customer called. Denies all activity, says she got a text "from the bank" the day before asking her to confirm her login.

**Recovery**
- Recall requested from the receiving institution 2026-11-04; $0 recovered as of 2026-11-10
