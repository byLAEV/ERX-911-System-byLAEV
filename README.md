# ERX-911-System-byLAEV

**ERX byLAEV** is a UTXO-inspired protocol architecture for recording and validating the lifecycle of emergency 911 communications. It applies the single-spend principle to operational events: a valid state can authorize one transition only, and a consumed state cannot be reused to create a second independent operation.

The project explores how UTXO-style state management can be applied beyond monetary transactions, using an emergency-call workflow as a concrete, understandable reference case.

> **Project status:** Phase 0 is still open. The SQLite implementation is a bounded, single-authority reference prototype—not a production 911 system. It is not certified, institutionally approved for operation, or integrated with live emergency infrastructure.

---

## At a glance

| Item | Description |
|---|---|
| Project | ERX byLAEV — 911 Double-Spend System |
| Repository | [byLAEV/ERX-911-System-byLAEV](https://github.com/byLAEV/ERX-911-System-byLAEV) |
| Design and authorship | LAEV / byLAEV |
| Core model | Three call-lifecycle UTXO stages and three phase-evidence OTS commitments |
| Reference implementation | Python + SQLite, single-authority prototype |
| Test framework | Python standard-library unittest |
| CI | GitHub Actions — WP-0.8 conformance workflow |
| Current documentary phase | Phase 0 — OPEN |

## 1. Purpose

ERX structures a 911 communication as a sequence of uniquely identified events and state transitions. Each call has its own lifecycle, ordered event history, phase manifests and evidence commitments.

The design separates four responsibilities:

- **UTXO state transitions:** authorize operational progression and prevent reuse of consumed states.
- **Institutional and operator authorization:** establish whether an endpoint, destination or operator is genuinely authorized. This must ultimately be provided by the institution's trusted identity and credential systems.
- **Call event records and JSON manifests:** preserve the ordered account of what actually happened during the communication.
- **OpenTimestamps (OTS):** provide a later-verifiable temporal anchor for a cryptographic commitment to a phase manifest.

ERX is not a cryptocurrency, does not issue monetary tokens and does not replace telephone routing, dispatch systems, Computer-Aided Dispatch (CAD), emergency operators or existing official 911 infrastructure.

## 2. The three-stage call lifecycle

A call uses three defined UTXO stage types and three corresponding OTS phase commitments. These are not three independent coins; they are single-use operational states associated with one call.

| Stage | UTXO | OTS | Purpose |
|---|---|---|---|
| 1. Incoming request and authorized transfer | UTXO-01 | OTS-01 | Identify one incoming request, record its institutional endpoint and authorized destination, and record the transfer outcome. |
| 2. Operator initial protocol | UTXO-02, only when completed | OTS-02 | Record the authorized operator's actual completion of the required initial protocol. If it did not occur, the phase manifest records NOT_REACHED; no UTXO-02 is fabricated. |
| 3. Communication closure | UTXO-03 | OTS-03 | Close the communication on every device-to-center disconnect and commit to the events that actually occurred. |

### Lifecycle rules

1. A unique incoming request creates UTXO-01.
2. UTXO-01 is consumed once when the authorized destination accepts the transfer.
3. UTXO-02 is created only after the authorized operator actually completes the defined initial protocol.
4. The communication's disconnect creates the terminal UTXO-03, whether the disconnect occurs before transfer acceptance, before an operator answers, during the initial protocol or after a full conversation.
5. A stage that did not occur is recorded truthfully as NOT_REACHED. The system must not invent an operator, protocol, dialogue or action.
6. OTS-01, OTS-02 and OTS-03 represent the three phase-evidence slots. OTS-02 can commit to a NOT_REACHED manifest even when no UTXO-02 exists.
7. Operator availability is a separate agent lifecycle. It is not a fourth call UTXO and must not be confused with the lifecycle of an individual call.

### Simplified flow

~~~text
Incoming 911 request
        |
        v
     UTXO-01  ---- OTS-01
        |
        | authorized transfer accepted; consume once
        v
Operator completes initial protocol?
        |
        +---- YES ----> UTXO-02 ---- OTS-02: COMPLETED
        |
        +---- NO -----> no UTXO-02; OTS-02: NOT_REACHED
                              |
                              v
                    Device-to-center disconnect
                              |
                              v
                         UTXO-03
                           OTS-03
                              |
                              v
                    Communication is closed

Operator availability: separate state lifecycle
~~~

The call's communication closure is distinct from the closure of the emergency incident or any continuing institutional response.

## 3. Single-spend and integrity principles

The reference design is built around the following invariants:

- **Single consumption:** a valid UTXO input cannot be consumed more than once.
- **Atomic transition:** consumption and creation of the successor state are committed together in the authoritative store.
- **Idempotency:** a retry using the same operation identity and request returns the original result; reusing an event identity with a different request is rejected.
- **Replay resistance:** consumed or invalid states cannot be reused to create another transition.
- **Ordered history:** call events are recorded in sequence and linked through event hashes.
- **Truthful closure:** only events that actually occurred are represented; incomplete stages are marked NOT_REACHED.
- **Evidence non-interference:** OTS submission or confirmation is asynchronous and must not delay, block or interrupt emergency handling.
- **Separation of verification:** UTXO transition validity, institutional identity, event-log integrity and OTS proof validity are distinct checks.

A timestamp commitment does not, by itself, authenticate a 911 center or operator, prove the truth of a conversation, establish operator competence or validate the correctness of emergency actions.

## 4. Reference implementation

The repository contains a Python reference prototype in the erx_utxo/ directory:

- **ERXUTXOEngine** — single-authority SQLite state-transition engine.
- **TransitionError** — rejection for invalid, unauthorized, out-of-order or already-consumed operations.
- SQLite transactions — local atomicity for prototype transitions.
- Operation records — stable event identity and idempotent retry handling.
- Ordered call events — append-only event sequence with hash linkage.
- OTS outbox — phase commitments recorded as pending work; no live OTS network submission is claimed.
- Agent records — separate operator-availability lifecycle.

The prototype uses authorization booleans as test inputs. These booleans are placeholders for institutional verification and are **not** production credentials, signatures or identity proof.

### Run the tests

Requirements: Python 3.12 or a compatible Python 3 release supporting the code in this repository. The prototype uses Python's standard library; no third-party package installation is required for the current unit tests.

From the repository root:

~~~bash
python --version
python -m unittest discover -s tests -v
~~~

The WP-0.8 acceptance record reports a regression suite of **25 test methods** and a successful GitHub Actions conformance run:

- [WP-0.8 conformance workflow](.github/workflows/wp-0.8-conformance.yml)
- [Recorded CI run #16](https://github.com/byLAEV/ERX-911-System-byLAEV/actions/runs/46246884193)
- [WP-0.8 formal acceptance record](docs/acceptance/WP-0.8-FORMAL-ACCEPTANCE-RECORD-001.md)

The recorded tests cover the normal call lifecycle, early disconnects, single-spend and replay rejection, idempotency, concurrent spend attempts, persistence, event-log closure behavior, pending OTS behavior and the separate availability lifecycle. Passing prototype tests demonstrate the tested behavior in this reference environment; they do not establish production readiness or institutional interoperability.

## 4A. Installable product module: UTXO-01 + OTS-01

The laboratory branch packages the first commercial module as `erx-utxo-ots` (version 0.1.0):

- UTXO-01 single-use incoming-call transfer authorization.
- OTS-01 phase-1 JSON commitment, created only after a final accepted or failed transfer outcome.
- Optional `erx-ots stamp` and `erx-ots verify` commands backed by the OpenTimestamps client.
- Python package metadata in `pyproject.toml`; core runtime uses the standard library.

Install from the repository root with `python -m pip install .`. Install the optional timestamp client with `python -m pip install '.[ots]'`. See [the product specification](docs/product/ERX-UTXO-01-OTS-01-PRODUCT-001.md).

**Commercial boundary:** this is an installable reference module, not yet a production-ready emergency-services product. Institutional authorization booleans remain test seams and must be replaced by a formally approved credential/signature adapter before deployment. OpenTimestamps is asynchronous and never blocks emergency handling. OTS proves temporal commitment, not the truth or authority of a call record.

## 5. Repository guide

| Path | Contents |
|---|---|
| erx_utxo/ | UTXO reference implementation |
| tests/ | Automated regression and conformance tests |
| .github/workflows/ | GitHub Actions workflow definitions |
| docs/ | Foundational ERX documents, specifications and source materials |
| docs/decisions/ | Architecture Decision Records (ADRs) and controlling clarifications |
| docs/acceptance/ | Formal work-package acceptance records |
| docs/phase-0/ | Phase 0 governance, requirements, traceability and work-package evidence |
| docs/foundational/ | Foundational source register and cross-reference material |
| docs/reports/ | Compliance and readiness reports |
| registers/ | Controlled registers and traceability data |
| WORKPLAN-PHASE-0.md | Phase 0 work plan and current work-package status |

For interpretation conflicts, use the repository's document-governance and subject-matter authority records, adopted decisions and their explicit scope boundaries. Do not treat an early conceptual document as silently overriding a later, formally adopted clarification.

## 6. Current project status

The recorded status as of **29 November 2026** is:

- **WP-0.3 through WP-0.8:** recorded as completed/accepted within their respective documented boundaries.
- **WP-0.8:** accepted on a scope-limited basis, including the SQLite reference prototype and its regression tests.
- **WP-0.9:** in progress; risk and dependency semantics, institutional appointments and formal acceptance remain open.
- **WP-0.10:** in progress; governance approval and independent/institutional role appointments remain open.
- **WP-0.11:** in progress; change-control approval and historical reconciliation remain open.
- **WP-0.12:** in progress; Phase 0 verification and formal closure have not been completed.

**Phase 0 remains OPEN.** See the [preliminary compliance report](docs/reports/ERX-PHASE-0-COMPLIANCE-REPORT-001.md) and [work plan](WORKPLAN-PHASE-0.md) for the controlling status and outstanding conditions.

## 7. Explicit scope limits — not yet claimed

The current repository and WP-0.8 acceptance do not claim:

- Production cryptographic signatures, key management or institutional credential verification.
- A finalized production JSON Schema, canonical-byte profile or signature envelope.
- Live OpenTimestamps submission, proof retrieval or independent proof verification.
- Multi-institutional distributed consensus or fault-tolerant replication.
- Production-grade recovery, replication, backup/restore or operational continuity certification.
- Integration with live telephone networks, 911 centers, dispatch or CAD systems.
- Regulatory certification, institutional approval, external independent audit or production deployment.
- Authorization to handle live emergency calls.

ERX must never become a dependency whose failure prevents the official emergency service from receiving or attending calls. Existing official 911 infrastructure remains authoritative.

## 8. Security, privacy and responsible evaluation

The design treats caller identity, precise location, medical details, audio and transcripts as institutionally controlled information. Public timestamp commitments should contain cryptographic commitments, not raw sensitive records. Actual retention, access control, lawful processing, credential validation, incident response and deployment safeguards require institutional design and approval.

Do not use this prototype to route, receive, prioritize, reject or manage real emergency calls. Evaluation should be limited to isolated test data and non-production environments.

If you identify a security issue, avoid publishing sensitive exploit details in a public issue. Use an appropriate private disclosure channel with the repository maintainer.

## 9. Project authorship

**Designed and authored by LAEV / byLAEV.**

ERX is part of the broader research direction **911 — Sistema de Doble Gasto**, investigating how the UTXO single-spend model can be applied to unique non-monetary events and operational state transitions.

---

*This README describes the repository's documented design and current reference implementation. It does not expand the authority, acceptance scope or operational status of any project document.*

## Institutional authorization and release artifacts

The package now includes an Ed25519 institutional-grant verifier. Production mode is fail-closed: boolean authorization flags are accepted only when the engine is explicitly created with `allow_unsafe_test_authorizations=True` for isolated tests. Production must configure issuer trust roots and pass signed, scoped grants. See [the security specification](docs/security/ERX-INSTITUTIONAL-AUTH-ED25519-001.md).

Version tags matching `v*` trigger the release workflow. It installs the package, runs the complete test suite, builds a wheel and source distribution, and attaches both plus `SHA256SUMS.txt` to the GitHub Release. A release is not created by ordinary branch commits.

A real OpenTimestamps proof still requires stamping the actual canonical ERX manifest with the OTS client and later independently verifying the resulting `.ots` file. A synthetic CI run or a pending outbox record is not a Bitcoin anchor.

