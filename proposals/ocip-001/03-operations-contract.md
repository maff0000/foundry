# Proposed standard — operations contract

**Status: PROPOSAL.** Schemas: [manifest](contracts/operations-manifest.schema.json), [deployment record](contracts/deployment-record.schema.json). Validator with accepted and rejected cases: [validate_contracts.py](contracts/validate_contracts.py).

## Two parts

| Part | Where | Answers | Writer |
| --- | --- | --- | --- |
| Operations manifest | `foundry/operations.json` in the application repository | What the application is, what it provides and consumes, how to judge it | Engineer, within each Work Order that changes those facts; ForgeV2 requires and checks it (decision D12) |
| Deployment record | Release evidence store, outside the identified revision | What is running here, from which revision and build, with which graph | Release step, confirmed by an observation of the running system |

The mission asks for build and deployed revision in the manifest. A file cannot name the commit that contains it, and one source revision is deployed to several environments, so those fields live in the deployment record. This split is a decision for the Architect.

## Rules

- JSON, so engine tooling needs no extra parser.
- One application per manifest. No knowledge of other applications beyond a `contract_id` shared by provider and consumer.
- No secrets, host addresses, personal contact data or governance text.
- Unestablished facts go in `unknowns`.
- Schema validity is necessary, not sufficient. The engine also checks that declared paths exist, health targets exist in code or configuration, and the manifest changed when a candidate changed interfaces, dependencies, schedules or health. A reviewer judges the rest.
- A breaking schema change raises `schema_version`; readers reject versions they do not know.
