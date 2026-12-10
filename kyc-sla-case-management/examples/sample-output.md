# SLA & Case Volume Report — KYC Onboarding & Reviews — 2026-12-09

*Fictional example output. Sample SLA rules applied (no SOP provided).*

**Headline:** 2 cases breached and 5 at risk. Team capacity is sufficient; the problem is distribution: one analyst holds 3 of the 4 High/EDD onboardings, 2 cases are unassigned, and QA is a bottleneck.

**Open cases:** 14 · **Breached:** 2 · **At risk:** 5 · **On track:** 6 · **Paused:** 1

## Today's action plan
| Priority | Case | Workflow / risk | SLA status (math) | Action | Owner | By |
|---|---|---|---|---|---|---|
| 1 | C-104 | EDD onboarding / High | **Breached**: 11 of 10 days (1 over) | QA today; route to approver | Ana (QA) | Today |
| 2 | C-107 | Onboarding / Medium | **Breached**: 6 of 5 days (1 over) | Finish today; record breach reason | Cara | Today |
| 3 | C-103 | EDD onboarding / High | At risk: 9 of 10 (90%) | Finish CRA memo today; reserve QA slot tomorrow AM | Ben → Ana | Tomorrow |
| 4 | C-108 | Periodic review / High | At risk: 3 days to due date | Complete by Friday; no new work to Dev until done | Dev | Fri |
| 5 | C-110 | Periodic review / High | At risk: 4 days to due date, **unassigned** | Assign today (see moves) | Ana | Mon |
| 6 | C-111 | Event-driven / High | At risk: 8 of 10 (80%) | Prioritize; 2 days left | Eli | Fri |
| 7 | C-102 | Onboarding / Medium | At risk: 4 of 5 (80%) | Complete tomorrow | Ana | Tomorrow |
| 8 | C-114 | Onboarding / Medium | On track (1 of 5), but assignment SLA (1 day) due today | Assign today | Eli | Today |
| 9 | C-113 | EDD onboarding / High | Paused: RFI 7 days old | Chase customer today; close as incomplete if no response in 3 days | Cara | Today |

## Breached cases
| Case | Days over | Root cause | Escalated to | Recovery plan |
|---|---|---|---|---|
| C-104 | 1 | QA backlog | KYC manager | Ana QAs first thing today; approver notified |
| C-107 | 1 | Analyst absence (Cara out Mon–Tue) | KYC manager | Cara completes today as top priority |

## Workload & capacity
Effort weights: Low/Medium onboarding 1, periodic/event-driven review 2, High/EDD onboarding 3.

| Analyst | Qualified for | Open workload (before) | Weekly capacity | After rebalance |
|---|---|---|---|---|
| Ana | All incl. EDD; QA | 2 (C-101, C-102) | 8 | 4 (+C-110) |
| Ben | All incl. EDD | **9** (C-103, C-104, C-105) | 10 | 6 (−C-105) |
| Cara | Non-EDD + existing C-113 | 5 (C-106, C-107, C-113) | 10 | 5 |
| Dev | All incl. EDD | 4 (C-108, C-109) | 10 | 7 (+C-105) |
| Eli | Non-EDD | 3 (C-111, C-112) | 10 | 4 (+C-114) |
| Unassigned | — | 3 (C-110, C-114) | — | 0 |
| **Total** | | **26** | **48** | **26** |

**Diagnosis: distribution, not capacity.** Open workload of 26 points plus about 18 expected intake is 44, under the team's 48-point weekly capacity (about 92% utilization, which is tight but workable). Breaches come from Ben holding 35% of all workload (9 of 26 points), unassigned High-risk work, and QA depending on one senior analyst.

## Rebalancing moves
1. **C-105 → Dev** (EDD-qualified; 60% of SLA used, so it can move without risk). Ben drops to 6 and can focus on C-103 and C-104.
2. **C-110 → Ana** (EDD-qualified; High-risk periodic review due in 4 days).
3. **C-114 → Eli** (Medium onboarding; meets the 1-day assignment SLA).
- Constraint: Cara and Eli aren't EDD-qualified, so High-risk work can only go to Ana, Ben or Dev.

## RFIs & paused cases
- C-113: RFI 7 business days old, past the 5-day follow-up point. Chase today; under the sample rule, close as incomplete at 10 days (3 business days from now) if there's no response.

## SLA trend & root causes
- Last 4 weeks: 37 of 41 within SLA = **90.2%** vs. 95% target
- Breach causes: QA backlog 2 (50%), analyst absence 1, vendor outage 1. Today's C-104 is another QA-backlog breach.

## Process fixes
1. **QA capacity:** QA depends on Ana alone. Reserve a daily QA block, and certify a second reviewer (e.g., Ben or Dev) for EDD memos.
2. **Assignment rule:** auto-route new High-risk cases to the EDD-qualified analyst with the lowest workload, so no case waits unassigned.
3. **Absence cover:** when an analyst is out for more than 1 day, reassign any case at 60%+ of SLA the same morning.

## Manager decisions needed
- Approve the 3 rebalancing moves
- Approve the breach records and reasons for C-104 and C-107
- Decide on certifying a second EDD QA reviewer
