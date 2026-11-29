# ERX-WP-0.9-DEPENDENCY-CYCLE-REVIEW-001

| Field | Value |
|---|---|
| Version | 0.1.0 |
| Status | PARTIALLY DISPOSITIONED — 3 CYCLES; REMAINING DEPENDENCY REVIEW OPEN |
| Date | 2026-11-29 |
| Source | `registers/wp-0.9-dependency-map.csv` |

## 1. Graph inspection

A directed graph was constructed using only exact requirement-ID dependency references from the 79-gap population. No edge was inferred from free-text dependency descriptions.

- Source-declared dependency tokens: 152.
- Direct requirement edges: 136.
- Nodes represented: 79.
- Cross-phase edge candidates: 61.
- Directed cycles detected: 3.

## 2. Cycles requiring disposition

| Cycle | Existing phase allocations | Finding |
|---|---|---|
| `ERX-REQ-UTXO-0003 → ERX-REQ-UTXO-0004 → ERX-REQ-UTXO-0003` | PHASE_1 ↔ PHASE_3 | Mutual dependency reference; cannot be treated as a strict one-way execution order without clarifying whether one edge is a conceptual dependency, interface dependency or iterative design relationship. |
| `ERX-REQ-UTXO-0003 → ERX-REQ-UTXO-0010 → ERX-REQ-UTXO-0003` | PHASE_1 ↔ PHASE_1 | Same-phase mutual reference; define a joint specification package or identify the true prerequisite direction. |
| `ERX-REQ-UTXO-0005 → ERX-REQ-UTXO-0009 → ERX-REQ-UTXO-0005` | PHASE_1 ↔ PHASE_1 | Same-phase mutual reference; define the shared idempotency/replay specification boundary or clarify prerequisite direction. |

## 3. Interpretation boundary

A directed cycle in this extracted graph proves that the source register contains mutually referencing dependency tokens under a literal edge interpretation. It does **not** prove the requirements are logically inconsistent or impossible to implement. The dependency field may describe conceptual coupling rather than a strict "must be completed before" relation.

Do not silently delete or reverse any edge. LAEV must decide whether each cycle represents:
- a joint specification/design package;
- an interface dependency that can be satisfied by a versioned contract;
- an iterative dependency with a controlled convergence gate; or
- an incorrect dependency direction requiring a source-register correction.

## 4. Required controls

Until disposition:
- Keep the affected requirements OPEN.
- Do not derive a strict topological implementation order from the raw graph.
- Preserve source dependency text and exact source IDs.
- Record the approved direction/relationship type and evidence in a decision addendum.
- Re-run the graph validator after any approved change.

## 5. Conclusion

The dependency extraction is structurally traceable and reproducible, but its semantic graph is not yet an approved execution plan. Three cycles have been dispositioned as joint specification/contract relationships. Six source tokens belong to those cycle pairs. The remaining 146 dependency tokens (55 cross-phase candidates and 91 same-phase/non-gap references) still require semantic validation before WP-0.9 can claim complete dependency validation.


## 6. LAEV-directed semantic disposition — 2026-11-29

The following three cycles are classified as joint specification/contract relationships, not strict "must be completed before" edges. This disposition preserves every original source token and does not delete or reverse an edge.

| Cycle | Disposition | Phase-order consequence |
|---|---|---|
| UTXO-0003 ↔ UTXO-0004 | JOINT_NORMATIVE_ARCHITECTURAL_CONSTRAINT. Phase 1 defines the invariant and acceptance outcome; Phase 3 defines and proves implementation mechanisms within authorized coordination scope. | Remove this pair from strict topological ordering; retain a Phase 1 normative gate before Phase 3 implementation release. |
| UTXO-0003 ↔ UTXO-0010 | JOINT_CONCURRENCY_SPECIFICATION. Co-specify the no-two-consumers outcome and verifiable storage concurrency constraints as one Phase 1 contract. | No sequential order between the two requirements. |
| UTXO-0005 ↔ UTXO-0009 | JOINT_IDEMPOTENCY_REPLAY_SPECIFICATION. Co-specify no duplicate institutional effect, persistent event identity, atomicity and retry result as one Phase 1 contract. | No sequential order between the two requirements. |

These are documentary semantic dispositions derived from the exact source requirement statements. They do not prove implementation, concurrency safety or recovery behavior; the specified verification tests remain NOT EXECUTED until their receiving work packages.

## 7. Remaining dependency gate

The remaining cross-phase source-declared edges are not all semantically approved. They must be classified as normative prerequisite, implementation realization, interface contract, verification dependency or documentary traceability, with receiving-phase gate and owner. Until then, do not infer a complete topological execution plan from the raw map.
