# Case study 1 — Pocketline Inc. (Fintech / wallet app) · full memo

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

## KYB Onboarding Review — Pocketline Inc. (full memo)

- **Entity type:** Fintech / wallet app (sponsor-bank program)
- **Recommendation:** Approve with conditions
- **Risk rating:** Medium (review every 2 years; approver: senior analyst, SOP 7)
- **Prepared:** 2026-12-09 · **Status:** Draft for analyst review

*Fictional example output, reviewed against the [sample SOP](../../../sample-sops/b2b-onboarding-edd-sop.md) v1.1.*

### Summary
Pocketline is a licensed U.S. consumer wallet app with about 420,000 users who hold, send and spend a stablecoin, with a debit card issued through a sponsor bank. Licensing, ownership, the customer's own KYC and its AML program are well evidenced, and its wallets show no direct high-risk exposure. It is rated Medium because it is consumer-facing at scale, with typical scam and account-takeover exposure, and because BSA responsibilities are split across Pocketline, its sponsor bank and a custody partner. Two items were not provided and are raised as RFIs: evidence that users are only in licensed states, and source of funds for minting.

### Input inventory
| Item | Status |
|---|---|
| Formation documents, registry, good standing | Provided |
| EIN | Provided |
| Licenses (FinCEN MSB, state MTLs) | Provided |
| Sponsor-bank program agreement | Provided |
| Ownership chart, UBO and control person details | Provided |
| Screening results | Provided |
| AML questionnaire, policies, audit report | Provided |
| Audited financials (2025) | Provided |
| Wallet addresses and ownership proof | Provided (2 wallets) |
| Bank letter | Provided |
| User geography report | **Not provided** |
| Source of funds for minting | **Not provided** |

### Findings

#### Business existence & identity
- Delaware corporation formed 2021; active and in good standing (Source: registry)
- Operating office in Denver, CO (Source: application)
- Business model: consumer stablecoin wallet; users hold, send and spend the stablecoin; reason for the stablecoin: in-app balances and instant transfers (Source: questionnaire)
- Expected activity: $20M/month mint and redeem vs. $15M/month 2025 platform run rate ($180M ÷ 12) = 1.33x, consistent with growth; set as the monitoring baseline (Source: application, audited financials)

#### Licensing & operating footprint
- FinCEN MSB registration and money transmitter licenses in 44 states and DC (Source: FinCEN MSB search, NMLS)
- No New York license; NY residents blocked at signup (Source: configuration evidence)
- Sponsor-bank program: First Prairie Bank issues the debit card and oversees the card program's BSA controls; Pocketline holds its own MTLs for stablecoin activity; custody through a chartered trust company partner (Source: program agreement)
- Licensing reality check: **not completed**; no user geography report to confirm users are only in licensed states

#### Ownership & control
| Person / entity | Role | Ownership | IDV | Sanctions / PEP | Adverse media |
|---|---|---|---|---|---|
| Ana Reyes | CEO, director | 32% | Pass | Clear | None |
| Jordan Mills | CTO, director | 28% | Pass | Clear | None |
| Foxglove Ventures Fund II | Investor | 22% (no 25%+ individual through it) | n/a | Clear | None |
| CFO, CCO, 3 other directors | Control persons | — | Pass | Clear | None |

No history with failed or penalized crypto firms found for any UBO or control person (Source: adverse media, regulator databases).

#### Their compliance program
| Control | Status | Evidence |
|---|---|---|
| BSA/AML officer (CCO, full-time, 12 years' AML) | Evidenced | Résumé |
| Customer KYC (IDV, SSN verification, sanctions) before any activity; no no-KYC tier | Evidenced | Procedure, samples |
| Transaction monitoring with fraud and scam rules | Evidenced | Rule list |
| Blockchain analytics on deposits and withdrawals | Evidenced | Vendor reports |
| Travel Rule | Evidenced | Vendor contract |
| Sanctions screening and geoblocking (incl. NY) | Evidenced | Configuration |
| Independent audit (2026) | Evidenced | No open findings |
| Nested services | None | Questionnaire |

#### Wallets & banking
- 2 wallets; ownership proven by signed message (Source: wallet verification)
- Exposure: exchanges 88%, DeFi 7%, payment processors 4.2%, scam (indirect) 0.8%; no direct high-risk exposure (Source: blockchain analytics)
- Funding bank account in Pocketline Inc.'s own name (Source: bank letter)

### Red flags
| # | Red flag | Evidence (source) | Severity |
|---|---|---|---|
| 1 | Consumer-facing at scale; scam and account-takeover exposure | 420,000 users; 0.8% indirect scam exposure (analytics) | Medium |
| 2 | BSA responsibilities split across Pocketline, sponsor bank and custody partner | Program agreement | Medium |
| 3 | Licensing reality check incomplete | User geography report not provided | Medium |
| 4 | Source of funds for minting not documented | Not provided | Low |

### Assessment
Pocketline is a well-controlled, licensed wallet app: full KYC before any activity, analytics on both deposits and withdrawals, a live Travel Rule solution and a clean independent audit. Expected volume is consistent with its history. The remaining risk is typical of consumer wallets (scams and account takeover) plus the need to be clear about who owns which BSA control across three parties. Rated **Medium**.

### Conditions / RFIs
- **RFI before activation:** user geography report confirming users are only in licensed states (SOP 6.B5); source of funds for minting (SOP 6.D6)
- **Condition:** letter from First Prairie Bank confirming the division of BSA responsibilities for the card program
- **Condition:** quarterly scam and account-takeover metrics for the first year
- Allowlist only the 2 proven and screened wallets (SOP 6.G3)

### SOP alignment — B2B Onboarding, EDD & Ongoing Due Diligence, v1.1
| SOP step | Status | Evidence or gap |
|---|---|---|
| 6.B1 Legal existence, good standing | Met | Registry |
| 6.B3 Licensing | Met | FinCEN, NMLS |
| 6.B5 Licensing reality check | **Not evidenced** | User geography report missing |
| 6.B6 Geoblocking | Met | NY and sanctioned countries blocked |
| 6.B7 Business model & baseline | Met | $20M/month baseline |
| 6.B8 Bank account in own name | Met | Bank letter |
| 6.C1–C4 UBOs, IDV, control persons | Met | Cap table, IDV |
| 6.C5 Crypto-firm history | Met | None found |
| 6.D1 Screening | Met | All clear |
| 6.D2 On-chain screening | Met | No direct high-risk exposure |
| 6.D5 Wallet ownership | Met | Signed messages |
| 6.D6 Source of funds for minting | **Not evidenced** | Not provided |
| 6.E1–E7 Compliance program | Met | All controls evidenced; no nested services |
| 6.F2 Rating with drivers | Met | Medium |
| 7 Approval authority | Met | Senior analyst (Medium) |

**Deviations from SOP:** none. **SOP gaps:** none found.

### Analyst decision
☐ Agree  ☐ Override — reason: ________


---
© 2026 Rene Ike. All rights reserved. Shared for viewing and evaluation only; no reuse without written permission. See [LICENSE](../../../LICENSE).
