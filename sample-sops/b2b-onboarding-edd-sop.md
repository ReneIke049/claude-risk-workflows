# SOP: B2B Customer Onboarding, EDD & Ongoing Due Diligence — Payment Stablecoin Issuer

*Fictional sample SOP for an invented company, "Northwind Digital," a U.S. payment stablecoin issuer serving business customers. Written to show how a KYC procedure maps to BSA/AML and digital asset requirements, and used by the workflows in this repo. It is not any real company's procedure and is not legal advice. Regulatory references are as of December 2026; confirm them with Legal before relying on them.*

| Field | Value |
|---|---|
| SOP owner | Head of KYC, Compliance Operations |
| Approver | BSA/AML Officer |
| Version / effective date | 1.0 / [DATE] |
| Review frequency | At least annually, and on any rule change in Section 2 |
| Related policies | BSA/AML Program; Sanctions Compliance Program; Customer Due Diligence Policy; Records Retention Policy |

---

## 1. Purpose & scope
This SOP sets out how Compliance Operations identifies, verifies, risk-rates, approves and monitors **business (B2B) customers** that mint, redeem, hold or transfer Northwind's payment stablecoin through direct accounts.

- **In scope:** exchanges and other VASPs, OTC desks, fintechs and payment companies, banks and other financial institutions, asset managers, and corporates; all direct products (mint/redeem, custody wallets, payouts API)
- **Out of scope:** retail users of customers' platforms (covered by the customer's own program and assessed under Section 6.E), secondary-market holders with no direct relationship, transaction monitoring alert handling and SAR investigations (separate SOPs)

## 2. Regulatory basis
| Requirement | Source | How this SOP applies it |
|---|---|---|
| AML program, recordkeeping, reporting | Bank Secrecy Act (31 U.S.C. 5311 et seq.); FinCEN regulations, 31 CFR Chapter X | Entire SOP |
| Current BSA status of stablecoin issuers | FinCEN treats stablecoin issuers as money transmitters (MSBs) today, 31 CFR Part 1022; FinCEN CVC guidance FIN-2019-G001 | MSB obligations apply until PPSI rules take effect |
| GENIUS Act (enacted July 2025) | Permitted payment stablecoin issuers (PPSIs) become BSA financial institutions. FinCEN/OFAC joint proposed rule (April 2026; comments closed June 9, 2026; proposed effective date 12 months after a final rule) | Monitor; Section 11 lists changes to make when the final rule is issued |
| Customer due diligence & beneficial ownership | CDD Rule, 31 CFR 1010.230 (UBOs at 25%+ plus one control person; ongoing CDD) | Sections 6.B, 6.C, 9 |
| Suspicious activity reporting | MSB SAR rule, 31 CFR 1022.320 ($2,000 threshold; file within 30 days of initial detection, up to 60 if no suspect is identified) | Section 8 escalations |
| Funds transfer recordkeeping & Travel Rule | 31 CFR 1010.410 (transfers of $3,000+); FATF Recommendation 16 | Section 6.E (VASP Travel Rule capability) |
| Sanctions | OFAC regulations, 31 CFR Chapter V; 50 Percent Rule; OFAC *Sanctions Compliance Guidance for the Virtual Currency Industry* (Oct 2021) and FAQs on blocking virtual currency | Sections 6.D, 7, 8 |
| International standards | FATF Recommendations 10 (CDD) and 15 (virtual assets / VASPs) | Risk rating, VASP due diligence |
| State requirements | State money transmitter laws; NYDFS 23 NYCRR Part 200 (virtual currency) and Part 504 (monitoring and filtering), where applicable | License checks in 6.B |
| Non-U.S. counterparties | e.g., EU MiCA and Transfer of Funds Regulation for EU CASPs | License and Travel Rule checks for foreign VASPs |

## 3. Roles & responsibilities
| Activity | KYC analyst | Senior analyst | KYC manager | BSA/AML Officer | Sanctions team |
|---|---|---|---|---|---|
| Intake & completeness | R | — | A | — | — |
| Verification & screening | R | C | A | I | C |
| Blockchain analytics review | R | C | A | I | C (sanctions exposure) |
| Risk rating | R | C | A | I | — |
| EDD & CRA memo (High) | R | C (QA) | A | I | — |
| Approval — Low / Medium | — | R | A | — | — |
| Approval — High / non-U.S. VASP | — | — | R | A | — |
| Sanctions escalations & blocking | I | — | I | I | R/A |
| Periodic & event-driven reviews | R | C | A | I | — |

*R = responsible, A = accountable, C = consulted, I = informed*

## 4. Definitions
- **Beneficial owner (UBO):** any individual who owns 25% or more of the customer directly or indirectly, plus one individual with significant control (control person)
- **VASP:** a business that exchanges, transfers or safeguards virtual assets for others
- **Nested exposure:** a customer's own users transacting through the customer's account with us
- **Allowlisted wallet:** a customer wallet address approved for mint, redeem or payout after screening
- **Direct / indirect exposure:** funds received from or sent to a risk entity in one hop (direct) or through intermediaries (indirect), as reported by blockchain analytics
- **CRA memo:** Customer Risk Acceptance memo documenting risks, mitigations and the recommendation for a High-risk customer

## 5. Risk factors
Rate each factor; the overall rating is the highest factor unless the KYC manager documents a reason to adjust.

| Factor | Higher risk indicators |
|---|---|
| Customer type | Unlicensed or offshore VASP, OTC desk, nested payment provider, newly formed entity |
| Geography | Incorporation or operations in high-risk or FATF grey/black-list jurisdictions; corridors to high-risk jurisdictions |
| Ownership | Layered or offshore structures, nominees, undisclosed owners, PEPs |
| Product & volume | Mint/redeem at high volume, payouts to third parties, volume out of line with financials |
| Licensing | Missing licenses where required; license doesn't cover the activity |
| AML program (VASPs and payment companies) | Missing sanctions screening, monitoring, blockchain analytics or Travel Rule |
| On-chain exposure | Direct exposure to mixers, darknet markets, gambling, fraud or high-risk exchanges |
| Adverse media | Financial crime, sanctions, fraud or regulatory actions |

**Prohibited (decline):** persons or entities on OFAC's SDN list or owned 50%+ by blocked persons; customers located, organized or ordinarily resident in comprehensively sanctioned jurisdictions; shell banks; unlicensed money transmitters where a license is required; customers that refuse to disclose beneficial ownership.

## 6. Procedure

### Stage A — Intake & completeness
| # | Role | Action | System | Record |
|---|---|---|---|---|
| A1 | Analyst | Assign the application within 1 business day | Onboarding portal | Assignment timestamp |
| A2 | Analyst | Confirm the file has: formation documents, ownership chart, UBO/control person details, business description, products requested, expected monthly volume and counterparties, licenses, wallet addresses; VASPs and payment companies also the AML questionnaire and policies | Portal | Completeness checklist |
| A3 | Analyst | Send one consolidated RFI for anything missing; pause the SLA clock | Portal | RFI log |

### Stage B — Entity verification & licensing
| # | Role | Action | System | Record |
|---|---|---|---|---|
| B1 | Analyst | Verify legal name, registration number, status, formation date and address against the official registry | KYB vendor | Registry result |
| B2 | Analyst | Verify TIN/EIN (U.S.) or local tax/registration ID | KYB vendor | Match result |
| B3 | Analyst | Verify every license and registration (FinCEN MSB, state licenses, NYDFS, foreign VASP/CASP) against the regulator's public register, and confirm it covers the requested activity | Regulator registers | Registry extract |
| B4 | Analyst | Check for enforcement actions or consent orders against the entity | Regulator sites, adverse media | Search record |

### Stage C — Beneficial ownership & control
| # | Role | Action | System | Record |
|---|---|---|---|---|
| C1 | Analyst | Identify every UBO at 25%+ and one control person; trace entity owners to individuals | Ownership chart | Annotated chart |
| C2 | Analyst | Confirm disclosed ownership adds up to 100% or is explained | Ownership chart | Reconciliation note |
| C3 | Analyst | Verify identity of each UBO and the control person | IDV vendor | IDV results |
| C4 | Analyst | Identify directors and senior officers | Registry / filings | Officer list |

### Stage D — Screening
| # | Role | Action | System | Record |
|---|---|---|---|---|
| D1 | Analyst | Screen the entity, UBOs, control persons, directors and officers for sanctions (incl. 50% Rule ownership), PEP and adverse media | Screening tool | Results with dispositions |
| D2 | Analyst | Screen every wallet address the customer provides, including direct and indirect exposure categories | Blockchain analytics | Exposure report |
| D3 | Analyst | **Hard stop:** any potential sanctions match, sanctioned-jurisdiction nexus, or direct exposure to a sanctioned address: stop work, do not contact the customer about the match, escalate to the Sanctions team the same day | Case system | Escalation record |
| D4 | Analyst | Disposition every other hit with a specific reason (e.g., "different date of birth"), never "false positive" alone | Screening tool | Hit disposition |

### Stage E — VASP and payment company due diligence
Required for exchanges, OTC desks, wallet providers, payment companies and any customer serving its own users (nested exposure).

| # | Role | Action | System | Record |
|---|---|---|---|---|
| E1 | Analyst | Assess the customer's AML program against the AML questionnaire and documents. Mark each control **Evidenced / Asserted only / Missing**: BSA/AML officer, policies, user KYC/KYB, sanctions screening and geo-blocking, transaction monitoring, blockchain analytics, Travel Rule, SAR process, training, independent testing | Questionnaire + documents | Program assessment |
| E2 | Analyst | Confirm Travel Rule capability for transfers in scope (vendor, procedure, counterparty VASP due diligence) | Documents / demo | Travel Rule evidence |
| E3 | Analyst | Understand the customer's user base: types, geographies, volumes, and how they reach our stablecoin | Questionnaire | Nested-exposure summary |
| E4 | KYC manager | For High-risk VASPs, hold a compliance walkthrough with the customer's AML officer and record findings | Video call | Walkthrough notes |

### Stage F — Risk rating & EDD
| # | Role | Action | System | Record |
|---|---|---|---|---|
| F1 | Analyst | Check prohibited criteria (Section 5). If met, recommend decline | Case system | Prohibited check |
| F2 | Analyst | Rate each risk factor and assign the overall rating Low / Medium / High with drivers | Risk model | Rating rationale |
| F3 | Analyst | **High risk only:** obtain source of funds for expected activity and source of wealth for each UBO; test expected volume against financials | Case system | SoF/SoW assessment |
| F4 | Analyst | **High risk only:** draft the CRA memo: summary, risk matrix (inherent → mitigation → residual), open risks, conditions | Case system | CRA memo |
| F5 | Senior analyst | QA the memo before submission | Case system | QA sign-off |

### Stage G — Decision & activation
| # | Role | Action | System | Record |
|---|---|---|---|---|
| G1 | Approver | Approve, approve with conditions, or decline, per the authority matrix (Section 7) | Case system | Signed decision |
| G2 | Analyst | Record conditions, the expected-activity profile and the next review date | Case system | Customer profile |
| G3 | Analyst | Allowlist approved wallets only after D2 is clear | Platform admin | Allowlist log |
| G4 | Analyst | Activate the account; notify Transaction Monitoring of the expected-activity profile and any enhanced monitoring condition | Platform / TM system | Activation log |

## 7. Decision & approval authority
| Rating | Approver | EDD | CRA memo | Periodic review |
|---|---|---|---|---|
| Low | Senior analyst | No | No | Every 36 months |
| Medium | Senior analyst | Targeted RFIs | No | Every 24 months |
| High | BSA/AML Officer | Yes | Yes | Every 12 months |
| Any non-U.S. VASP | BSA/AML Officer | Yes | Yes | Every 12 months |
| Prohibited | — | — | Decline memo | — |

## 8. Escalations & SLAs
| Situation | Escalate to | Timing |
|---|---|---|
| Potential sanctions match or direct sanctioned-address exposure | Sanctions team | Same day |
| Confirmed blocked person or property (including stablecoins the issuer controls) | Sanctions team → OFAC blocking and reporting process | Per OFAC rules (blocked property reports are due within 10 business days) |
| Suspicious activity identified during onboarding or review | Financial Intelligence Unit for SAR decision | Same day referral; SAR within 30 days of initial detection |
| Lawful order (freeze, seize, burn) from law enforcement or regulator | Legal + Sanctions team | Same day |
| Complete file decision | Approver | 5 business days |
| RFI not answered | KYC manager | Close as incomplete after [X — confirm] business days |

**Tipping-off:** never tell a customer, directly or indirectly, that a SAR was or may be filed, and do not discuss sanctions escalations with the customer.

## 9. Ongoing due diligence
- **Periodic reviews** on the cycle in Section 7: re-verify ownership and licenses, re-screen all parties and wallets, compare actual activity with the expected-activity profile, and check every prior condition of approval
- **Event-driven reviews** within 10 business days of: ownership or control change, new adverse media, sanctions designation of a related party, license loss or enforcement action, material change in volume, corridors or products, or a SAR filing
- **Continuous screening:** daily rescreening of all parties against updated sanctions lists; ongoing wallet screening
- **Exit:** if a customer is exited, document the reason, coordinate with Legal and Sanctions, and follow the account closure procedure

## 10. Quality assurance, records & exceptions
- **QA:** each month, sample [N — confirm] approved files including all High-risk approvals; verify every Stage A–G record exists and decisions match the evidence. Report results to the KYC manager and track repeat findings by analyst.
- **Records:** retain all CDD records, screening results, memos and decisions for at least **5 years** after the relationship ends (BSA recordkeeping; confirm against the Records Retention Policy)
- **Exceptions:** any deviation requires written approval from the KYC manager (Low/Medium) or BSA/AML Officer (High), recorded in the case with the reason and an expiry date

## 11. Use of AI tools
- AI may summarize documents, extract data, draft memos and check files against this SOP.
- AI does **not** rate, approve, decline or disposition sanctions hits.
- The analyst verifies every AI-drafted fact against source documents and owns the content.
- Only approved AI tools may process customer data; prompts and outputs that support a decision are kept with the case record.

## 12. Change log & pending regulatory updates
| Item | Action when final |
|---|---|
| GENIUS Act FinCEN/OFAC final rule for PPSIs | Update Section 2 and the program from MSB to PPSI obligations; review the sanctions program for secondary-market and smart-contract requirements; confirm technical ability to block, freeze and reject transactions under lawful orders |
| FinCEN AML/CFT program modernization rule | Align risk assessment and "effective program" language |
| State and foreign regulatory changes | Review license checks and counterparty VASP requirements |

---
© 2026 Rene Ike. All rights reserved. Shared for viewing and evaluation only; no reuse without written permission. See [LICENSE](../LICENSE).
