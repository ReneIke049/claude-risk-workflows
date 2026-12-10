# Customer Risk Acceptance Memo — Brightway Pay Inc.

**Recommendation:** Approve with conditions (activation held until 2 SOP steps are completed) · **Residual risk:** Medium
**Requested products:** Stablecoin mint/redeem, payouts API · **Review cycle:** 12 months (SOP 7, High risk)
**Approver:** BSA/AML Officer (SOP 7) · **Prepared:** 2026-12-09 · **Status:** Draft for approver

*Fictional example output, run against the sample SOP.*

## Executive summary
Brightway Pay is a licensed U.S. payouts platform (FinCEN MSB, 38 state licenses) requesting about $12M a month to pay contractors in the Philippines, India and Colombia on behalf of about 300 business clients. Ownership, licensing and the customer's own AML program are well evidenced, and screened wallets show no high-risk exposure. It is rated High under the SOP because of nested payouts into higher-risk corridors. Two steps the SOP requires are not yet done: source of wealth for the CEO/UBO, and screening of the third wallet. Recommend approval with conditions once those are complete.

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

## Customer AML program (SOP 6.E1)
| Control | Status | Evidence |
|---|---|---|
| BSA officer | Evidenced | Full-time, résumé |
| Policies | Evidenced | 2026-02 |
| Client KYB | Evidenced | 3 complete samples |
| Sanctions screening & geo-blocking | Evidenced | Vendor configuration |
| Transaction monitoring | Evidenced | Rules and alert stats |
| Blockchain analytics | Evidenced | Vendor reports |
| Travel Rule | Evidenced | Contract and procedure (SOP 6.E2) |
| Independent testing | Evidenced | 2026-04 audit; 1 open medium finding |

## On-chain & activity risk
Two of three wallets screened: 93% exchanges, 6% payment processors, 1% unattributed; no direct or indirect high-risk exposure. The third wallet is unscreened and can't be allowlisted until it is (SOP 6.G3).

## Risk matrix
| Risk area | Inherent | Mitigation | Residual |
|---|---|---|---|
| Nested exposure (300 clients, contractor payees) | High | Client KYB and payee sanctions screening evidenced | Medium |
| Geography (PH, IN, CO corridors) | High | Geo-blocking; corridor reporting condition | Medium |
| Licensing | Low | Verified MSB + state licenses | Low |
| Ownership | Low | Single UBO identified and screened | Low |
| AML program | Medium | Well evidenced; 1 open audit finding | Low |
| On-chain | Medium | 2 of 3 wallets clean; third pending | Low (after screening) |

## Open risks / RFIs
1. Source of wealth for Dana Ruiz (SOP 6.F3)
2. Screening of the third wallet before allowlisting (SOP 6.D2, 6.G3)
3. Closure evidence for the open audit finding

## Conditions of approval
- **Before activation:** items 1 and 2 complete and clear
- Allowlist only screened wallets (SOP 6.G3)
- Quarterly payout volume by corridor for the first year
- Audit finding closure evidence within 90 days
- 12-month periodic review (SOP 7)

## SOP alignment — B2B Onboarding, EDD & Ongoing Due Diligence, v1.0
| SOP step / requirement | Status | Evidence or gap |
|---|---|---|
| 6.A2 File completeness | Met | All items received |
| 6.B1–B2 Registry & EIN | Met | Registry and EIN match |
| 6.B3 License verification | Met | FinCEN MSB search; NMLS |
| 6.B4 Enforcement check | Met | None found |
| 6.C1–C3 UBO identification & IDV | Met | Ruiz identified and verified; fund traced |
| 6.C2 Ownership adds to 100% | Met | 45 + 30 + 25 |
| 6.D1 Party screening | Met | All parties clear |
| 6.D2 Wallet screening | **Not met** | 1 of 3 wallets unscreened |
| 6.E1–E3 Payment company due diligence | Met | Program assessment complete; nested-exposure summary in "Customer & use case" |
| 6.E4 Walkthrough (High-risk VASPs) | N/A | Brightway is a payment company, not a VASP |
| 6.F2 Risk rating with drivers | Met | High: nested exposure, corridors |
| 6.F3 Source of funds | Met | Bank statements, contracts |
| 6.F3 Source of wealth (each UBO) | **Not evidenced** | Not yet received |
| 6.F4 CRA memo | Met | This memo |
| 6.F5 Senior analyst QA | Pending | To be completed before submission |
| 7 Approval authority | Met | Routed to BSA/AML Officer |

**Deviations from SOP:** none proposed. Activation is held until 6.D2 and 6.F3 are complete, rather than requesting an exception.

**SOP gaps or conflicts for the manager:**
1. SOP 6.E4 requires a compliance walkthrough only for High-risk **VASPs**. It is silent on High-risk payment companies with nested exposure like Brightway. Recommend clarifying whether walkthroughs apply.
2. SOP 7 sets periodic review by rating but doesn't say whether conditions (e.g., quarterly corridor reporting) are tracked by KYC or Transaction Monitoring. Recommend assigning an owner.

## Approver decision
☐ Accept risk  ☐ Accept with changes: ____  ☐ Decline — reason: ____
