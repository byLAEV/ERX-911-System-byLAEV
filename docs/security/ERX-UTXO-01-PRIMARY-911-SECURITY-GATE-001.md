# ERX-UTXO-01 — Primary 911 Security Gate and OTS Non-Blocking Boundary

**Version:** 1.0.0  
**Status:** LAEV design requirement — implementation profile and institutional validation OPEN  
**Scope:** first incoming 911 request, institutional ingress identity, destination authorization and transfer acceptance.

## 1. Controlling requirement

**UTXO-01 is the mandatory security-critical core of ERX.** It is the first and indispensable authorization state for an incoming 911 request. ERX must not authorize a transfer unless the ingress endpoint, destination and transfer result are authenticated under the institution's approved trust policy. The same incoming authorization cannot be successfully consumed twice.

UTXO-02 (operator initial protocol) and UTXO-03 (communication closure) are downstream lifecycle stages. Their implementation, availability or failure must not weaken, bypass, delay or disable UTXO-01. They may be deferred or marked NOT_IMPLEMENTED in a deployment profile, provided institutional call-handling and audit obligations are preserved. They must never become alternate paths around UTXO-01.

OTS-01 is a separate asynchronous evidence process. It is not an authorization input, routing decision, consensus mechanism, or precondition for a telephone transfer.

## 2. UTXO-01 security duties

Before ERX authorizes a destination transfer, the institutional adapter must provide verifiable evidence for:

1. **Ingress authenticity:** the request arrived through an institution-authorized 911 ingress endpoint or carrier/trunk gateway.
2. **Destination authenticity:** the destination is an institution-authorized 911 center/operator pool for the relevant jurisdiction and current routing policy.
3. **Transfer binding:** ingress, CALL_ID, SESSION_ID, destination, route identifier, nonce/JTI, action and validity window are cryptographically bound together.
4. **Destination acceptance:** the destination returns an authenticated receipt bound to the same CALL_ID, SESSION_ID, UTXO-01 outpoint, destination and one-time transfer capability.
5. **Single consumption:** the authoritative UTXO store atomically consumes the pending UTXO-01 once and records the accepted transfer outcome.
6. **Replay resistance:** persistent JTI/nonce consumption and UTXO outpoint uniqueness prevent retries or replay from authorizing a second independent transfer.
7. **Fail-closed ERX behavior:** if identity, signature, trust, freshness, destination, receipt or authoritative-store validation fails, ERX must not mark its own transfer as accepted or issue a second authorized destination.
8. **Independent emergency continuity:** an ERX failure must not stop the official telephone emergency service. The institution's approved native/fallback call path remains available and must not depend on ERX, OTS or a remote ERX evidence service.

## 3. Security meaning and limits

UTXO-01 provides a single-use state-transition control. **The UTXO data structure alone does not prove that a telephone endpoint is genuine and cannot, by itself, prevent carrier-level redirection, compromised SIP/PSTN infrastructure, malicious routing policy, stolen institutional keys, compromised endpoints or collusion by trusted parties.**

Those threats require an institution-approved telecom trust boundary and operational controls, such as authenticated ingress trunks/gateways, mutual authentication between centers, signed destination receipts, protected key custody and rotation/revocation, route allowlists, independent monitoring and controlled integration testing.

Therefore, “impossible to evade” is a release objective expressed as testable security invariants—not a claim that cryptography or this prototype can guarantee against every compromise. The system may claim only the threats actually covered by its verified deployment controls and adversarial evidence.

## 4. OTS-01 is asynchronous and non-blocking

The UTXO-01 authorization/transfer path must not call OpenTimestamps synchronously.

Required sequence:

1. Validate ingress and destination authorization.
2. Perform the authorized transfer and authenticate the destination receipt.
3. Atomically consume UTXO-01 and persist the final transfer outcome and exact phase-1 JSON manifest/outbox record.
4. Return control to the emergency-call workflow without waiting for a calendar or Bitcoin.
5. A separate worker submits the exact manifest commitment to OpenTimestamps and later records proof/verification status.

OTS pending, delayed, unavailable, calendar failure, Bitcoin congestion, worker crash, retry or proof-upgrade failure must not change the already-authorized transfer result, interrupt the call, or reopen/spend UTXO-01. Evidence status is independent of call state.

OTS proves a temporal commitment to bytes under its verification model. It does not prove the caller's identity, the actual physical route, the legitimacy of a center, the truth of a record, or the absence of a telecom interception.

## 5. Optional downstream lifecycle

- UTXO-02 records the authenticated operator's initial-protocol completion when implemented and actually completed.
- UTXO-03 records communication closure when implemented and actually observed.
- If either stage is absent, unavailable or not implemented, no synthetic transition may be fabricated and no alternate transfer authorization is created.
- OTS-02/OTS-03 are evidence commitments for their respective manifests when those lifecycle stages are implemented; neither is a condition for UTXO-01.

## 6. Release-blocking tests for UTXO-01

The candidate must pass, with production-mode cryptographic verification and persistent JTI enabled.

### Ingress and route identity
- forged ingress identity; untrusted issuer; revoked/unknown key; wrong signature; expired/future token; wrong action/subject/resource;
- unauthorized destination, altered jurisdiction, route substitution and destination alias confusion;
- mismatched CALL_ID/SESSION_ID/outpoint/nonce/destination between origin grant and destination receipt;
- replayed, duplicated, delayed and reordered destination acknowledgements;
- destination acceptance signed by a different center or key;
- compromised or unavailable trust-root/revocation service.

### Single-use and persistence
- simultaneous spend attempts from separate processes/connections;
- crash before and after commit; duplicate callback; retry with same and different idempotency keys;
- database busy, disk full, read-only, corruption and unavailable persistent JTI registry;
- restore stale DB snapshot with independent witness; attempted rollback of both registry and witness;
- UTXO state and JTI registry disagreement.

### Telecom attack simulation
- spoofed SIP identity/caller ID, forged transfer response, route manipulation, unauthorized trunk/gateway, replayed SIP transaction and injected destination response;
- man-in-the-middle between origin and destination, TLS/certificate errors, DNS/route substitution, network partition and delayed delivery;
- failover and native emergency fallback while ERX is unavailable.

These are controlled lab tests only. No live public emergency number, real caller or production carrier should be used without explicit institutional authorization and safety controls.

### OTS non-interference
- remove the OTS client, block calendar access, delay Bitcoin anchoring, corrupt proof or stop the worker;
- verify UTXO-01 transfer outcome is unchanged and call handling is not blocked;
- verify the exact original JSON and matching .ots proof can later be independently checked;
- verify altered JSON is rejected against the original proof.

## 7. Current implementation status (candidate branch)

The current Python/SQLite engine is a single-authority reference prototype. It records state transitions and uses injected institutional authorization. It does **not** itself operate a live SIP/PSTN transfer, authenticate a carrier trunk, verify real jurisdiction data, or receive a production destination receipt. The test booleans are permitted only through explicit unsafe test mode.

This candidate adds a constructor guard: an Ed25519 verifier configured to bypass persistent JTI replay protection cannot be attached to an engine in production mode. This is a hardening measure, not a completed telecom integration.

SQLite remains a single-authority prototype. It does not establish independent multi-center finality or partition safety.

## 8. Release decision

UTXO-01 is the only mandatory security gate for the initial ERX transfer module. OTS-01 remains a mandatory evidence capability where required by the approved evidence policy, but its execution is asynchronous and non-blocking. UTXO-02/UTXO-03 are not allowed to become prerequisites for the first transfer authorization.

**Do not label this implementation production-ready or impossible to break.** Release requires passing the above adversarial gates, a real institutional telecom adapter, persistent replay authority, operational fallback proof, independent security review and institutional approval.
