# ERX-ADVERSARIAL-LAB-001 — Initial Adversarial Findings

| Field | Value |
|---|---|
| Document ID | ERX-ADVERSARIAL-LAB-001 |
| Version | 0.1.0 |
| Status | IMPLEMENTED TEST REPRODUCTIONS / EXECUTION PENDING |
| Branch | lab/erx-adversarial-001 |
| Scope | Synthetic software-level adversarial tests |

## 1. Purpose

Attempt to falsify ERX's current guarantees rather than treating ordinary success-path tests as security evidence. This increment targets provenance of appended call events and global single-spend semantics when independent authorities hold divergent database snapshots.

All scenarios use synthetic call identifiers, institutions and operator identities. They do not contact telephone networks, public-safety answering points, real operators or emergency services.

## 2. Reproducible findings

### ADV-01 — Unsigned event injection

**Attack:** after a synthetic call is created, invoke `append_call_event()` with an operator-authentication event and attacker-controlled payload, without an institutional authorization token.

**Expected property:** an event asserting an institutional or operator fact must not enter authoritative history unless origin, authority, scope and integrity are verified.

**Current behavior:** the method accepts the event without a credential parameter. The test intentionally asserts persistence. This is a reproduced trust-boundary finding, not a security pass.

**Impact:** a hash chain can preserve the integrity of a fabricated claim after insertion. Hash chaining does not establish who originated the claim or whether it happened.

**Remediation:** classify event types by trust domain; require signed, scoped institutional event envelopes for authoritative events; separate untrusted caller/device assertions from institution-verified observations; bind issuer, subject, call/resource, event type, event ID, timestamp, nonce/JTI and payload digest into signed claims; verify before append. Preserve a distinct path for explicitly unverified observations.

### ADV-02 — Split-brain double spend across database snapshots

**Attack:** create UTXO-01, close the database, clone its SQLite file to two independent center databases, then let both centers consume the same outpoint with different event IDs.

**Expected property:** at most one globally accepted transition may consume an outpoint, even when centers are partitioned or operate on stale replicas.

**Current behavior:** each SQLite database can atomically accept its own spend. Both isolated copies therefore accept the same prior state. SQLite transaction atomicity is local to one database; it does not provide distributed consensus or global uniqueness.

**Impact:** two centers can produce internally consistent but mutually conflicting local histories.

**Remediation:** define a shared authoritative serialization or consensus boundary before claiming global single-spend. Candidates include a strongly consistent transactional authority with fencing/leases or a consensus-backed replicated state machine. Specify partition behavior: fail closed for authorization consumption or explicitly accept a weaker guarantee. Reconcile signed receipts and conflicts; never silently choose a winner after both centers have acted.

### ADV-03 — Boolean authorization negative control

Production-default engine mode rejects legacy boolean authorization flags. Boolean fixtures remain usable only when the caller explicitly enables `allow_unsafe_test_authorizations=True`. This is a control test, not evidence of deployed institutional PKI.

## 3. Interpretation rules

- A passing `test_unverified_event_injection_is_reproducible` means the vulnerability reproduction succeeded.
- A passing `test_independent_database_clones_can_both_spend_same_outpoint` means the split-brain limitation was reproduced.
- These outcomes must never be summarized as “ERX resisted the attack”.
- Hashes, signatures and OTS commitments prove properties about bytes and authorized key use; they do not independently prove that a conversation, location, operator action or caller statement actually occurred.
- A valid OTS proof timestamps the exact committed data. It does not validate the truth of the data or identity of its author.
- This lab does not test SIP, RTP, Asterisk, SIPp, radio, carrier networks, Android telephony, human deception, Bitcoin mainnet or real OTS calendars.

## 4. Execution

From the repository root:

```bash
python -m unittest discover -s tests -p 'test_adversarial_lab.py' -v
python -m unittest discover -s tests -v
```

These are deterministic software-level reproductions. CI logs and commit SHA must be attached before recording execution evidence.

## 5. Initial severity and status

| ID | Finding | Initial severity | Evidence status |
|---|---|---|---|
| ADV-01 | Unsigned authoritative-looking event insertion | HIGH | Test implemented; execution pending |
| ADV-02 | Same outpoint spent on independent SQLite snapshots | CRITICAL | Test implemented; execution pending |
| ADV-03 | Legacy boolean flags in production-default mode | CONTROL | Negative control implemented; execution pending |

Severity is preliminary and requires review against the threat model, deployment topology and institutional operating model.

## 6. Exit criteria

- Retain ADV-01 reproduction and add a separate remediation test.
- Retain ADV-02 reproduction; scope product guarantees to the actual serialization authority until distributed safety is proven.
- Keep production-default authorization fail-closed.
- Keep the full existing suite green.
- Make no claim of real telecom, human, Bitcoin or OTS testing.

## 7. Next increments

- LAB-02: multi-center concurrency, cloned-state and partition/recovery matrix.
- LAB-03: caller-ID spoofing boundaries, operator credential lifecycle, transfer destination binding, replay and controlled human-factors scenarios.
- LAB-01: isolated Asterisk/SIPp topology and call-flow instrumentation.
- LAB-04: real OTS submission and independent proof verification, initially with non-sensitive manifests and Bitcoin regtest/Signet.
