# KYB Onboarding Review

**Problem:** Reviewing a business for card or payment products means pulling together registry checks, UBO verification, watchlist results and a website review, then writing a memo. Analysts each do it a bit differently, write-ups vary in quality, and red flags like a registered-agent address or a free-trial subscription model are easy to miss.

**Approach:** The skill identifies the entity type and applies a playbook for it (fintechs and wallet apps, payment processors, banks, remittance companies, institutional investors, custodians, Web3 apps, corporates). It then walks Claude through a fixed review: input inventory, then existence and identity, ownership, business activity against restricted and prohibited lists, red flags, a risk rating and a recommendation. Missing data is called out instead of assumed, every finding is sourced, and the analyst signs off.

**Time saved (illustrative estimate, not measured):** About 30 minutes down to about 5 per review. The analyst's time shifts from writing to checking.

## Risk ratings
| Rating | Outcome |
|---|---|
| Low | Approve under standard monitoring; review every 3 years |
| Medium | Approve under standard monitoring (targeted RFIs/conditions if needed); review every 2 years |
| High | Escalate for EDD, senior sign-off and a Customer Risk Acceptance memo; review every year |
| Unacceptable | Decline; SAR referral if anything suspicious turned up |

## Examples (fictional)

Examples 0, 1 and 2 are full memos in the skill's output template, including an SOP alignment table for 1 and 2. Case studies 3 to 8 are condensed reviews that show how the decision changes by entity type.

| # | Entity | Type | Rating → outcome | Files |
|---|---|---|---|---|
| 0 | Supplement seller on free-trial subscriptions | Merchant (card program) | High → Escalate | [input](examples/sample-input.md) → [output](examples/sample-output.md) |
| 1 | Pocketline: consumer wallet app on a sponsor-bank program | Fintech / neobank / wallet | Medium → Approve with conditions | [full memo](examples/case-studies/01-fintech-wallet-app.md) |
| 2 | Meridian Merchant Services: lets merchants accept stablecoins | Payment processor | High → Escalate for EDD | [full memo](examples/case-studies/02-payment-processor.md) |
| 3 | Harbor State Bank: cross-border settlement | Bank | Low → Approve | [case study](examples/case-studies/03-bank.md) |
| 4 | Andes Remit: U.S.–Latin America remittances | Remittance | High → Escalate for EDD | [case study](examples/case-studies/04-remittance.md) |
| 5 | Kestrel Point Capital: offshore master fund | Institutional investor | Medium → Approve with conditions | [case study](examples/case-studies/05-institutional-fund.md) |
| 6 | Granite Digital Trust: crypto custodian | Custodian | Medium → Approve | [case study](examples/case-studies/06-custodian.md) |
| 7 | Oddsmith Labs: offshore prediction market | Web3 app | Unacceptable → Decline | [case study](examples/case-studies/07-web3-prediction-market.md) |
| 8 | Brightwave Staffing: global contractor payouts | Large company | Low → Approve | [case study](examples/case-studies/08-corporate-payouts.md) |
