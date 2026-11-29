# ERX-TRANSITIONS-001 — Valid Transition Catalogue

| Field | Value |
|---|---|
| Version | 0.1.0 |
| Status | FOUNDATION SPECIFICATION — DRAFT / LAEV APPROVAL PENDING |
| Phase | 1 |
| Authority | LAEV / byLAEV |
| Date | 2026-11-29 |

## 1. Transition contract

Every transition specifies input state, authority, preconditions, event, output, evidence and failure behavior. No transition may be inferred from an OTS receipt alone.

## 2. Call transitions

| ID | Input | Authority | Preconditions and action | Output | Evidence | Failure |
|---|---|---|---|---|---|---|
| CALL-T01 Receive | none | authenticated institutional ingress | unique call request; allocate CALL_ID/SESSION_ID; record known/unknown origin and location | create UTXO-01 | JSON-01 reception manifest; OTS-01 only after phase-01 transfer result is finalized | duplicate identical event returns same result; collision rejected; emergency native path continues |
| CALL-T02 Resolve route | UTXO-01 unspent | authorized routing/location service | resolve best available location, provenance/confidence and authorized regional destination | no new call UTXO | append routing/location events | uncertainty recorded; do not invent exact location |
| CALL-T03 Initiate transfer | UTXO-01 unspent | institutional telephony adapter | invoke existing telephone/network transfer to authorized destination | no new call UTXO | append attempt event | timeout/failure recorded; fallback, retry idempotently |
| CALL-T04 Accept transfer | UTXO-01 unspent | authenticated authorized destination | signed/authorized acceptance bound to CALL_ID, destination, nonce and attempt; atomically consume UTXO-01 | no extra acceptance UTXO; protocol pending state only | finalize JSON-01; queue OTS-01 | duplicate callback returns same result; conflicting acceptance rejected; ambiguous result reconciled before retry |
| CALL-T05 Operator protocol | transfer accepted | authenticated operator + workstation/session | operator answers, states name, performs approved introduction and initial protocol, begins declaration intake | create UTXO-02 once | JSON-02; queue OTS-02 | wrong operator/protocol or incomplete milestones rejected; caller remains on institution-native service |
| CALL-T06 Append dialogue event | active call session | authenticated operator/system source | unique ordered declaration, response, location, input, dispatch or technical event; append only | no new call UTXO | append to call log; included in JSON-03 closure commitment | duplicate exact event idempotent; same ID/different bytes rejected |
| CALL-T07 Close communication | UTXO-02 active/unspent | authorized operator or authorized system closure actor | terminal end event; freeze ordered log snapshot; atomically consume UTXO-02 and create UTXO-03 | terminal UTXO-03 | JSON-03; queue OTS-03 | race/duplicate closure has one winner; later corrections append separate records |
| CALL-T08 Correction | closed call record | authorized correction authority | identify prior event/manifest and reason; never overwrite | no new call-stage UTXO | linked correction/supplemental record; separately governed timestamping policy | invalid authority or missing target rejected |

## 3. Agent transitions

| ID | Input | Authority | Preconditions and action | Output | Failure |
|---|---|---|---|---|---|
| AGENT-T01 Set available | none or prior non-available state | operator plus institutional readiness service | explicit ONLINE choice; active authenticated session; eligible and not busy/paused | fresh availability UTXO | no output if any readiness check fails |
| AGENT-T02 Assign | one unspent availability output | authoritative assignment service | select agent; conditional consume; bind assignment to call/session | ASSIGNED/BUSY; no AVAILABLE output | concurrent assignments: one winner |
| AGENT-T03 Release | BUSY/ASSIGNED | authorized operator and institution | communication closure; operator selects ONLINE/OFFLINE | RELEASE_PENDING; no output yet | failure leaves unavailable |
| AGENT-T04 Reissue | RELEASE_PENDING | operator plus institutional readiness service | explicit ONLINE and fresh readiness check | new availability UTXO | offline, paused, stale or unknown: no output |
| AGENT-T05 Disable | AVAILABLE output | operator or institution | OFFLINE, pause, sign-out, revocation or readiness loss | consume/revoke output | stale restore must not resurrect it |

## 4. Transfer and handoff rule

The initial implementation is single-institution. A destination outside the same authority domain is not eligible until a separate inter-center protocol defines mutual authentication, unique transfer capability, acknowledgement, origin relinquishment, timeout, partition and reconciliation semantics. No local database transaction is represented as atomic across institutions.

## 5. OTS rule

The phase event and manifest are committed locally first. A durable outbox is populated in the same local transaction. A separate worker submits/upgrades proofs. No OTS network call is permitted in CALL-T01 through CALL-T08 critical operations. OTS pending or outage changes only evidence status.

## 6. Approval boundary

This catalogue is a Phase 1 proposal. Exact credentials, signatures, canonicalization and cross-center federation remain in their later ADR/phase gates. LAEV approval is pending.
