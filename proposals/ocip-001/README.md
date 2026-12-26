# OCIP-001 — Foundry Codebase and Operational Intelligence

**Status: `READY_FOR_ARCHITECT` (`READY_FOR_CGPT`). PROPOSAL ONLY. Do not merge as adopted doctrine without an explicit decision. Nothing is implemented, installed, approved or dispatched.**

## Recommendation

Proceed. Build it in three layers that stay separable: standards and contracts in FOUNDRY; commissioning and the graph lifecycle in ForgeV2; VIRGIL and estate intelligence in their own repository. Use Graphify only as a pinned, sandboxed command-line builder that rebuilds from content, never through its own hooks or automatic modes. Enforce VIRGIL's limits outside the model.

## Decisions requested

| # | Decision | Recommendation | Who |
| --- | --- | --- | --- |
| D1 | Record approval of the programme direction on GitHub | Record it on the programme Issue | Product Owner |
| D2 | Amendment 007 (FND-048 to 057) and these standards | Review; adopt an exact version through the framework change path | Architect, Product Owner |
| D3 | Graphify form: engine-owned build, instructions and query command instead of upstream hooks, skills and plugin | Approve | Architect |
| D4 | Semantic documentation intelligence | Accept structural only for now, recorded as an exception on checklist C5 | Architect |
| D5 | Model-provider access to operational data | Prohibited by default; synthetic data for proofs; per-customer authorisation later | Product Owner |
| D6 | Log platform version and SSPL/AGPL clearance | Supported Graylog line; legal review before customer redistribution | Product Owner, Architect |
| D7 | Operations manifest plus deployment record | Approve | Architect |
| D8 | Engine-development host, root, disposable VM class, Lead credential | Designate | Product Owner |
| D9 | Dependency approval of the exact Graphify wheel and lock | Approve after review of the evidence | Architect |
| D10 | Create the VIRGIL repository | Before OCIP-11 | Product Owner |
| D11 | Graph build failure during delivery | Continue with an explicit unavailable label, not block | Architect |
| D12 | Manifest authorship | Engineer writes, ForgeV2 requires and checks | Architect |
| D13 | First step | D1–D4, D7, D11, D12, then adopt OCIP-01; then D8, D9 and draft the OCIP-02 Work Order against the real host | Architect |

## Package map

| Requested item | Where |
| --- | --- |
| Current state, authority, blockers, conflicts, exclusions, risks | [00](00-baseline-authority-blockers.md) |
| Proposed FOUNDRY amendments | [01](01-amendment-007.md) |
| Observability standard | [02](02-observability-by-design.md) |
| Operations manifest and deployment record | [03](03-operations-contract.md), [contracts](contracts/) |
| Commissioning checklist and evidence contract | [04](04-commissioning.md), [checklist](contracts/commissioning-checklist.md) |
| VIRGIL role and permission model | [05](05-virgil-role-and-permissions.md) |
| Fault report and controlled remediation | [06](06-fault-report-and-remediation.md) |
| Estate commissioning | [07](07-estate-commissioning.md) |
| Threat model | [08](08-threat-model.md) |
| Technology, dependencies, installation and reuse | [09](09-technology-assessment.md), [candidates](external-software-candidates.yaml) |
| Scaffolding design, release, upgrade, rollback | [ForgeV2: scaffolding design](https://github.com/maff0000/forgev2/blob/d1429cd7e9a6574f9a971a631950fa1e75d67248/proposals/ocip-001/scaffolding-design.md) |
| Graphify lifecycle and runtime evidence | [ForgeV2: lifecycle](https://github.com/maff0000/forgev2/blob/d1429cd7e9a6574f9a971a631950fa1e75d67248/proposals/ocip-001/graphify-lifecycle.md), [evidence](https://github.com/maff0000/forgev2/blob/d1429cd7e9a6574f9a971a631950fa1e75d67248/proposals/ocip-001/graphify-evidence.md) |
| Milestones, work packages and Work Order sequencing, assurance, documentation plan, budget | [ForgeV2: delivery plan](https://github.com/maff0000/forgev2/blob/d1429cd7e9a6574f9a971a631950fa1e75d67248/proposals/ocip-001/delivery-plan.md) ([draft PR 12](https://github.com/maff0000/forgev2/pull/12)) |
| Immutable artifact references | Programme Issue (commit SHAs recorded after publication) |
| Pilot proposal | Pilot product repository (private) |
| Host evidence, specific findings, estimates | Restricted annex (private) |

## Limits of this package

Contract schemas were validated with accepted and rejected examples. Graphify behaviour was probed in disposable containers on one machine. No commissioning, observability or VIRGIL capability exists or was run. Technology facts outside Graphify come from public documentation. Work packages are outlines; no Work Order contract exists until a development host does.
