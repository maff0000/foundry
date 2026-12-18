# Build-host governance standard

States where engineering work may run and how that is enforced. It applies with the [Work Order contract](work-order-contract.md), [project scaffolding](project-scaffolding.md) and [commissioning](commissioning.md).

**A machine is used only within its authority:** internal development on a compatible machine (below), otherwise what the project record authorises. Access, spare capacity or an earlier project's use does not make an unsuitable machine suitable.

## Internal development

For internal development on a compatible machine, **no authorised host record and no host sign-off is needed** (FND-070). The Orchestrator discovers the machine's identity and the project workspace and records them automatically; ForgeV2's `forge-start` checks that the Work Order's `HOST` identifies this machine and records that value, with the project root and worktree, in the ledger. Using or changing such a machine is routine.

A machine is compatible when it has the delivery engine's prerequisites, is not a customer or production installation, is not recorded only for another purpose (for example inference), and delivery there creates no new material exposure, such as root delivery beside live services or customer data. Anything else needs the approved record and the rules below.

The wrong-target check always applies: a Work Order whose machine or paths do not match the executing machine is `BLOCKED`.

## Host capability classes

| Class | Permits, for the named project |
| --- | --- |
| `development` | Repository checkout for engineering, application and engine development, builds, dependency compilation, code intelligence indexing |
| `testing` | Test execution, including disposable containers and virtual machines, and engineering experiments |
| `inference` | Serving models to authorised callers |
| `shared_infrastructure` | Running shared operations services |
| `application_runtime` | Running the application outside production |
| `production` | Running the production service |

A host may hold several classes, each separately approved. No class is implied by another: an `inference` host has no engineering role unless the record grants one. Calling an approved inference endpoint is use of a service, not a workload on that host. Administering model serving is separate infrastructure authority.

## Authorised host record

Required outside the internal-development case above. One record per project, approved by the Product Owner, validated by the [host record schema](../contracts/host-record.schema.json) and held where the project's privacy requires. It is not part of the application's operations manifest.

- Each host: a record-local reference, its expected identity (host name and a digest of a stable machine identifier), its approved classes and the approval reference for them.
- Each activity (`develop`, `build`, `test`, `index`, `infrastructure`, `inference`, `run`, `production`): exactly one designated host, or none.
- A change of designation, identity or class is a new Product Owner approval and a new record version.

| Activity | Required class |
| --- | --- |
| `develop`, `build`, `index` | `development` |
| `test` | `testing` |
| `infrastructure` | `shared_infrastructure` |
| `inference` | `inference` |
| `run` | `application_runtime` |
| `production` | `production` |

## Enforcement

Where a record is required, before engineering dispatch, any build and any test, the engine verifies on the executing machine, not from a value supplied by the caller:

1. an approved record exists for the project and its version matches the Work Order;
2. the activity has a designated host and this machine's observed identity equals that host's expected identity;
3. that host holds the class the activity requires.

Anything unknown, missing, unreadable or different **fails closed**: the result is `BLOCKED` with the failed condition, recorded in the delivery ledger. There is no override flag. A remote target is verified on the target.

**No silent relocation.** Where a record designates a host and that host is unavailable, incompatible or short of capacity, dependent work stops and the Orchestrator reports it with a proposal. Another host is used only after a new approval changes the record. Falling back to the Orchestrator's host is relocation.

Under a record, the Orchestrator's reading of records, correspondence and dispatch needs no engineering class. A checkout, build, test or index performed by the Orchestrator is an engineering workload like any other.

## Assurance

Positive and negative tests on the real engine cover at least: the designated host accepted; a different host refused; the same host name with a different machine identity refused; a missing class refused; an `inference` host asked to build refused; no record, an unapproved record and a stale record version refused; designated host unavailable with no fallback; and the ledger showing each result. The contract examples in this repository show the decision rules only; they enforce nothing.

## Existing use

Where a record is required, work that ran on a host without an approved role is inventoried and its removal prepared for approval, without disturbing the host's authorised services. Evidence obtained there is labelled as obtained outside the designated host and is repeated before it supports acceptance.
