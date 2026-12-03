# Operational Fault Report and controlled remediation standard

Schema: [OFR](../contracts/ofr.schema.json). The JSON is authoritative; a rendered Markdown copy is for reading.

## Lifecycle

| Status | Who moves it | Needs |
| --- | --- | --- |
| `draft` → `submitted` | VIRGIL | Valid schema; actions block derived from the adapter audit record |
| → `reviewed`, `rejected` or `closed_no_change` | Reviewing engineer | Recorded reason |
| → `architect_scoped` | Architect | Scope decision |
| → `work_ordered` | Orchestrator | Exact approved Work Order |
| → `released` | Release authority | Deployment record for the corrected revision |
| → `recovery_verified` or `recovery_failed` | VIRGIL, confirmed by the engineer | The report's verification list, observed after release |

A report is a recommendation and grants nothing. Receiving, reading or automating its delivery never starts engineering. Use the product's GitHub Issues for the chain; there is no separate queue and no autonomous dispatch.

## Analysis provenance

Each report names the agent runtime, model, inference location, data class and the model qualification record. External inference requires a [data-processing authorisation](../contracts/data-processing-authorisation.schema.json) reference.

## Evidence handling

Each evidence item records adapter, query, window, collection time, digest and whether it was truncated. Retained evidence stays with the customer under that project's access and retention rules. A public or shared Issue carries only report ID, severity and a sanitised summary.

## Incidents without a good revision or graph

An unknown deployed revision is recorded as `UNKNOWN` and graph state as `missing` or `stale`. Investigation continues with lower confidence, and the gap is listed under missing evidence.
