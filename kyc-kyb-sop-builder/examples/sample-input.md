# Sample input — KYC/KYB SOP Builder

*All data is fictional. "Northwind Digital" is an invented company.*

**Request:** Write the SOP for B2B customer onboarding and EDD.

**Company:** Northwind Digital, a stablecoin payments and settlement company. B2B customers only: fintechs, exchanges, OTC desks, payment companies and corporates.

**Policy excerpt (Customer Due Diligence Policy v3.0)**
- Collect and verify: legal entity, registration, address, nature of business, expected activity, licenses
- Identify and verify all beneficial owners at 25% or more, plus one control person
- Screen the entity, UBOs, control persons and directors against sanctions, PEP and adverse media
- Screen all customer wallet addresses with blockchain analytics before activation
- Risk-rate every customer Low / Medium / High at onboarding
- EDD required for High risk: source of funds, source of wealth for UBOs, review of the customer's AML program, and approval by the MLRO
- Prohibited: customers in comprehensively sanctioned jurisdictions; unlicensed money transmitters where a license is required; shell banks
- Periodic review: High every 12 months, Medium every 24, Low every 36

**Process notes (from the ops team)**
- Applications come in through the onboarding portal; documents verified with a KYB vendor
- Analysts draft a Customer Risk Acceptance memo for every High-risk customer
- "High-risk customers are re-reviewed every 24 months"
- Target: decision within 5 business days of a complete file
- Team uses an AI assistant to draft memos and summarize documents
- QA samples some approved files each month
