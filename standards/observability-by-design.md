# Observability by Design standard

A foundational engineering standard alongside the [secure engineering standard](secure-engineering.md). Apply judgement proportionate to risk; record what does not apply and why.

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

Every governed application is independently observable and supportable. No standalone obligation depends on estate commissioning, another application or an operations agent.

## Field contract

Applications emit these names. Each project records the OpenTelemetry semantic conventions version it applies. Transport may rewrite names, so the one chosen shipping path owns a documented mapping, and queries are written against the contract through that mapping.

| Contract name | Note |
| --- | --- |
| `timestamp`, `severity_text`, `severity_number` | OpenTelemetry log data model |
| `event.code` | FOUNDRY field; stable, documented per application |
| `otel.event.name` | When an event has a schema |
| `service.name`, `service.version`, `service.namespace`, `service.instance.id` | Stable conventions |
| `deployment.environment.name` | Stable convention |
| `vcs.ref.head.revision` | Release-candidate convention; recheck on upgrade |
| `correlation_id`, `trace_id`, `span_id` | Correlation |
| `outcome`, `duration_ms`, `error.type`, `dependency.name`, `retry.attempt` | Outcome and failure; names without an upstream convention are FOUNDRY fields |

## Cardinality, privacy and retention

Metric labels come from small fixed sets: never user, session, request or free-text values. Never log credentials, tokens, unnecessary personal data or whole request bodies. Redaction happens before data leaves the process and is tested with a seeded marker that must be absent downstream. Each project declares who may read its telemetry and how long it is kept.

## Delivery and assurance

The Work Order states which components change, which signals prove the change, and the failing state to be demonstrated. The Engineer instruments and keeps the [operations manifest](operations-contract.md) true; the Auditor checks the contract and the manifest; the Tester observes real events, metrics and a failing functional check on the running candidate; DevSecOps checks redaction, access and egress. A mock sink does not prove ingestion.

## Components

Shared infrastructure follows the [VIRGIL infrastructure standard](virgil-infrastructure.md). Core: structured logging, Prometheus-compatible metrics, Graylog or an approved compatible log platform, Alertmanager-compatible deterministic alerting. Added only with a stated need: telemetry collector, dashboards, tracing and other exporters. Compatible customer infrastructure may be reused when it meets this contract.

## Failure behaviour

| Unavailable | Behaviour |
| --- | --- |
| Log store or shipper | Application continues; bounded local buffer or local logs; the gap is detectable and alerted by a rule that does not use the missing system |
| Metrics collector | Application continues; the collector's absence is itself monitored |
| Graph or graph producer | Delivery follows the [codebase intelligence standard](codebase-intelligence.md); running applications are unaffected |
| Operations agent or any model | No effect on the application or on deterministic alerting |
