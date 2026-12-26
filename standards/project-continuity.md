# Project continuity — Git and GitHub are the record

**Amendment 009 (FND-068, FND-069); in force from Architect acceptance, Product Owner approval and merge, as recorded in DECISIONS.md.** Direction: the Product Owner, 3 December 2026 — all project memory is in Git and GitHub, the single source of truth and record.

## Rule

Git and GitHub are the **sole durable, authoritative record** of a project's state, approvals, handovers and evidence. A fresh Orchestrator, Project Lead or Architect session must be able to recover the whole active project from them alone.

The following are **not required and not authorised as a dependency** of any FOUNDRY project or of the Orchestrator role: a separate durable project-memory database or agent-memory service, a key-value or messaging service holding project state, a local notes or index file needed to start, or hidden history that exists only in a session. A local Git clone is a cache of GitHub, never an independent authority.

This standard governs project governance state: approvals, decisions, handovers, evidence and counters. It does not restrict a product's own runtime data or an approved communications service, provided neither is the record of project authority. Existing services that other consumers use are outside it; they are neither removed by it nor relied on by a FOUNDRY project.

## Where each kind of fact lives

| Fact | Record |
| --- | --- |
| Approvals, decisions, Work Orders, exact versions, evidence, handovers | The project repository, its Issues and pull requests, immutable commits |
| Restricted evidence, host identity, credentials' labels and scopes, private findings | A restricted GitHub repository named in the project's initiation record. Never secrets, never customer data in a public repository |
| Current state for the next session | The project's **continuity record** (below) |
| Transient execution context; protected temporary logs and ledgers | Allowed during a run. Material state and counters are reconciled into an authorised GitHub record before a handover or the end of a session |

## Continuity record

One per project, written by the Orchestrator. Where its content is safe for the project repository it is a pinned **continuity Issue** there, appended to by comment (the latest comment supersedes earlier ones); where it holds restricted material it is a file in the restricted records repository. The Orchestrator writes it with the existing login (FND-070), only to that Issue or restricted file, never to source code in a product repository (a role rule, ORCHESTRATOR.md A2; publication under FND-072 excepted). **Locating it:** the router names the restricted records repository, its branch and the **project register**, a file listing each project with its public programme record, canonical repositories and continuity record; the project's initiation record links the same record. It is a pointer and summary, never an approval: it cites the exact Issue, pull request or commit that carries each authority. Updated at every material change and before any handover, with the UTC time and the GitHub revisions checked. It states:

1. project identifier, canonical repositories and the default-branch revision last verified;
2. current Orchestrator owner and host, or `UNKNOWN`; any observer;
3. approved Work Orders by exact version, state, and in-flight dispatches or Project Lead runs with their identifiers;
4. cumulative execution counters and limits per Work Order and role, or the exact evidence record that holds them;
5. unresolved decisions and who decides each;
6. blockers, each with affected activity, evidence and required resolution;
7. the next authorised gate;
8. the evidence records, by link.

## Counters and ledgers

A Project Lead's ledger is authoritative **during a run**. The Orchestrator records in the continuity record the counters it can lawfully observe — as the Project Lead's returned result reports them, with the sealed ledger's outcome, candidate and digest confirmed by the engine's read-only verify command (FND-071) — when a Project Lead run returns and before any handover (mid-run counters are not observable and are `UNKNOWN`), after the Project Lead has closed and sealed its record; it reads the Project Lead's private state directory only through the engine's read-only verify command and the publication tool's own read-only check of the sealed record, and does not otherwise read, change or copy it (FND-071). The delivery record stays sealed there and is not published; the Orchestrator records its outcome, candidate SHA and seal digest with the counters and, once published, the published SHAs (FND-071, FND-073). Counters that cannot be observed or reconciled are `UNKNOWN`: recovery reports them as such and the Orchestrator dispatches no further specialist execution until the Project Lead's result or the Product Owner's record settles them. A new Work Order version never resets them.

## Fresh-session recovery test

Required before a host adoption of the Orchestrator role is accepted, and after any change to this standard. A new session with only the approved role file, the router and scoped GitHub access, no connection to any memory service and no imported local project memory, recovers the project, the current main, approvals, exact Work Order, counters, current owner, blockers and next gate, and a reviewer compares the answers with GitHub. Where GitHub is unreachable or an authority is unknown, the session reports `BLOCKED` or `UNKNOWN`; it does not invent state or repeat a dispatch. The test also shows that no memory-service call was made and no local memory file was read.

## Relationship to other records

Local copies of the approved role file and the router are **verified copies** compared with their GitHub blobs, not memory. Superseded by this standard: the local project index and working-notes workflow of earlier versions of the Orchestrator role file and installation procedure, and the local project-memory provisions of the unapproved proposal in Issue #2. Historical text is preserved; it is not an active requirement.
