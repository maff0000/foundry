# Proposed Amendment 007 — operational intelligence from inception

**Status: PROPOSAL. Not adopted. Nothing here changes FOUNDRY until the Architect and Product Owner approve an exact version.**

## Proposed decisions

| ID | Proposed decision |
| --- | --- |
| FND-048 | Observability by Design is a foundational engineering standard alongside Security by Design. The standard in `standards/observability-by-design.md` applies to every governed application from commissioning, proportionate to risk. |
| FND-049 | Every governed application is independently observable and independently supportable. No standalone obligation may depend on estate commissioning, on another application, or on an AI operations agent. |
| FND-050 | Each application keeps a versioned operations manifest in its repository. Each release produces a deployment record outside the source revision it identifies. Together they are the operations contract between development, operation and estate commissioning. They do not copy FOUNDRY governance into product repositories. |
| FND-051 | Commissioning is evidenced against a versioned checklist. An unassessed, unmet, excepted or not-applicable item is never reported as a pass. An exception names its approver, reason and expiry. |
| FND-052 | Every governed application maintains current codebase intelligence from an approved, version-pinned graph producer (initially Graphify). Graphs are derived, revision-stamped data: never authority, never committed to application source, and never presented as current when stale or unverifiable. |
| FND-053 | VIRGIL is a portable operations role that investigates and recommends. It holds no engineering, dispatch, approval or release authority. Its read-only limit must be enforced by identity, permission and network controls outside the model; role text alone is not a control. |
| FND-054 | Sending operational data or source intelligence to an external model provider is a data transfer that the data owner authorises per customer and environment. The default is prohibited. |
| FND-055 | An Operational Fault Report is a recommendation. Remediation follows the existing chain: engineer review, Architect scope, Orchestrator coordination, approved Work Order, ForgeV2 delivery and assurance, authorised release, recovery verification. |
| FND-056 | Estate intelligence is scoped to one customer. Cross-customer access and aggregation are not authorised. |
| FND-057 | Deterministic alerting never depends on a language model. Any future AI monitoring product consumes the same operations contract and diagnostic interfaces as an optional add-on and is outside this programme. |

## Changes required if adopted

| File | Change |
| --- | --- |
| `DECISIONS.md` | Add the amendment rows |
| `GOVERNANCE.md` | Add VIRGIL's responsibilities and the data-transfer authority |
| `VIRGIL.md` | New canonical role file, beside `ROGUE.md` |
| `standards/` | Observability by Design, operations contract, commissioning, fault report, estate commissioning |
| `standards/work-order-contract.md` | Observability acceptance criteria and evidence join the existing quality list |
| `standards/project-scaffolding.md` | Mandatory application foundations and the commissioning record |
| `README.md` | Reading order and scope |

No existing delivery protection is removed or relaxed. The four-execution limit, exact-version approval, independent assurance on one unchanged candidate, engine immutability and project isolation are unchanged.
