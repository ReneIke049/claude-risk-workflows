# Sample input — TM Alert Triage

*All data is fictional. Alert-period = last 30 days.*

```csv
alert_id,rule,customer,segment,kyc_risk,expected_monthly_volume,alert_period_volume,txn_count,rails,counterparties,notes
A-1001,Cash deposits near CTR threshold,Golden Fork Bistro LLC,Small business - restaurant,Medium,40000,58400,6,Cash deposit,Self,"Deposits of 9500; 9800; 9700; 9900; 9600; 9900 over 10 days at different locations"
A-1002,Rapid movement of funds,Altura Trade Partners LLC,Small business - consulting,Medium,30000,120000,4,ACH in / Wire out,"1 ACH sender; 3 new wire beneficiaries","$120,000 ACH in on 11/18; wires out of $40,000 x3 on 11/19 to 3 new beneficiaries"
A-1003,Card velocity,Ridgeway Logistics Inc,Small business - trucking,Low,25000,22800,46,Card,Fuel merchants,"Fleet fuel card program; 12 drivers; spend at truck stops along I-35 and I-40"
A-1004,Round-dollar transfers,Kevin Tran,Consumer,Low,4000,8000,4,ACH out,1 crypto exchange,"4 x $2,000 ACH to crypto exchange; stated income $45,000/yr"
A-1005,High-risk geography wire,Lumen Home Imports LLC,Small business - home goods importer,Medium,60000,15000,1,International wire,1 supplier (Hong Kong),"KYC notes supplier payments to Asia expected; invoice on file"
```
