# SOP: B2B Customer Onboarding & Enhanced Due Diligence

*Fictional sample SOP for an invented company ("Northwind Digital"). Used to show how the workflows apply an SOP. Not any real institution's procedure.*

| Field | Value |
|---|---|
| SOP owner | KYC Manager, Compliance Operations |
| Approver | MLRO / BSA Officer |
| Version / effective date | 1.0 / [DATE] |
| Review frequency | Annually, or when the CDD Policy changes |
| Related policy | Customer Due Diligence Policy v3.0 |

## 1. Purpose & scope
Sets out how Compliance Operations onboards B2B customers and performs enhanced due diligence (EDD), in line with the CDD Policy.
- **In scope:** all new B2B customers (fintechs, exchanges, OTC desks, payment companies, corporates) for all products
- **Out of scope:** periodic reviews, transaction monitoring and sanctions alert handling (covered by separate SOPs)

## 2. Roles & responsibilities
| Activity | Analyst | Senior analyst | KYC manager | MLRO/BSA officer |
|---|---|---|---|---|
| Document collection & verification | R | — | A | — |
| Screening & blockchain analytics | R | — | A | I |
| Risk rating | R | C | A | I |
| CRA memo (High risk) | R | C | A | I |
| Approval — Low / Medium | — | R | A | — |
| Approval — High | — | — | R | A |
| QA sampling | — | R | A | I |

*R = responsible, A = accountable, C = consulted, I = informed*

## 3. Definitions
- **UBO:** an individual who owns 25% or more of the customer, directly or indirectly
- **Control person:** an individual with significant responsibility to manage the customer (e.g., CEO, CFO)
- **EDD:** additional due diligence required for High-risk customers
- **CRA memo:** Customer Risk Acceptance memo documenting the risks, mitigations and recommendation for a High-risk customer

## 4. Procedure

### Stage A — Intake & completeness
| # | Role | Action | System | Record |
|---|---|---|---|---|
| A1 | Analyst | Pick up the application from the queue within 1 business day | Onboarding portal | Case assignment timestamp |
| A2 | Analyst | Check the file has: registration documents, ownership chart, UBO/control person details, business description, expected activity, licenses | Onboarding portal | Completeness checklist |
| A3 | Analyst | If anything is missing, send one consolidated RFI; pause the SLA clock | Portal messaging | RFI log |

### Stage B — Verification
| # | Role | Action | System | Record |
|---|---|---|---|---|
| B1 | Analyst | Verify entity registration, status and address | KYB vendor | Vendor result saved to case |
| B2 | Analyst | Verify identity of every UBO (25%+) and one control person | KYB vendor / IDV | IDV results saved to case |
| B3 | Analyst | Confirm ownership adds up; trace any entity owning 25%+ to its individuals | Ownership chart | Annotated ownership chart |
| B4 | Analyst | Verify licenses against regulator registries; confirm they cover the requested activity | Regulator websites | Screenshot / registry extract |

### Stage C — Screening
| # | Role | Action | System | Record |
|---|---|---|---|---|
| C1 | Analyst | Screen entity, UBOs, control persons and directors for sanctions, PEP and adverse media | Screening tool | Screening results with dispositions |
| C2 | Analyst | Screen all customer wallet addresses | Blockchain analytics | Exposure report |
| C3 | Analyst | Any potential sanctions match or direct sanctioned/illicit on-chain exposure: stop and escalate to the MLRO the same day | Case system | Escalation record |

### Stage D — Risk rating & prohibited check
| # | Role | Action | System | Record |
|---|---|---|---|---|
| D1 | Analyst | Check against prohibited categories (sanctioned jurisdictions, unlicensed money transmitters, shell banks). If prohibited, recommend decline | Case system | Prohibited check |
| D2 | Analyst | Assign Low / Medium / High using the risk rating model | Risk model | Rating with drivers |

### Stage E — EDD (High risk only)
| # | Role | Action | System | Record |
|---|---|---|---|---|
| E1 | Analyst | Obtain and assess source of funds for expected activity | Case system | SoF documents + assessment |
| E2 | Analyst | Obtain source of wealth for each UBO | Case system | SoW documents + assessment |
| E3 | Analyst | Review the customer's AML program; mark each control Evidenced / Asserted only / Missing | Questionnaire + documents | Program assessment |
| E4 | Analyst | Draft the CRA memo | Case system | CRA memo |
| E5 | Senior analyst | QA the memo before submission | Case system | QA sign-off |

### Stage F — Decision & activation
| # | Role | Action | System | Record |
|---|---|---|---|---|
| F1 | Approver | Approve, approve with conditions, or decline (approver per RACI) | Case system | Signed decision |
| F2 | Analyst | Record conditions and set the periodic review date | Case system | Conditions + review date |
| F3 | Analyst | Allowlist approved wallets and activate | Platform admin | Activation log |

## 5. Risk rating & decision matrix
| Rating | Approver | EDD | Periodic review |
|---|---|---|---|
| Low | Senior analyst | No | 36 months |
| Medium | Senior analyst | No (targeted RFIs as needed) | 24 months |
| High | MLRO | Yes (Stage E) | 12 months |

## 6. Escalations & SLAs
- Decision within **5 business days** of a complete file
- Potential sanctions match or direct sanctioned on-chain exposure: escalate to MLRO **same day**
- Customer not responding to an RFI within [X — confirm] days: close the application as incomplete

## 7. Quality assurance
Each month, QA samples [N — confirm sample size] approved files, including all High-risk approvals [confirm], and checks every step in Section 4 has its record. Findings go to the KYC manager and feed analyst coaching.

## 8. Recordkeeping
Keep all records for at least 5 years after the relationship ends, or longer if the Records Retention Policy requires.

## 9. Exceptions
Any deviation from this SOP needs written approval from the KYC manager (Low/Medium) or MLRO (High), recorded in the case with the reason.

## 10. Use of AI tools
- AI may summarize documents and draft memos. It does not rate, approve or decline customers.
- The analyst verifies every fact in AI-drafted content against source documents before submission and owns the content.
- Customer data is entered only into approved AI tools.

## 11. Open items
1. **Conflict:** process notes say High-risk customers are re-reviewed every **24 months**; CDD Policy v3.0 requires **12 months**. This SOP follows the policy (12 months). Ops should confirm current practice and remediate any overdue reviews.
2. **Missing:** RFI non-response timeline (Section 6)
3. **Missing:** QA sample size and whether all High-risk approvals are sampled (Section 7)
4. **Confirm:** retention period against the Records Retention Policy
5. **Confirm:** approved AI tools list and data-handling rules
