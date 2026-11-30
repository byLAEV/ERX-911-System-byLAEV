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
| CI | GitHub Actions — UTXO conformance and security evidence checks |
| Documentary phase | Phase 0 closeout/Phase 1 initiation status remains governed by project records |

## 1. Purpose

ERX structures a 911 communication as a sequence of uniquely identified events and state transitions. Each call has its own lifecycle, ordered event history, phase manifests and evidence commitments.

The design separates:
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

```text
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
```

The call's communication closure is distinct from the closure of the emergency incident or any continuing institutional response.

## 3. Single-spend and integrity principles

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

The repository contains a Python reference prototype in `erx_utxo/`:
- **ERXUTXOEngine** — single-authority SQLite state-transition engine.
- **TransitionError** — rejection for invalid, unauthorized, out-of-order or already-consumed operations.
- SQLite transactions — local atomicity for prototype transitions.
- Operation records — stable event identity and idempotent retry handling.
- Ordered call events — append-only event sequence with hash linkage.
- OTS outbox — phase commitments recorded as pending work; no live OTS network submission is claimed.
- Agent records — separate operator-availability lifecycle.

The prototype uses authorization booleans as test inputs. These booleans are placeholders for institutional verification and are **not** production credentials, signatures or identity proof.

### Run the tests

Requirements: Python 3.12 or compatible.

```bash
python --version
python -m unittest discover -s tests -v
python scripts/verify_security_evidence.py
```

The recorded WP-0.8 acceptance baseline reports 25 test methods and a successful GitHub Actions conformance run:
- [WP-0.8 conformance workflow](.github/workflows/wp-0.8-conformance.yml)
- [Recorded CI run #16](https://github.com/byLAEV/ERX-911-System-byLAEV/actions/runs/46246884193)
- [WP-0.8 formal acceptance record](docs/acceptance/WP-0.8-FORMAL-ACCEPTANCE-RECORD-001.md)

Passing prototype tests demonstrate only the tested behavior in this reference environment; they do not establish production readiness or institutional interoperability.

## 5. Security evaluation and historical attack evidence

ERX uses a dedicated security evidence framework:
- [ERX-SECURITY-001 policy](docs/security/ERX-SECURITY-001-POLICY.md)
- [Security implementation plan](docs/security/ERX-SECURITY-001-IMPLEMENTATION-PLAN.md)
- [Attack and test register](security/ATTACK-REGISTER.md)
- [Attack case template](security/ATTACK-CASE-TEMPLATE.md)
- [Evidence storage rules](security/evidence/README.md)
- [SHA-256 evidence verifier](scripts/verify_security_evidence.py)

The register distinguishes reproduced vulnerabilities, failed attacks and inconclusive tests. Original evidence is preserved; fixes create linked records and permanent regression coverage. CI checks the evidence manifests and security register tests.

**Baseline declaration:** the initial register contains no reproduced vulnerabilities and no completed adversarial campaign results. Existing unit tests are not retroactively represented as successful attacks or independent security audits. A fix is not considered verified until the original reproduction is rerun against the corrected revision and the relevant regression checks pass.

The planned campaigns cover UTXO single-spend/concurrency/replay, OTS commitment and proof integrity, isolated telecom workflow simulation, and scripted human-trust testing. All testing must use synthetic data and non-production infrastructure.

## 6. Repository guide

| Path | Contents |
|---|---|
| erx_utxo/ | UTXO reference implementation |
| tests/ | Automated regression and conformance tests |
| scripts/ | Security evidence verification utilities |
| security/ | Attack register, case templates and evidence rules |
| docs/security/ | Security policy and implementation plan |
| .github/workflows/ | GitHub Actions workflow definitions |
| docs/ | Foundational ERX documents, specifications and source materials |
| docs/decisions/ | Architecture Decision Records and controlling clarifications |
| docs/acceptance/ | Formal work-package acceptance records |
| docs/phase-0/ | Phase 0 governance, requirements, traceability and work-package evidence |
| docs/foundational/ | Foundational source register and cross-reference material |
| docs/reports/ | Compliance and readiness reports |
| registers/ | Controlled registers and traceability data |
| WORKPLAN-PHASE-0.md | Phase 0 work plan and work-package status |

For interpretation conflicts, use the repository's document-governance and subject-matter authority records, adopted decisions and their explicit scope boundaries. Do not treat an early conceptual document as silently overriding a later, formally adopted clarification.

## 7. Project status and limits

The repository's current documentary phase and work-package statuses are governed by the controlling records, not by this README. A commit or file publication does not constitute formal approval or acceptance.

The current repository does not claim:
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

Caller identity, precise location, medical details, audio and transcripts are institutionally controlled information. Public timestamp commitments should contain cryptographic commitments, not raw sensitive records. Actual retention, access control, lawful processing, credential validation, incident response and deployment safeguards require institutional design and approval.

Do not use this prototype to route, receive, prioritize, reject or manage real emergency calls. Evaluation must be limited to isolated test data and non-production environments. Do not commit personal data, secrets, credentials, private keys or live operational details.

## 9. Project authorship

**Designed and authored by LAEV / byLAEV.**

ERX is part of the broader research direction **911 — Sistema de Doble Gasto**, investigating how the UTXO single-spend model can be applied to unique non-monetary events and operational state transitions.

---

*This README describes the documented design and reference implementation. It does not expand the authority, acceptance scope or operational status of any project document.*
