# Framework decision register

This register records FOUNDRY-level doctrine agreed in **FOUNDRY-BOOTSTRAP-001**, approved for implementation by Matt Scott, as amended by **FOUNDRY — BOOTSTRAP AMENDMENT 001** (approval dated 2026-10-23). Amendment 001 records Matt/CGPT architectural reassessment and Matt’s explicit approval of Stage 1 v0.2. Engineering & Security Foundation Amendment 002 and Amendment 003 were accepted and merged into `main` before this Amendment 004 candidate. This register excludes individual product decisions and backlogs. Changes to the framework require deliberate agreement by Matt and CGPT and traceable rationale.

## Agreed decisions

| ID | Decision |
| --- | --- |
| FND-001 | FOUNDRY is the separate overarching Agile-based AI Software Development Framework, adapting established Agile practice for AI agents. It is not an application, project management product, scripted workflow, form system, replacement for Agile, deterministic decision tree or AI orchestration engine. |
| FND-002 | GitHub is the durable source of truth for authoritative decisions and evidence, supporting continuity across fresh AI sessions. |
| FND-003 | Each product has its own GitHub repository and authoritative project records. FOUNDRY does not hold active product backlogs or outstanding product decisions. |
| FND-004 | Matt Scott is Product Owner and retains product direction, scope, priority and final product acceptance authority. |
| FND-005 | CGPT is Project Architect and retains architectural stewardship through delivery, including critical review and architectural acceptance. |
| FND-006 | Rogue is Matt's personal implementation of the portable Orchestrator role and coordinates authorised delivery without granting itself scope or overriding product or architectural decisions. |
| FND-007 | FORGE and ANVIL are Claude Code-based and Codex-based implementation tooling respectively; detailed integration is deferred. |
| FND-008 | Stage 1 is Product Initiation & Discovery (FND-S1, v0.4), supporting new products and existing-product initiation reconciliation, reassessment or re-scoping through iterative discovery rather than mandatory Scrum ceremonies or a waterfall phase. |
| FND-009 | The Product Backlog is progressively elaborated through DEFINED, PROVISIONAL and PLACEHOLDER PBIs. These states do not grant implementation authority. |
| FND-010 | Stage 1 requires CGPT's critical review and Matt's explicit approval of the Product Vision and initial Product Backlog, recorded in the project's GitHub repository. Completion does not authorise implementation. |
| FND-011 | The Orchestrator (implemented personally by Matt as Rogue), PLs and specialists may propose improvements and backlog additions. CGPT critically evaluates these proposals; product-direction changes ultimately require Matt's authority. |
| FND-012 | One PBI may map to multiple Work Orders. A PBI is not a Work Order or Sprint. |
| FND-013 | One Work Order corresponds to one bounded FORGE delivery cycle. Work Orders will represent limited pieces of work that can be delivered and tested. |
| FND-014 | Independently authorised work may progress while another area is blocked, provided dependencies permit. |
| FND-015 | Material architectural ambiguity must return to CGPT. |
| FND-016 | Execution cost and AI token consumption require governance; the detailed mechanisms are deferred. |

FND-001 and FND-008 are clarified by Amendment 001; their previous wording remains traceable in Git history. The following decisions record its additional doctrine.

| ID | Decision |
| --- | --- |
| FND-017 | Agents exercise professional judgment within governance. FOUNDRY supplies organisational context without replacing their existing domain and engineering knowledge or imposing conversational scripts. |
| FND-018 | Architects generate product records from actual context, evidence and agreed direction, not blank forms or placeholder-based document templates. Each product requires its own GitHub repository with README, Product Vision and Product Backlog before Stage 1 closes. |
| FND-019 | Discovery is proportionate to complexity, uncertainty and risk. Use minimum sufficient documentation, independently research technical matters and preserve meaningful uncertainty. |
| FND-020 | Framework improvements remain proposals until deliberately agreed by Matt and CGPT and preserved through traceable Git history. |
| FND-021 | Stage 1 approval provenance identifies exact reviewed artifact versions without circular commit-SHA references. Preserve the approved baseline and record completion and non-blocking uncertainties; identify the next applicable process or report the framework gap. |

## Engineering & Security Foundation Amendment 002

Matt and CGPT agreed this doctrine and authorised implementation on the approved base `4a9739211f73e38e0ef8fa681c53a406c6c9ba0d`. FND-008 advances from v0.3 to v0.4 to identify the added Stage 1 requirements; all existing approval gates and downstream principles are preserved. FND-018's project records are supplemented by the external software register, not replaced. The [secure engineering standard](standards/secure-engineering.md) is authoritative for the requirements summarised here.

| ID | Decision |
| --- | --- |
| FND-022 | Engineering quality and Security by Design are foundational to AI-first project initiation and authorised development, applied with professional judgment. |
| FND-023 | Engineering is reuse-first and user interfaces are component-first under the secure engineering standard. |
| FND-024 | Applications own their code and reusable assets; project isolation and shared-package considerations follow the secure engineering standard. |
| FND-025 | Third-party software, provenance, approvals and external executable code are controlled under the secure engineering standard. |
| FND-026 | Each product maintains an authoritative external software register with truthful inventory coverage; SBOM evidence supplements it. |
| FND-027 | All coding agents inherit applicable foundational security requirements. The Security by Design skill reference describes competence, not authority or runtime skill loading. |
| FND-028 | Both Stage 1 routes establish security context and the provenance register before closure, without beginning security implementation or weakening approval gates. |
| FND-029 | Matt owns product risk acceptance; CGPT approves dependencies and exceptions within project governance and escalates risk beyond architectural authority. Proposers and independent auditors gain no scope-changing authority. |

## Amendment 003 — initiation, Orchestrator/PL hierarchy and ForgeV2 reference

Architectural Correction 001 corrected the delivery hierarchy based on ForgeV1 evidence. Amendment 003 originated as a stacked review candidate based on Amendment 002 candidate `7fa9e10ee299284770eb07062f94bede495e39ee`; Matt and CGPT subsequently accepted it and it was merged into `main` at `cc8fccf3ea1a794db0de355bc707890814ecfc1a`. The later Matt-approved Project Initiation and Communication Architecture Candidate (2026-10-24) takes precedence over conflicting earlier Amendment 003 draft text. Existing FND decisions remain unless explicitly clarified below.

| ID | Decision |
| --- | --- |
| FND-030 | The Architect generates a complete, project-specific `PROJECT-INITIATION-MANDATE.md` in the project root from approved direction and evidence. It is not a FOUNDRY form, and living product authority remains in approved project records. |
| FND-031 | Matt creates/confirms each project's GitHub repository, designated development host and project root. Infrastructure identity, access and path are verified per project, never globally presumed. Where applicable, Linux topology separates canonical `main/` from isolated `worktrees/` beneath that verified root; no fixed absolute root is established. |
| FND-032 | The portable Orchestrator assigns bounded initiation and approved WOs to PLs, aggregates progress/escalation and returns evidence to CGPT. Rogue is Matt's personal implementation of the Orchestrator role. For initiation, Architect authors the PIM; Matt establishes the repository/workspace; Orchestrator assigns a PL to perform authorised scaffolding and prepare draft WOs. Architect accepts initiation; Matt retains product authority. Delivery uses fresh PL contexts per separately approved WO. Codex is optional. |
| FND-033 | Each initiation assignment and approved WO uses an exact GitHub Issue as its bounded communication and escalation channel. If the initiation Issue is absent, the assigned PL may be authorised to create it as its first action and verify/return its URL before substantive bootstrap. Each WO specifies resolved per-role log paths and writer/reader boundaries. |
| FND-034 | Status is concise and event-driven. A ten-minute Architect inspection interval is a target, not an assertion of a continuously running session or unattended scheduler. Context is need-to-know while independent reviewers retain authoritative requirements. |
| FND-035 | Each PL owns Git operations within its assigned WO. Internal Forge specialist agents cannot commit, push, alter refs/history or mutate GitHub. Tool/credential enforcement remains a future property to prove. The Orchestrator assigns work and receives aggregate status/escalation; it does not take over PL Git operations. |
| FND-036 | Approved ForgeV2 design target: each of ENGINEER, AUDITOR, TESTER and DEVSECOPS has an independent per-WO counter; maximum four executions including first, fifth prohibited; counts persist across restarts; agents check limits and the PL holds authoritative persisted execution state for its WO; exhaustion is FAIL with reason/evidence; only Engineer escalates execution failure to the PL; the PL reports aggregate progress/terminal escalation to the Orchestrator. Neither PL nor Orchestrator silently resets counts or creates replacement WOs to bypass limits. This is design doctrine, not implemented behaviour. |
| FND-037 | The ForgeV2 repository contains the inherited ForgeV1 baseline at `665b32c991caaace95710abd22af6d4c97eefc3b`, with no v2 functional implementation. Operational ForgeV1 remains unchanged. `dell-debian` is unavailable; no replacement host is presumed. |

| FND-038 | Six ForgeV2 Markdown role files are proposed: `forge-orchestrator`, `forge-project-lead`, `forge-engineer`, `forge-auditor`, `forge-tester` and `forge-devsecops`. These are design proposals, not implemented agent roles. |
| FND-039 | Preserve established ForgeV1 PL capabilities and browser assurance. Multiple PLs on different projects follows the documented hub model; concurrent PLs in one project is unproven and requires independent worktrees, branches and explicit coordination if authorised. |
| FND-040 | FND-006 and FND-011 are clarified: Rogue implements the Orchestrator role, while a PL is the authorised engineering delivery controller for an individual WO. During delivery, the Orchestrator dispatches approved WOs, the PL coordinates specialists and controls WO-scoped Git operations, and the PL returns evidence through the Orchestrator for Architect acceptance. Specialists cannot commit or push. This does not establish safe same-project PL concurrency or change the ForgeV1 operating instructions. |

## Work Order Contract Amendment 004

Amendment 004 establishes minimum Work Order content, approval provenance and pre-dispatch gates. It does not implement ForgeV2 behavior or alter ForgeV1.

| ID | Decision |
| --- | --- |
| FND-041 | Each engineering WO is a project-specific, versioned artifact tied to an exact GitHub Issue and one bounded ForgeV2 delivery cycle. One PBI may map to multiple WOs. A PIM and Product Backlog approval do not authorize implementation. Only CGPT approves the exact WO version for engineering delivery within approved product/architectural scope; Matt retains product authority and material product-risk decisions. |
| FND-042 | Before specialist dispatch, the PL verifies the approved WO, repository/baseline, correct project branch/worktree, scope and exclusions, testable acceptance criteria, applicable engineering/security requirements, communication paths and authority evidence, and absence of a responsible-execution blocker. Failed prerequisites produce BLOCKED with reason/evidence. The PL owns persisted per-specialist execution state under the existing four-execution limit; exhaustion is FAIL and cannot be bypassed by reset or replacement WO. |
| FND-043 | ForgeV1's existing `PID.md` startup gate remains unchanged. FOUNDRY's PIM and an approved WO are distinct artifacts; neither replaces the ForgeV1 PID. ForgeV2's exact intake representation and runtime gate remain undecided. |

## Delivery Engine and Application Isolation Amendment 005

| ID | Decision |
| --- | --- |
| FND-044 | The ForgeV2 engine installation is distinct from each target application's repository and workspace and is protected from application delivery writes. Application worktrees and artifacts belong to their project root. The PIM records verified project environment and, when relevant, engine identity/version; each WO identifies the application repository/root/branch/worktree and verifies engine/application separation before dispatch. Changes to ForgeV2 require separately authorised engine-development or upgrade activity and cannot be mixed into an application WO. Hostnames, paths and repository identities remain deployment-specific, not FOUNDRY globals. |
| FND-045 | Matt's Nov 3 execution-boundary clarification: every application delivery has a verified, explicit development `host:/absolute/path`, canonical checkout and separate authorised worktree location. The Orchestrator/control host is never an implicit development target; remote execution must be proven or dispatch is BLOCKED. During application WOs, both the ForgeV2 engine and any locally installed FOUNDRY reference are immutable. For the planned Trinity installation, their reserved paths are `/srv/forgev2` and `/srv/foundry` respectively, to be set up only after sign-off. These are Trinity-specific facts, not global application defaults. |

FND-031 supersedes the deferral of any project-specific infrastructure standard only to the extent described: relative topology and discovery rules are defined; actual host/root, absolute paths, and environment-specific requirements remain project decisions. The optional [FORGE v2 target](references/forge-v2-target.md) is not mandatory fresh-Architect reading and does not establish runtime truth.

## Amendment 006 — portable Architect role and development-host delivery identity

Matt's decisions of 2026-11-19. Earlier rows are unchanged and remain the record of what was agreed at the time.

| ID | Decision |
| --- | --- |
| FND-046 | The Project Architect is a portable role, like the Orchestrator. Matt appoints the AI agent that holds it for each project; FOUNDRY no longer names a product or model. This supersedes FND-005 to that extent. References to CGPT in earlier rows of this register, in Git history and in existing project records denote the Architect role as held at the time. Rogue's reporting status `READY_FOR_CGPT` is renamed `READY_FOR_ARCHITECT`; existing records using the earlier name mean the same state. |
| FND-047 | On a host Matt designates as a development host, the Orchestrator and the ForgeV2 PL may run under one existing account, including root. A dedicated, locked, no-login PL account is not required there; ForgeV2's root override is the sanctioned mechanism and is recorded in the WO ledger. Unchanged: one fresh PL per WO, PL-only Git through the engine's tools, sandboxed specialists, the four-execution limit, engine/application separation and engine immutability. On such a host the specialists' sandbox is the only boundary between a WO and whatever the shared account can read. Identity separation is reviewed with Matt before any production host is used. Host designation is a per-host fact recorded in the project's PIM, not a FOUNDRY default. |

## Amendment 007 — operational intelligence from inception

Based on Matt's decisions and the Architect's rulings of 30 November 2026 on programme OCIP-001 (Issue #10). The rows bind only when Matt and the Architect approve this exact version and it is merged. They adopt obligations and boundaries; they approve no dependency, installation, Work Order or deployment.

| ID | Decision |
| --- | --- |
| FND-048 | Observability by Design is a foundational engineering standard alongside Security by Design, applied from commissioning and proportionate to risk. |
| FND-049 | Every governed application is independently observable and independently supportable. No standalone obligation depends on estate commissioning, another application or an operations agent. |
| FND-050 | Each application keeps a versioned operations manifest in its repository; each release produces a separate deployment record validated against observed runtime evidence. The Engineer maintains application-specific manifest facts within the Work Order, the delivery engine enforces presence, schema, provenance and consistency, and independent reviewers verify accuracy. |
| FND-051 | Commissioning is evidenced against a versioned, machine-verifiable checklist. Unmet, unassessed, excepted and not-applicable items are never reported as a pass. Documentation is a continuous delivery requirement, proven by an independent fresh-agent commissioning exercise. |
| FND-052 | Every governed application maintains current structural codebase intelligence from an approved, version-pinned, isolated and replaceable producer (initial approach: Graphify), rebuilt by content and owned by the delivery engine. Semantic extraction is recorded as not performed. The authoritative main graph is reconciled automatically after approved merges. |
| FND-053 | Safe engineering may continue when graph intelligence is unavailable, but initial commissioning cannot pass without it and a delivery missing mandatory graph evidence is not accepted. A stale or failed graph is never presented as current or substituted. An exception needs explicit Architect approval with reason, scope and expiry. |
| FND-054 | The graph producer must demonstrate engineering value against recorded minimum criteria, including known false negatives, and is supplemented or replaced when it does not. An empty graph result never establishes absence. |
| FND-055 | VIRGIL is a separately deployable operations role, read-only toward applications and infrastructure, writing only its own authorised reports and records. It does not implement, approve or dispatch engineering. Its limit is enforced by identity, permission and network controls outside the model. |
| FND-056 | Local model inference is the default for operational investigation and a supported local-model path is part of VIRGIL's core design. External processing of operational data, source intelligence, logs or customer information needs the data owner's explicit authorisation for the customer, environment, provider and data scope. Synthetic data may be used for approved hosted-model testing. |
| FND-057 | An Operational Fault Report is a recommendation. Remediation follows the existing chain of review, Architect scope, Orchestrator coordination, approved Work Order, delivery and assurance, authorised release and recovery verification. |
| FND-058 | Estate intelligence is scoped to one customer; cross-customer access or aggregation is not authorised. Estate integration is a later, separate activity. |
| FND-059 | Shared operations infrastructure is built once per authorised environment from canonical, version-controlled definitions in the `virgil-` namespace, discovered and reused before anything is installed, installed only under a recorded grant, and never silently upgraded, replaced or restarted. A name is not proof of ownership or function. The Orchestrator owns the commissioning outcome. |
| FND-060 | FOUNDRY owns governance, standards, roles and contracts; ForgeV2 owns scaffolding, approved installation, graph maintenance, readiness checks and controlled delivery; VIRGIL owns operational investigation, fault reports and customer-scoped estate intelligence. |
| FND-061 | Deterministic alerting never depends on a language model. Intelligent monitoring (VIRGIL Monitor) is a possible future separately deployable add-on; it, autonomous remediation, autonomous dispatch or approval and AI-generated notifications are not authorised. |
| FND-062 | Obligations that depend on an engine capability bind a project from its commissioning under an accepted ForgeV2 release providing it. Until then they are unassessed, never passed, and previously adopted gates continue to apply. |

No earlier delivery protection is removed or relaxed. This amendment supersedes the deferral of schema and checklist definitions only to the extent of the standards and contracts it adds; their enforcement remains unimplemented until separately delivered and accepted.

## Amendment 008 — build-host governance (PROPOSED)

Proposed under OCIP-001 on the Product Owner's direction of 30 November 2026. In force only when approved at an exact version and adopted.

| ID | Decision |
| --- | --- |
| FND-063 | A project's authorised host record, approved by the Product Owner, states which host performs each activity, how it is identified and which capability classes it holds. No class is assumed. |
| FND-064 | The classes are development, testing, inference, shared infrastructure, application runtime and production. An inference host has no engineering role unless one is separately recorded. |
| FND-065 | Host identity and class are verified on the executing machine before dispatch, build and test. Any mismatch fails closed without override. Work is never relocated without a new approval. |
| FND-066 | Every existing project receives an explicit onboarding assessment or carries an Architect-approved due date. This conditions FND-062: no project is silently exempt indefinitely. |
| FND-067 | Supersedes the part of FND-045 that reserves engine and framework installation paths on a named host. Installation paths are recorded per host in the authorised host record; a host receives an installation only when its approved classes require one. The rest of FND-045 stands. |

## Amendment 009 — Git-only project continuity

Originated under OCIP-001 on the Product Owner's direction of 3 December 2026; in force from approval at an exact version and adoption.

| ID | Decision |
| --- | --- |
| FND-068 | Git and GitHub are the sole durable, authoritative record of project state, approvals, handovers and evidence (Product Owner direction, 3 December 2026). No memory service, key-value store, local project index or notes file is a required dependency of the Orchestrator role, ForgeV2 or any project. Local Git clones and verified copies of the role file and router are caches, not authority. Transient execution context and protected temporary logs and ledgers are permitted and are reconciled into authorised GitHub records before handover. Supersedes the local project-memory workflow of `ROGUE.md` sections 3 and 4, the local-memory provisions of `delivery/rogue-host-bootstrap.md` and records the unapproved Issue #2 proposal as not adopted as to project memory. Architect-side journal, memory-library and durable-inbox proposals in Issue #4 are outside this decision; if one is adopted it must keep Git and GitHub as the record. Specified in `standards/project-continuity.md`. |
| FND-069 | Acceptance of an Orchestrator host adoption includes the fresh-session recovery test of the project continuity standard: with no memory service and no imported local project memory, the session recovers the project from GitHub, or reports `BLOCKED`/`UNKNOWN` and invents nothing. |

## Amendment 010 — Internal-tool, root-first baseline

Originated under OCIP-001 on the Product Owner's direction of 8 December 2026; in force from approval at an exact version and adoption.

| ID | Decision |
| --- | --- |
| FND-070 | **Internal-tool, root-first baseline and generic role names** (Product Owner direction, 2026-12-08). FOUNDRY and ForgeV2 are internal engineering tools. The roles are Product Owner, Architect, Orchestrator, Project Lead and specialists; no person, AI product or implementation name is part of an active definition, and the reporting status is `READY_FOR_ARCHITECT`. The default installation and development delivery run locally as the existing root account for the Orchestrator, PL and specialists, on any compatible development machine, with ForgeV2’s root override recorded in the WO ledger. No separate service account, account switch, sudoers rule, separate account credential, remote orchestration, named machine or optional external service is required. One operating-system identity is not technical separation between agents, and root-written records are not tamper-proof. Unchanged: native delegation, independent review, one fresh PL per WO, execution limits, GitHub as the source of truth, secret and confidentiality controls, and Product Owner merge authority. This is not authority to change customer or production installations, or to use root to get past a refused action. It also supersedes FND-047 and FND-046 to the extent that they require host designation or name a person or implementation; `ROGUE.md` and the `delivery/rogue-*` files are renamed to `ORCHESTRATOR.md` and `delivery/orchestrator-*`. **Proposed supersession, binding only on the Product Owner’s exact acceptance:** for internal development the local machine’s identity and the project workspace are discovered and recorded automatically, and routine use or change of a compatible internal development machine needs no separate Architect or Product Owner host-record sign-off. This supersedes FND-031, FND-045, FND-063, FND-065 and FND-067, to the extent each is in force, only where it requires a person to designate or approve such a machine or its classes before use or installation. Approval is still required for customer or production use, for a machine recorded only for another purpose, and for any new material exposure, including root delivery beside live services or customer data. The wrong-target check stays: a Work Order that does not match the executing machine is `BLOCKED`. Earlier rows, Git history and existing records keep their original names. |

## Amendment 011 — ForgeV2 v0.4 records and publication model (PROPOSED)

Proposed under OCIP-001 on 26 December 2026. In force only when approved by the Product Owner at an exact version, with the Architect's agreement (FND-020), and adopted. Sentences in other files that cite FND-071 to FND-073 are part of this proposal and have no force until then. Adoption requires the fresh-session recovery test of the project continuity standard, which this amendment changes. It records in FOUNDRY the engine behaviour the Product Owner accepted for ForgeV2 on 17 December 2026 (ForgeV2 issue 5, decisions A and B), as documented at ForgeV2 main `4ee88f107375965ceef1db5fa878d5f5c87bf244`, plugin 0.4.0. It changes role text: the PL no longer pushes, the Orchestrator gains one publication step, and the Orchestrator reads the PL's private state directory only through the engine's read-only verify command and the publication tool's own read-only check of the sealed record. It approves no publication, Work Order, installation or deployment.

| ID | Decision |
| --- | --- |
| FND-071 | **Delivery records are sealed and restricted.** Under ForgeV2 the delivery record of a WO (the ledger, the report, the prompts and the captured specialist output) stays in the PL's private state directory, is sealed there with the engine's seal command once the PL has closed the WO and written its report, and is never written to the worktree, committed or pushed. Git and GitHub remain the sole authoritative project record (FND-068). For a delivery, FND-068 is met by the Orchestrator recording in the project's continuity record the outcome, the candidate SHA, the seal digest and the execution counters it can observe, not by publishing the raw record. The counters are those the PL's returned result reports; the engine's read-only verify command (`forge-ledger verify-records`) confirms the sealed ledger's outcome, candidate and digest and writes nothing. The Orchestrator reads the PL's private state directory only through that command and the publication tool's own read-only check of the sealed record (FND-072), and does not otherwise read, change or copy it. What the Orchestrator cannot observe is `UNKNOWN`. FND-068, and FND-002 where it makes GitHub the durable source of truth for evidence, are superseded only to the extent that they call such a delivery record temporary, could be read as requiring its content in GitHub, or treat every local clone as a cache: an unpublished `forge/<WO>` candidate exists only in the local clone. FND-036 and FND-042 stand: the PL's ledger remains the authoritative execution state for its WO. |
| FND-072 | **The PL commits locally; publication is a separate Product Owner gate.** Under ForgeV2 the PL commits candidates to the local `forge/<WO>` branch with the engine's commit tool and never pushes; the engine's PL push tool is retired and `PUSH: no` is the default. Publication of source is the Orchestrator's step, taken only with the engine's publication tool (`forge-publish`) and only under an explicit Product Owner gate for that exact candidate and, for the push, for the exact planned commits the dry run reports. The tool publishes source only, as new commits with exactly the approved trees, bound through a restricted approval file to the sealed record's digest, the reviewed candidate and the named review authority; it is a dry run by default, never forces and never targets a protected branch. A `DELIVERED` result, an Architect acceptance or a login that can push is not that gate. This supersedes, to that extent only: FND-035 and FND-040, where they give the PL every Git operation of its WO including the push, and FND-035 where it would bar the Orchestrator's publication step; FND-039, where it would preserve a PL push or pull-request step in ForgeV2; FND-047's "PL-only Git through the engine's tools", so far as FND-070 left it in force; and the role-file text introduced with FND-070 that the Orchestrator does not push source code and that only the PL's tools push. Unchanged: the PL owns the worktree, local branch, commits and ledger of its WO; specialists do not commit or push; the Orchestrator does not author or edit source, does not edit the PL's branch, ledger or record, and does not approve or merge a candidate; merge authority stays with the Product Owner. ForgeV1 is not changed. |
| FND-073 | **Limits, stated as conditions of use.** The seal is tamper-evident, not tamper-proof: a root process can still change a sealed record, as FND-070 already says of root-written records. That the PL never publishes is a procedural control, not a security boundary, and the approval file is transcribed by the operator, not authenticated: the model assumes a single trusted operator. Specialists use the account's shared Claude configuration; the engine measures writes to it and does not isolate it. The sealed record exists only on the delivery machine. The candidate's content exists only there until publication, which creates new commits with the approved trees: the continuity record carries the candidate SHA and, once published, the published SHAs. At the reference revision the engine's own evidence records the seal and publication as exercised by fixture tests only. The engine's documented operational limits of publication and integrity checks also apply, and isolation of the shared configuration remains an open release blocker of the engine. This model is for internal development; it is not for customer or production use without separate approval (FND-070). |

Earlier rows keep their wording as the record of what was agreed at the time; they are superseded only to the extent stated.

## Amendment 012 — Rogue, the orchestration agent and fixed Work Orders

Product Owner direction, 1 January 2027, given in conversation and recorded here by the Product Owner's agent at his request. His words: "github is the source of truth. Rogue Orchestrates the other agents. those agents have boundaries defined by rogue and fixed WO for delivery", corrected by him the same day: "actually, Rogue manages the Orchestration agent".

| ID | Decision |
| --- | --- |
| FND-074 | **Chain of work and boundaries.** (1) GitHub is the source of truth; FND-002 and FND-068 already say so and stand. (2) Rogue manages the orchestration agent, and the orchestration agent coordinates the delivery agents (Engineer, Auditor, Tester, DevSecOps). The chain is Product Owner → Rogue → orchestration agent → delivery agents. (3) Rogue defines the boundaries of the agents under him: what each may do, read, change and decide. No agent widens its own. (4) Delivery is made only against a fixed Work Order: an exact version in the project's GitHub repository that does not change while it is being delivered. A change is a new version, never an edit under way. **Supersedes, to that extent only:** FND-006, FND-011, FND-032 and FND-040 where they make Rogue the Orchestrator role itself, and FND-070 where it keeps the name Rogue out of an active definition. **Not settled by this row:** whether the orchestration agent also takes over the Project Lead's duties for a Work Order, how the Architect's duties fall between the Product Owner and Rogue, and the publication gate of FND-070 and FND-072. Until those are recorded, the existing rows apply to them. `AGENTS.md`, `GOVERNANCE.md`, `ORCHESTRATOR.md` and the standards still describe the earlier chain; where they differ from points (1) to (4), this row governs. |

## Deferred framework design

The following are intentionally undecided mechanisms, not permission to invent defaults:

- FORGE delivery-cycle mechanics.
- ANVIL integration.
- Token, cost and time budgets, recovery policy and enforcement (the per-role four-execution target does not define them).
- Retry policies.
- Audit protocols.
- Full PR/merge acceptance and authority lifecycle.
- Low-level inter-agent transport, issue monitoring/scheduling and unattended Architect polling.
- Delivery status reporting mechanics.
- Automated enforcement.
- Security implementation machinery, scanners, SBOM generators, register automation and schema enforcement, runtime skill loading and audit agents.
- Detailed stop conditions.
- Project-specific host/root values, absolute paths and environment provisioning.
- Worktree/tool/credential technical isolation, orchestration mechanisms, deployment procedures and CI/CD automation.

Later development stages are not designed in this foundation. Future proposals must be identified as proposals until deliberately agreed. The principles above preserve downstream interfaces without specifying their implementation.

See [Governance](GOVERNANCE.md) for responsibilities and [Stage 1](stages/01-product-discovery.md) for the currently defined process.
