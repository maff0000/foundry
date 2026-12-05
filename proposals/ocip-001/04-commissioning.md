# Proposed standard — commissioning and evidence

**Status: PROPOSAL.** Checklist: [machine-readable](contracts/commissioning-checklist.json), [readable](contracts/commissioning-checklist.md).

## Evidence contract

One commissioning record per project and environment, append-only. Each item result carries: item ID, state, evidence reference and digest, explanation, verifier and version, input digest, assessment time, and approval reference where required. States and aggregation rules are in the checklist file. A result becomes `STALE` when its input digest changes. Evidence is produced by the verifier that observed the fact; a configuration file is not evidence that a service works.

## New project

1. Architect and Product Owner establish the project records already required by project scaffolding.
2. `discover` runs read-only and records host, repository and shared infrastructure facts.
3. One commissioning plan lists every change, its authority and its reversal.
4. Approved changes are applied and verified.
5. Foundations that need source or a runtime are `AWAITING_SOURCE`; the first candidate that creates them cannot be accepted until they are `VERIFIED`. The first graph is built automatically then.
6. The Architect accepts the exact record digest. Normal implementation starts after acceptance.

## Existing project

1. Assess first, read-only. Nothing is installed, executed from the project, or rewritten to assess it.
2. Graphify onboarding is the first authorised technical integration. It runs on a clean export of an immutable revision in a sandbox with no network, and writes nothing into the project.
3. Observability gaps become prioritised backlog proposals in the product's own repository. No rewrite for uniformity.
4. Where authority is missing (host, live system, protected checkout), prepare one bounded onboarding package that lists every item, risk and reversal, and stop.

## What commissioning never does

It does not approve a Work Order, dispatch delivery, create credentials silently, alter a production system without authority, replace an existing hook, skill or setting it does not own, or deploy a second copy of shared infrastructure.
