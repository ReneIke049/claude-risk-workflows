# Case study 2 — Meridian Merchant Services LLC (Payment processor)

*All data is fictional. Reviewed against the [sample SOP](../../../sample-sops/b2b-onboarding-edd-sop.md) v1.1.*

## Application & verification (input)
- **Entity:** Meridian Merchant Services LLC, Georgia (2019), Atlanta; good standing confirmed
- **Business:** lets about 6,500 merchants accept stablecoin payments and settle in USD or stablecoins
- **Requested:** mint/redeem and settlement API · **Expected:** $35M/month
- **Licenses:** FinCEN MSB; money transmitter licenses in 40 states
- **Merchant mix by volume:** e-commerce retail 61%, travel 14%, **nutraceuticals/subscriptions 11%**, **online gaming/sweepstakes 6%**, other 8%
- **Merchant underwriting:** written policy with a prohibited list; restricted categories allowed "with management approval"
- **Sub-merchants:** 3 payment facilitators onboard about 900 **sub-merchants that Meridian does not underwrite itself**
- **Merchant monitoring:** chargeback and refund monitoring; **no blockchain analytics on merchant settlement wallets**
- **Ownership:** Carla Duarte 60% (CEO), Peachtree Growth Partners 40%; control persons verified; screening clear
- **Bank account:** own name · **Wallets:** ownership proven; exposure clean

## KYB review (output)
**Entity type:** Payment processor · **Risk rating:** High · **Recommendation:** Escalate for EDD · **Review:** every year

**Summary:** The company and its owners verify cleanly, but the risk sits in its merchant base. 17% of volume (11% + 6%) comes from high-risk categories, about 900 sub-merchants arrive through payment facilitators without Meridian's own underwriting (a nested-services pattern), and merchant settlement wallets aren't screened on-chain.

| Check | Finding | Source |
|---|---|---|
| Licensing | MSB + 40 states; merchants in other states need confirmation | NMLS |
| Merchant underwriting | Policy exists; restricted categories approved case by case | Policy |
| High-risk concentration | 17% of volume in nutraceuticals and gaming/sweepstakes | Merchant mix |
| Nested activity | ~900 sub-merchants via 3 payfacs, not underwritten by Meridian | Questionnaire |
| On-chain controls | No screening of merchant settlement wallets | Questionnaire |
| Ownership | Duarte 60%; fund 40% with no 25%+ individual | Cap table |

**EDD and RFIs:** sweepstakes legality by state and how it's checked; underwriting files for the top 20 restricted-category merchants; payfac agreements and how Meridian oversees sub-merchant underwriting; plan and timeline for settlement-wallet screening; licensing coverage for all merchant states.
**Likely conditions if approved:** sub-merchant volume capped until oversight is evidenced; settlement-wallet screening before stablecoin settlement goes live; quarterly merchant-mix reporting.
