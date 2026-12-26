# Technology and dependency assessment (as researched 2026-11-30)

**Status: PROPOSAL.** Public-source research, mostly unexercised. Nothing is approved. Re-verify versions at approval; licence notes flag items for legal review and are not legal advice. Graphify detail is in the ForgeV2 evidence note.

## Approved technology baseline

| Component | Current release seen | Licence | Assessment | Proposal |
| --- | --- | --- | --- | --- |
| Graphify | 0.9.123 assessed | Apache-2.0 | Deterministic structural builds proven; hooks, incremental mode and backends unfit for unattended use; fast release churn | Adopt as pinned, sandboxed command-line builder |
| Graylog Open | 7.2.2; only 7.1 and 7.2 in release support | SSPL v1 | Short release-support windows | Install or reuse only a line in release support |
| Graylog data store | OpenSearch or Graylog Data Node | Apache-2.0 / SSPL | Matrix-bound versions | Follow the vendor matrix |
| MongoDB (required by Graylog) | 8.0 supported to 2029-10 | SSPL v1 | Support windows differ by major version | A supported release the matrix allows |
| OpenTelemetry semantic conventions | 1.45.0 | Apache-2.0 | Revision attribute still release candidate | Pin per project |
| OpenTelemetry Collector | 0.166.0 | Apache-2.0 | No long-term release found; no GELF exporter | Only if needed; OTLP gRPC to Graylog |
| Prometheus | 3.16.0; long-term line 3.13.x to 2027-07 | Apache-2.0 | Enable authentication; assume readers see all data | Long-term line |
| Alertmanager | 0.35.1 | Apache-2.0 | 0.35.0 has breaking changes | Adopt for deterministic alerts |
| Node and Blackbox exporters, cAdvisor | 1.13.1, 0.29.1, 0.61.1 | Apache-2.0 | Restrict access; exporter probes can be abused | Only with a stated need |
| Grafana OSS | 13.3.2 | AGPL-3.0 | Redistribution and modified network use carry obligations | Optional; customer reuse preferred |
| Tempo | 3.1.1 | AGPL-3.0 | Same | Deferred until a tracing need |
| Claude Code | 2.1.260 or later for fixed permission advisories | Commercial service | Managed settings and removed tools enforce; command patterns are not a boundary | One VIRGIL profile, proven by tests |
| Codex CLI | 0.172.0 seen | Apache-2.0 client, commercial service | Sandbox covers local commands, not tool servers; no managed per-tool allowlist found | Separate profile, enforced at the server side |

**Decision flags.** SSPL (Graylog, Data Node, MongoDB) and AGPL (Grafana, Tempo) need clearance before any operator or customer installs or redistributes them as part of a delivered offering. Using a hosted model on operational data is an external, normally paid, transfer. Graylog's own tool server is experimental in its documentation and is not proposed for the first release.

## Researched only (not proposed for adoption)

| Candidate | Observation | Recommendation |
| --- | --- | --- |
| ast-grep (MIT) | Deterministic structural rules usable in CI | Propose separately if a rule need appears; useful to enforce logging conventions |
| CodeGraph projects (several, unrelated owners) | One popular tool ships telemetry on by default; staleness banner idea is worth copying | Revisit if Graphify accuracy fails the pilot threshold |
| code-review-graph (MIT) | Incremental hooks and impact analysis; overlaps | Revisit |
| SCIP (Apache-2.0) | Precise references per language indexer | Strongest candidate if call accuracy proves inadequate |
| Community Graphify add-ons | Small, young projects | Do not adopt |
| Backstage catalog (Apache-2.0) | Entity and relation vocabulary | Design reference only |

## Installation and reuse

Discover first. Reuse a customer's or host's log, metric and alert services when they pass the operations contract on version support, access control and retention; never deploy a duplicate. Graphify is installed once per host from a digest-verified local wheel store into a root-owned environment. No other new always-running service is introduced by application commissioning.
