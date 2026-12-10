# Customer Risk Acceptance Memo — Harborline Digital Ltd

**Recommendation:** Approve with conditions · **Residual risk:** High → Medium once conditions are met
**Requested products:** Stablecoin mint/redeem, API access · **Review cycle:** 6 months (accelerated)
**Prepared:** 2026-12-09 · **Status:** Draft for approver

*Fictional example output.*

## Executive summary
Harborline Digital Ltd is a Cayman-incorporated OTC desk run from Miami that serves corporate clients in Latin America, requesting mint/redeem access at about $40M a month. Ownership is fully identified and screened clean, and on-chain exposure is mostly to exchanges with no direct sanctions or darknet exposure. The main risks are a young AML program with no independent audit, a part-time BSA officer, Travel Rule and monitoring controls that are asserted but not evidenced, and a US operating presence without state licenses. Recommend approval only once three conditions precedent are met, with volume caps and a 6-month review.

## Customer & use case
- Institutional OTC desk; clients are importers and payment companies in Mexico, Brazil and Argentina (Source: questionnaire)
- Requested: stablecoin mint/redeem + API; expected about $40M/month, about 25 clients (Source: application)

## Ownership & control
| Name | Role | Ownership % | IDV | Sanctions/PEP | Adverse media |
|---|---|---|---|---|---|
| Harborline Holdings Ltd (BVI) | Parent | 100% direct | n/a | Clear | None |
| Elena Voss | CEO, Director | 60% indirect | Pass | Clear | None |
| Tomás Reyes | COO | 40% indirect | Pass | Clear | Prior exchange closed after 2021 hack; no charges found |

Layered BVI holding company, but UBOs are fully disclosed and add up to 100% (Source: register of members).

## Regulatory status
- FinCEN MSB registration and Cayman VASP registration on file
- **No state money transmitter licenses.** The customer says it serves only non-US clients, but it operates from Miami. Whether its activity requires state licensing is a legal question that must be answered before activation.
- No enforcement actions found

## Customer AML program
| Control | Status | Evidence |
|---|---|---|
| BSA/AML officer | Asserted only | CFO named, part-time; no résumé or qualifications |
| AML/KYC policy | Evidenced | Policy dated 2025-03 |
| KYB on its clients | Evidenced | 3 complete sample files |
| Transaction monitoring | Asserted only | No vendor contract, rules or alert stats |
| Blockchain analytics | Evidenced | Vendor wallet-screening reports |
| Sanctions / geo-blocking | Evidenced | Policy provided |
| Travel Rule | Asserted only | No vendor or procedure |
| Independent AML audit | Missing | First audit planned Q2 2027 |

## On-chain & activity risk
82% of wallet volume is with exchanges, consistent with an OTC desk. No direct sanctioned or darknet exposure. Indirect gambling (2.6%) and mixer (0.4%) exposure is low but should be watched; 4% unattributed volume is normal for this business type. Expected $40M/month from about 25 clients averages $1.6M per client, plausible for corporate FX/payments flows.

## Risk matrix
| Risk area | Inherent | Mitigation | Residual |
|---|---|---|---|
| Jurisdiction (Cayman/BVI; LatAm corridors) | High | Full UBO transparency; geo-blocking evidenced | Medium |
| Ownership | Medium | UBOs identified and screened | Low |
| Product (mint/redeem at volume) | High | Volume cap; wallet allowlisting | Medium |
| Customer base (LatAm corporates) | High | KYB files evidenced; client list RFI | Medium |
| On-chain exposure | Medium | Ongoing wallet screening | Low |
| AML program maturity | High | Conditions precedent below | Medium (once met) |
| Reputational (COO adverse media) | Medium | No charges; interview on hack response | Low |
| US licensing | High | Legal opinion required | Open |

## Open risks / RFIs
1. Legal confirmation that the customer's US-based operations don't require state money transmitter licenses
2. TM evidence: vendor contract, rule list, alert volumes for the last 6 months
3. Travel Rule solution and procedure
4. BSA officer résumé and time commitment; plan for a dedicated hire
5. Top 10 clients by volume, with country and business type

## Conditions of approval
- **Before activation:** RFIs 1–3 closed satisfactorily
- Monthly mint/redeem cap of $25M for the first 6 months, then review
- Wallet allowlisting for mint/redeem; ongoing on-chain screening with escalation on any direct high-risk exposure
- Independent AML audit report delivered by Q2 2027
- 6-month periodic review (instead of the standard annual cycle for this tier)

## Approver decision
☐ Accept risk  ☐ Accept with changes: ____  ☐ Decline — reason: ____
