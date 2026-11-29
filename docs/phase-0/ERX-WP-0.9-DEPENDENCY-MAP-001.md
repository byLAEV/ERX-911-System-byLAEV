# ERX-WP-0.9-DEPENDENCY-MAP-001

| Field | Value |
|---|---|
| Work package | WP-0.9 — Risk and Dependency Register |
| Version | 0.2.0 |
| Status | SEMANTIC DISPOSITION DRAFT — LAEV REVIEW REQUIRED |
| Date | 2026-11-29 |
| Source | `registers/requirements-traceability.csv` on accepted WP-0.7 baseline |
| Canonical map | `registers/wp-0.9-dependency-map.csv` |

## 1. Method and source fidelity

The map preserves the exact dependency token text and source/target requirement IDs extracted from the 79 accepted WP-0.7 gap-parent rows. A direct edge exists only where the token exactly matches another requirement ID in that 79-gap population. All other tokens remain explicit external/non-gap references. No source edge is silently deleted or reversed.

## 2. Reconciliation

- Open-gap parent rows examined: 79/79.
- Source dependency fields populated: 79/79.
- Source-declared tokens: 152.
- Direct requirement references: 136.
- External/non-gap references: 16.
- Cross-phase direct references: 61.
- Same-phase direct references: 75.
- Cycle tokens previously dispositioned by LAEV: 6 across three pairs.
- Remaining tokens proposed for semantic disposition: 146.

The 146 remaining tokens comprise 57 cross-phase candidates, 67 same-phase relationships and 16 external/non-gap references. The 61 cross-phase and 75 same-phase totals include the six tokens already covered by the three cycle dispositions.

## 3. Semantic disposition

Every one of the 146 remaining tokens now has a proposed semantic class, rationale and receiving-gate note in the canonical CSV. The classes distinguish:
- co-specification/traceability within a phase;
- implementation realization and prerequisites;
- normative, architectural, security and privacy constraints;
- interface, cryptographic, key-management and transfer contracts;
- verification and recovery-verification dependencies;
- non-blocking emergency-path constraints;
- institutional release and homologation gates;
- documentary references, bounded deferrals and external prerequisites.

The complete rationale and exact external-reference mapping are recorded in `ERX-WP-0.9-SEMANTIC-DEPENDENCY-DISPOSITION-001.md`.

## 4. Cycle disposition

The following previously approved joint specification/contract dispositions remain unchanged:
- UTXO-0003 ↔ UTXO-0004: joint normative/architectural constraint.
- UTXO-0003 ↔ UTXO-0010: joint concurrency specification.
- UTXO-0005 ↔ UTXO-0009: joint idempotency/replay specification.

These six source tokens remain in the map. They are not strict precedence edges and do not imply sequential implementation order.

## 5. Approval and execution boundary

The new semantic classifications are **PROPOSED — NOT APPROVED** pending LAEV review and confirmation by the receiving-phase authority. They do not establish a complete topological order, prove implementation, close the 79 underlying requirements, appoint institutional owners or authorize later phases.

A dependency becomes an approved release gate only after its exact meaning, direction, interface/contract, receiving authority, evidence, fallback and release condition are approved. The map is a traceability and planning artifact, not proof that every possible dependency has been discovered.
