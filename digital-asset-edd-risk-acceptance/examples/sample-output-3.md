# Customer Risk Acceptance Memo — Brightway Pay Inc.

- **Recommendation:** Approve with conditions. Activation is held until 4 outstanding SOP steps are complete (open items 1 to 3 under "Open risks / RFIs"; item 4, the audit finding, is a post-approval condition and doesn't hold up activation).
- **SOP risk rating:** High. This rating governs approval authority, EDD and the 12-month review cycle (SOP 7).
- **Residual risk after mitigations:** Medium. This describes the risk left once conditions are met; it does not lower the rating or the review cycle.
- **Requested products:** Stablecoin mint/redeem, payouts API · **Review cycle:** 12 months (set by the High SOP rating)
- **Approver:** BSA/AML Officer (SOP 7) · **Prepared:** 2026-12-09 · **Status:** Draft for approver

*Fictional example output, run against the sample SOP.*

## Executive summary
Brightway Pay is a licensed U.S. payouts platform (FinCEN MSB, 38 state licenses) requesting about $12M a month to pay contractors in the Philippines, India and Colombia on behalf of about 300 business clients. Ownership, licensing and the customer's own AML program are well evidenced, and screened wallets show no high-risk exposure. Under the SOP it is rated **High** because of nested payouts into higher-risk corridors, so it needs EDD, BSA/AML Officer approval and a yearly review. After the mitigations and conditions below, the **residual risk is Medium**. Four SOP steps are not yet done, grouped into three open items: source of wealth for the CEO/UBO (6.F3); ownership proof and screening for wallet 3 (6.D5, 6.D2); and the compliance walkthrough required for High-risk payment companies with nested exposure (6.E8). Recommend approval with conditions once those are complete.

## Customer & use case
- B2B payouts for marketplaces and staffing firms; payees are contractors in PH, IN, CO (Source: application)
- Expected $12M/month vs. $110M processed in 2025 (about $9.2M/month), so expected volume is about 1.3x last year's run rate, consistent with growth (Source: audited financials)

## Ownership & control
| Name | Role | Ownership % | IDV | Sanctions/PEP | Adverse media |
|---|---|---|---|---|---|
| Dana Ruiz | CEO, control person | 45% | Pass | Clear | None |
| Northfield Growth Fund III LP | Investor | 30% | n/a | Clear | None |
| Option pool / small holders | — | 25% | n/a | — | — |

No individual owns 25%+ through the fund (Source: fund ownership letter). Only one UBO (SOP 6.C1).

## Regulatory status
FinCEN MSB registration verified; 38 state licenses verified on NMLS, including Texas for the requested activity (SOP 6.B3). No enforcement actions found (SOP 6.B4).

## Customer AML program (SOP 6.E1–E7)
| Control | Status | Evidence |
|---|---|---|
| BSA officer | Evidenced | Full-time, résumé |
| Policies | Evidenced | 2026-02 |
| Client KYB | Evidenced | 3 complete samples |
| Sanctions screening & geo-blocking | Evidenced | Vendor configuration |
| Transaction monitoring | Evidenced | Rules and alert stats |
| Blockchain analytics | Evidenced | Vendor reports |
| Their own customer KYC | Evidenced | KYB on clients, KYC on payees; no accounts without KYC |
| Travel Rule | Evidenced | Contract and procedure |
| Nested services | Evidenced: none allowed | Contractual prohibition checked at client onboarding |
| Independent testing | Evidenced | 2026-04 audit; 1 open medium finding |

## On-chain & activity risk
Wallets 1 and 2: ownership proven by signed message (SOP 6.D5) and screened clean: 93% exchanges, 6% payment processors, 1% unattributed. Wallet 3 has no ownership proof and no screening, so it can't be allowlisted (SOP 6.G3).

## Risk matrix
| Risk area | Inherent | Mitigation | Residual |
|---|---|---|---|
| Nested exposure (300 clients, contractor payees) | High | Client KYB and payee sanctions screening evidenced | Medium |
| Geography (PH, IN, CO corridors) | High | Geo-blocking; corridor reporting condition | Medium |
| Licensing | Low | Verified MSB + state licenses | Low |
| Ownership | Low | Single UBO identified and screened | Low |
| AML program | Medium | Well evidenced; 1 open audit finding | Low |
| On-chain | Medium | 2 of 3 wallets clean; third pending | Low (after screening) |

## How the ratings fit together
| Rating | Value | What it decides |
|---|---|---|
| SOP risk rating (inherent, before mitigations) | **High** | Approval authority (BSA/AML Officer), EDD and CRA memo, **12-month review cycle** (SOP 7) |
| Residual risk (after mitigations and conditions) | **Medium** | How much risk the approver is accepting; the intensity of ongoing monitoring |

The SOP rating governs the review cycle. A Medium residual risk does **not** move the customer to the 2-year Medium cycle; only a re-rating at a periodic or trigger review can change it.

## Open risks / RFIs
1. Source of wealth for Dana Ruiz (SOP 6.F3)
2. Ownership proof and screening for wallet 3 before allowlisting (SOP 6.D5, 6.D2, 6.G3)
3. Compliance walkthrough with Brightway's BSA officer (SOP 6.E8)
4. Closure evidence for the open audit finding

## Conditions of approval
- **Before activation:** items 1, 2 and 3 complete and clear
- Allowlist only wallets with proven ownership and clear screening (SOP 6.G3)
- Quarterly payout volume by corridor for the first year
- Audit finding closure evidence within 90 days
- 12-month periodic review (SOP 7)

## SOP alignment — B2B Onboarding, EDD & Ongoing Due Diligence, v1.1
| SOP step / requirement | Status | Evidence or gap |
|---|---|---|
| 6.A2 File completeness | Met | All items received |
| 6.B1 Legal existence, good standing, operating address | Met | Active, matches application; Austin operating office |
| 6.B2 EIN | Met | Match |
| 6.B3 Licensing | Met | FinCEN MSB search; 38 states on NMLS; no NY virtual currency activity, so no BitLicense needed |
| 6.B4 Enforcement check | Met | None found |
| 6.B5 Licensing reality check | Met | U.S.-only client base matches licensed states |
| 6.B6 Geoblocking evidence | Met | Configuration evidence |
| 6.B7 Business model & expected-activity baseline | Met | $12M/month baseline set |
| 6.B8 Bank account in own name | Met | Bank letter, U.S. national bank |
| 6.C1–C2 UBOs traced, ownership adds to 100% | Met | Ruiz 45%; fund traced, no 25%+ individual; 45 + 30 + 25 |
| 6.C3 IDV of UBOs and control persons | Met | Ruiz, Ellery, Kent |
| 6.C4 Control persons identified | Met | CEO, directors, signers, BSA officer |
| 6.C5 History with failed or penalized crypto firms | Met | None found |
| 6.D1 Sanctions, PEP, adverse media | Met | All parties clear |
| 6.D2 On-chain screening | **Not met** | Wallet 3 unscreened |
| 6.D5 Wallet ownership proof | **Not met** | Wallet 3 proof not received |
| 6.D6 Source of funds for minting | Met | Client prefunding; statements and contracts |
| 6.E1–E7 Compliance program | Met | All controls evidenced; no nested services |
| 6.E8 Compliance walkthrough | **Not met** | Required for High-risk payment companies with nested exposure; not yet held |
| 6.F2 Risk rating with drivers | Met | High: nested payouts, corridors |
| 6.F3 Source of wealth (each UBO) | **Not evidenced** | Not yet received for Ruiz |
| 6.F4 CRA memo | Met | This memo |
| 6.F5 Senior analyst QA | Pending | Before submission |
| 7 Approval authority | Met | Routed to BSA/AML Officer |

**Deviations from SOP:** none proposed. Activation is held until the 4 outstanding steps (6.D2, 6.D5, 6.E8 and 6.F3) are complete, rather than requesting an exception.

**SOP gaps or conflicts for the manager:**
1. SOP 7 sets review cycles by rating but doesn't say whether conditions (e.g., quarterly corridor reporting) are tracked by KYC or Transaction Monitoring. Recommend assigning an owner.
2. SOP 6.B3 doesn't say how to evidence that a customer has *no* New York activity (and so needs no BitLicense). Recommend adding a required attestation or data check.

## Approver decision
☐ Accept risk  ☐ Accept with changes: ____  ☐ Decline — reason: ____
