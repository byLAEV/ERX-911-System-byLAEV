# ERX-ADR-007 — Independent verifier trust boundary and evidence report

| Field | Value |
|---|---|
| Version | 0.2.0 |
| Status | PENDING — VERIFICATION CONTRACT CLARIFIED; IMPLEMENTATION NOT APPROVED |
| Authority | LAEV |
| Date | 2026-11-29 |

## 1. Context
The verifier must independently assess whether a 911 call's three UTXO stages occurred in the required order and whether the corresponding OTS commitments can be verified. It must not treat an OTS proof as evidence that the 911 endpoint, operator or factual content is authentic. Those claims depend on institutional trust anchors, credentials, signatures and source records.

## 2. Decision problem
Define verifier inputs, independent trust configuration, validation sequence, offline behavior, report semantics and privacy-preserving export.

## 3. Verification dimensions
The verifier must report these checks separately rather than collapse them into one boolean:
1. **Manifest/schema:** supported schema version, required fields, canonical serialization and manifest integrity.
2. **UTXO transition chain:** exactly the three call-stage purposes, correct predecessor/successor linkage, authorized transition, single consumption, no replay or duplicate spend, and terminal closure.
3. **Institution/endpoint authenticity:** trust anchor and endpoint credential valid for the claimed institution and event time; routing/receipt evidence bound to the call/session.
4. **Operator authenticity/authorization:** operator and workstation identities authenticated; institutional role/qualification authorization valid at event time; required initial protocol events present and correctly ordered.
5. **Closure:** authorized terminal event for the same call/session and no later valid call-stage spend.
6. **OTS-01/02/03:** each proof independently verifies against the exact corresponding manifest commitment; missing/pending proof is distinguished from invalid proof.
7. **Availability lifecycle (if included in bundle):** separate from call UTXOs; no AVAILABLE authorization is reused or resurrected.

## 4. Alternatives
1. Standalone verifier consuming a signed evidence bundle and locally configured institutional trust roots.
2. Independent verifier service operated outside the call-center runtime.
3. Reference standalone verifier plus optional service API sharing one verification specification and conformance suite.

## 5. Result semantics
- **VALID:** all required checks for the requested verification scope pass.
- **INVALID:** cryptographic, state-transition, authorization or integrity evidence contradicts a required invariant.
- **INCOMPLETE:** required evidence is missing or a proof is pending; this is not equivalent to INVALID.
- **UNVERIFIABLE:** required trust material, schema support or external verification capability is unavailable.
- **NOT_APPLICABLE:** a check is outside the declared verification scope.

The report must list each dimension and its status, source references, verifier version and verification time. It must not label an entire call invalid solely because OTS anchoring is pending, especially while emergency handling is ongoing.

## 6. Evaluation criteria
- Verifier does not trust assertions solely from the component under review.
- UTXO validity, signature/credential validity, manifest integrity and OTS proof validity are separate checks.
- Offline verification is possible when required trust material and OTS proof data are already available.
- Sensitive call content is not required in a public report when commitments and protected references suffice.
- Versioned schemas and conformance test vectors are supported.

## 7. Decision
**PENDING — verifier architecture and contract not approved.** The validation dimensions and result vocabulary above are proposed requirements for LAEV review. Deployment model, trust-root distribution, supported profiles and export format remain undecided.

## 8. Rationale
Independent verification must be able to identify precisely what failed. A valid OTS proof does not make an unauthorized endpoint valid; a valid signature does not prove that all three UTXO transitions occurred; a pending OTS proof does not mean the emergency call was invalid. Separate results preserve evidentiary accuracy.

## 9. Consequences and dependencies
- ADR-001 supplies the call transition rules.
- ADR-003 supplies manifest and commitment formats.
- ADR-004 supplies trust anchors, credential profiles and signature validation.
- ADR-006 supplies monotonicity and recovery checks.
- The verifier needs positive, negative, incomplete and unavailable test vectors for every dimension.

## 10. Sources
- ERX-ROADMAP-001, ERX Verifier component and Phase 7.
- ERX-WP-0.8-CLARIFICATION-001.
- ERX-DEC-CAND-007.

## 11. History
- 2026-11-29 — v0.1.0 initial draft.
- 2026-11-29 — v0.2.0 separated verification dimensions and defined result vocabulary; implementation remains pending.

---
