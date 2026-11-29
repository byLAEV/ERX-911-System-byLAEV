# ERX-911-PRODUCT-001
## Commercial Product Scope — UTXO-01 and OTS-01 Institutional Verification

| Field | Value |
|---|---|
| Document ID | ERX-911-PRODUCT-001 |
| Version | 0.1.0 |
| Status | DRAFT — FOR LAEV REVIEW |
| Product | ERX-911 byLAEV |
| Authority | LAEV / byLAEV |
| Date | 2026-11-29 |

## 1. Product objective

ERX-911 is an institutional verification product intended for acquisition and deployment by the organization responsible for a 911 emergency communications network. The initial commercial product is limited to a functioning UTXO-01 authorization and its supporting OTS-01 evidence, integrated with the institution's existing identity, dispatch and telephony infrastructure.

ERX is not a replacement for the telephone network, call-taking platform, CAD, institutional PKI, operator directory, or emergency dispatch procedures.

## 2. Minimum product boundary

The deployable core MUST operate with:
- UTXO-01: the single-use institutional authorization/reference associated with the incoming 911 communication and the institutionally verified operator identity/code that authenticates the service endpoint handling that communication.
- OTS-01: the timestamped evidence commitment supporting UTXO-01. OTS-01 is evidence for the UTXO, not a second authorization or a substitute for institutional identity validation.

UTXO-02, UTXO-03, OTS-02 and OTS-03 are outside the initial commercial core. They MAY exist as separate internal audit extensions, but MUST NOT be required to install, configure, operate, or verify the UTXO-01 + OTS-01 product.

## 3. Institutional integrations are mandatory product dependencies

The product is designed to operate only as an authorized integration with the 911 institution's existing infrastructure:

1. **Institutional PKI:** validate trusted certificate chains, signatures, validity periods, key usage, issuer policy and revocation status according to the institution's configured trust policy.
2. **Active operator directory:** resolve the operator code to an institution-recognized operator record and verify active/authorized status at the event time. The public evidence MUST use a privacy-preserving reference, not expose unnecessary personal information.
3. **CAD:** correlate the call/event identifiers and institutional dispatch context through supported, authorized interfaces. CAD remains the institutional system of record for incident/dispatch operations.
4. **Telephony / SIP / NG911:** receive authenticated call-ingress and routing/endpoint events through institution-approved interfaces or vendor-specific adapters. ERX MUST NOT claim a physical call path or operator handling based solely on an untrusted client assertion.

No standalone or self-issued operator identity may create a valid institutional UTXO-01. A local test credential is permitted only in an explicitly marked test environment and MUST never be represented as a production institutional credential.

## 4. Core event and evidence relationship

The minimum logical relationship is:

Institution + trusted PKI credential + active operator code + authenticated telephony event
→ authorized UTXO-01
→ canonical evidence manifest committed to OTS-01
→ independently verifiable public reference.

The UTXO record represents the unique authorization/state output. The OTS manifest commits to the evidence supporting that UTXO, including the relevant institution, operator-code reference, credential/key reference, call/session reference, event type, trusted event time, source-system provenance, UTXO identifier and schema/version identifiers.

The manifest MUST minimize personal and emergency-sensitive data. Public verification should use hashes, opaque identifiers and privacy-preserving references; detailed call/location/incident records remain under institutional access control.

OTS submission and Bitcoin timestamp confirmation are asynchronous. A pending OTS operation MUST NOT delay call handling or be displayed as confirmed. The UTXO's authorization validity and the OTS submission/confirmation state MUST be represented separately.

## 5. Required runtime behavior

- Accept only events from configured, authenticated institutional adapters.
- Verify the institutional credential and operator authorization/code at the relevant event time.
- Bind the verified operator/institution reference to the UTXO-01 authorization and supporting OTS-01 manifest.
- Enforce one-time UTXO consumption with atomic state transition, idempotency and replay protection.
- Reject or quarantine invalid, expired, revoked, unknown, conflicting or unverifiable authorization data.
- Preserve the institution's existing emergency-call path if ERX, blockchain, network connectivity or OTS is unavailable. ERX failure MUST NOT block, delay or reject a genuine emergency call.
- Expose a verifiable reference/status to an authorized institutional interface and, where the phone platform permits, to the caller-facing emergency-call screen. Do not assume arbitrary modification of native Android/iOS dialer UI.
- Never claim that OTS alone proves operator identity or the physical telephone route. Those claims depend on authenticated institutional identity and trusted telephony event sources.

## 6. Non-goals for the initial sale

The initial product does not include:
- a replacement telephone switch, SIP proxy, NG911 core, CAD or operator directory;
- a new government PKI or authority to issue government operator credentials;
- a new blockchain or monetary token;
- the UTXO-02 / UTXO-03 call-audit lifecycle or OTS-02 / OTS-03 audit evidence;
- a consumer calling application;
- a claim of production certification before tests with the target institution and vendors.

## 7. Acceptance criteria for the commercial core

The product is not accepted until the following tests pass in an institution-approved integration environment:

1. A valid institutional PKI chain and active operator code produce a valid UTXO-01 bound to the authenticated call event.
2. The OTS-01 manifest cryptographically commits to the exact UTXO-01 evidence package; independent verification detects any changed field or substituted UTXO.
3. Unknown, expired, revoked, wrong-institution or unauthorized operator credentials cannot produce a valid production UTXO-01.
4. A replayed event or duplicate spend cannot create a second valid authorization.
5. A false operator endpoint or unauthenticated telephony event cannot be represented as an institutionally authenticated 911 communication.
6. OTS pending, unavailable or unconfirmed does not block emergency call handling; status is accurately reported.
7. ERX outage, blockchain outage or adapter failure leaves the institution's existing emergency handling and fallback operational.
8. CAD and telephony adapters pass interface-specific contract tests with the target institution/vendor.
9. Public verification reveals no unnecessary caller, operator personal, precise location or incident-sensitive data.
10. A documented deployment package defines institutional configuration, trust anchors, operator-directory mapping, adapter credentials, key custody, monitoring, backup, revocation and upgrade procedures.

## 8. Implementation order

1. Freeze the UTXO-01 / OTS-01 product contract and event schema.
2. Implement institutional identity and operator-code verification interfaces with test doubles clearly separated from production trust.
3. Implement UTXO-01 atomic authorization/consumption and idempotency.
4. Implement the OTS-01 evidence manifest, durable outbox, submission and independent verification.
5. Implement adapter contracts for the selected PKI, operator directory, CAD and telephony/SIP/NG911 vendors.
6. Run adversarial, failure, privacy and end-to-end integration tests.
7. Package the deployable institutional product and its acceptance dossier.

## 9. Status and evidence boundary

This document defines the commercial product scope. It is not proof that the existing prototype already satisfies it. Existing three-UTXO/three-OTS normative drafts must be reconciled with this LAEV-directed minimum-product boundary before they are treated as implementation authority. Production readiness requires real institutional credentials, vendor-approved interfaces and end-to-end acceptance evidence.

---
End of ERX-911-PRODUCT-001.
