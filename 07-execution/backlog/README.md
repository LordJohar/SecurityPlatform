# SecurityPlatform — Engineering backlog v0.1

Proposed planning baseline, 2026-12-03. Source main commit `caa594e317079a6819236486b4c697d425a08bc8`. Separate from the 83-document presentation portal; not implementation or a release commitment.

## Team and scope

Core = one human engineer (Backend, Architecture, DevOps, Security, integration and QA) working with AI interactively. Frontend = existing team, capacity and skill TBD. Other personnel have zero committed capacity. AI is not an FTE; independent security, legal and product/customer approval remain human responsibilities. No background work assumed.

Full documented MVP: single organization, multiple sites, Standard on-premise and air-gap, selected human local Linux/Windows rotation only, SSH/RDP; no full SIEM/SOAR, OCR/AI analyst, advanced device posture, domain/service rotation, multi-tenancy or full HA. Provider stack remains candidate. [MVP overview](../../02-mvp/00-overview.html).

## Contents

- [EP-00 — Foundation & Feasibility](EP-00.md)
- [EP-01 — Identity & Access Management](EP-01.md)
- [EP-02 — ZTNA & Resource Access](EP-02.md)
- [EP-03 — Access Workflow & Grants](EP-03.md)
- [EP-04 — Privileged Accounts](EP-04.md)
- [EP-05 — Vault & Credential Management](EP-05.md)
- [EP-06 — Privileged Sessions](EP-06.md)
- [EP-07 — Audit & Evidence](EP-07.md)
- [EP-08 — Unified Management Portal](EP-08.md)
- [EP-09 — Integration & Adapters](EP-09.md)
- [EP-10 — Infrastructure & Operations](EP-10.md)
- [EP-11 — Security Validation & Release](EP-11.md)
- [Delivery roadmap and capacity](delivery-plan.md)
- [Definition of Ready/Done and risks](delivery-controls.md)
- [Deferred FR register](deferred.md)
- [Traceability and validation](traceability.md)
- [Machine-readable backlog](backlog.json) · [CSV](tasks.csv)

| Epic | Stories | Tasks | Core days O/M/P | Frontend days O/M/P |
| --- | --- | --- | --- | --- |
| EP-00 Foundation & Feasibility | 6 | 27 | 32.0 / 47.4 / 60.0 | 0.0 / 0.0 / 0.0 |
| EP-01 Identity & Access Management | 6 | 30 | 24.0 / 32.5 / 38.0 | 0.0 / 0.0 / 0.0 |
| EP-02 ZTNA & Resource Access | 6 | 48 | 28.0 / 39.1 / 48.0 | 0.0 / 0.0 / 0.0 |
| EP-03 Access Workflow & Grants | 6 | 54 | 30.0 / 39.9 / 48.0 | 0.0 / 0.0 / 0.0 |
| EP-04 Privileged Accounts | 4 | 27 | 18.0 / 24.1 / 28.0 | 0.0 / 0.0 / 0.0 |
| EP-05 Vault & Credential Management | 6 | 36 | 35.0 / 45.8 / 55.0 | 0.0 / 0.0 / 0.0 |
| EP-06 Privileged Sessions | 6 | 32 | 35.0 / 45.4 / 55.0 | 0.0 / 0.0 / 0.0 |
| EP-07 Audit & Evidence | 5 | 28 | 24.0 / 32.4 / 40.0 | 0.0 / 0.0 / 0.0 |
| EP-08 Unified Management Portal | 6 | 37 | 8.6 / 10.8 / 12.6 | 21.4 / 27.5 / 32.4 |
| EP-09 Integration & Adapters | 5 | 35 | 20.0 / 27.0 / 32.0 | 0.0 / 0.0 / 0.0 |
| EP-10 Infrastructure & Operations | 6 | 40 | 35.0 / 46.4 / 55.0 | 0.0 / 0.0 / 0.0 |
| EP-11 Security Validation & Release | 6 | 33 | 38.0 / 52.6 / 64.0 | 0.0 / 0.0 / 0.0 |

**12 epics, 68 stories, 427 actionable tasks; 285/285 mandatory FRs mapped to exactly one implementation task each; 83 non-Must FRs preserved separately.** All estimates provisional AI-assisted engineering hours (8h/day). No issue creation, test execution or technical decision closure. JSON is the canonical snapshot; keep mirrors synchronized.

Core O/M/P: 327.6 / 443.3 / 535.6 person-days; Frontend: 21.4 / 27.5 / 32.4; total: 349.0 / 470.8 / 568.0. Story dependencies indicate readiness of needed contract/slice, not completion of every future-phase task. No cross-phase acceptance claims before all required evidence.
