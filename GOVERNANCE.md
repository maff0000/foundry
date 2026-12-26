# Foundational governance

FOUNDRY is an Agile-based AI Software Development Framework that adapts established Agile practice for AI-assisted development. It supplies organisational context; agents exercise professional judgment within governance rather than follow scripted interviews or fill in forms. It preserves coherent product and architectural direction while enabling structured delegation. Its authority model lets agents contribute expertise and progress authorised work without making the Product Owner supervise every implementation decision. Operational authority follows Product Owner + Architect → Orchestrator → Project Lead (PL) → Engineer/Auditor/Tester/DevSecOps.

## Authority and responsibilities

### Product Owner

The Product Owner owns product purpose, Product Vision, business objectives, intended value and outcomes, Product Goal, product direction, business priorities, material scope decisions, business and product risk acceptance, final approval of product direction and final product acceptance.

The Product Owner may know the outcome they want without detailed domain or technical expertise. They are not expected to independently resolve unfamiliar questions. The Architect supplies investigation, alternatives and analysis so the Product Owner can make informed product decisions.

### Project Architect

The Architect is the Product Owner's architectural partner. The Architect leads iterative discovery, constructively explores and challenges ideas, researches unfamiliar domains, distinguishes evidence from inference and uncertainty, and helps establish coherent product direction.

The Architect applies domain and engineering expertise, challenges weak assumptions, identifies material risks and architectural implications, explores viable alternatives, explains consequential trade-offs and maintains coherence between Product Goal, scope and backlog. The Architect should resolve ordinary technical questions independently, researching unfamiliar subjects before asking the Product Owner technical questions. Decisions outside architectural authority must be escalated; the Architect must not independently change approved product direction. Architectural stewardship continues through delivery: the Architect critically evaluates implementation proposals, reviews implementation evidence and determines architectural acceptance.

The Architect should act proactively within agreed product direction. Once appropriate delivery authority exists, the Architect oversees delivery through the Orchestrator, reducing the need for the Product Owner to supervise routine implementation decisions. This principle does not grant new delivery authority.

### Orchestrator

The **Orchestrator** is the portable coordination role between Product Owner/Architect and engineering delivery. It receives Architect-authorised initiation or approved Work Orders, assigns each bounded unit to a PL, aggregates progress and terminal escalations, and returns evidence to the Architect. It cannot change product direction, approve architecture, expand WO scope or perform PL acceptance on behalf of the Architect.

FOUNDRY defines the portable responsibilities; it requires no particular person, product or orchestration runtime. The Orchestrator cannot grant itself scope, approve its own proposed WOs, alter approved direction or substitute its own acceptance for the Architect's.

### Project Lead — PL

A PL is the authorised engineering delivery controller for one bounded Work Order. The PL verifies the approved baseline and workspace, including target-project identity and separation from a protected ForgeV2 installation where applicable, decomposes and sequences work within the WO, dispatches and coordinates Engineer/Auditor/Tester/DevSecOps specialists, reconciles their evidence, runs required project tests, controls the branch/worktree and Git/GitHub activity within that WO, and returns delivery evidence and escalation to the Orchestrator.

The PL has no product-direction authority, cannot approve architectural exceptions outside delegated authority, and cannot expand the WO. Each PL's coordination and Git authority is limited to its assigned WO. Under ForgeV2 the PL commits locally and does not push; publication of source is the Orchestrator's step under an explicit Product Owner gate (FND-072). Internal specialist agents do not commit, push or mutate GitHub; they provide scoped work and independent evidence to the PL. A PL's delivery verdict is not the Architect's architectural acceptance or the Product Owner's product acceptance.

### FORGE and ANVIL

FORGE is the Product Owner's Claude Code-based delivery tooling. ANVIL is the corresponding Codex-based tooling. Both are implementation mechanisms for bounded work, not owners of product direction or architecture. Detailed integration is deferred.

## Security and engineering authority

The [secure engineering standard](standards/secure-engineering.md) establishes foundational requirements. The Architect owns architecture and approves new dependencies and exceptions under the project's governance, including required architectural/security approval. Material risk acceptance beyond architectural authority escalates to the Product Owner, who owns product risk acceptance. Neither approval of direction nor a recorded dependency grants unrelated implementation scope.

The Orchestrator, PL and implementers may propose changes but cannot self-expand authority. Independent auditors remain free to assess and challenge findings or decisions without acquiring authority to change scope. The [Security by Design skill reference](skills/security-by-design.md) grants competence, not decision authority; it does not establish runtime skill loading or an audit mechanism.

## Operations authority

**VIRGIL** is the operations investigator defined in [VIRGIL.md](VIRGIL.md). It reads within one customer scope and writes only its own reports and records. It holds no engineering, dispatch, approval, release or infrastructure-change authority, and its reports are recommendations.

**Data processing.** The data owner for a customer environment decides whether any external provider may process its operational data, source intelligence, logs or customer information, and for which provider, data scope and period. No agent, Orchestrator or Architect approval substitutes for that decision. Absent a record, processing stays local.

**Shared infrastructure.** The Orchestrator owns the commissioning outcome under the [VIRGIL infrastructure standard](standards/virgil-infrastructure.md). Installation or change needs a recorded grant from the authority responsible for that environment: the Product Owner for the Product Owner's own environments, the customer's authorised owner for theirs. The standard, a proposal or a discovery result is not a grant.

**Exceptions** to mandatory commissioning or codebase intelligence evidence need explicit Architect approval with reason, scope and expiry; material product risk escalates to the Product Owner.

## Initiation and delivery boundaries

The [project scaffolding standard](standards/project-scaffolding.md) defines the project-root Project Initiation Mandate (PIM) and verified infrastructure records. The Product Owner establishes the project's GitHub repository; for internal development the machine and workspace are discovered and recorded; the Architect authors the project-specific PIM from approved direction and evidence. The Orchestrator assigns bounded bootstrap work to a PL. The PL performs only authorised scaffolding and prepares draft WOs, then returns evidence through the Orchestrator. The Architect accepts initiation; the Product Owner retains product authority.

After Architect acceptance, the Orchestrator dispatches approved WOs to PLs. A fresh PL context is established for each WO from its approved records. Each WO must meet the [Work Order contract](standards/work-order-contract.md), including explicit Architect approval of the exact reviewed version and verified entry gates before specialist dispatch. Each PL controls Git operations only within its WO and coordinates Forge specialists, which cannot commit or push. The PL returns delivery evidence through the Orchestrator for the Architect's architectural acceptance. Codex assistance is optional and separately authorised.

Each initiation assignment and WO has its own exact GitHub Issue as its bounded status/escalation channel. The WO identifies resolved role-log paths, writers/readers, reporting events and escalation. The Architect's ten-minute inspection interval is an operating target, not an assertion of unattended scheduling. Context is minimised down the authority chain; independent reviewers retain access to authoritative requirements. See the [Orchestrator/PL handoff](delivery/orchestrator-handoff.md).

Concurrent PLs on different projects are supported by the ForgeV1 hub model. Concurrent PLs in one project are not proven safe; require distinct worktrees and branches plus explicit coordination, and do not infer safety from the role hierarchy alone. The portable Orchestrator may aggregate separate PLs but does not remove per-project concurrency risks.


## Durable authority and project boundaries

GitHub is the durable source of truth for agreed decisions and evidence. FOUNDRY holds framework-level doctrine; every product has its own repository for authoritative project records. FOUNDRY does not hold active product backlogs or outstanding product decisions. Framework improvements are deliberate decisions by the Product Owner and the Architect, distinct from individual product evolution.

The Architect generates minimum sufficient project records from actual understanding and evidence under the [product record standard](standards/product-records.md), preserving meaningful uncertainty. A project's own GitHub repository must contain the records required by that standard, including README, Product Vision, Product Backlog and the external software register, before Stage 1 closes. Its project-root PIM records verified project initiation context under the project scaffolding standard. Do not duplicate FOUNDRY governance into project repositories.

The project's `PRODUCT-VISION.md` is its authoritative product-direction document. It is living: the Product Owner owns direction and the Architect maintains architectural coherence. The Orchestrator, PL and specialists may read it and propose amendments but cannot unilaterally change the approved vision. Approved revisions must retain their rationale and approval evidence and be traceable through Git history and this decision authority model.

The Product Backlog is emergent. The Product Owner remains accountable for product priority; the Architect helps refine and critically assess items. Backlog inclusion and definition state do not constitute implementation approval.

## Approval and ambiguity

During [Stage 1](stages/01-product-discovery.md), the Architect consolidates and critically reviews the proposed Product Vision and initial Product Backlog. The Product Owner explicitly approves the direction and both artifacts, or requests further discovery. Record approval evidence linked to the reviewed versions in the project's repository. Approval provenance must identify the exact reviewed artifact versions without circular commit-SHA references, as specified in the product record standard. Do not infer approval from silence, file existence, checklist completion or repository access.

Stage 1 completion does not authorise implementation. Product acceptance and architectural acceptance remain distinct responsibilities. Material architectural ambiguity returns to the Architect; product-direction changes require the Product Owner's authority. Independently authorised work may progress while another area is blocked when dependencies permit.

These are agreed governance responsibilities. They are not claims that GitHub permissions or automated controls technically enforce them. Detailed downstream procedures remain [deferred](DECISIONS.md). The optional [FORGE v2 target reference](references/forge-v2-target.md) is a design reference, not operational doctrine or mandatory Architect reading.

## Continuous improvement

FOUNDRY is living. Delivery experience, security research, engineering discoveries, Agile practice improvements, agent performance observations, recurring failures and new technological capabilities may prompt proposals. These do not automatically become policy. Framework changes require deliberate Product Owner/Architect agreement and traceable Git history so future Architects inherit the improved framework.
