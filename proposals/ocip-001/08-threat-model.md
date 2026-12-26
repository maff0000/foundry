# Proposed threat model

**Status: PROPOSAL.** Design-level. Deployment-specific weaknesses are recorded privately, not here.

## Assets and boundaries

Source and history; engine and framework installations; delivery credentials; graph snapshots; telemetry and fault evidence; diagnostic credentials; customer separation. Boundaries: repository content → tools that read it; specialist sandbox → PL account; application → telemetry pipeline; telemetry and source → model; agent → diagnostic backends; one customer → another.

## Threats, controls and proof

| # | Threat | Control | Proof | Residual |
| --- | --- | --- | --- | --- |
| T1 | Hostile repository content abuses an analysis tool | Build a copy in an isolated sandbox without network or credentials; no upstream hooks | Hostile fixtures | Parser or tool flaws inside the sandbox |
| T2 | Source sent to a model provider or paid API | `GRAPHIFY_BACKEND=none`, cleared environment, no network; only deterministic commands exposed | Network-denied tests; environment seeded with dummy keys | An upgrade changes behaviour: re-prove per pin |
| T3 | Poisoned or stale graph misleads engineering or investigation | PL-only writes, digest and key verification, provenance, advisory-only rule | Tamper and staleness controls | Extraction omissions |
| T4 | Prompt injection through source, graph, logs or tool results | Content treated as data; no authority from content; the agent lacks the capability to act | Seeded instructions; mutation attempts refused by the system | Misleading conclusions; a human reviews every report |
| T5 | Operations agent changes a system | Identity, filesystem, network, credential and adapter limits | Negative tests per layer, per agent product | Flaw in a backend or the platform |
| T6 | Diagnostic credential theft or over-broad reading | Held outside the agent; source-side read-only; stream and route scoping; short lifetime | Access attempts from the agent identity | Whatever the scope legitimately reads |
| T7 | Secrets or personal data in logs, graphs, reports | Redaction at source, exclusions, secret scan of artifacts, retention | Seeded markers absent | Unrecognised secret formats, including in comments or docstrings |
| T8 | Cross-customer or cross-project access | One scope per instance, per-scope identity and store | Cross-access attempts | Misconfigured shared backend |
| T9 | Supply chain: look-alike packages, unpinned self-upgrade, mutable images | Digest-locked offline install, register, approval, no self-update | Altered artifact refused | Malicious approved release |
| T10 | Commissioning damages existing configuration or protections | Ownership ledger, plan approval, before/after digests | Seeded foreign configuration unchanged | Unanticipated tool side effects |
| T11 | Telemetry becomes a runtime dependency or denial of service | Non-blocking emission, bounded buffers | Outage test | Bounded data loss |
| T12 | Telemetry endpoints expose data to the network | Authenticated, restricted listeners; reuse only infrastructure that passes the contract | Exposure check in commissioning | Misconfiguration after commissioning |
| T13 | A fault report is mistaken for authority | Schema fixes `RECOMMENDATION_ONLY`; no automated dispatch path | Lifecycle test | Human error |

Critical deterministic alerting depends on no model. Loss of Graphify, the log store, metrics or VIRGIL follows the failure behaviour in the observability standard.
