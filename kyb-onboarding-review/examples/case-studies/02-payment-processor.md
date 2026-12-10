# Case study 2 — Meridian Merchant Services LLC (Payment processor) · full memo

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

## KYB Onboarding Review — Meridian Merchant Services LLC (full memo)

- **Entity type:** Payment processor
- **Recommendation:** Escalate for EDD
- **Risk rating:** High (EDD, BSA/AML Officer sign-off and a Customer Risk Acceptance memo required; review every year, SOP 7)
- **Prepared:** 2026-12-09 · **Status:** Draft for analyst review

*Fictional example output, reviewed against the [sample SOP](../../../sample-sops/b2b-onboarding-edd-sop.md) v1.1.*

### Summary
Meridian is a licensed processor that lets about 6,500 merchants accept stablecoin payments and settle in USD or stablecoins, at about $35M a month. The company and its owners verify cleanly, but the risk sits in its merchant base and controls. 17% of volume comes from high-risk categories, about 900 sub-merchants arrive through payment facilitators that Meridian doesn't underwrite (a nested-services pattern), and merchant settlement wallets aren't screened on-chain. Several items needed to judge its program were not provided. Recommend escalation for EDD.

### Input inventory
| Item | Status |
|---|---|
| Formation documents, registry, good standing | Provided |
| Licenses (FinCEN MSB, state MTLs) | Provided |
| Ownership chart, UBO and control person details | Provided |
| Screening results | Provided |
| Merchant underwriting policy | Provided |
| Merchant mix by volume | Provided |
| Wallet addresses and ownership proof | Provided |
| Bank letter | Provided |
| Financial statements | **Not provided** |
| Merchant state footprint vs. licenses | **Not provided** |
| BSA/AML officer details, AML policy, independent audit | **Not provided** |
| Travel Rule solution | **Not provided** |
| Payfac agreements and sub-merchant oversight | **Not provided** |
| History of owners with failed or penalized crypto firms | **Not provided** |

### Findings

#### Business existence & identity
- Georgia LLC formed 2019; active and in good standing; Atlanta operating office (Source: registry)
- Business model: merchants accept stablecoin payments; Meridian settles in USD or stablecoins (Source: questionnaire)
- Expected activity: $35M/month set as the baseline; cannot be tested against financials, which were not provided

#### Licensing & operating footprint
- FinCEN MSB registration and money transmitter licenses in 40 states (Source: FinCEN MSB search, NMLS)
- Licensing reality check: **not possible**; no data on which states its merchants operate in

#### Ownership & control
| Person / entity | Role | Ownership | IDV | Sanctions / PEP | Adverse media |
|---|---|---|---|---|---|
| Carla Duarte | CEO | 60% | Pass | Clear | None |
| Peachtree Growth Partners | Investor | 40% (no 25%+ individual through it) | n/a | Clear | None |
| Other control persons | — | — | Pass | Clear | None |

#### Business activity & merchant controls
| Merchant category | Share of volume |
|---|---|
| E-commerce retail | 61% |
| Travel | 14% |
| **Nutraceuticals / subscriptions** | **11%** |
| **Online gaming / sweepstakes** | **6%** |
| Other | 8% |

- Underwriting policy has a prohibited list; restricted categories are allowed "with management approval," with no documented criteria (Source: policy)
- 3 payment facilitators onboard about 900 sub-merchants that Meridian does not underwrite itself (Source: questionnaire)
- Merchant monitoring covers chargebacks and refunds; **no blockchain analytics on merchant settlement wallets** (Source: questionnaire)

#### Wallets & banking
- Meridian's own wallets: ownership proven; exposure clean (Source: wallet verification, analytics)
- Funding bank account in Meridian's own name (Source: bank letter)

### Red flags
| # | Red flag | Evidence (source) | Severity |
|---|---|---|---|
| 1 | Nested activity: ~900 sub-merchants not underwritten by Meridian | Questionnaire | High |
| 2 | 17% of volume in high-risk categories (11% + 6%) | Merchant mix | High |
| 3 | No on-chain screening of merchant settlement wallets | Questionnaire | High |
| 4 | Restricted categories approved case by case without criteria | Underwriting policy | Medium |
| 5 | Licensing coverage of merchant states unconfirmed | Not provided | Medium |
| 6 | AML program, financials and Travel Rule not evidenced | Not provided | Medium |

### Assessment
Meridian's ownership and licensing basics are sound, but the controls that matter most for a processor are either missing or unevidenced. Sub-merchants it doesn't underwrite mean it can't vouch for who is actually being paid, high-risk categories make up a material share of volume, and stablecoin settlement to unscreened merchant wallets could expose the issuer to illicit or sanctioned counterparties. These risks may be mitigable, but not without EDD. Rated **High**.

### Conditions / RFIs
**EDD and RFIs:**
1. Sweepstakes legality by state and how Meridian checks it
2. Underwriting files for the top 20 restricted-category merchants
3. Payfac agreements and how Meridian oversees sub-merchant underwriting
4. Plan and timeline for screening merchant settlement wallets
5. Merchant state footprint vs. licenses
6. AML policy, BSA/AML officer, independent audit, Travel Rule solution, financial statements

**Likely conditions if approved:** sub-merchant volume capped until oversight is evidenced; settlement-wallet screening live before stablecoin settlement; quarterly merchant-mix reporting.

### SOP alignment — B2B Onboarding, EDD & Ongoing Due Diligence, v1.1
| SOP step | Status | Evidence or gap |
|---|---|---|
| 6.B1 Legal existence, good standing | Met | Registry |
| 6.B3 Licensing | Met | FinCEN, NMLS |
| 6.B5 Licensing reality check | **Not evidenced** | Merchant state footprint missing |
| 6.B6 Geoblocking | **Not evidenced** | Not provided |
| 6.B7 Business model & baseline | Partly met | Baseline set; financials missing |
| 6.B8 Bank account in own name | Met | Bank letter |
| 6.C1–C4 UBOs, IDV, control persons | Met | Cap table, IDV |
| 6.C5 Crypto-firm history | **Not evidenced** | Not provided |
| 6.D1 Screening | Met | All clear |
| 6.D2, 6.D5 Own wallets | Met | Proven and clean |
| 6.E1–E2 AML officer, audit, training | **Not evidenced** | Not provided |
| 6.E3 Their own customer (merchant) KYB | Partly met | Policy exists; sub-merchants not covered |
| 6.E4 Blockchain analytics | **Missing** | No settlement-wallet screening |
| 6.E5 Travel Rule | **Not evidenced** | Not provided |
| 6.E7 Nested services | **Red flag** | Payfac sub-merchants |
| 6.E8 Walkthrough | Required | High risk with nested exposure; not yet held |
| 6.F3–F4 EDD and CRA memo | Pending | Follows this escalation |
| 7 Approval authority | Met | Routed to BSA/AML Officer |

**Deviations from SOP:** none. **SOP gaps:** none found.

### Analyst decision
☐ Agree  ☐ Override — reason: ________


---
© 2026 Rene Ike. All rights reserved. Shared for viewing and evaluation only; no reuse without written permission. See [LICENSE](../../../LICENSE).
