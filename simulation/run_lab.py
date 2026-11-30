"""Run a complete synthetic 911 call through the existing ERX UTXO engine."""
from __future__ import annotations
import json
from erx_utxo import ERXUTXOEngine


def run_scenario(database: str = ":memory:") -> dict:
    engine = ERXUTXOEngine(database, allow_unsafe_test_authorizations=True)
    try:
        incoming = engine.receive_call(
            event_id="lab-call-001-received", call_id="LAB-CALL-001",
            endpoint_id="SIMULATED-911-INGRESS",
            destination_id="SIMULATED-CENTER-A",
            endpoint_authorized=True, destination_authorized=True,
            payload={"environment": "SYNTHETIC", "scenario": "NORMAL_CALL"},
        )
        accepted = engine.accept_transfer(
            event_id="lab-call-001-accepted", call_id="LAB-CALL-001",
            previous=incoming["utxo"],
            destination_acceptance_authorized=True,
            payload={"route_id": "SIMULATED-ROUTE-A"},
        )
        operator = engine.complete_operator_protocol(
            event_id="lab-call-001-protocol", call_id="LAB-CALL-001",
            actor_id="SIMULATED-OPERATOR-7", actor_authorized=True,
            operator_name="Synthetic Operator 7",
            protocol_id="SIMULATED-911-INITIAL-01",
            greeting_completed=True, intake_started=True,
        )
        # A synthetic caller/device location sample is an observation, not an
        # institutionally verified location assertion. Keep it non-authoritative.
        engine.append_call_event(
            call_id="LAB-CALL-001", event_id="lab-call-001-location",
            event_type="LOCATION_OBSERVATION",
            payload={"location_ref": "SYNTHETIC-LOCATION-ONLY"},
        )
        engine.append_call_event(
            call_id="LAB-CALL-001", event_id="lab-call-001-dialogue",
            event_type="CALLER_DECLARATION",
            payload={"record_ref": "SYNTHETIC-RECORD-ONLY"},
        )
        closed = engine.close_call(
            event_id="lab-call-001-closed", call_id="LAB-CALL-001",
            previous=operator["utxo"], actor_id="SIMULATED-OPERATOR-7",
            actor_authorized=True,
            closure_event="SIMULATED_OPERATOR_ENDED_CALL",
        )
        utxos = engine.call_utxos("LAB-CALL-001")
        ots = engine.ots_status("LAB-CALL-001")
        return {
            "scenario": "NORMAL_CALL", "call_id": "LAB-CALL-001",
            "transfer_consumed": accepted["consumed"],
            "phases": [x["phase"] for x in utxos],
            "spent": [bool(x["spent_by"]) for x in utxos],
            "ots_phases": [x["phase"] for x in ots],
            "ots_status": [x["status"] for x in ots],
            "event_count": len(engine.call_events("LAB-CALL-001")),
            "final_state": closed["state"], "ots_is_timestamped": False,
            "note": "PENDING means queued only; this lab does not submit to OpenTimestamps.",
        }
    finally:
        engine.close()


if __name__ == "__main__":
    print(json.dumps(run_scenario(), indent=2, ensure_ascii=False))
