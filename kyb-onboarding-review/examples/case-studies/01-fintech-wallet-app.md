# Case study 1 — Pocketline Inc. (Fintech / wallet app)

*All data is fictional. Reviewed against the [sample SOP](../../../sample-sops/b2b-onboarding-edd-sop.md) v1.1.*

## Application & verification (input)
- **Entity:** Pocketline Inc., Delaware corporation (2021), operating office Denver, CO; good standing confirmed
- **Business:** consumer app where about 420,000 users hold, send and spend a stablecoin; debit card issued through a **sponsor-bank program** (First Prairie Bank, fictional)
- **Why the stablecoin:** in-app balances and instant transfers between users
- **Requested:** mint/redeem account · **Expected:** $20M/month mint and redeem
- **Financials (audited 2025):** revenue $14M; platform volume $180M
- **Licenses:** FinCEN MSB; money transmitter licenses in 44 states + DC; **no New York license**; the app blocks NY residents at signup (configuration evidence)
- **Sponsor-bank program:** card program agreement shows First Prairie issues the card and oversees the card program's BSA controls; stablecoin custody is through a chartered trust company partner
- **Ownership:** Ana Reyes (CEO) 32%, Jordan Mills (CTO) 28%, Foxglove Ventures Fund II 22%, others under 10%
- **Control persons:** CEO, CFO, CCO (full-time, 12 years AML), 5 directors; IDV pass for all
- **Screening:** all clear; no adverse media; no history with failed crypto firms
- **Their customer KYC:** full KYC (IDV, SSN verification, sanctions screening) before any wallet activity; no no-KYC tier
- **Program:** blockchain analytics on deposits and withdrawals; Travel Rule vendor; transaction monitoring with fraud and scam rules; 2026 independent audit, no open findings
- **Wallets:** 2 wallets, ownership proven by signed message; exposure: exchanges 88%, DeFi 7%, payment processors 4.2%, scam (indirect) 0.8%
- **Bank account:** in Pocketline Inc.'s own name

## KYB review (output)
**Entity type:** Fintech / wallet app · **Risk rating:** Medium · **Recommendation:** Approve with conditions · **Review:** every 2 years

**Summary:** A licensed consumer wallet app with strong customer KYC, a full-time compliance officer and clean on-chain results. It is rated Medium rather than Low because it is consumer-facing at scale, with typical scam and account-takeover exposure, and because responsibilities are split across a sponsor bank and a custody partner.

| Check | Finding | Source |
|---|---|---|
| Legal existence & address | Active, good standing; Denver operating office | Registry |
| Licensing | MSB + 44 states + DC; NY not licensed and geoblocked | NMLS, FinCEN, config evidence |
| Licensing reality check | User geography matches licensed states | User report |
| Sponsor-bank program | Bank issues the card; Pocketline holds its own MTLs for stablecoin activity | Program agreement |
| UBOs & control persons | Reyes 32%, Mills 28%; all control persons verified | Cap table, IDV |
| Their customer KYC | Full KYC before activity; no no-KYC tier | Procedure, samples |
| On-chain | No direct high-risk exposure; 0.8% indirect scam | Analytics |
| Expected volume | $20M vs. $15M/month 2025 run rate ($180M ÷ 12) = 1.33x, consistent with growth | Financials |
| Bank account | Own name | Bank letter |

**Mitigants:** licensed in every market served; NY blocked; strong KYC; independent audit clean.
**Conditions / RFIs:** (1) letter from First Prairie confirming the division of BSA responsibilities for the card program; (2) quarterly scam and account-takeover metrics for the first year.
