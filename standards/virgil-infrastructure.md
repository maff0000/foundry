# VIRGIL infrastructure standard

Applies to the shared operations infrastructure that FOUNDRY projects use: log storage, metrics, deterministic alerting, telemetry collection and the operations agent. It applies with the [secure engineering standard](secure-engineering.md), [Observability by Design](observability-by-design.md) and [commissioning](commissioning.md).

**Define once. Build consistently. Verify every time. Reuse wherever possible.**

## Scope and ownership

- One shared stack per authorised environment, never one stack per application.
- An environment belongs to one customer scope. Stacks, credentials, storage and backups are not shared between customers.
- ForgeV2 owns the deployment definitions and the commissioning capability. The Orchestrator owns the commissioning outcome: discover the gap, propose the minimum installation, obtain authority, coordinate installation and independent verification, then reuse.
- VIRGIL reads this infrastructure. It does not install, change or restart it.

## Canonical deployment definitions

- Approved Compose definitions and configuration are version controlled in the ForgeV2 repository. A project or an Orchestrator instance reuses them and never generates its own variant.
- They are self-contained files that can be deployed and verified without the ForgeV2 engine, so a customer who does not use ForgeV2 can receive the same bundle.
- A release of the bundle is identified by an immutable digest covering definitions, configuration templates and the version lock. Images are pinned by digest.
- A change updates definitions, dependency register, documentation and assurance tests together.

## Naming

All VIRGIL-managed containers, networks, volumes, configuration directories, manifests, backups and evidence use the `virgil-` prefix.

| Container | Purpose | Requirement |
| --- | --- | --- |
| `virgil-graylog-server` | Central logging | Core |
| `virgil-graylog-mongodb` | Log platform metadata | Core |
| `virgil-graylog-datanode` | Search and indexing | Core, subject to the supported architecture |
| `virgil-prometheus` | Metrics | Core |
| `virgil-alertmanager` | Deterministic alerting | Core |
| `virgil-otel-collector` | Telemetry collection | Where required |
| `virgil-grafana` | Dashboards | Optional |
| `virgil-tempo` | Tracing | Optional |
| `virgil-agent` | Operations agent | At operational commissioning |
| `virgil-monitor` | Future intelligent alerting | Deferred; not to be installed |

Compatible customer-owned infrastructure keeps its own names.

## Ownership and identification

A matching name proves nothing. A managed resource is accepted only when all of these agree:

1. Its labels: `io.virgil.owner`, `io.virgil.environment`, `io.virgil.bundle-digest`, `io.virgil.component`.
2. The environment's [infrastructure record](../contracts/infrastructure-record.schema.json), which is the authority for what was installed and under which grant.
3. The running image digest and configuration digest against the approved bundle.
4. A functional check of the capability.

A resource with a `virgil-` name that is not in the record is a conflict: report it and do not modify, stop, adopt or remove it.

## Directories

Each environment has one dedicated, verified infrastructure root, recorded in its infrastructure record. The recommended Linux default is `/srv/virgil/`, used only after filesystem, capacity and permission boundaries are verified.

```text
<infrastructure-root>/
  infrastructure/{graylog,prometheus,alertmanager,opentelemetry}/
  configuration/
  secrets/          restricted to the operating identity; never in Git or evidence
  backups/
  documentation/
  evidence/
```

## Versions and dependencies

- Every component and image has an entry in the approved dependency register: version, digest, source, licence, support status, compatibility constraints, advisory source and review date.
- Only supported releases are approved. A release leaving support, or an applicable advisory, produces an upgrade proposal.
- Licence clearance for the intended use (own operation, customer deployment, redistribution or hosted service) is recorded before relevant commercial deployment.
- Host prerequisites (kernel settings, CPU features, storage driver, memory, disk) are checked before installation, and any host change is listed in the installation package.

## Network security and authentication

- Publish only the ports a verified consumer needs, bound to an explicit approved address. Datastores and internal interfaces are not published.
- Verify exposure from outside the host. Host firewall tooling may not govern container-published ports, so configuration alone is not evidence.
- Default and shared credentials are prohibited. Secrets are generated at installation, held under `secrets/` or the environment's secret store, and rotated by documented procedure.
- Authentication on every interface that returns data or accepts configuration; transport encryption where traffic leaves the host. Components without adequate native authentication sit behind an authenticating proxy.
- Distinct credentials for ingestion, reading (VIRGIL) and administration. Reading credentials cannot mutate.

## Storage, resources, backup and recovery

- Named persistent storage per component, with declared retention and a disk ceiling. Reaching a ceiling is alerted before data loss.
- The bundle states measured minimum processor, memory and disk, and sets container limits. Commissioning refuses an environment without that headroom; it does not reclaim resources from unrelated workloads.
- Backups cover metadata, configuration and, where declared, indexed data. A backup counts only after a restore into a disposable instance has been verified.

## Startup behaviour

| Observed state | Required behaviour |
| --- | --- |
| Not installed | Provision through authorised commissioning |
| Installed and healthy | Reuse |
| Installed but unhealthy | Diagnose and report |
| Unsupported version | Flag and prepare an upgrade proposal |
| Incorrect configuration | Report configuration drift |
| Conflicting names or ports | Verify ownership; never overwrite blindly |
| Existing customer infrastructure | Validate compatibility; reuse where approved |
| Missing mandatory capability | Hold the applicable commissioning gate |

## Full commissioning and delivery-start readiness

**Commissioning** runs discover, plan, install, configure, verify, reuse, recover and rollback as reusable modules. Verification includes real ingestion and retrieval of a marked log event, real metric collection, delivery of a test alert, rejected unauthenticated access, persistence across restart and a restore.

**Delivery start** runs a bounded, read-only readiness check against a current infrastructure record. It never installs, upgrades, reconfigures or restarts. A failed check is recorded; its effect on acceptance follows the [commissioning standard](commissioning.md).

## Installation authority

Installation needs a recorded grant naming the environment, bundle digest, permitted operations (install, configure, start; upgrades, restarts of existing services and removal only if listed), any host changes, rollback boundary, expiry and approver. Within a current grant, routine approved setup needs no further request. Anything outside it returns to the approver. Discovery, a proposal or this standard is not a grant.

Existing log or metrics platforms and unrelated services are preserved. Migration, decommissioning or modification of them is separate, separately authorised work.

## Upgrade, rollback and drift

- Upgrades are proposals naming source and target digests, data migrations, irreversible steps, backup and restore proof, and rollback.
- Rollback restores the previous bundle and, where the data format changed, the matching backup. State plainly where rollback is not possible.
- Drift between record, definitions and running state is reported, not silently corrected.
- Interrupted installation resumes or rolls back from an append-only journal; a partial stack is never reported as ready.

## Documentation and assurance

Installation, configuration, troubleshooting, recovery, security, version management, upgrade and handover procedures are written from verified deployment evidence and kept with the bundle.

Independent assurance covers: clean installation, existing installation, duplicate prevention, incompatible versions, failed services, port and name conflicts, configuration drift, interrupted installation and recovery. A fresh Orchestrator instance, given only canonical FOUNDRY and ForgeV2 records and approved artifacts, must commission the infrastructure correctly; questions it cannot answer from them are defects.

## Boundary with future intelligent monitoring

`virgil-monitor` is a future, separately deployable add-on. It would consume the same read-only interfaces and operations contract. Nothing here designs, installs or authorises it. Deterministic alerting never depends on it or on a language model.
