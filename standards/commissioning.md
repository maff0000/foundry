# Commissioning and evidence standard

Commissioning establishes the mandatory foundations of a project and of the environment it runs in, and proves them. It is a delivery capability of ForgeV2; the Orchestrator owns the outcome.

Checklist: [machine readable](../contracts/commissioning-checklist.json), [readable](../contracts/commissioning-checklist.md).

## Required properties

Discover, plan, apply, verify and rollback, with idempotency, explicit capability ownership, version pinning, recoverable execution, append-only evidence, safe interruption, non-destructive configuration, discovery and reuse of existing infrastructure, modular installation, clear authority boundaries and verification on the real runtime.

## Evidence contract

One commissioning record per project and environment, append-only. Each item result carries item ID, state, evidence reference and digest, explanation, verifier and version, input digest, assessment time, and approval reference, scope and expiry where required. A result becomes `STALE` when its input changes. Evidence is produced by the verifier that observed the fact; a configuration file is not evidence that a service works.

Every applicable item has an evidence-backed state. Unmet, unassessed, excepted and not-applicable items are never counted as pass. States and aggregation rules are in the checklist file.

## New project

1. Establish the project records required by [project scaffolding](project-scaffolding.md).
2. Apply the [build-host governance standard](build-host-governance.md) (an authorised host record only where it requires one), then discover read-only: host, repository and shared infrastructure.
3. One plan lists every change, its authority and its reversal.
4. Apply approved changes and verify them.
5. Establish mandatory foundations before normal implementation. A foundation that needs source or a runtime that does not exist yet is `AWAITING_SOURCE`; the first candidate that creates it cannot be accepted until it is `VERIFIED`.
6. The Architect accepts the exact record digest.

## Existing project

1. Assess first, read-only. Nothing is installed, executed from the project or rewritten to assess it.
2. Codebase intelligence onboarding is the first authorised technical integration, on a clean export of an immutable revision, under the [isolation requirements](codebase-intelligence.md), writing nothing into the project.
3. Observability gaps become prioritised backlog proposals in the product's repository. No rewrite for uniformity.
4. Where authority is missing, prepare one bounded onboarding package listing every item, risk and reversal.

**No indefinite exemption.** Every existing project receives an explicit onboarding assessment. Until it has one, it carries an Architect-approved assessment due date, set no later than the first delivery after an accepted engine release provides the capability; the Architect may approve a later date with a recorded reason. A project with neither is reported as `NOT_ASSESSED — ONBOARDING REQUIRED` in every delivery record. After the due date, acceptance of work that depends on the capability needs an unexpired Architect exception.

## Shared infrastructure

Per environment, on a host holding the `shared_infrastructure` class, under the [VIRGIL infrastructure standard](virgil-infrastructure.md): discover, propose the minimum installation, obtain a grant, install, verify independently, then reuse. Report a missing capability together with the proposal that closes it.

## Delivery-start readiness

Every delivery start runs a bounded read-only check of codebase intelligence and required infrastructure and records the result. It changes nothing. A failure does not by itself stop safe authorised work; it holds acceptance of whatever depends on the failed capability.

## Exceptions

An exception requires explicit Architect approval (the Product Owner for material risk) with reason, scope and expiry. It is shown as `EXCEPTION` and becomes `FAILED` on expiry.

## Documentation

Documentation is a continuous delivery requirement: installation, configuration, troubleshooting, recovery, security, version management, operational handover and upgrade. An independent fresh agent, using only recorded artifacts, performs the commissioning exercise; what it cannot do from them is a defect.

## Estate integration

Cross-application integration is a separate, later [estate commissioning](estate-commissioning.md) activity. Standalone development carries none of it.

## What commissioning never does

It does not approve a Work Order, dispatch delivery, create credentials silently, change a production system without authority, replace a hook, skill or setting it does not own, or deploy a second copy of shared infrastructure.

## When these obligations apply

Adoption of this standard does not make existing deliveries fail retrospectively. An obligation that depends on an engine capability applies to a project from its commissioning under an accepted ForgeV2 release that provides it. Until then the item is `NOT_ASSESSED`, is never shown as pass, and the previously adopted gates continue to apply. Each project records the date and release from which the obligations bind it.
