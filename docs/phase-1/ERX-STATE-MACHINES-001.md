# ERX-STATE-MACHINES-001
## Independent Communication and Agent-Availability State Machines

| Field | Value |
|---|---|
| Document ID | ERX-STATE-MACHINES-001 |
| Version | 0.1.0 |
| Status | DRAFT — FOR LAEV REVIEW |
| Phase | 1 — Normative Closure and State Model |
| Work package | WP-1.2 |
| Authority | LAEV / byLAEV |
| Date | 2026-11-29 |

## 1. Purpose

Define the two independent state machines required by ERX: (A) the lifecycle of one 911 communication and (B) the lifecycle of one operator's availability. They may reference each other through CALL_ID, SESSION_ID, AGENT_ID and ASSIGNMENT_ID, but neither state machine may consume or impersonate the other's outputs.

This is a normative model draft, not production implementation or authorization for live 911 integration.

## 2. Shared principles

- Each call has a unique CALL_ID and SESSION_ID.
- Each operator has a stable institutional AGENT_ID; availability instances have unique output identifiers.
- Call-stage UTXOs and agent-availability UTXOs are distinct output types and independent lifecycles.
- A transition is authorized by the relevant institution and actor.
- A single-use output is consumed at most once, atomically with its authorized successor effect.
- Retries with the same idempotency identity and same request return the original result; conflicting reuse is rejected.
- Event history is append-only. Corrections append linked records and do not rewrite sealed history.
- OTS commitments are asynchronous evidence; they do not authorize transitions or gate emergency handling.
- Unknown or stale state is not equivalent to AVAILABLE, ACTIVE or UNCONSUMED.
- ERX failure must not block the institution's telephone, answering, dispatch or fallback process.

## 3. Machine A — Communication call

### 3.1 States

| State ID | State | Meaning | Terminal |
|---|---|---|---|
| CALL-RECEIVED | RECEIVED | Authorized ingress event recorded and UTXO-01 issued; operator contact outcome not yet finalized | No |
| CALL-CONTACT | CONTACT_OUTCOME_RECORDED | Contact outcome is recorded under LAEV-approved SC-01 policy; UTXO-01 is consumed and UTXO-02 is created atomically | No |
| CALL-DEVELOPMENT | DEVELOPMENT | Initial protocol and ongoing call development are recorded against active UTXO-02; no additional call UTXO is created | No |
| CALL-CLOSED | CLOSED | Device-to-center communication disconnected; UTXO-03 issued and closure manifest sealed | Yes |
| CALL-EXCEPTION | EXCEPTION_RECORDED | A nonterminal failure/observation is appended without inventing a successful transition | No |
| CALL-CORRECTION | COMPLEMENTARY_CORRECTION_RECORDED | A linked correction/addendum is appended under policy; prior evidence remains unchanged | No |

A call may close from RECEIVED before the contact outcome has been finalized, or from CONTACT_OUTCOME_RECORDED/DEVELOPMENT after UTXO-02 creation. The exact NO_RESPONSE branch depends on LAEV's SC-01 decision. CALL-CLOSED cannot transition back to an active state.

### 3.2 Valid transition catalogue (state-machine view)

| Transition | From | To | Required authority/condition | UTXO effect | Evidence |
|---|---|---|---|---|---|
| T-CALL-01 Receive | Not existing | RECEIVED | Institution-authorized ingress and destination configuration validated | Create UTXO-01 | Phase-01 event/manifest; OTS-01 |
| T-CALL-02 Record contact outcome | RECEIVED | CONTACT_OUTCOME_RECORDED | Contact outcome satisfies LAEV-approved SC-01 rule: accepted operator, or contact-attempt result including no response | Consume UTXO-01 and create UTXO-02 atomically | JSON 02/contact result; OTS-02 |
| T-CALL-03 Begin/record initial protocol and development | CONTACT_ACCEPTED | DEVELOPMENT | Same assigned operator establishes contact and performs the initial protocol | UTXO-02 remains active; append events only | OTS-02 commits acceptance plus initial protocol; status COMPLETED or ACCEPTED_PROTOCOL_INCOMPLETE |
| T-CALL-04 Close before operator acceptance | RECEIVED | CLOSED | Authenticated disconnect/terminal event | Consume UTXO-01; create UTXO-03; no UTXO-02 | OTS-02 NOT_REACHED; OTS-03 closure |
| T-CALL-05 Close after acceptance but before initial protocol completion | CONTACT_ACCEPTED | CLOSED | Authenticated disconnect/terminal event | Consume UTXO-02; create UTXO-03 | OTS-02 ACCEPTED_PROTOCOL_INCOMPLETE; OTS-03 closure |
| T-CALL-06 Close after development | DEVELOPMENT | CLOSED | Authorized closure event / authenticated disconnect | Consume UTXO-02; create UTXO-03 | OTS-03 closure |
| T-CALL-07 Record exception | Any nonterminal | Same operational state + exception record | Event is authenticated or explicitly marked unverified | No automatic call UTXO | Append exception event |
| T-CALL-08 Add correction | Any state, including closed | Same state + linked correction | Authorized correction procedure; original evidence immutable | No replacement or resurrection of old UTXO | Addendum linked to original hashes |

The communication disconnect is the terminal trigger for UTXO-03. Closure of the telephone communication is not closure of the CAD incident or emergency response.

### 3.3 Call state invariants

1. One CALL_ID identifies one incoming call lifecycle.
2. UTXO-01 is created at most once for that CALL_ID.
3. The contact-outcome transition consumes UTXO-01 at most once under the LAEV-approved SC-01 rule.
4. UTXO-02 issuance follows the LAEV-approved SC-01 rule: accepted operator only (Option A), or recorded contact-attempt outcome including NO_RESPONSE (Option B). The output must never imply a human operator responded when none did.
5. OTS-02 records the operator acceptance and initial-protocol phase. It may be COMPLETED, ACCEPTED_PROTOCOL_INCOMPLETE or NOT_REACHED depending on the events that actually occurred.
6. Every communication disconnect produces exactly one UTXO-03 closure output.
7. UTXO-03 is unique and terminal; a closed call cannot be reactivated.
8. Dialogue, location updates, dispatch references and other intermediate events append to the call log and do not create extra call UTXOs.
9. No OTS submission or confirmation is a precondition for any call transition.
10. The call lifecycle cannot make an operator AVAILABLE.

## 4. Machine B — Agent availability

### 4.1 States

| State ID | State | Meaning | Has spendable AVAILABLE output |
|---|---|---|---|
| AGENT-UNKNOWN | UNKNOWN_PENDING | Institutional state cannot be established or is stale | No |
| AGENT-AVAILABLE | AVAILABLE | Operator explicitly selected ONLINE and institution confirms readiness | Yes, exactly one |
| AGENT-RESERVED | RESERVED_ASSIGNED | One assignment reserved the available output | No |
| AGENT-ACCEPTED | ACCEPTED | Authorized operator accepted the assigned call/task | No |
| AGENT-OCCUPIED | OCCUPIED | Operator is handling a call | No |
| AGENT-RELEASE-PENDING | RELEASE_PENDING | Call ended but institution/operator release conditions are not complete | No |
| AGENT-PAUSED | PAUSED_UNAVAILABLE | Operator or institution has paused availability | No |
| AGENT-OFFLINE | OFFLINE | Operator explicitly unavailable, signed out or institutionally ineligible | No |

### 4.2 Valid transitions

| Transition | From | To | Required authority/condition | Availability UTXO effect |
|---|---|---|---|---|
| T-AGENT-01 Set online | OFFLINE / PAUSED / UNKNOWN | AVAILABLE | Explicit operator ONLINE action plus institutional readiness confirmation | Create one fresh AVAILABLE output |
| T-AGENT-02 Reserve assignment | AVAILABLE | RESERVED_ASSIGNED | Institution assigns one unique call/task to this operator | Consume AVAILABLE output once |
| T-AGENT-03 Accept assignment | RESERVED_ASSIGNED | ACCEPTED | Authorized operator acknowledges assignment | No AVAILABLE output |
| T-AGENT-04 Begin handling | ACCEPTED | OCCUPIED | Institution confirms handling has begun | No AVAILABLE output |
| T-AGENT-05 End handling | OCCUPIED | RELEASE_PENDING | Communication ends or task release requested | No AVAILABLE output yet |
| T-AGENT-06 Release online | RELEASE_PENDING | AVAILABLE | Operator chooses ONLINE and institution confirms eligibility/readiness | Create a fresh AVAILABLE output |
| T-AGENT-07 Release offline | RELEASE_PENDING | OFFLINE | Operator chooses OFFLINE or institution marks unavailable | No AVAILABLE output |
| T-AGENT-08 Pause | AVAILABLE / RELEASE_PENDING | PAUSED_UNAVAILABLE | Authorized pause event; if AVAILABLE, consume/revoke that output atomically | No AVAILABLE output |
| T-AGENT-09 Mark unknown | Any state | UNKNOWN_PENDING | Stale heartbeat, lost connectivity, contradictory status or failed recovery | No AVAILABLE output; quarantine for new ERX assignments |
| T-AGENT-10 Restore known status | UNKNOWN_PENDING | AVAILABLE / OFFLINE / PAUSED | Fresh authoritative institutional reconciliation; AVAILABLE requires new explicit ONLINE + readiness | Create a new output only if eligible; never restore an old output |

### 4.3 Agent invariants

1. AGENT_ID is stable; each availability output is unique and single-use.
2. At most one unconsumed AVAILABLE output may exist per agent.
3. A single availability output cannot authorize two simultaneous assignments.
4. Assignment consumes the AVAILABLE output atomically with recording the assignment.
5. ONLINE without institutional readiness does not create AVAILABLE.
6. BUSY, PAUSED, OFFLINE, signed-out, stale or UNKNOWN means no AVAILABLE output.
7. Closing a call does not automatically create availability.
8. A new AVAILABLE output requires explicit release/ONLINE plus institutional readiness.
9. Agent availability is not a call-stage UTXO and is not counted in the call's three OTS commitments.
10. Recovery must not resurrect a consumed availability output or an assignment already made.

## 5. Relationship between the machines

The machines communicate only through explicit references and authorized events:

- A call assignment references CALL_ID and SESSION_ID and consumes the operator's availability output.
- The operator identity in the call protocol references AGENT_ID.
- UTXO-03 closes the communication; it does not release the agent.
- The agent remains OCCUPIED or RELEASE_PENDING until the institution and operator complete the separate availability transition.
- A call may be CLOSED while the CAD incident remains open.
- A call can be handled without ERX if institutional fallback is active; such handling must not be falsely represented as an ERX-authorized transition.

## 6. Open normative issue — SC-01

The source documents conflict on whether UTXO-02 is created only after an identified operator accepts the call, or after any completed contact-attempt outcome including NO_RESPONSE. See ERX-SOURCE-CONFLICTS-001. The state machine's contact-outcome transition remains conditional on LAEV's decision. No fourth call UTXO is introduced.

## 7. Traceability

- ERX-ROADMAP-001 v1.0 — Phase 1 sections 1.2–1.5.
- ERX-WP-PHASE-1-001 v1.0.0 — WP-1.2.
- ERX-ADR-001 — three call UTXO stages and early-disconnect closure.
- ERX-ADR-002 — independent agent availability.
- ERX-ADR-003 — three phase manifests and asynchronous OTS.
- ERX-ADR-006 — atomicity, idempotency, append-only history and recovery.
- ERX-ADR-008 — local institutional authority boundary.
- UTXO-911-001 v1.0, ERX-ATLAS-001 v1.1 and the controlling WP-0.8 clarification.

## 8. Acceptance status

WP-1.2 remains DRAFT / REVIEW REQUIRED. The two independent machines are drafted; SC-01 and the retry/rerouting consequences remain open for LAEV.

---
End of ERX-STATE-MACHINES-001.
