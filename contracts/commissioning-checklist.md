# Commissioning checklist (generated from commissioning-checklist.json; edit the JSON)

Method: A = automated, T = attested by a named role, A+T = both. All items are mandatory when applicable.
Result states and aggregation rules are defined in the JSON file.

## A — Host and security

| ID | Requirement | Method | Evidence | May await source |
| --- | --- | --- | --- | --- |
| A1 | Development machine and environment identified and matched to the executing machine | A | host identity probe compared with the declared target |  |
| A2 | Installation and delivery permissions verified for each acting identity | A+T | per-identity capability probe including a negative case |  |
| A3 | Existing shared infrastructure discovered before any installation | A | discovery inventory with search scope stated |  |
| A4 | Dependency versions match the approved lock by digest | A | digest comparison |  |
| A5 | External software and licences reviewed and registered | T | register entry with approver |  |
| A6 | Secret handling verified: no secret in repository, manifest, graph, logs or evidence | A | secret scan of each artifact class with a seeded positive control |  |
| A7 | Project, tenant and environment isolation verified | A+T | negative access probe from the execution identity |  |
| A8 | Existing security controls and hooks unchanged by commissioning | A | before/after digest of hooks, settings and engine files |  |

## B — Repository and agents

| ID | Requirement | Method | Evidence | May await source |
| --- | --- | --- | --- | --- |
| B1 | Repository identity and immutable baseline verified | A | origin slug and base SHA |  |
| B2 | Canonical checkout and worktree topology verified | A | path and worktree listing |  |
| B3 | Git hooks and protections inventoried, including core.hooksPath | A | hook inventory with digests |  |
| B4 | Claude Code skills and session instructions installed without overwriting project files | A | managed-block digest |  |
| B5 | Foundry revision and ForgeV2 engine revision recorded and compatible | A | engine and framework SHAs |  |
| B6 | Specialist access proven from the real sandboxed execution context | A | dispatch-context probe output |  |

## C — Graphify codebase intelligence

| ID | Requirement | Method | Evidence | May await source |
| --- | --- | --- | --- | --- |
| C1 | Approved Graphify release discovered or installed, verified by digest | A | version and artifact digests |  |
| C2 | Exclusions configured, including secrets and generated output | A | config digest and seeded excluded files absent from graph |  |
| C3 | Graph initialised from eligible source and recorded with provenance | A | snapshot provenance or readiness record | yes |
| C4 | Automatic source updates proven through the real delivery lifecycle | A | lifecycle test log | yes |
| C5 | Documentation content is part of graph freshness identity; semantic extraction is recorded as NOT_PERFORMED unless separately approved and evidenced | A | provenance showing document digests and the semantic state |  |
| C6 | Branch and worktree isolation proven | A | concurrent worktree test | yes |
| C7 | Stale or invalid intelligence is refused or labelled, with provenance | A | negative control | yes |
| C8 | Interrupted update recovers without presenting partial output | A | kill-during-build test | yes |
| C9 | Authorised graph queries answered from each permitted context | A | query transcript | yes |
| C10 | Authoritative main graph reconciled automatically after approved merges, including external merges and interrupted reconciliation, without changing protected Git state | A | external-merge and interruption tests with state records | yes |
| C11 | Build and query isolation proven by negative controls in the real execution contexts | A | negative control transcript per context |  |
| C12 | Graph dependency assurance current: identities, attestations, advisories, licences, offline reproducible install and rollback | A+T | assurance record with approver and review date |  |
| C13 | Graph usefulness measured for the repository against the approved criteria, with known gaps recorded | A | benchmark result per language and relationship | yes |

## D — Observability foundations

| ID | Requirement | Method | Evidence | May await source |
| --- | --- | --- | --- | --- |
| D1 | Application and service identities established | A | manifest validation |  |
| D2 | Structured logging convention applied | A | sample events validated against the field contract | yes |
| D3 | Graylog connectivity verified where a Graylog target is authorised | A | input reachability from the shipper context |  |
| D4 | A real uniquely marked event is ingested and retrieved by query | A | marker round trip | yes |
| D5 | OpenTelemetry semantic conventions version pinned and applied | A | attribute check |  |
| D6 | Metrics collected from the running component | A | query result for a declared metric | yes |
| D7 | Functional health requirements defined per component | T | manifest functional entries |  |
| D8 | Deployed revision attributable from the running system | A | revision attestation matched to a commit | yes |
| D9 | Redaction, access control and retention defined and redaction tested | A+T | seeded secret absent from stored events; retention setting | yes |
| D10 | Deterministic alerting requirements defined | T | alert rule list or rationale |  |
| D11 | Application runs correctly with all telemetry infrastructure unavailable | A | outage test | yes |

## E — Commissioning acceptance

| ID | Requirement | Method | Evidence | May await source |
| --- | --- | --- | --- | --- |
| E1 | Real integration function proven (not mocks) | A | evidence from checks C and D |  |
| E2 | Second run makes no change | A | empty change journal and equal digests |  |
| E3 | Interruption and recovery proven | A | fault-injected run |  |
| E4 | Capability states recorded | A | commissioning record |  |
| E5 | Installation and configuration identities recorded | A | digests |  |
| E6 | Unresolved risks and limitations recorded | T | record section |  |
| E7 | Documentation complete for what was installed | T | document list |  |
| E8 | Commissioning accepted by the applicable authority | T | approval reference to exact record digest |  |
| E9 | Existing project has a recorded onboarding assessment, or an Architect-approved assessment due date | T | assessment record or dated approval |  |

## F — Application delivery

| ID | Requirement | Method | Evidence | May await source |
| --- | --- | --- | --- | --- |
| F1 | Graph maintained automatically for the delivered candidate | A | snapshot for candidate SHA |  |
| F2 | Changed components instrumented | A+T | reviewer verdict against the field contract |  |
| F3 | Meaningful error paths tested | A | test evidence |  |
| F4 | Functional health tested, including its failing state | A | positive and negative control |  |
| F5 | Operational evidence observed in a running candidate | A | retrieved events and metrics |  |
| F6 | Operations manifest updated and valid | A | schema and consistency check on the candidate |  |
| F7 | Independent assurance verifies observability | T | reviewer verdicts |  |
| F8 | Infrastructure readiness checked at delivery start and recorded per capability | A | readiness result referencing a current environment record |  |

## G — Operational handover

| ID | Requirement | Method | Evidence | May await source |
| --- | --- | --- | --- | --- |
| G1 | Deployed application identity verified | A | revision attestation |  |
| G2 | Graph for the deployed revision published to the operator | A | snapshot provenance |  |
| G3 | Operational runbooks complete and exercised | T | exercise record |  |
| G4 | Logging and metrics verified in the operating environment | A | round trip |  |
| G5 | Operational thresholds configured | T | rules |  |
| G6 | VIRGIL commissioned | A | doctor output |  |
| G7 | Read-only diagnostic permissions technically enforced, with rejected mutations | A | negative tests from the VIRGIL identity |  |
| G8 | Model-provider data egress authorised or disabled | T | data owner decision matching the manifest |  |
| G9 | Operational acceptance evidence recorded | T | approval reference |  |

## H — Estate commissioning (only where applicable)

| ID | Requirement | Method | Evidence | May await source |
| --- | --- | --- | --- | --- |
| H1 | Approved applications discovered for one customer scope | T | approved list |  |
| H2 | Manifests and graph provenance registered without rebuilding other applications | A | registry diff |  |
| H3 | Declared dependencies identified and classed | A | relationship report |  |
| H4 | Actual interfaces verified, with runtime observation distinguished | A+T | observed evidence |  |
| H5 | Customer-scoped access established and cross-scope access rejected | A | negative test |  |
| H6 | Cross-application fault investigation proven | A | OFR from two test applications |  |
| H7 | Missing and uncertain relationships recorded | A | unknowns report |  |

## I — Shared operations infrastructure (once per authorised environment)

| ID | Requirement | Method | Evidence | May await source |
| --- | --- | --- | --- | --- |
| I1 | Existing infrastructure discovered with the search scope stated, before any installation | A | discovery inventory |  |
| I2 | Ownership and identity established by labels and an environment record; a matching name is not accepted as proof | A | ownership check including a foreign same-name negative control |  |
| I3 | Versions match the approved bundle by digest, or a compatible external platform is approved | A | digest comparison or approval reference |  |
| I4 | Health and connectivity verified | A | health results |  |
| I5 | A real marked log event is ingested and retrieved | A | marker round trip |  |
| I6 | A real metric is collected and queried | A | query result |  |
| I7 | A deterministic test alert fires and is delivered to the approved receiver | A | delivery record |  |
| I8 | Authentication is enforced and network exposure is restricted | A | unauthenticated and off-scope probes rejected |  |
| I9 | Persistent storage, retention and resource limits verified | A | volume, retention and limit inspection with restart persistence |  |
| I10 | Backup taken and restore proven into a disposable instance | A | restore record |  |
| I11 | Upgrade and rollback exercised, with irreversible steps stated | A+T | exercise record |  |
| I12 | Name and port conflicts are detected without modifying foreign resources | A | conflict negative control |  |
| I13 | Configuration drift is detected | A | seeded drift reported |  |
| I14 | One shared stack per authorised environment; no duplicate is installed | A | second commissioning reuses the stack |  |
| I15 | Installation grant recorded: environment, bundle digest, permitted operations and expiry | T | grant reference |  |
| I16 | Repeated installation makes no change and interrupted installation recovers | A | fault-injected runs |  |
| I17 | A fresh agent commissions the stack from canonical documents and artifacts only | A+T | exercise record |  |
| I18 | Licence clearance recorded for the intended use | T | clearance reference |  |

## J — Build-host governance

| ID | Requirement | Method | Evidence | May await source |
| --- | --- | --- | --- | --- |
| J1 | Machine identity and workspace recorded; where the build-host standard requires it, an authorised host record approved by the Product Owner | A+T | recorded identity and workspace; record version, digest and approval reference where required |  |
| J2 | Executing machine's observed identity matched to the Work Order's target before dispatch, build and test | A | identity observation and comparison in the delivery ledger |  |
| J3 | Where a host record is required, the designated host holds the class the activity requires; no class assumed | A | class check result |  |
| J4 | Wrong host, changed identity, missing class and missing or stale record each fail closed | A | negative test results on the real engine |  |
| J5 | Where a host record applies, no workload moved to another host without a new approval; unavailability reported as blocked | A+T | blocked result and approval history |  |
| J6 | Inference hosts refused for engineering work unless a further class is recorded | A | negative test result |  |
| J7 | Independent assurance of the positive and negative host tests | T | assurance report for the engine release |  |
| J8 | Where a host record applies, earlier use of hosts without an approved role inventoried and its removal prepared | T | inventory and removal plan |  |

## Result states

| State | Meaning |
| --- | --- |
| `VERIFIED` | the verifier itself observed the required evidence in this run or an unexpired earlier run |
| `ATTESTED` | a named role confirmed an item that cannot be machine-verified; the evidence reference is mandatory |
| `NOT_ASSESSED` | no assessment has run; never treated as a pass |
| `ABSENT` | assessed and not present |
| `STALE` | previously verified, inputs have since changed |
| `FAILED` | assessed and does not meet the requirement |
| `BLOCKED` | cannot be assessed or applied for a named missing authority or prerequisite |
| `EXCEPTION` | not met; an explicit Architect approval reference (Product Owner for material risk), reason, scope and expiry are recorded; never reported as a pass; an expired exception is FAILED |
| `AWAITING_SOURCE` | allowed only for items marked deferrable_until_source in a project with no eligible source or runtime; readiness evidence is mandatory; the item becomes due at the first candidate that creates that source or runtime and blocks its acceptance until VERIFIED |
| `NOT_APPLICABLE` | does not apply, with a recorded reason approved at commissioning acceptance |

## Rules

- A mandatory item passes only as VERIFIED or ATTESTED; EXCEPTION, NOT_APPLICABLE and AWAITING_SOURCE are displayed as themselves, never as a pass.
- An aggregate result is never better than its worst mandatory item.
- Every automated check has a negative control in its own test suite.
- Initial commissioning cannot pass without the mandatory graph items (section C); no exception substitutes for the first graph where eligible source exists.
- A delivery whose mandatory graph evidence is missing, failed or stale is not accepted without an unexpired Architect exception naming its scope; no other graph is substituted.
