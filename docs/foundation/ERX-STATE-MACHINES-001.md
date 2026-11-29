# ERX-STATE-MACHINES-001 — Call and Agent State Machines

| Field | Value |
|---|---|
| Version | 0.1.0 |
| Status | FOUNDATION SPECIFICATION — DRAFT / LAEV APPROVAL PENDING |
| Phase | 1 |
| Authority | LAEV / byLAEV |
| Date | 2026-11-29 |

## 1. Separation

ERX defines two independent state machines. The call communication lifecycle has exactly three call UTXO stages. Agent availability has separate states and separate UTXO outputs. A call closure does not automatically make an operator available.

## 2. Call communication machine

| State | Meaning | UTXO relation | Permitted next state |
|---|---|---|---|
| RECEIVED | Unique request reached ERX ingress | UTXO-01 created, unspent | ROUTING_PENDING |
| ROUTING_PENDING | Regional location/destination and transfer are being resolved | UTXO-01 remains unspent | TRANSFER_ACCEPTED, TRANSFER_FAILED, TRANSFER_UNKNOWN |
| TRANSFER_ACCEPTED | Authorized destination accepted transfer | UTXO-01 consumed; OTS-01 queued | OPERATOR_PROTOCOL_PENDING |
| TRANSFER_FAILED | Transfer failed; no successful acceptance | UTXO-01 not falsely consumed as success; fallback event recorded | ROUTING_PENDING or INSTITUTIONAL_FALLBACK |
| TRANSFER_UNKNOWN | Acknowledgement missing/ambiguous | No second acceptance allowed until reconciled | TRANSFER_ACCEPTED or TRANSFER_FAILED |
| OPERATOR_PROTOCOL_PENDING | Operator answers and performs prescribed initial introduction | no UTXO-02 until milestones complete | PROTOCOL_COMPLETED |
| PROTOCOL_COMPLETED | Authenticated operator completed introduction and began intake | UTXO-02 created; OTS-02 queued | IN_DIALOGUE |
| IN_DIALOGUE | Caller declaration, location, responses, inputs and dispatch events | no extra call UTXO | CLOSURE_PENDING |
| CLOSURE_PENDING | Operator/system is finalizing terminal communication event | UTXO-02 remains active until atomic closure | CLOSED |
| CLOSED | Conversation ended and closure committed | UTXO-02 consumed; UTXO-03 terminal output created; OTS-03 queued | no reopening |
| INSTITUTIONAL_FALLBACK | ERX/route failure; institution-native 911 path handles emergency | ERX evidence may be incomplete; no false success | reconciliation record only |

The call log spans RECEIVED through CLOSED and is append-only. A CLOSED communication is never reopened by editing prior events. A later correction is a linked supplemental record and does not mutate the original phase manifests.

## 3. Agent availability machine

| State | Meaning | Availability UTXO |
|---|---|---|
| OFFLINE | Operator selected offline | none |
| PAUSED | Operator is paused | none |
| SIGNED_OUT | Institutional session ended | none |
| UNKNOWN | Status cannot be trusted | none |
| AVAILABLE | ONLINE selected and institution confirms readiness | one unspent output |
| ASSIGNED | A call allocation consumes the availability output | consumed |
| BUSY | Operator is handling a call | none |
| RELEASE_PENDING | Call closed; explicit availability choice/readiness pending | none |
| AVAILABLE_AGAIN | Fresh ONLINE choice and readiness confirmation | new output |

## 4. Cross-machine interaction

1. An eligible AVAILABLE output may be consumed once to assign an incoming call.
2. The assignment links AGENT_ID to CALL_ID/SESSION_ID but does not create a fourth call UTXO.
3. Agent state becomes ASSIGNED/BUSY and has no spendable AVAILABLE output.
4. UTXO-03 closes only the communication.
5. The operator then chooses ONLINE or OFFLINE. A new availability output is issued only for ONLINE plus institutional readiness.

## 5. Invariants

- No call stage can mutate agent availability implicitly.
- No agent availability state can substitute for a call UTXO.
- No AVAILABLE output exists for BUSY, OFFLINE, PAUSED, SIGNED_OUT, UNKNOWN or STALE.
- A single availability output can authorize at most one assignment.
- UTXO-03 is terminal for the communication but not the CAD incident.
- OTS status is evidence metadata, not a call or agent state.
- Institutional fallback remains authoritative during ERX failure.

## 6. Approval boundary

State names and transition semantics are proposed for the Foundation Package. LAEV approval is pending; the tables do not authorize live operational use.
