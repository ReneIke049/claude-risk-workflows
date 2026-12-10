# Case study 6 — Granite Digital Trust Company (Custodian)

*All data is fictional. Reviewed against the [sample SOP](../../../sample-sops/b2b-onboarding-edd-sop.md) v1.1.*

## Application & verification (input)
- **Entity:** Granite Digital Trust Company, **South Dakota-chartered trust company** (2020), supervised by the state Division of Banking; good standing confirmed
- **Business:** custody of digital assets for about 140 institutional clients (asset managers, family offices, a few OTC desks)
- **Use case:** mint and redeem stablecoins on behalf of custody clients · **Expected:** $40M/month
- **Client asset segregation:** each client has **separately designated on-chain wallets** and separate book entries; client assets held off the trust company's balance sheet; policy provided
- **Assurance:** SOC 1 Type II and SOC 2 Type II reports (2026), independent financial audit
- **AML program:** full-time BSA officer, policy, independent AML audit 2026 (1 low finding), blockchain analytics on all wallets, Travel Rule vendor
- **Their client KYC:** KYB on every custody client including UBOs; 3 sample files complete
- **Ownership:** Granite Holdings Inc. 100%; behind it, Paul Brennan 40% and Ione Vasquez 35%; control persons verified; screening clear
- **Bank account:** own name · **Wallets:** ownership proven for the omnibus mint/redeem wallets; exposure clean

## KYB review (output)
**Entity type:** Custodian · **Risk rating:** Medium · **Recommendation:** Approve (standard monitoring) · **Review:** every 2 years

**Summary:** A state-chartered, supervised trust company with clear client-asset segregation, independent SOC and AML assurance, and evidenced client KYB. It is rated Medium rather than Low because it acts on behalf of underlying clients, including some OTC desks, so its clients' activity flows through it.

| Check | Finding | Source |
|---|---|---|
| Charter & regulator | South Dakota trust charter; state-supervised | State register |
| Segregation of client assets | Separately designated wallets and book entries per client; off balance sheet | Policy, SOC 1 report |
| Assurance | SOC 1 and SOC 2 Type II; independent audit | Reports |
| Client KYB | Evidenced, including UBOs | Sample files |
| UBOs | Brennan 40%, Vasquez 35% | Ownership chart |
| On-chain | Clean | Analytics |

**Conditions:** none required. Monitor the share of volume from OTC-desk clients; a material increase should trigger a review.
