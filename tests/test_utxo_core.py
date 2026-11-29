import threading, unittest
from erx_utxo import ERXUTXOEngine, TransitionError
class UTXOTests(unittest.TestCase):
 def setUp(self): self.e=ERXUTXOEngine()
 def tearDown(self): self.e.close()
 def start(self): return self.e.receive_call(event_id="receive-1",call_id="call-1",endpoint_id="911-main",destination_id="center-A",endpoint_authorized=True,destination_authorized=True)
 def test_three_phase_lifecycle_and_three_ots(self):
  a=self.start(); b=self.e.advance_call(event_id="protocol-1",call_id="call-1",previous=a["utxo"],next_phase=2,actor_id="operator-7",actor_authorized=True)
  self.e.append_call_event(call_id="call-1",event_id="dialogue-1",event_type="CALLER_DECLARATION",payload={"record_ref":"private-1"})
  self.e.advance_call(event_id="close-1",call_id="call-1",previous=b["utxo"],next_phase=3,actor_id="operator-7",actor_authorized=True)
  self.assertEqual([1,2,3],[x["phase"] for x in self.e.call_utxos("call-1")]); self.assertEqual([1,2,3],[x["phase"] for x in self.e.ots_status("call-1")]); self.assertEqual(4,len(self.e.call_events("call-1")))
 def test_idempotent_retry(self): self.assertEqual(self.start(),self.start()); self.assertEqual(1,len(self.e.call_utxos("call-1")))
 def test_event_id_payload_collision_rejected(self):
  self.start()
  with self.assertRaises(TransitionError): self.e.receive_call(event_id="receive-1",call_id="call-1",endpoint_id="fake",destination_id="center-A",endpoint_authorized=True,destination_authorized=True)
 def test_unauthorized_endpoint_rejected(self):
  with self.assertRaises(TransitionError): self.e.receive_call(event_id="x",call_id="c",endpoint_id="fake",destination_id="x",endpoint_authorized=False,destination_authorized=True)
 def test_cannot_spend_another_calls_output_by_spoofing_reference(self):
  a=self.start()
  self.e.receive_call(event_id="receive-2",call_id="call-2",endpoint_id="911-main",destination_id="center-A",endpoint_authorized=True,destination_authorized=True)
  forged={"txid":a["utxo"]["txid"],"vout":0,"call_id":"call-2","phase":1}
  with self.assertRaises(TransitionError): self.e.advance_call(event_id="cross-call",call_id="call-2",previous=forged,next_phase=2,actor_id="op",actor_authorized=True)
 def test_double_spend_rejected(self):
  a=self.start(); self.e.advance_call(event_id="p1",call_id="call-1",previous=a["utxo"],next_phase=2,actor_id="op",actor_authorized=True)
  with self.assertRaises(TransitionError): self.e.advance_call(event_id="p2",call_id="call-1",previous=a["utxo"],next_phase=2,actor_id="op",actor_authorized=True)
 def test_concurrent_spend_one_winner(self):
  a=self.start(); results=[]; barrier=threading.Barrier(2)
  def go(i):
   barrier.wait()
   try: self.e.advance_call(event_id=f"p{i}",call_id="call-1",previous=a["utxo"],next_phase=2,actor_id="op",actor_authorized=True); results.append("ok")
   except TransitionError: results.append("rejected")
  ts=[threading.Thread(target=go,args=(i,)) for i in range(2)]
  [t.start() for t in ts]; [t.join() for t in ts]; self.assertCountEqual(["ok","rejected"],results)
 def test_dialogue_does_not_mint_utxo_or_ots(self):
  self.start(); self.e.append_call_event(call_id="call-1",event_id="loc-1",event_type="LOCATION_UPDATE",payload={"ref":"location-1"})
  self.assertEqual(1,len(self.e.call_utxos("call-1"))); self.assertEqual(1,len(self.e.ots_status("call-1")))
 def test_ots_pending_does_not_block(self): self.assertEqual("PENDING",self.start()["ots"]["status"])
 def test_agent_availability_separate_and_single_use(self):
  x=self.e.set_agent_availability(agent_id="op",online=True,institution_confirmed_ready=False); self.assertEqual("UNAVAILABLE",x["status"])
  self.e.set_agent_availability(agent_id="op",online=True,institution_confirmed_ready=True); self.e.assign_agent(agent_id="op",assignment_id="assign-1")
  with self.assertRaises(TransitionError): self.e.assign_agent(agent_id="op",assignment_id="assign-2")
if __name__=="__main__": unittest.main()
