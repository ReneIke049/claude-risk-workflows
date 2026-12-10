# Case study 3 — Harbor State Bank (Bank)

*All data is fictional. Reviewed against the [sample SOP](../../../sample-sops/b2b-onboarding-edd-sop.md) v1.1.*

## Application & verification (input)
- **Entity:** Harbor State Bank, Ohio state-chartered bank, FDIC-insured, FDIC-supervised; $6.2B in assets; founded 1958
- **Use case:** move business clients' cross-border payments through a stablecoin settlement network; settle with partner banks in Canada and the UK
- **Expected:** $50M/month mint and redeem
- **Regulator & exams:** most recent exam rated BSA/AML program satisfactory (bank attestation); **no enforcement actions or consent orders** in public records
- **AML program:** BSA officer with 15 years' experience; board-approved policy; independent BSA audit 2026 with no high findings; sanctions screening and transaction monitoring evidenced
- **Correspondent risk:** 2 foreign correspondent relationships (Canada, UK); **no downstream (nested) correspondents permitted**; only the bank's own business clients will use the service
- **Ownership:** Harbor Bancorp (100%), publicly traded; no individual owns 25%+
- **Control persons:** CEO, CFO, BSA officer, directors identified from public filings; screening clear
- **Wallets:** 2 wallets, ownership proven by test transaction; exposure clean

## KYB review (output)
**Entity type:** Bank · **Risk rating:** Low · **Recommendation:** Approve · **Review:** every 3 years

**Summary:** A long-established, state-chartered, FDIC-insured bank with a satisfactory BSA exam history, no enforcement actions, a strong evidenced AML program, and correspondent exposure limited to two low-risk jurisdictions with no nested relationships. Standard monitoring is enough.

| Check | Finding | Source |
|---|---|---|
| Charter & regulator | Ohio charter; FDIC-insured and supervised | FDIC BankFind, state register |
| Enforcement history | None found | FDIC and state enforcement searches |
| AML program | Evidenced; clean independent audit | Policy, audit report |
| Correspondent risk | Canada and UK only; no nested correspondents | Questionnaire, attestation |
| Ownership | Public holding company; no 25%+ individual | Public filings |
| On-chain | Clean | Analytics |

**Conditions:** none beyond standard monitoring. Trigger a review if the bank adds correspondents in higher-risk jurisdictions or allows downstream institutions to use the service.
