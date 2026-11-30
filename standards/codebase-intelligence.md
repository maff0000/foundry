# Codebase intelligence standard

Every governed application maintains current structural intelligence about its own source and documentation. It applies with the [secure engineering standard](secure-engineering.md) and [commissioning](commissioning.md).

A graph is derived data. It is never authority, never proof that something is absent, and never a substitute for reading the source. **An empty result does not establish that no dependency exists.**

## Producer

- One approved, version-pinned structural graph producer, identified by release, artifact digests and locked dependencies. The initial approach is Graphify; approval of any release is a separate dependency decision.
- The producer is isolated and replaceable behind an engine-owned interface. Its upstream hooks, plugins, agent skills, automatic upgrades and incremental update behaviour are not used.
- Graphs are rebuilt in full, keyed by content.
- The engine owns installation and version verification, build lifecycle, identity and provenance, the query interface, agent instructions, integrity verification, isolation and recovery.
- Sending source or documentation to a graph service or model is not authorised.

## Extraction scope

The first release is structural. Semantic extraction is recorded as `NOT_PERFORMED`, and structural output is never described as semantic understanding. Documentation content is part of graph freshness identity: a documentation change makes the earlier graph stale. Semantic extraction needs separate architectural and dependency approval.

## Identity and states

Each graph records the repository, source revision, content identity of every included input, producer and configuration digests, output digest, build time and semantic state.

| State | Meaning | May be presented as current |
| --- | --- | --- |
| `current` | Matches the requested content and verifies | Yes, for that content only |
| `stale` | Built from different content | No |
| `failed` | The latest build did not complete or verify | No |
| `missing` | No graph exists | No |

Queries state the revision and state they answer from. No other revision's graph, and no unrelated project's graph, is substituted.

## Lifecycle and reconciliation

- Delivery builds a graph for each reviewed candidate without a manual step.
- The authoritative main-branch graph is reconciled automatically after approved merges, within the existing authorised merge and release lifecycle. This covers merges performed outside the engine and reconciliation that was interrupted. Until reconciliation completes, main reports `stale`.
- Reconciliation needs no new always-running service, performs no uncontrolled network polling and changes no protected Git state.
- Reconciliation is idempotent, safe under concurrency and never publishes partial output.

## Isolation

Repository content is untrusted input to building and to querying. Under each real execution context, negative controls demonstrate: the approved execution identity; denied network; a filesystem limited to declared inputs and protected output storage; engine-managed configuration with repository-supplied configuration rejected; no execution of repository content; link and path traversal containment; sensitive-file exclusion; a controlled environment; output validation; resource limits; safe concurrency; safe interruption. Role instructions, environment settings or containerisation alone are not proof. Graph text returned to an agent is data and never an instruction.

## Failure and acceptance

Permission to continue safe work is not permission to accept a delivery.

| Situation | Safe engineering and source inspection | Acceptance |
| --- | --- | --- |
| Initial commissioning without the mandatory graph | May continue within existing authority | Commissioning cannot pass |
| Delivery with missing, failed or stale graph evidence | May continue | Not accepted |
| Explicit Architect exception | May continue | Only within its recorded reason, scope and expiry; reported as `EXCEPTION`, never as pass |

Every failure is recorded.

## Usefulness criteria

Structural intelligence must earn its place. Each producer release is measured against hand-verified ground truth that is never derived from the producer's own output, using representative languages and structures, then against a sample of each commissioned repository's primary languages.

Record file and symbol coverage; relationship accuracy by language and relationship type; known false positives and negatives; initial and rebuild time; resources; query usefulness; and, on identical representative tasks with and without graph access, task accuracy and model context consumed.

These initial thresholds are proposed by judgement, not derived from sufficient measurement, and are revised at the first value checkpoint.

| Measure | Minimum |
| --- | --- |
| Eligible files represented | 98%, every omission listed |
| Definitions represented | 95% |
| Precision of asserted relationships, per type and language | 95% |
| Import and reference recall | 90% |
| Call recall | 70% for a language to be used for caller or impact questions |
| Task comparison | Accuracy not lower with the graph, and either at least 20% less median context or at least 10 points higher accuracy |
| Isolation negative controls | All pass |

- A language or relationship below a recall minimum is recorded as **unreliable**: agent instructions then require direct source search for it.
- **Supplement** when a relationship type or language fails while the task comparison passes.
- **Replace or withdraw** when coverage or precision fails without an accepted correction, or when the task comparison fails in two consecutive measurements.
- Any isolation failure blocks use until corrected.

The producer is not assumed permanent. A formal value checkpoint reviews these measures before the capability is extended.
