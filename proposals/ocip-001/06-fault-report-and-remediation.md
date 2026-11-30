# Proposed standard — Operational Fault Report and controlled remediation

**Status: PROPOSAL.** Schema: [OFR](contracts/ofr.schema.json). The JSON is authoritative; a rendered Markdown copy is for reading.

## Lifecycle

| Status | Who moves it | Needs |
| --- | --- | --- |
| `draft` → `submitted` | VIRGIL | Valid schema; actions block written from the adapter audit log |
| → `reviewed` / `rejected` / `closed_no_change` | Reviewing engineer | Recorded reason |
| → `architect_scoped` | Architect | Scope decision |
| → `work_ordered` | Orchestrator | Exact approved Work Order |
| → `released` | Release authority | Deployment record for the corrected revision |
| → `recovery_verified` / `recovery_failed` | VIRGIL, confirmed by the engineer | The report's verification list, observed after release |

A report grants nothing. Receiving, reading or automating the delivery of a report never starts engineering. Reuse the product's GitHub Issues for the chain; no new queue or autonomous dispatch.

## Evidence handling

Each evidence item records the adapter, query, window, collection time, digest and whether it was truncated. Retained evidence sits with the customer, under that project's access and retention rules. A public or shared Issue carries only the report ID, severity and a sanitised summary; sensitive evidence stays in the customer-controlled store.

## Incident without a good revision or graph

An unknown deployed revision is recorded as `UNKNOWN` and graph state as `missing` or `stale`. Investigation continues; confidence is lowered and the gap listed under missing evidence.
