# Proposed approach — Application Estate Commissioning

**Status: PROPOSAL.** A late, separate activity. No application waits for it.

## Registry

One version-controlled registry per customer, private to that customer, holding only references: application ID, repository, manifest digest, latest deployment record, graph snapshot location and producer identity. No central graph database, and no merged graph is authoritative. Adding or updating one application rewrites only its own entry and recomputes relationships.

## Relationships

A relationship names source, target, kind (API, shared datastore, identity, queue, external provider, schedule, runtime dependency, ownership), evidence and exactly one or more classes:

| Class | Source | Meaning |
| --- | --- | --- |
| `declared` | Manifests | Someone says so |
| `static` | Code or configuration extraction at a revision | The source contains it |
| `inferred` | Name or heuristic match, or a model | Possible; never presented as fact |
| `observed` | Runtime telemetry in a stated window | It happened |

Disagreement is a finding: declared but never observed, observed but undeclared, or matching contract IDs with different versions. First matching is exact `contract_id` between `provides` and `consumes`. A merged graph view may be built on demand from per-application snapshots, keeping each node's project and revision, after its accuracy is measured; upstream merge features are not assumed correct.

## Scope

A VIRGIL instance is given one customer's registry and that customer's adapters. There is no operation that spans two registries. Negative tests prove it.
