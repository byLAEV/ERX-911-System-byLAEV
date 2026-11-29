import os
import tempfile
import threading
import unittest

from erx_utxo import ERXUTXOEngine, TransitionError


class UTXOTests(unittest.TestCase):
    def setUp(self):
        self.e = ERXUTXOEngine(allow_unsafe_test_authorizations=True)

    def tearDown(self):
        self.e.close()

    def incoming(self, call_id="call-1", event_id="receive-1"):
        return self.e.receive_call(
            event_id=event_id, call_id=call_id, endpoint_id="911-main",
            destination_id="center-A", endpoint_authorized=True,
            destination_authorized=True,
        )

    def accepted(self, call_id="call-1", event_id="accept-1", incoming=None):
        incoming = incoming or self.incoming(call_id)
        return self.e.accept_transfer(
            event_id=event_id, call_id=call_id, previous=incoming["utxo"],
            destination_acceptance_authorized=True,
            payload={"route_id": "regional-route-A"},
        )

    def protocol(self, call_id="call-1", event_id="protocol-1"):
        return self.e.complete_operator_protocol(
            event_id=event_id, call_id=call_id, actor_id="operator-7",
            actor_authorized=True, operator_name="Operator Seven",
            protocol_id="911-INITIAL-01", greeting_completed=True,
            intake_started=True,
        )

    def test_production_mode_fails_closed_without_cryptographic_authority(self):
        production = ERXUTXOEngine()
        try:
            with self.assertRaises(TransitionError):
                production.receive_call(
                    event_id="no-auth", call_id="no-auth-call",
                    endpoint_id="endpoint", destination_id="center",
                    endpoint_authorized=True, destination_authorized=True,
                )
            self.assertEqual([], production.call_utxos("no-auth-call"))
        finally:
            production.close()

    def test_three_utxo_three_ots_complete_call_lifecycle(self):
        one = self.incoming()
        accepted = self.accepted(incoming=one)
        two = self.protocol()
        self.e.append_call_event(
            call_id="call-1", event_id="dialogue-1",
            event_type="CALLER_DECLARATION",
            payload={"record_ref": "protected-record-1"},
        )
        self.e.append_call_event(
            call_id="call-1", event_id="location-1",
            event_type="LOCATION_CONFIRMED",
            payload={"location_ref": "protected-location-1"},
        )
        three = self.e.close_call(
            event_id="close-1", call_id="call-1", previous=two["utxo"],
            actor_id="operator-7", actor_authorized=True,
            closure_event="OPERATOR_ENDED_CALL",
        )
        self.assertTrue(accepted["consumed"])
        self.assertEqual([1, 2, 3], [x["phase"] for x in self.e.call_utxos("call-1")])
        self.assertEqual([1, 2, 3], [x["phase"] for x in self.e.ots_status("call-1")])
        self.assertEqual(["PENDING"] * 3, [x["status"] for x in self.e.ots_status("call-1")])
        self.assertTrue(self.e.call_utxos("call-1")[0]["spent_by"])
        self.assertTrue(self.e.call_utxos("call-1")[1]["spent_by"])
        self.assertIsNone(self.e.call_utxos("call-1")[2]["spent_by"])
        self.assertEqual(6, len(self.e.call_events("call-1")))
        self.assertEqual(3, three["phase"])
        self.assertEqual("COMPLETED", __import__("json").loads(self.e.ots_status("call-1")[1]["manifest_json"])["state"])

    def test_ots01_is_queued_only_after_final_transfer_outcome(self):
        self.incoming()
        self.assertEqual([], self.e.ots_status("call-1"))
        self.accepted()
        ots = self.e.ots_status("call-1")
        self.assertEqual([1], [x["phase"] for x in ots])
        self.assertEqual("TRANSFER_ACCEPTED", __import__("json").loads(ots[0]["manifest_json"])["state"])

    def test_transfer_requires_authorized_destination_acceptance(self):
        one = self.incoming()
        with self.assertRaises(TransitionError):
            self.e.accept_transfer(
                event_id="accept-denied", call_id="call-1",
                previous=one["utxo"],
                destination_acceptance_authorized=False,
            )
        self.assertIsNone(self.e.call_utxos("call-1")[0]["spent_by"])
        self.assertEqual([], self.e.ots_status("call-1"))

    def test_operator_protocol_requires_transfer_and_required_steps(self):
        self.incoming()
        with self.assertRaises(TransitionError):
            self.protocol()
        self.accepted()
        with self.assertRaises(TransitionError):
            self.e.complete_operator_protocol(
                event_id="bad-protocol", call_id="call-1", actor_id="operator-7",
                actor_authorized=True, operator_name="Operator Seven",
                protocol_id="911-INITIAL-01", greeting_completed=False,
                intake_started=True,
            )

    def test_operator_protocol_requires_real_operator_authorization(self):
        self.accepted()
        with self.assertRaises(TransitionError):
            self.e.complete_operator_protocol(
                event_id="unauthorized", call_id="call-1", actor_id="fake",
                actor_authorized=False, operator_name="Fake",
                protocol_id="911-INITIAL-01", greeting_completed=True,
                intake_started=True,
            )

    def test_disconnect_before_transfer_acceptance_consumes_pending_request(self):
        one = self.incoming()
        result = self.e.close_call(
            event_id="disconnect-before-transfer", call_id="call-1",
            previous=None, actor_id="911-ingress", actor_authorized=True,
            closure_event="DEVICE_DISCONNECTED_BEFORE_REGIONAL_ACCEPTANCE",
        )
        self.assertEqual("RECEIVED_NOT_TRANSFERRED", result["phase_01"])
        self.assertEqual("NOT_REACHED", result["phase_02"])
        self.assertEqual([1, 3], [x["phase"] for x in self.e.call_utxos("call-1")])
        self.assertTrue(self.e.call_utxos("call-1")[0]["spent_by"])
        ots = self.e.ots_status("call-1")
        self.assertEqual([1, 2, 3], [x["phase"] for x in ots])
        self.assertEqual("TRANSFER_FAILED_FINAL", __import__("json").loads(ots[0]["manifest_json"])["state"])
        self.assertEqual("FAILED", __import__("json").loads(ots[0]["manifest_json"])["transfer_state"])
        self.assertEqual("NOT_REACHED", __import__("json").loads(ots[1]["manifest_json"])["state"])
        self.assertEqual("RECEIVED_NOT_TRANSFERRED", __import__("json").loads(ots[2]["manifest_json"])["phase_01"])
        with self.assertRaises(TransitionError):
            self.e.accept_transfer(
                event_id="replay-after-disconnect", call_id="call-1",
                previous=one["utxo"], destination_acceptance_authorized=True,
            )

    def test_early_disconnect_closes_without_fabricating_phase_two_utxo(self):
        self.accepted()
        result = self.e.close_call(
            event_id="early-close", call_id="call-1", previous=None,
            actor_id="911-center", actor_authorized=True,
            closure_event="DEVICE_DISCONNECTED_BEFORE_OPERATOR_ANSWER",
        )
        self.assertEqual("NOT_REACHED", result["phase_02"])
        self.assertEqual([1, 3], [x["phase"] for x in self.e.call_utxos("call-1")])
        ots = self.e.ots_status("call-1")
        self.assertEqual([1, 2, 3], [x["phase"] for x in ots])
        self.assertEqual("NOT_REACHED", __import__("json").loads(ots[1]["manifest_json"])["state"])
        self.assertEqual("NOT_REACHED", __import__("json").loads(ots[2]["manifest_json"])["phase_02"])
        self.assertIsNone(self.e.call_utxos("call-1")[-1]["spent_by"])

    def test_early_disconnect_rejects_fabricated_phase_two_outpoint(self):
        self.accepted()
        with self.assertRaises(TransitionError):
            self.e.close_call(
                event_id="bad-early-close", call_id="call-1",
                previous={"txid": "fake", "vout": 0},
                actor_id="911-center", actor_authorized=True,
                closure_event="DEVICE_DISCONNECTED",
            )

    def test_closure_after_protocol_consumes_phase_two_utxo(self):
        self.accepted()
        two = self.protocol()
        result = self.e.close_call(
            event_id="normal-close", call_id="call-1", previous=two["utxo"],
            actor_id="operator-7", actor_authorized=True,
            closure_event="OPERATOR_ENDED_CALL",
        )
        self.assertEqual("COMPLETED", result["phase_02"])
        self.assertEqual([1, 2, 3], [x["phase"] for x in self.e.call_utxos("call-1")])
        self.assertEqual([1, 2, 3], [x["phase"] for x in self.e.ots_status("call-1")])

    def test_idempotent_receive_and_transfer(self):
        one = self.incoming()
        self.assertEqual(one, self.incoming())
        a = self.accepted(incoming=one)
        self.assertEqual(a, self.accepted(incoming=one))
        self.assertEqual(1, len(self.e.ots_status("call-1")))

    def test_event_id_collision_with_different_payload_rejected(self):
        self.incoming()
        with self.assertRaises(TransitionError):
            self.e.receive_call(
                event_id="receive-1", call_id="call-1", endpoint_id="fake",
                destination_id="center-A", endpoint_authorized=True,
                destination_authorized=True,
            )

    def test_event_id_collision_between_log_events_rejected(self):
        self.incoming()
        self.e.append_call_event(
            call_id="call-1", event_id="loc-1", event_type="LOCATION",
            payload={"value": "A"},
        )
        with self.assertRaises(TransitionError):
            self.e.append_call_event(
                call_id="call-1", event_id="loc-1", event_type="LOCATION",
                payload={"value": "B"},
            )

    def test_double_spend_of_incoming_utxo_rejected(self):
        one = self.incoming()
        self.accepted(incoming=one)
        with self.assertRaises(TransitionError):
            self.e.accept_transfer(
                event_id="accept-again", call_id="call-1",
                previous=one["utxo"],
                destination_acceptance_authorized=True,
            )

    def test_cross_call_outpoint_substitution_rejected(self):
        one = self.incoming()
        self.incoming(call_id="call-2", event_id="receive-2")
        forged = dict(one["utxo"], call_id="call-2", phase=1)
        with self.assertRaises(TransitionError):
            self.e.accept_transfer(
                event_id="cross-call", call_id="call-2", previous=forged,
                destination_acceptance_authorized=True,
            )

    def test_wrong_phase_reference_rejected(self):
        one = self.incoming()
        self.accepted(incoming=one)
        two = self.protocol()
        with self.assertRaises(TransitionError):
            self.e.close_call(
                event_id="wrong-phase", call_id="call-1",
                previous=one["utxo"], actor_id="operator-7",
                actor_authorized=True, closure_event="END",
            )

    def test_concurrent_transfer_has_one_winner(self):
        one = self.incoming()
        barrier = threading.Barrier(2)
        outcomes = []

        def attempt(index):
            barrier.wait()
            try:
                self.e.accept_transfer(
                    event_id=f"accept-{index}", call_id="call-1",
                    previous=one["utxo"],
                    destination_acceptance_authorized=True,
                )
                outcomes.append("accepted")
            except TransitionError:
                outcomes.append("rejected")

        workers = [threading.Thread(target=attempt, args=(i,)) for i in range(2)]
        for worker in workers:
            worker.start()
        for worker in workers:
            worker.join()
        self.assertCountEqual(["accepted", "rejected"], outcomes)
        self.assertEqual(1, len(self.e.ots_status("call-1")))

    def test_two_database_connections_cannot_double_spend(self):
        with tempfile.TemporaryDirectory() as directory:
            path = os.path.join(directory, "shared.sqlite")
            first = ERXUTXOEngine(path, allow_unsafe_test_authorizations=True)
            second = ERXUTXOEngine(path, allow_unsafe_test_authorizations=True)
            try:
                one = first.receive_call(
                    event_id="shared-receive", call_id="shared-call",
                    endpoint_id="911-main", destination_id="center-A",
                    endpoint_authorized=True, destination_authorized=True,
                )
                barrier = threading.Barrier(2)
                outcomes = []

                def attempt(engine, event_id):
                    barrier.wait()
                    try:
                        engine.accept_transfer(
                            event_id=event_id, call_id="shared-call",
                            previous=one["utxo"],
                            destination_acceptance_authorized=True,
                        )
                        outcomes.append("accepted")
                    except TransitionError:
                        outcomes.append("rejected")

                workers = [
                    threading.Thread(target=attempt, args=(first, "shared-accept-A")),
                    threading.Thread(target=attempt, args=(second, "shared-accept-B")),
                ]
                for worker in workers:
                    worker.start()
                for worker in workers:
                    worker.join()
                self.assertCountEqual(["accepted", "rejected"], outcomes)
                self.assertEqual(1, len(first.ots_status("shared-call")))
            finally:
                first.close()
                second.close()

    def test_dialogue_location_events_do_not_create_extra_utxos_or_ots(self):
        self.incoming()
        self.e.append_call_event(
            call_id="call-1", event_id="location-1",
            event_type="LOCATION_UPDATE", payload={"ref": "private-location"},
        )
        self.assertEqual(1, len(self.e.call_utxos("call-1")))
        self.assertEqual(0, len(self.e.ots_status("call-1")))
        self.accepted()
        self.assertEqual(1, len(self.e.ots_status("call-1")))
        self.assertEqual(1, len(self.e.call_utxos("call-1")))

    def test_call_log_is_immutable_after_closure(self):
        self.accepted()
        two = self.protocol()
        self.e.close_call(
            event_id="close-final", call_id="call-1", previous=two["utxo"],
            actor_id="operator-7", actor_authorized=True,
            closure_event="OPERATOR_ENDED_CALL",
        )
        with self.assertRaises(TransitionError):
            self.e.append_call_event(
                call_id="call-1", event_id="late-event",
                event_type="LATE_DIALOGUE", payload={"ref": "late"},
            )

    def test_operation_event_id_cannot_be_reused_by_log_event(self):
        self.incoming()
        with self.assertRaises(TransitionError):
            self.e.append_call_event(
                call_id="call-1", event_id="receive-1",
                event_type="FAKE_DUPLICATE", payload={},
            )

    def test_ots_outage_state_does_not_block_call_progress(self):
        self.incoming()
        self.accepted()
        self.protocol()
        self.assertEqual("PENDING", self.e.ots_status("call-1")[0]["status"])
        self.assertEqual(2, len(self.e.call_utxos("call-1")))

    def test_agent_online_requires_institutional_readiness(self):
        result = self.e.set_agent_availability(
            agent_id="operator-7", online=True,
            institution_confirmed_ready=False,
        )
        self.assertEqual("OFFLINE", result["status"])
        self.assertIsNone(result["utxo"])

    def test_agent_availability_utxo_is_separate_and_single_use(self):
        available = self.e.set_agent_availability(
            agent_id="operator-7", online=True,
            institution_confirmed_ready=True,
        )
        self.assertEqual("AVAILABLE", available["status"])
        assigned = self.e.assign_agent(
            agent_id="operator-7", assignment_id="assign-1",
        )
        self.assertEqual("BUSY", assigned["status"])
        with self.assertRaises(TransitionError):
            self.e.assign_agent(agent_id="operator-7", assignment_id="assign-2")

    def test_assignment_id_cannot_be_reused_for_another_agent(self):
        self.e.set_agent_availability(
            agent_id="operator-A", online=True,
            institution_confirmed_ready=True,
        )
        self.e.set_agent_availability(
            agent_id="operator-B", online=True,
            institution_confirmed_ready=True,
        )
        self.e.assign_agent(agent_id="operator-A", assignment_id="assignment-1")
        with self.assertRaises(TransitionError):
            self.e.assign_agent(agent_id="operator-B", assignment_id="assignment-1")

    def test_persistent_database_reopens_with_spent_state(self):
        with tempfile.TemporaryDirectory() as directory:
            path = os.path.join(directory, "erx.sqlite")
            first = ERXUTXOEngine(path, allow_unsafe_test_authorizations=True)
            one = first.receive_call(
                event_id="receive-persist", call_id="persisted",
                endpoint_id="911-main", destination_id="center-A",
                endpoint_authorized=True, destination_authorized=True,
            )
            first.accept_transfer(
                event_id="accept-persist", call_id="persisted",
                previous=one["utxo"], destination_acceptance_authorized=True,
            )
            first.close()
            second = ERXUTXOEngine(path, allow_unsafe_test_authorizations=True)
            try:
                self.assertTrue(second.call_utxos("persisted")[0]["spent_by"])
                self.assertEqual([1], [x["phase"] for x in second.ots_status("persisted")])
                with self.assertRaises(TransitionError):
                    second.accept_transfer(
                        event_id="replay-after-restart", call_id="persisted",
                        previous=one["utxo"], destination_acceptance_authorized=True,
                    )
            finally:
                second.close()


    def test_closed_call_rejects_new_close_event_without_mutation(self):
        self.accepted()
        two = self.protocol()
        self.e.close_call(
            event_id="close-once", call_id="call-1", previous=two["utxo"],
            actor_id="operator-7", actor_authorized=True,
            closure_event="OPERATOR_ENDED_CALL",
        )
        before_events = self.e.call_events("call-1")
        before_utxos = self.e.call_utxos("call-1")
        before_ots = self.e.ots_status("call-1")
        with self.assertRaisesRegex(TransitionError, "already terminally closed"):
            self.e.close_call(
                event_id="close-again", call_id="call-1",
                previous=two["utxo"], actor_id="operator-7",
                actor_authorized=True, closure_event="SECOND_CLOSE",
            )
        self.assertEqual(before_events, self.e.call_events("call-1"))
        self.assertEqual(before_utxos, self.e.call_utxos("call-1"))
        self.assertEqual(before_ots, self.e.ots_status("call-1"))

    def test_busy_agent_cannot_be_made_available_again(self):
        self.e.set_agent_availability(
            agent_id="operator-7", online=True,
            institution_confirmed_ready=True,
        )
        self.e.assign_agent(agent_id="operator-7", assignment_id="assign-once")
        with self.assertRaisesRegex(TransitionError, "BUSY agent"):
            self.e.set_agent_availability(
                agent_id="operator-7", online=True,
                institution_confirmed_ready=True,
            )
        with self.assertRaises(TransitionError):
            self.e.assign_agent(agent_id="operator-7", assignment_id="assign-twice")

    def test_concurrent_agent_assignment_has_one_winner(self):
        self.e.set_agent_availability(
            agent_id="operator-7", online=True,
            institution_confirmed_ready=True,
        )
        barrier = threading.Barrier(8)
        outcomes = []
        lock = threading.Lock()
        def attempt(index):
            barrier.wait()
            try:
                self.e.assign_agent(
                    agent_id="operator-7", assignment_id=f"parallel-{index}"
                )
                result = "accepted"
            except TransitionError:
                result = "rejected"
            with lock:
                outcomes.append(result)
        workers = [threading.Thread(target=attempt, args=(i,)) for i in range(8)]
        for worker in workers:
            worker.start()
        for worker in workers:
            worker.join(timeout=10)
        self.assertTrue(all(not worker.is_alive() for worker in workers))
        self.assertEqual(1, outcomes.count("accepted"))
        self.assertEqual(7, outcomes.count("rejected"))

    def test_payload_cannot_override_operator_authority_fields(self):
        self.accepted()
        self.e.complete_operator_protocol(
            event_id="safe-payload", call_id="call-1", actor_id="real-operator",
            actor_authorized=True, operator_name="Verified Operator",
            protocol_id="911-INITIAL-01", greeting_completed=True,
            intake_started=True,
            payload={"actor_id": "attacker", "protocol_id": "FAKE"},
        )
        import json
        stored = json.loads(self.e.call_events("call-1")[-1]["payload"])
        self.assertEqual("real-operator", stored["actor_id"])
        self.assertEqual("911-INITIAL-01", stored["protocol_id"])

    def test_payload_cannot_override_closure_authority_fields(self):
        self.accepted()
        two = self.protocol()
        self.e.close_call(
            event_id="safe-close", call_id="call-1", previous=two["utxo"],
            actor_id="real-operator", actor_authorized=True,
            closure_event="OPERATOR_ENDED_CALL",
            payload={"actor_id": "attacker", "closure_event": "FAKE"},
        )
        import json
        stored = json.loads(self.e.call_events("call-1")[-1]["payload"])
        self.assertEqual("real-operator", stored["actor_id"])
        self.assertEqual("OPERATOR_ENDED_CALL", stored["closure_event"])


    def test_ots01_commits_only_after_successful_transfer_outcome(self):
        one = self.incoming()
        self.assertEqual([], self.e.ots_status("call-1"))
        accepted = self.accepted(incoming=one)
        status = self.e.ots_status("call-1")
        self.assertEqual(1, len(status))
        self.assertEqual("PENDING", status[0]["status"])
        import json
        manifest = json.loads(status[0]["manifest_json"])
        self.assertEqual("ACCEPTED", manifest["transfer_state"])
        self.assertEqual(accepted["event"]["event_hash"], manifest["acceptance_event"]["event_hash"])

    def test_ots01_commits_final_failed_transfer_without_fabricating_success(self):
        one = self.incoming()
        result = self.e.finalize_transfer_failure(
            event_id="fail-final", call_id="call-1", previous=one["utxo"],
            reason_code="DESTINATION_UNAVAILABLE",
            payload={"fallback_reference": "institutional-fallback-001"},
        )
        status = self.e.ots_status("call-1")
        self.assertEqual(1, len(status))
        import json
        manifest = json.loads(status[0]["manifest_json"])
        self.assertEqual("FAILED", manifest["transfer_state"])
        self.assertEqual("TRANSFER_FAILED_FINAL", manifest["state"])
        self.assertTrue(self.e.call_utxos("call-1")[0]["spent_by"])
        self.assertEqual("TRANSFER_FAILED_FINAL", result["state"])
        with self.assertRaises(TransitionError):
            self.e.accept_transfer(
                event_id="accept-after-final-failure", call_id="call-1",
                previous=one["utxo"], destination_acceptance_authorized=True,
            )

    def test_ots01_manifest_is_stable_on_idempotent_accept_retry(self):
        one = self.incoming()
        first = self.accepted(incoming=one)
        second = self.e.accept_transfer(
            event_id="accept-1", call_id="call-1", previous=one["utxo"],
            destination_acceptance_authorized=True,
            payload={"route_id": "regional-route-A"},
        )
        self.assertEqual(first, second)
        self.assertEqual(1, len(self.e.ots_status("call-1")))


    def test_ots01_and_transfer_authority_fields_cannot_be_overridden(self):
        one = self.e.receive_call(
            event_id="protected-ingress", call_id="protected-call",
            endpoint_id="official-endpoint", destination_id="official-destination",
            endpoint_authorized=True, destination_authorized=True,
            payload={"endpoint_id": "attacker-endpoint",
                     "destination_id": "attacker-destination"},
        )
        self.assertEqual([], self.e.ots_status("protected-call"))
        accepted = self.e.accept_transfer(
            event_id="protected-accept", call_id="protected-call",
            previous=one["utxo"], destination_acceptance_authorized=True,
            payload={"destination_acceptance": "FORGED"},
        )
        import json
        ingress = json.loads(self.e.call_events("protected-call")[0]["payload"])
        acceptance = json.loads(self.e.call_events("protected-call")[1]["payload"])
        self.assertEqual("official-endpoint", ingress["endpoint_id"])
        self.assertEqual("official-destination", ingress["destination_id"])
        self.assertEqual("AUTHENTICATED", acceptance["destination_acceptance"])
        manifest = json.loads(self.e.ots_status("protected-call")[0]["manifest_json"])
        self.assertEqual("ACCEPTED", manifest["transfer_state"])
        self.assertEqual(accepted["event"]["event_hash"], manifest["acceptance_event"]["event_hash"])

if __name__ == "__main__":
    unittest.main()
