import base64, shutil, tempfile, time, unittest
from pathlib import Path
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from erx_utxo.auth import Ed25519AuthorizationVerifier, canonical_claims
from erx_utxo.jti_registry import ReplayDetected, SQLiteJTIReplayRegistry

import multiprocessing

def _consume_in_child(db_path, barrier, queue, claimant):
    registry = SQLiteJTIReplayRegistry(db_path)
    try:
        barrier.wait(timeout=10)
        try:
            registry.consume('institution-A', 'contended-jti', {'claimant': claimant})
            queue.put('ACCEPTED')
        except ReplayDetected:
            queue.put('REJECTED')
    finally:
        registry.close()

class PersistentJTIRegistryTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(); self.root = Path(self.tmp.name)
        self.db = self.root / 'registry.sqlite'; self.witness = self.root / 'external' / 'jti-witness.json'
        self.private = Ed25519PrivateKey.generate()
        self.public = self.private.public_key().public_bytes(encoding=serialization.Encoding.Raw, format=serialization.PublicFormat.Raw)
    def tearDown(self): self.tmp.cleanup()
    def token(self, jti='jti-once'):
        now = int(time.time())
        claims = {'issuer':'institution-A','subject':'operator-A','action':'911:OPERATOR_PROTOCOL','resource':'call-A','issued_at':now-1,'expires_at':now+300,'jti':jti}
        return {'issuer':'institution-A','claims':claims,'signature':base64.b64encode(self.private.sign(canonical_claims(claims))).decode('ascii')}
    def verifier(self, registry): return Ed25519AuthorizationVerifier({'institution-A':self.public}, replay_registry=registry)
    def test_same_signed_authorization_is_rejected_on_second_use(self):
        reg=SQLiteJTIReplayRegistry(str(self.db),witness_file=str(self.witness))
        try:
            v=self.verifier(reg); t=self.token()
            self.assertTrue(v.verify(t,action='911:OPERATOR_PROTOCOL',subject='operator-A',resource='call-A'))
            self.assertFalse(v.verify(t,action='911:OPERATOR_PROTOCOL',subject='operator-A',resource='call-A'))
        finally: reg.close()
    def test_two_independent_connections_share_one_spend_domain(self):
        a=SQLiteJTIReplayRegistry(str(self.db)); b=SQLiteJTIReplayRegistry(str(self.db))
        try:
            t=self.token('shared-jti')
            self.assertTrue(self.verifier(a).verify(t,action='911:OPERATOR_PROTOCOL',subject='operator-A',resource='call-A'))
            self.assertFalse(self.verifier(b).verify(t,action='911:OPERATOR_PROTOCOL',subject='operator-A',resource='call-A'))
        finally: a.close(); b.close()
    def test_two_os_processes_cannot_consume_same_jti(self):
        ctx = multiprocessing.get_context('fork')
        barrier = ctx.Barrier(2); queue = ctx.Queue()
        workers = [ctx.Process(target=_consume_in_child, args=(str(self.db), barrier, queue, n)) for n in (1, 2)]
        for worker in workers: worker.start()
        outcomes = [queue.get(timeout=20) for _ in workers]
        for worker in workers: worker.join(timeout=20)
        self.assertTrue(all(worker.exitcode == 0 for worker in workers))
        self.assertEqual(['ACCEPTED', 'REJECTED'], sorted(outcomes))

    def test_registry_survives_close_and_reopen(self):
        a=SQLiteJTIReplayRegistry(str(self.db),witness_file=str(self.witness)); a.consume('institution-A','persistent-jti',{'jti':'persistent-jti'}); a.close()
        b=SQLiteJTIReplayRegistry(str(self.db),witness_file=str(self.witness))
        try:
            with self.assertRaises(ReplayDetected): b.consume('institution-A','persistent-jti',{'jti':'persistent-jti'})
        finally: b.close()
    def test_old_database_snapshot_is_detected_by_external_witness(self):
        a=SQLiteJTIReplayRegistry(str(self.db),witness_file=str(self.witness)); a.close()
        snapshot=self.root/'old-registry.sqlite'; shutil.copy2(self.db,snapshot)
        b=SQLiteJTIReplayRegistry(str(self.db),witness_file=str(self.witness)); b.consume('institution-A','after-snapshot',{'jti':'after-snapshot'}); b.close()
        shutil.copy2(snapshot,self.db)
        with self.assertRaises(ReplayDetected): SQLiteJTIReplayRegistry(str(self.db),witness_file=str(self.witness))
    def test_malformed_witness_fails_closed(self):
        a=SQLiteJTIReplayRegistry(str(self.db),witness_file=str(self.witness)); a.consume('institution-A','one',{'jti':'one'}); a.close()
        self.witness.write_text('{bad',encoding='utf-8')
        with self.assertRaises(ReplayDetected): SQLiteJTIReplayRegistry(str(self.db),witness_file=str(self.witness))
    def test_exact_idempotent_retry_is_allowed_but_new_operation_is_rejected(self):
        reg=SQLiteJTIReplayRegistry(str(self.db))
        try:
            v=self.verifier(reg); t=self.token('retry-jti')
            args={'action':'911:OPERATOR_PROTOCOL','subject':'operator-A','resource':'call-A'}
            self.assertTrue(v.verify(t,**args,idempotency_key='operation-123'))
            self.assertTrue(v.verify(t,**args,idempotency_key='operation-123'))
            self.assertFalse(v.verify(t,**args,idempotency_key='operation-456'))
        finally: reg.close()
    def test_same_jti_with_different_claims_is_replay(self):
        a=SQLiteJTIReplayRegistry(str(self.db))
        try:
            a.consume('institution-A','global-jti',{'v':1})
            with self.assertRaises(ReplayDetected): a.consume('institution-A','global-jti',{'v':2})
        finally: a.close()

if __name__ == '__main__': unittest.main()