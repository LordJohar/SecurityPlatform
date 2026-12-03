# Engineering delivery controls

## Definition of Ready

Source FR/decision/contract known; scope and owner agreed; acceptance/negative path identified; test environment and synthetic data available; prerequisites or mock contract identified; estimate and phase set; open OD explicitly tracked. Spike ready can still have unknown answer; no unapproved provider assumptions.

## Definition of Done

Code/config reviewed; unit/integration/contract tests plus positive/negative paths; actual-state and error behavior verified where applicable; no secrets in normal portal/log/DB/queue; documentation/migration/rollback updated; trace IDs, PR/CI evidence attached; RTM QA marked only by actual test run; no high-severity blocker; independent human security review and legal approval as required. AI-generated code is not trusted by default. Destructive tests only in isolated authorized lab, synthetic data; no production tests without approval. Product release requires all eight applicable gates, all 285 Must, 15 E2E plus agreed thresholds and pilot sign-off. Production SLA/certification not implied.

## Ownership

Core owner = user, with AI-assisted design/implementation/test/review in active sessions. Frontend team owns UX, UI implementation, UI test code; Core owns backend authorization, sensitive data isolation, integration contract, final security acceptance. Product/Legal/Independent reviewer = external roles TBD, never implicitly assigned to AI. Independent human review before pilot/release for access, secrets, recording, recovery or release.

| Risk | Response | Related work |
| --- | --- | --- |
| Single Core owner / context switching | One primary WIP; reserve capacity; short PRs; FE contract mocks | EP00 |
| Provider API/version/edition & distribution | Evidence matrix, legal approval, alternatives; no hard commitment before G02 | WP-01/P09/G02 |
| Revocation/outage/bypass | PoC early; verify actual effect; deny unsupported mandatory controls | P02/P06/G03 |
| Secret exposure/rotation | No browser/log secrets; selected local accounts only; reconciliation; independent review | P03/P04/G04 |
| Recording/evidence gap | Preflight deny/stop, honest gap, authorized playback/export | P05/G05 |
| Air-gap and restore | Signed offline supply and non-resurrection test | P07/P08/G06/G07 |
| Scope creep | Keep Should/Could/Won't deferred; change request | deferred.md |
| Unknown FE capacity | Mock API, capability check, assign after availability confirmed | EP08 |
| Legal/security reviewer availability | Identify approvers; include external wait separately; no self sign-off | EP11 |

Two-week sprint; weekly risk/evidence review; one Core primary WIP implementation task plus bounded review/spike work, separate FE WIP. Backlog grooming: verify scope, dependencies, task-specific acceptance, then estimate. Issues not created yet; use stable IDs in future issue titles. Keep README, epic Markdown, CSV, JSON and traceability synchronized. No changes to original design or OD state without approved decision.
