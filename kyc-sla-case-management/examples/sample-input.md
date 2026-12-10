# Sample input — KYC SLA & Case Volume Management

*All data is fictional. Report date: Wednesday 2026-12-09. No SOP provided, so the skill's sample SLA rules and effort weights apply.*

## Team roster
| Analyst | Role | EDD-qualified | Weekly capacity (effort points) |
|---|---|---|---|
| Ana | Senior analyst (also does QA) | Yes | 8 |
| Ben | Analyst | Yes | 10 |
| Cara | Analyst | No | 10 |
| Dev | Analyst | Yes | 10 |
| Eli | Analyst | No | 10 |

## Open queue export
```csv
case_id,workflow,risk,assigned_to,status,business_days_used,sla_business_days,days_to_due,notes
C-101,Onboarding,Low,Ana,In progress,2,5,,
C-102,Onboarding,Medium,Ana,In progress,4,5,,
C-103,Onboarding (EDD),High,Ben,Drafting CRA memo,9,10,,Needs senior QA before approval
C-104,Onboarding (EDD),High,Ben,Awaiting QA,11,10,,QA queue backed up
C-105,Onboarding (EDD),High,Ben,In progress,6,10,,
C-106,Onboarding,Medium,Cara,In progress,1,5,,
C-107,Onboarding,Medium,Cara,In progress,6,5,,Cara out sick Mon-Tue
C-108,Periodic review,High,Dev,In progress,,,3,
C-109,Periodic review,Medium,Dev,Not started,,,12,
C-110,Periodic review,High,,Not started,,,4,Unassigned
C-111,Event-driven review,High,Eli,In progress,8,10,,Adverse media trigger
C-112,Onboarding,Low,Eli,In progress,3,5,,
C-113,Onboarding (EDD),High,Cara,RFI pending,,,,"RFI sent 7 business days ago; clock paused"
C-114,Onboarding,Medium,,Unassigned,1,5,,In queue 1 business day
```

## Other inputs
- Expected intake over the next 5 business days: about 18 effort points
- Last 4 weeks: 41 cases closed, 37 within SLA. Target: 95%. Breach causes: QA backlog (2), analyst absence (1), KYB vendor outage (1).
