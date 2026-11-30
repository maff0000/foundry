# Proposed standard — Observability by Design

**Status: PROPOSAL.** Applies with the secure engineering standard. Use judgement proportionate to risk; record what does not apply and why.

## Principle

A change is not complete until an operator who did not write it can tell, from the running system, which revision is running, whether it is doing its business job, and why it failed.

## Required of every governed application

| Area | Requirement |
| --- | --- |
| Identity | `service.name` (stable per component), `service.namespace`, `deployment.environment.name`, `service.version`, full source revision |
| Logs | One structured event per line to standard output; UTC RFC 3339 timestamps; a stable event code; severity |
| Correlation | A correlation ID across each unit of work; `trace_id` and `span_id` when tracing exists |
| Outcomes | Outcome, duration and, on failure, `error.type`; dependency name and retry attempt for dependency failures |
| Metrics | Prometheus-compatible; request or job rate, errors, duration; a last-success timestamp for every scheduled or ingesting process |
| Health | Liveness (process runs), readiness (can accept work) and at least one functional check (the business result is correct and fresh enough) |
| Revision | The running system reports its revision by one declared method |
| Alerting | Deterministic conditions with an owner and a response note, or a recorded reason for none |
| Independence | The application starts and serves with every telemetry system unavailable. Emission never blocks business work; loss is bounded and countable |

Process availability is not business success. An ingestion service that is up while its data is stale is failing.

## Field contract

Applications emit these names. The pinned OpenTelemetry semantic conventions version is recorded per project (assessed release: v1.45.0). Transport may rewrite names (the OTLP path into Graylog yields `otel_`-prefixed, underscore-separated fields; GELF yields custom fields), so the one chosen shipping path owns a documented mapping, and queries are written against the contract through that mapping.

| Contract name | Note |
| --- | --- |
| `timestamp`, `severity_text`, `severity_number` | OpenTelemetry log data model |
| `event.code` | FOUNDRY field; stable, documented per application |
| `otel.event.name` | When an event has a schema |
| `service.name`, `service.version`, `service.namespace`, `service.instance.id` | Stable conventions |
| `deployment.environment.name` | Stable convention |
| `vcs.ref.head.revision` | Release-candidate convention; re-check on upgrade |
| `correlation_id`, `trace_id`, `span_id` | Correlation |
| `outcome`, `duration_ms`, `error.type`, `dependency.name`, `retry.attempt` | Outcome and failure; names without an upstream convention are FOUNDRY fields |

## Cardinality, privacy and retention

Metric labels come from small fixed sets: never user, session, request or free-text values. Never log credentials, tokens, personal data that is not required, or whole request bodies. Redaction happens before data leaves the process and is tested with a seeded marker that must be absent downstream. Each project declares who may read its telemetry and how long it is kept.

## Delivery and assurance

The Work Order states which components change, which signals prove the change, and the failing state to be demonstrated. The Engineer instruments; the Auditor checks the contract and the manifest; the Tester observes real events, metrics and a failing functional check on the running candidate; DevSecOps checks redaction, access and egress. A mock sink does not prove ingestion.

## Components

Required where authorised: structured logging, Prometheus-compatible metrics, Graylog as preferred log store, Alertmanager for deterministic alerts. Added only with a stated need: Grafana, tracing and Tempo, Blackbox exporter, Node exporter, container metrics. Compatible customer infrastructure may be reused when it meets this contract.

## Failure behaviour

| Unavailable | Behaviour |
| --- | --- |
| Log store or shipper | Application continues; local bounded buffer or local logs; the gap is detectable and alerted by a rule that does not use the missing system |
| Metrics collector | Application continues; the collector's absence is itself monitored |
| Graph or graph producer | Delivery follows the engine's stale-intelligence rule; running applications are unaffected |
| Operations agent or any model | No effect on the application or on deterministic alerting |
