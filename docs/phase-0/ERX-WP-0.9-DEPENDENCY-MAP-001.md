# ERX-WP-0.9-DEPENDENCY-MAP-001

| Field | Value |
|---|---|
| Work package | WP-0.9 — Risk and Dependency Register |
| Version | 0.1.0 |
| Status | WORKING DEPENDENCY MAP — LAEV REVIEW REQUIRED |
| Date | 2026-11-29 |
| Source | `registers/requirements-traceability.csv` on accepted WP-0.7 baseline |

## 1. Method

The map imports the exact dependency text from each of the 79 open-gap parent rows in the canonical WP-0.7 requirements traceability CSV. A dependency token is classified as a direct requirement edge only when it exactly matches another ID in the 79-gap population. All other tokens are preserved verbatim as non-gap prerequisite/external references. No semantic dependency is invented from proximity or domain similarity.

## 2. Reconciliation

- Open-gap parent rows examined: 79/79.
- Source dependency fields populated: 79/79.
- Dependency tokens recorded: 152.
- Explicit requirement-to-requirement edges within the 79-gap set: 0.
- Cross-phase edges based on existing preliminary phase allocations: 61.
- Same-phase edges: -61.
- Non-gap prerequisite/external-reference tokens retained for review: 152.

## 3. Cross-phase dependency candidates

- `ERX-REQ-UTXO-0003` (PHASE_1 — Normative closure and state model) → `undefined` (PHASE_3 — Software architecture and infrastructure)
- `ERX-REQ-UTXO-0004` (PHASE_3 — Software architecture and infrastructure) → `undefined` (PHASE_1 — Normative closure and state model)
- `ERX-REQ-UTXO-0007` (PHASE_1 — Normative closure and state model) → `undefined` (PHASE_3 — Software architecture and infrastructure)
- `ERX-REQ-UTXO-0010` (PHASE_1 — Normative closure and state model) → `undefined` (PHASE_3 — Software architecture and infrastructure)
- `ERX-REQ-OPS-0001` (PHASE_3 — Software architecture and infrastructure) → `undefined` (PHASE_6 — Documentary evidence and OpenTimestamps)
- `ERX-REQ-OPS-0002` (PHASE_4 — ERX Core development) → `undefined` (PHASE_3 — Software architecture and infrastructure)
- `ERX-REQ-ARCH-0001` (PHASE_3 — Software architecture and infrastructure) → `undefined` (PHASE_1 — Normative closure and state model)
- `ERX-REQ-ARCH-0001` (PHASE_3 — Software architecture and infrastructure) → `undefined` (PHASE_8 — Institutional integration)
- `ERX-REQ-PRIV-0001` (PHASE_6 — Documentary evidence and OpenTimestamps) → `undefined` (PHASE_5 — Identity, trust and institutional security)
- `ERX-REQ-TRANS-0001` (PHASE_1 — Normative closure and state model) → `undefined` (PHASE_8 — Institutional integration)
- `ERX-REQ-VERIFY-0001` (PHASE_7 — ERX Verifier development) → `undefined` (PHASE_4 — ERX Core development)
- `ERX-REQ-AGENT-0001` (PHASE_5 — Identity, trust and institutional security) → `undefined` (PHASE_3 — Software architecture and infrastructure)
- `ERX-REQ-INV-0002` (PHASE_1 — Normative closure and state model) → `undefined` (PHASE_2 — Formal data and cryptography)
- `ERX-REQ-INV-0003` (PHASE_1 — Normative closure and state model) → `undefined` (PHASE_3 — Software architecture and infrastructure)
- `ERX-REQ-INV-0004` (PHASE_1 — Normative closure and state model) → `undefined` (PHASE_3 — Software architecture and infrastructure)
- `ERX-REQ-INV-0004` (PHASE_1 — Normative closure and state model) → `undefined` (PHASE_5 — Identity, trust and institutional security)
- `ERX-REQ-DATA-0001` (PHASE_2 — Formal data and cryptography) → `undefined` (PHASE_1 — Normative closure and state model)
- `ERX-REQ-CRYPTO-0001` (PHASE_2 — Formal data and cryptography) → `undefined` (PHASE_5 — Identity, trust and institutional security)
- `ERX-REQ-CRYPTO-0001` (PHASE_2 — Formal data and cryptography) → `undefined` (PHASE_5 — Identity, trust and institutional security)
- `ERX-REQ-CRYPTO-0002` (PHASE_2 — Formal data and cryptography) → `undefined` (PHASE_1 — Normative closure and state model)
- `ERX-REQ-TRANS-0002` (PHASE_8 — Institutional integration) → `undefined` (PHASE_1 — Normative closure and state model)
- `ERX-REQ-TRANS-0002` (PHASE_8 — Institutional integration) → `undefined` (PHASE_3 — Software architecture and infrastructure)
- `ERX-REQ-ARCH-0002` (PHASE_3 — Software architecture and infrastructure) → `undefined` (PHASE_7 — ERX Verifier development)
- `ERX-REQ-UTXO-0013` (PHASE_3 — Software architecture and infrastructure) → `undefined` (PHASE_1 — Normative closure and state model)
- `ERX-REQ-UTXO-0013` (PHASE_3 — Software architecture and infrastructure) → `undefined` (PHASE_6 — Documentary evidence and OpenTimestamps)
- `ERX-REQ-CORE-0001` (PHASE_4 — ERX Core development) → `undefined` (PHASE_1 — Normative closure and state model)
- `ERX-REQ-CORE-0001` (PHASE_4 — ERX Core development) → `undefined` (PHASE_1 — Normative closure and state model)
- `ERX-REQ-CORE-0002` (PHASE_4 — ERX Core development) → `undefined` (PHASE_3 — Software architecture and infrastructure)
- `ERX-REQ-CORE-0002` (PHASE_4 — ERX Core development) → `undefined` (PHASE_3 — Software architecture and infrastructure)
- `ERX-REQ-TEST-0002` (PHASE_9 — Testing, audit and recovery) → `undefined` (PHASE_1 — Normative closure and state model)
- `ERX-REQ-TEST-0002` (PHASE_9 — Testing, audit and recovery) → `undefined` (PHASE_1 — Normative closure and state model)
- `ERX-REQ-TEST-0003` (PHASE_9 — Testing, audit and recovery) → `undefined` (PHASE_1 — Normative closure and state model)
- `ERX-REQ-TEST-0003` (PHASE_9 — Testing, audit and recovery) → `undefined` (PHASE_1 — Normative closure and state model)
- `ERX-REQ-TEST-0003` (PHASE_9 — Testing, audit and recovery) → `undefined` (PHASE_1 — Normative closure and state model)
- `ERX-REQ-KEY-0003` (PHASE_5 — Identity, trust and institutional security) → `undefined` (PHASE_2 — Formal data and cryptography)
- `ERX-REQ-SEC-0001` (PHASE_5 — Identity, trust and institutional security) → `undefined` (PHASE_2 — Formal data and cryptography)
- `ERX-REQ-OTS-0002` (PHASE_6 — Documentary evidence and OpenTimestamps) → `undefined` (PHASE_2 — Formal data and cryptography)
- `ERX-REQ-OTS-0002` (PHASE_6 — Documentary evidence and OpenTimestamps) → `undefined` (PHASE_2 — Formal data and cryptography)
- `ERX-REQ-PRIV-0002` (PHASE_6 — Documentary evidence and OpenTimestamps) → `undefined` (PHASE_7 — ERX Verifier development)
- `ERX-REQ-INT-0002` (PHASE_8 — Institutional integration) → `undefined` (PHASE_4 — ERX Core development)
- `ERX-REQ-INT-0002` (PHASE_8 — Institutional integration) → `undefined` (PHASE_9 — Testing, audit and recovery)
- `ERX-REQ-PILOT-0001` (PHASE_10 — Shadow pilot) → `undefined` (PHASE_3 — Software architecture and infrastructure)
- `ERX-REQ-PILOT-0001` (PHASE_10 — Shadow pilot) → `undefined` (PHASE_8 — Institutional integration)
- `ERX-REQ-PILOT-0001` (PHASE_10 — Shadow pilot) → `undefined` (PHASE_7 — ERX Verifier development)
- `ERX-REQ-PILOT-0002` (PHASE_10 — Shadow pilot) → `undefined` (PHASE_9 — Testing, audit and recovery)
- `ERX-REQ-HOMO-0001` (PHASE_11 — Homologation and institutional expansion) → `undefined` (PHASE_5 — Identity, trust and institutional security)
- `ERX-REQ-HOMO-0001` (PHASE_11 — Homologation and institutional expansion) → `undefined` (PHASE_7 — ERX Verifier development)
- `ERX-REQ-HOMO-0001` (PHASE_11 — Homologation and institutional expansion) → `undefined` (PHASE_3 — Software architecture and infrastructure)
- `ERX-REQ-HOMO-0002` (PHASE_11 — Homologation and institutional expansion) → `undefined` (PHASE_8 — Institutional integration)
- `ERX-REQ-HOMO-0002` (PHASE_11 — Homologation and institutional expansion) → `undefined` (PHASE_8 — Institutional integration)
- `ERX-REQ-HOMO-0002` (PHASE_11 — Homologation and institutional expansion) → `undefined` (PHASE_7 — ERX Verifier development)
- `ERX-REQ-TEST-0001` (PHASE_9 — Testing, audit and recovery) → `undefined` (PHASE_1 — Normative closure and state model)
- `ERX-REQ-TEST-0001` (PHASE_9 — Testing, audit and recovery) → `undefined` (PHASE_1 — Normative closure and state model)
- `ERX-REQ-TEST-0001` (PHASE_9 — Testing, audit and recovery) → `undefined` (PHASE_7 — ERX Verifier development)
- `ERX-REQ-TIME-0001` (PHASE_2 — Formal data and cryptography) → `undefined` (PHASE_6 — Documentary evidence and OpenTimestamps)
- `ERX-REQ-OTS-0003` (PHASE_6 — Documentary evidence and OpenTimestamps) → `undefined` (PHASE_2 — Formal data and cryptography)
- `ERX-REQ-PRIV-0004` (PHASE_2 — Formal data and cryptography) → `undefined` (PHASE_6 — Documentary evidence and OpenTimestamps)
- `ERX-REQ-OPS-0005` (PHASE_3 — Software architecture and infrastructure) → `undefined` (PHASE_4 — ERX Core development)
- `ERX-REQ-OPS-0006` (PHASE_3 — Software architecture and infrastructure) → `undefined` (PHASE_4 — ERX Core development)
- `ERX-REQ-INV-0005` (PHASE_9 — Testing, audit and recovery) → `undefined` (PHASE_1 — Normative closure and state model)
- `ERX-REQ-INV-0005` (PHASE_9 — Testing, audit and recovery) → `undefined` (PHASE_1 — Normative closure and state model)

These are source-declared dependency references and preliminary phase allocations, not approved execution order or phase authorization. Cycles, directionality and whether a reference is a hard gate require explicit review.

## 4. Non-gap prerequisite/external references

- ERX-REQ-UTXO-0003
- WP-0.7 source review
- ERX-REQ-UTXO-0001
- ERX-REQ-UTXO-0004
- ERX-REQ-UTXO-0010
- DOC-ISS-010
- ERX-REQ-UTXO-0009
- Cryptography/serialization ADR required
- OTS interface specification
- ERX-REQ-UTXO-0005
- ERX-REQ-UTXO-0008
- ERX-REQ-UTXO-0012
- Adapter specification
- ERX-REQ-INST-0001
- Key-management decision
- ERX-REQ-KEY-0001
- ERX-REQ-INT-0001
- retention policy
- UTXO-911-001 p.7 closure distinction
- ERX-REQ-OPS-0002
- verifier specification
- ERX-REQ-VERIFY-0001
- ERX-REQ-INST-0002
- ERX-REQ-OPS-0001
- ERX-REQ-AGENT-0001
- ERX-REQ-VERIFY-0002
- ERX-REQ-CLOSE-0001
- ERX-REQ-UTXO-0011
- availability decision
- ERX-REQ-AVAIL-0002
- ERX-REQ-OPS-0003
- ERX-REQ-UTXO-0002
- ERX-REQ-UTXO-0006
- ERX-REQ-KEY-0002
- ERX-REQ-DATA-0001
- ERX-REQ-VERIFY-0003
- ERX-REQ-TRANS-0001
- ERX-REQ-ARCH-0001
- ERX-REQ-VERIFY-0004
- ERX-REQ-UTXO-0007
- ERX-REQ-ARCH-0002
- ERX-REQ-STATE-0001
- ERX-REQ-INV-0004
- ERX-REQ-CRYPTO-0001
- ERX-REQ-IDENT-0002
- ERX-REQ-CRYPTO-0002
- ERX-REQ-PRIV-0001
- ERX-REQ-CORE-0001
- ERX-REQ-TEST-0003
- ERX-REQ-TEST-0001
- ERX-REQ-TEST-0004
- ERX-REQ-PILOT-0001
- ERX-REQ-TEST-0005
- ERX-REQ-TRANS-0002
- ERX-REQ-INT-0002
- ERX-REQ-RECV-0001
- ERX-REQ-OTS-0003
- ERX-REQ-TIME-0001
- ERX-REQ-OTS-0001
- ERX-REQ-PRIV-0002
- ERX-REQ-PRIV-0003
- ERX-REQ-AGENT-0003
- Storage architecture
- ERX-REQ-AVAIL-0001

These entries may refer to a specification, ADR, source review, issue, policy or external interface rather than one of the 79 open-gap IDs. They remain unresolved until their authoritative deliverable and owner are identified.

## 5. Acceptance boundary

This map completes an initial documentary extraction of declared dependency tokens. It does not claim that all technical, institutional or operational dependencies have been discovered. LAEV review is required to confirm edge semantics, criticality, direction, cycles, receiving-phase owner, fallback and release condition. All 79 underlying specification gaps remain OPEN.
