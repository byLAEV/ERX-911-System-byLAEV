# ERX Security Hardening 002 — Event Provenance and OTS Binding

Status: implementation committed to an isolated hardening branch; CI execution pending.

## Changes

### SH-01 — Signed provenance for authoritative event types

The event API distinguishes observations from authoritative assertions. Only the explicit `OBSERVATION_EVENT_TYPES` allow-list may be appended without institutional authorization; unknown event labels fail closed. Event types in `TRUSTED_EVENT_TYPES` (including operator authentication, protocol completion, location confirmation, dispatch authorization and institutional identity/transfer assertions) require an Ed25519 authorization grant.

The grant is checked against:
- issuer trust root configured in the verifier;
- actor identity as subject;
- exact action `911:EVENT:<event_type>`;
- exact call identifier as resource;
- validity window and JTI syntax;
- Ed25519 signature over canonical claims.

The explicit unsafe boolean test mode does not bypass this check. Failed authorization occurs before the event transaction and must leave the event history unchanged.

Important limitation: this proves that a trusted key authorized the event assertion. It does not prove the asserted real-world event occurred. Device/caller observations must remain explicitly untrusted until independently corroborated.

### SH-02 — OTS proof must be checked against the exact manifest

The CLI now requires `--manifest` for verification and invokes the official client with `ots verify -f <manifest> <proof>`. A proof-only verification command is intentionally not offered by the ERX wrapper because it can lead an operator to verify an embedded commitment without binding it to the expected ERX manifest.

The wrapper also rejects missing files and symlinks, resolves explicit paths, uses an argument array (never a shell), disables stdin, and applies a bounded subprocess timeout.

The official OpenTimestamps client documents `ots verify -f <target-file> <timestamp.ots>`. This establishes exact-file binding at the client layer; independent Bitcoin block-header verification still depends on a correctly configured Bitcoin Core node.

## Tests added

- unsigned operator assertion rejected without event-history mutation;
- wrong actor/scope authorization rejected;
- valid signed scoped operator assertion accepted;
- OTS verification receives exact manifest path;
- missing manifest and symlink inputs rejected;
- boolean timestamps (Python's `bool` is an `int` subclass), expired/future grants, tampered claims/signatures and unknown issuers rejected.

## Non-claims and remaining gates

- No global JTI replay/revocation registry is implemented by this increment.
- No distributed consensus or cross-centre single-spend guarantee is implemented.
- SQLite remains a single-authority serialization boundary.
- No real OTS proof, Bitcoin mainnet anchoring, SIP/Asterisk interoperability or human-subject test is claimed.
- Signature does not prove conversation, GPS location, audio or caller statements are factually true.
- CI must execute both the new test module and the complete existing suite before this increment is considered validated.

## Run

```bash
python -m unittest discover -s tests -p 'test_security_hardening.py' -v
python -m unittest discover -s tests -v
```
