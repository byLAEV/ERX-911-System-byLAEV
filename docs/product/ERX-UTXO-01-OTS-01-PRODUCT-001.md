# ERX UTXO-01 + OTS-01 — Product package 0.1.0

**Maintainer:** LAEV / byLAEV  
**Status:** executable reference package; not production-certified  
**Scope:** one incoming 911 transfer authorization and its phase-1 evidence commitment.

## Product boundary

- **UTXO-01** creates one incoming-call authorization and consumes it once when the institutionally authorized destination accepts the transfer.
- **OTS-01** commits to the exact JSON manifest describing that final transfer outcome. The commitment is queued in the same SQLite transaction as the final outcome.
- **Failed final transfer** consumes the pending UTXO-01 into a terminal failure record and seals a FAILED OTS-01 manifest. It does not mean the emergency was handled; the institution's independent fallback procedure remains mandatory.
- **OpenTimestamps** is asynchronous. Submission, confirmation, retry, or outage must never block or alter emergency routing.

The package is a single-authority SQLite reference implementation. The current booleans `endpoint_authorized`, `destination_authorized`, and `destination_acceptance_authorized` are test seams, not production authentication. A deployment must inject institution-approved cryptographic identity, signatures, endpoint trust, destination authorization, key lifecycle, and audit controls.

## Install

Python 3.10+:

```bash
python -m pip install .
python -m unittest discover -s tests -v
```

Optional OpenTimestamps client:

```bash
python -m pip install '.[ots]'
```

## UTXO-01 API

```python
from erx_utxo import ERXUTXOEngine

engine = ERXUTXOEngine("erx.sqlite")
incoming = engine.receive_call(
    event_id="ingress-0001",
    call_id="call-0001",
    endpoint_id="institution-911-ingress",
    destination_id="regional-center-01",
    endpoint_authorized=True,       # replace with institutional verifier
    destination_authorized=True,   # replace with institutional verifier
)
accepted = engine.accept_transfer(
    event_id="transfer-accepted-0001",
    call_id="call-0001",
    previous=incoming["utxo"],
    destination_acceptance_authorized=True,  # replace with signed receipt verifier
    payload={"receipt_ref": "institutional-receipt-0001"},
)
assert accepted["consumed"] is True
assert accepted["ots"]["status"] == "PENDING"
engine.close()
```

For a terminal failed handoff, call `finalize_transfer_failure(..., reason_code=...)`. Do not call it for a transient retryable failure: retain the pending state and use the institution's retry/fallback policy.

## OTS-01

After an accepted or terminally failed transfer, retrieve the manifest using:

```python
rows = engine.ots_status("call-0001")
assert rows[0]["phase"] == 1
assert rows[0]["status"] == "PENDING"
```

Write the exact `manifest_json` bytes to a `.json` file without changing or reformatting it, then:

```bash
erx-ots stamp call-0001-phase-01.json
# Later, when the .ots proof has been upgraded / Bitcoin inclusion is available:
erx-ots verify call-0001-phase-01.json.ots
```

Stamping submits a commitment; it does not guarantee immediate Bitcoin inclusion. Preserve the original manifest, .ots proof, command output, software version and verification result. OTS proves temporal existence of the committed bytes under its verification model; it does not prove caller identity, operator identity, geographic truth, institutional authority, or truth of the transfer record.

## Acceptance tests

The test suite must prove:
1. One accepted transfer consumes UTXO-01 once.
2. A second independent consume/replay is rejected.
3. Same event ID + same request is idempotent; same event ID + changed request is rejected.
4. Concurrent attempts across separate SQLite connections yield at most one accepted transition.
5. Restart does not resurrect the consumed UTXO.
6. OTS-01 is absent before the final transfer outcome and exists once afterward.
7. Accepted and failed final outcomes produce distinct manifests with explicit states.
8. OTS outage does not block the UTXO transition.
9. Manifest bytes are stable and their SHA-256 matches the stored commitment.
10. A real .ots proof can be verified independently when the optional OTS client and Bitcoin anchoring are available.

## Explicit limitations

Not a live 911 integration, not multi-institution consensus, not distributed double-spend prevention across independent databases, not an institutional PKI, and not a certification. Do not route real emergency calls through this prototype.
