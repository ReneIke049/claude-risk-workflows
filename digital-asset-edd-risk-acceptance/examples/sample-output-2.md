# Customer Risk Acceptance Memo — Corvid Wallet Labs Inc.

**Recommendation:** Decline · **Residual risk:** High (not mitigable)
**Requested products:** Stablecoin mint/redeem, payouts API · **Review cycle:** n/a
**Prepared:** 2026-12-09 · **Status:** Draft for approver

*Fictional example output.*

## Executive summary
Corvid Wallet Labs is an unlicensed, Seychelles-incorporated wallet app requesting about $15M a month in mint/redeem and payouts. Its wallets show **direct exposure to a sanctioned entity (0.6%) and to mixers (3.8%)**, it has no sanctions screening or geo-blocking while serving users in sanctioned jurisdictions, and 49% of its ownership is undisclosed. These are hard-stop issues that conditions can't fix in a reasonable time. Recommend decline; route the sanctions exposure to the sanctions team for review.

## Customer & use case
- Consumer wallet app with swaps; offers both self-custody and custodial ("managed") accounts (Source: questionnaire)
- Requested: mint/redeem + payouts API; about $15M/month (Source: application)

## Ownership & control
| Name | Role | Ownership % | IDV | Sanctions/PEP | Adverse media |
|---|---|---|---|---|---|
| Corvid Holdings Ltd (Seychelles) | Parent | 100% direct | n/a | Clear | None |
| Viktor Sand | CEO | 51% indirect | Pass | Clear | None |
| Undisclosed investors | — | 49% | Not provided | Not provided | Not provided |

The undisclosed 49% could include a 25%+ owner or a sanctioned person; ownership can't be verified without a shareholder register.

## Regulatory status
No registrations anywhere. The customer's "non-custodial" position conflicts with its own custodial "managed" accounts, which typically bring money transmission or VASP obligations. Not verified by counsel.

## Customer AML program
| Control | Status | Evidence |
|---|---|---|
| Compliance officer | Asserted only | CEO doubles as compliance officer |
| AML policy | Evidenced (weak) | 4 pages, undated |
| KYC | Evidenced (weak) | Only above $1,000/month |
| Sanctions screening / geo-blocking | Missing | None; sessions from sanctioned jurisdictions |
| Transaction monitoring | Missing | None |
| Blockchain analytics | Missing | None |
| Travel Rule | Missing | Not addressed |
| Independent audit | Missing | None |

## On-chain & activity risk
- **Direct sanctioned-entity exposure: 0.6%** of wallet volume (hard stop)
- **Direct mixer exposure: 3.8%**
- Gambling 6% and unattributed 18.6% are high for a consumer wallet
- Combined with no user-level sanctions screening, the platform can't show that sanctioned persons aren't using it

## Risk matrix
| Risk area | Inherent | Mitigation | Residual |
|---|---|---|---|
| Sanctions | High | None in place | High |
| On-chain exposure | High | None in place | High |
| Ownership | High | Register not provided | High |
| Regulatory status | High | No licenses; position unverified | High |
| AML program | High | Most controls missing | High |
| Jurisdiction | High | — | High |

## Open risks / RFIs
None recommended. The gaps are structural (no sanctions controls, no licensing, undisclosed owners) and can't be closed through RFIs before onboarding.

## Conditions of approval
Not applicable. If the customer reapplies, minimum requirements would be full ownership disclosure, licensing or a legal opinion, user-level sanctions screening and geo-blocking, blockchain analytics, and an independent AML review.

## Approver decision
☐ Accept risk  ☐ Accept with changes: ____  ☐ Decline — reason: ____

*Internal note: refer the direct sanctioned-entity exposure to the sanctions team to decide whether any reporting or blocking obligations apply.*
