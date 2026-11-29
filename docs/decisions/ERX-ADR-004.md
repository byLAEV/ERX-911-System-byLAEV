# ERX-ADR-004 — Digital signatures, trust chain and key lifecycle

| Field | Value |
|---|---|
| ADR ID | ERX-ADR-004 |
| Version | 0.1.0 |
| Status | PENDING — NOT APPROVED |
| Work package | WP-0.8 |
| Decision authority | LAEV |
| Date | 2026-11-29 |

## 1. Context
Transitions require authenticated issuers. Operator and 911 receiving endpoint identities must be institutionally verifiable.

## 2. Problem
Select algorithms, signature envelope, trust anchors, credential issuance, key custody, rotation, revocation and historical verification.

## 3. Alternatives to evaluate
1. Ed25519 with institution-managed trust roots and signed credentials.
2. ECDSA P-256 with institution PKI/X.509.
3. Algorithm-agile signed envelope with versioned profiles.

## 4. Evaluation criteria
- Institution interoperability.
- Secure key custody and compromise recovery.
- Historical verification after rotation/revocation.
- Canonical signed bytes.
- OTS alone does not authenticate caller/operator/center.

## 5. Decision
**PENDING.** No alternative is adopted. LAEV remains the accountable decision authority. This draft does not authorize implementation.

## 6. Rationale for pending status
The sources establish the need and constraints but do not provide sufficient detail or authority to select an implementation safely. A proposal must not silently become an approved design.

## 7. Consequences and dependencies
- Compact but requires trust integration.
- May align with PKI but adds profile complexity.
- Migration-friendly but more testing.

## 8. Sources
- ERX-ROADMAP-001 Phase 2.2.
- UTXO-911-001 §§2.5, 3.2, 6.
- ERX-DEC-CAND-004.

## 9. History
- 2026-11-29 — Initial WP-0.8 draft; PENDING.

---
