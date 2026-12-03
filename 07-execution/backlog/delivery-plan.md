# Delivery plan — one Core engineer + Frontend team

Core includes Backend, DevOps, Security, integration, QA, architecture, and provider validation coordination. Frontend capacity unknown, estimated separately. Effective capacity uses five days/week, 8 hours/person-day. AI savings already included; no second multiplier. Top-down calibrated epic ranges distributed by task complexity, rounded to hours; no measured velocity. O/M/P optimistic/likely/pessimistic. Foundation and release ranges increased from previous discussion for explicit WP/PoC/gate work. 20% calendar contingency applied once; licensing/reviewer/customer waiting, formal certification and large rework excluded. Core-only timeline is a lower bound if Frontend or external approvals lag. Frontend estimate provisional and potentially optimistic: UX discovery/design revisions and integration churn may require separate re-estimation.

| Core capacity | Effective days/week | O weeks | M weeks | P weeks | M months |
| --- | --- | --- | --- | --- | --- |
| 40% | 2.0 | 196.6 | 265.9 | 321.4 | 61.2 |
| 60% | 3.0 | 131.0 | 177.3 | 214.3 | 40.8 |
| 70% | 3.5 | 112.3 | 152.0 | 183.6 | 35.0 |
| 90% | 4.5 | 87.4 | 118.2 | 142.8 | 27.2 |
| 100% | 5.0 | 78.6 | 106.4 | 128.6 | 24.5 |

Frontend effort O/M/P 21.4 / 27.5 / 32.4 days; if one FE engineer delivers 3.5 effective days/week, 7.3 / 9.4 / 11.1 weeks including reserve, parallel where contracts ready. Capacity not confirmed.

## Milestones (Core 70% + 20% reserve)

| Phase | Core days O/M/P | Frontend days O/M/P | Cumulative likely weeks (core only) | Outcome |
| --- | --- | --- | --- | --- |
| 0 Foundation & feasibility | 46.5 / 66.9 / 83.4 | 5.5 / 6.6 / 7.8 | 23 | PoC evidence and contracts |
| 1 Secure access core | 100.9 / 136.4 / 163.4 | 8.9 / 11.5 / 13.6 | 70 | Employee/contractor secure-access demonstration |
| 2 PAM core | 66.6 / 87.9 / 105.1 | 4.0 / 5.4 / 6.3 | 100 | ZTNA + initial PAM |
| 3 Governance & evidence | 41.0 / 54.0 / 65.3 | 3.0 / 4.0 / 4.8 | 119 | Candidate including session/evidence |
| 4 MVP acceptance & release | 72.6 / 98.1 / 118.5 | 0.0 / 0.0 / 0.0 | 152 | Limited MVP only after all gates |

Task phases allocate work; stories span phases. Contract prerequisites can be delivered incrementally. Before sprint commitment split cross-phase dependencies into concrete task edges; future acceptance does not block earlier mock development.

## Sprint 0 — first two weeks

Core 7 effective days / 56h at 70%; timeboxes not promises: 4h repo/stack/workshop prep; 8h shared contract and threat model initial pass; 12h isolated lab bootstrap; 12h OIDC/ZTNA feasibility; 8h minimal CI; 8h provider/API/edition/license triage; 4h evidence + re-estimation. Map EP00-S01/02/03/04/05/06 and EP09-S01; unfinished work carries forward, no WP closed on timebox alone. Frontend starts EP08-S01 mock UI and design system after agreed shell contract, capacity TBD. No full PoC promised in two weeks.

## First 90 days (13 weeks)

At 70% capacity and 20% reserve, ~37 scheduled Core person-days. Prioritize feasibility, contract baseline and one actual lab vertical slice (OIDC + scoped resource access + minimal audit) if providers work, frontend mock/live shell. Stretch goal, not full secure access or PAM. No full MVP date commitment before Sprint 0 and two measured sprints.

## Re-estimation

Capture actual engineering hours per task and time lost waiting. After two sprints compare planned/actual, update O/M/P by category and weekly capacity. Review provider blockers each sprint; don't compress mandatory security gates. Scope changes need written decision and RTM update.
