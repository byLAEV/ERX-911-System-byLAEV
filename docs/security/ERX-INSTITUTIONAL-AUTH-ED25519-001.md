# Institutional authorization — UTXO-01

ERX now has an Ed25519 verifier in `erx_utxo.auth`. Deployments configure institution-controlled issuer trust roots as raw Ed25519 public keys. ERX does not ship a private key, default institution, or universal trust root.

A grant is a signed canonical JSON envelope with exact claims:
- issuer, subject, action, resource
- issued_at, expires_at
- jti (unique grant identifier)

The verifier rejects unknown issuers, malformed or altered signatures, wrong subject/action/resource, expired grants, future-issued grants outside configured clock skew, and unexpected claim sets.

**Important boundary:** the current engine retains legacy boolean parameters only as an explicitly opt-in test seam: `ERXUTXOEngine(allow_unsafe_test_authorizations=True)`. Production default is fail-closed. Supplying `True` booleans without a configured verifier does not authorize any transition. Production deployments must instantiate `ERXUTXOEngine(..., authorization_verifier=Ed25519AuthorizationVerifier(...))` and pass signed grant envelopes to the relevant authorization argument.

This verifier is a cryptographic building block, not a completed institutional PKI. Production still requires issuer onboarding, key rotation/revocation, secure trust-root distribution, audit, policy mapping, secure clock, and signed endpoint/destination receipts. A `jti` is validated as a claim but replay/one-time grant tracking and revocation are separate policy controls still to implement.
