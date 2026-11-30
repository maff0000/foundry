# Verified baseline, authority, blockers and conflicts (2026-11-30)

## Repository state

| Item | Verified |
| --- | --- |
| FOUNDRY `main` | `39cc45c25aa5305b60f4c4af1557bee8cec0bf20`, matches the mission's reference |
| ForgeV2 `main` | `adb89037ea1f166720659e188cf4e0d5e9f4482a`, matches the mission's reference |
| ForgeV2 self-tests on that commit | 90 of 90 passed on a disposable copy (self-tests only; not a sandbox or delivery proof) |
| FOUNDRY open | Issues #2, #3, #4; draft PR #6 |
| ForgeV2 open | Issues #2, #5, #6, #7, #9, #11; draft PR #8 |
| Programme records before today | No programme Issue, VIRGIL role or VIRGIL repository found |
| Graphify | Not found installed on the development hosts probed |
| Installed engines | Checked read-only; no probed host is recorded as ready for this programme's engine development. Host detail is held privately |

## Engine behaviour that constrains the design

Read from `plugin/` at the baseline: specialists run without skills, hooks or tool servers, with a fixed `PATH`, no network, and writes limited to the worktree (Engineer) and scratch; `forge-commit` stages everything in the worktree outside `.forge`, so generated graphs must live outside it; the Project Lead guard refuses shell commands that contain `claude`, so an upstream installer cannot run from a Lead session; four executions per specialist and a 30-minute specialist time limit; local filesystem only.

## Documentation that lags actual state

ForgeV2's product vision file still describes itself as unapproved although its decision register records approval. FOUNDRY describes installed engine and framework paths as planned and the ForgeV2 intake as undecided, while an engine exists. These are documentation defects to correct in the adopting change; they do not reopen recorded approvals.

## Authority

| Held | Not held |
| --- | --- |
| Discovery and preparation (this mission) | Implementation, installation on any host, live change |
| Existing delivery protections, unchanged | A GitHub record of the Product Owner's approval of this direction: the mission states it; please record it |
| | A designated engine-development host, root and worktrees |
| | Approval of any new dependency |
| | Creation of a VIRGIL repository |
| | Any transfer of operational data to a model provider |

## Conflicts between the mission and evidence

| # | Mission text | Evidence | Proposed resolution |
| --- | --- | --- | --- |
| C1 | §6 Graphify skills installed; §8 use upstream hooks and skills first | Investigated: hooks skip linked worktrees, which delivery uses; upstream skill instructs unpinned self-upgrade; specialists load no skills | Engine-owned instructions, skill and `forge-graph` command |
| C2 | §8 refresh on each change, incrementally where suitable | Incremental graphs differ from clean builds | Content-keyed full builds on demand |
| C3 | §8 keep semantic documentation current; §4 no paid API or external transfer | Meaning-level extraction needs a model backend | Structural extraction only; semantic status shown as not performed; decision D4 |
| C4 | §10 manifest includes build and deployed revision | A source file cannot name its own commit | Manifest plus deployment record |
| C5 | §11 VIRGIL under Claude Code or Codex; §4 and §16 no unauthorised transfer or paid API | Hosted agents send what they read to their provider | Default prohibited; per-customer authorisation; decision D5 |
| C6 | §4 Graylog preferred | Supported release lines are narrow; the server and its database are SSPL | Contract check on reuse; licence clearance; decision D6 |
| C7 | §6 Graphify mandatory; §16 safe behaviour when it is unavailable | Blocking delivery on a graph build would make an advisory third-party tool a hard dependency | Continue labelled `GRAPH_UNAVAILABLE`, shown as not passed; commissioning still requires it; decision D11 |
| C8 | §10 manifest maintained automatically by ForgeV2 | Owner, criticality, health expectations and failure behaviour cannot be derived truthfully by tooling | ForgeV2 requires and checks the update in each Work Order; the Engineer writes it; derivable fields may be generated later; decision D12 |

## Blockers to implementation

1. No decisions on this package.
2. No engine-development host and Lead route; ForgeV2 #7 is already blocked for lack of one.
3. Sandbox boundary proof on a development host not established (ForgeV2 #5).
4. Graphify dependency not approved.

## Unresolved risks

Graph call accuracy was zero for calls from ForgeV2's own scripts (cause not isolated). Upstream releases very often. Operations-agent enforcement is designed, not proven. On a shared root development host (FND-047) the specialist sandbox is the only boundary. Observability and diagnostic components were assessed from documentation only. Token or time savings from graphs are unmeasured. Delivery budgets for this novel work are estimates.

## Exclusions

VIRGIL Monitor and any automated AI alerting (its future boundary: it would consume the operations contract and read-only adapters, and nothing else depends on it); autonomous remediation or Work Order approval; predictive detection; a new observability platform; customer portal; cross-customer intelligence; central graph databases; Graphify hosted services; unapproved host upgrades; changes to unrelated projects; any change to a pilot application during framework work.
