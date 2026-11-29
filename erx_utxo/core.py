"""Minimal ERX UTXO engine, inspired by Bitcoin Core's outpoint/coin model.
Controlled prototype only; SQLite is the single-institution atomicity boundary.
"""
from __future__ import annotations
import hashlib, json, sqlite3, time, uuid, threading
from pathlib import Path
from typing import Any
PHASES={1:"INCOMING_TRANSFER",2:"OPERATOR_PROTOCOL",3:"CONVERSATION_CLOSED"}
class TransitionError(Exception): pass
def canonical_json(value:Any)->bytes:
    return json.dumps(value,sort_keys=True,separators=(",",":"),ensure_ascii=False).encode()
def digest(value:Any)->str: return hashlib.sha256(canonical_json(value)).hexdigest()
class ERXUTXOEngine:
    def __init__(self,database=":memory:"):
        self.db=sqlite3.connect(str(database),isolation_level=None,check_same_thread=False); self.db.row_factory=sqlite3.Row; self._lock=threading.RLock()
        self.db.execute("PRAGMA foreign_keys=ON")
        self.db.executescript("""
        CREATE TABLE IF NOT EXISTS utxos(txid TEXT NOT NULL,output_index INTEGER NOT NULL,call_id TEXT NOT NULL,phase INTEGER NOT NULL,payload TEXT NOT NULL,created_at INTEGER NOT NULL,spent_by TEXT,PRIMARY KEY(txid,output_index));
        CREATE TABLE IF NOT EXISTS operations(event_id TEXT PRIMARY KEY,request_hash TEXT NOT NULL,txid TEXT NOT NULL,result_json TEXT NOT NULL,created_at INTEGER NOT NULL);
        CREATE TABLE IF NOT EXISTS call_events(call_id TEXT NOT NULL,sequence INTEGER NOT NULL,event_id TEXT NOT NULL UNIQUE,event_type TEXT NOT NULL,payload TEXT NOT NULL,previous_hash TEXT,event_hash TEXT NOT NULL,created_at INTEGER NOT NULL,PRIMARY KEY(call_id,sequence));
        CREATE TABLE IF NOT EXISTS ots_outbox(commitment_id TEXT PRIMARY KEY,call_id TEXT NOT NULL,phase INTEGER NOT NULL,manifest_hash TEXT NOT NULL,status TEXT NOT NULL DEFAULT 'PENDING',created_at INTEGER NOT NULL);
        CREATE TABLE IF NOT EXISTS agents(agent_id TEXT PRIMARY KEY,status TEXT NOT NULL,utxo_txid TEXT,utxo_index INTEGER,updated_at INTEGER NOT NULL);
        """)
    def close(self): self.db.close()
    def _event(self,call_id,event_id,event_type,payload):
        row=self.db.execute("SELECT sequence,event_hash FROM call_events WHERE call_id=? ORDER BY sequence DESC LIMIT 1",(call_id,)).fetchone()
        seq=1 if row is None else row["sequence"]+1; prev=None if row is None else row["event_hash"]
        h=digest({"call_id":call_id,"sequence":seq,"event_id":event_id,"event_type":event_type,"payload":payload,"previous_hash":prev})
        self.db.execute("INSERT INTO call_events VALUES(?,?,?,?,?,?,?,?)",(call_id,seq,event_id,event_type,canonical_json(payload).decode(),prev,h,int(time.time())))
        return {"sequence":seq,"event_hash":h}
    def _commitment(self,call_id,phase,manifest):
        mh=digest(manifest); cid=digest({"call_id":call_id,"phase":phase,"manifest_hash":mh})
        self.db.execute("INSERT INTO ots_outbox(commitment_id,call_id,phase,manifest_hash,created_at) VALUES(?,?,?,?,?)",(cid,call_id,phase,mh,int(time.time())))
        return {"commitment_id":cid,"manifest_hash":mh,"status":"PENDING"}
    def _apply(self,event_id,request,call_id,phase,event_type,payload,predecessor):
        rh=digest(request); self._lock.acquire(); self.db.execute("BEGIN IMMEDIATE")
        try:
            old=self.db.execute("SELECT request_hash,result_json FROM operations WHERE event_id=?",(event_id,)).fetchone()
            if old:
                if old["request_hash"]!=rh: raise TransitionError("event_id reused with different request payload")
                self.db.execute("COMMIT"); return json.loads(old["result_json"])
            if predecessor is not None:
                cur=self.db.execute("UPDATE utxos SET spent_by=? WHERE txid=? AND output_index=? AND call_id=? AND phase=? AND spent_by IS NULL",(event_id,predecessor[0],predecessor[1],call_id,phase-1))
                if cur.rowcount!=1: raise TransitionError("UTXO missing, already spent, or concurrently consumed")
            ev=self._event(call_id,event_id,event_type,payload)
            out={"call_id":call_id,"phase":phase,"state":PHASES[phase],"event_hash":ev["event_hash"]}
            txid=digest({"event_id":event_id,"call_id":call_id,"phase":phase,"predecessor":predecessor,"output":out})
            self.db.execute("INSERT INTO utxos VALUES(?,?,?,?,?,?,NULL)",(txid,0,call_id,phase,canonical_json(out).decode(),int(time.time())))
            manifest={"schema":"ERX-CALL-PHASE-MANIFEST-0.1","call_id":call_id,"phase":phase,"state":PHASES[phase],"event_sequence":ev["sequence"],"event_hash":ev["event_hash"],"input":None if predecessor is None else {"txid":predecessor[0],"vout":predecessor[1]},"utxo":{"txid":txid,"vout":0}}
            ots=self._commitment(call_id,phase,manifest)
            result={"call_id":call_id,"phase":phase,"utxo":{"txid":txid,"vout":0,"call_id":call_id,"phase":phase},"event":ev,"ots":ots,"state":PHASES[phase]}
            self.db.execute("INSERT INTO operations VALUES(?,?,?,?,?)",(event_id,rh,txid,canonical_json(result).decode(),int(time.time())))
            self.db.execute("COMMIT"); return result
        except Exception: self.db.execute("ROLLBACK"); raise
        finally: self._lock.release()
    def receive_call(self,*,event_id,call_id,endpoint_id,destination_id,endpoint_authorized,destination_authorized,payload=None):
        if not endpoint_authorized or not destination_authorized: raise TransitionError("institutional endpoint or regional destination not authorized")
        request={"call_id":call_id,"endpoint_id":endpoint_id,"destination_id":destination_id,"payload":payload or {}}
        return self._apply(event_id,request,call_id,1,"CALL_RECEIVED_AND_ROUTED",{"endpoint_id":endpoint_id,"destination_id":destination_id,**(payload or {})},None)
    def advance_call(self,*,event_id,call_id,previous,next_phase,actor_id,actor_authorized,payload=None):
        if not actor_authorized: raise TransitionError("actor is not institutionally authorized")
        if next_phase not in (2,3): raise TransitionError("only phase 2 or 3 may follow UTXO-01")
        if previous.get("call_id")!=call_id or previous.get("phase")!=next_phase-1: raise TransitionError("predecessor does not match call and required prior phase")
        request={"call_id":call_id,"previous":previous,"next_phase":next_phase,"actor_id":actor_id,"payload":payload or {}}
        et="OPERATOR_INITIAL_PROTOCOL_COMPLETED" if next_phase==2 else "CONVERSATION_CLOSED"
        return self._apply(event_id,request,call_id,next_phase,et,{"actor_id":actor_id,**(payload or {})},(previous["txid"],int(previous["vout"])))
    def append_call_event(self,*,call_id,event_id,event_type,payload):
        self.db.execute("BEGIN IMMEDIATE")
        try:
            old=self.db.execute("SELECT event_hash FROM call_events WHERE event_id=?",(event_id,)).fetchone()
            if old: self.db.execute("COMMIT"); return {"event_hash":old["event_hash"],"duplicate":True}
            ref=self._event(call_id,event_id,event_type,payload); self.db.execute("COMMIT"); return {**ref,"duplicate":False}
        except Exception: self.db.execute("ROLLBACK"); raise
    def set_agent_availability(self,*,agent_id,online,institution_confirmed_ready):
        self.db.execute("BEGIN IMMEDIATE")
        try:
            old=self.db.execute("SELECT * FROM agents WHERE agent_id=?",(agent_id,)).fetchone()
            if old and old["utxo_txid"]: self.db.execute("UPDATE utxos SET spent_by=? WHERE txid=? AND output_index=? AND spent_by IS NULL",("availability-refresh:"+uuid.uuid4().hex,old["utxo_txid"],old["utxo_index"]))
            status="AVAILABLE" if online and institution_confirmed_ready else "UNAVAILABLE"; txid=None; idx=None
            if status=="AVAILABLE":
                txid=digest({"agent_id":agent_id,"nonce":uuid.uuid4().hex,"state":status}); idx=0
                self.db.execute("INSERT INTO utxos VALUES(?,?,?,?,?,?,NULL)",(txid,idx,"AGENT:"+agent_id,1,canonical_json({"agent_id":agent_id,"state":status}).decode(),int(time.time())))
            self.db.execute("INSERT INTO agents VALUES(?,?,?,?,?) ON CONFLICT(agent_id) DO UPDATE SET status=excluded.status,utxo_txid=excluded.utxo_txid,utxo_index=excluded.utxo_index,updated_at=excluded.updated_at",(agent_id,status,txid,idx,int(time.time())))
            self.db.execute("COMMIT"); return {"agent_id":agent_id,"status":status,"utxo":None if txid is None else {"txid":txid,"vout":idx}}
        except Exception: self.db.execute("ROLLBACK"); raise
    def assign_agent(self,*,agent_id,assignment_id):
        self.db.execute("BEGIN IMMEDIATE")
        try:
            old=self.db.execute("SELECT result_json FROM operations WHERE event_id=?",(assignment_id,)).fetchone()
            if old: self.db.execute("COMMIT"); return json.loads(old["result_json"])
            agent=self.db.execute("SELECT * FROM agents WHERE agent_id=?",(agent_id,)).fetchone()
            if not agent or agent["status"]!="AVAILABLE" or not agent["utxo_txid"]: raise TransitionError("agent has no AVAILABLE UTXO")
            cur=self.db.execute("UPDATE utxos SET spent_by=? WHERE txid=? AND output_index=? AND spent_by IS NULL",(assignment_id,agent["utxo_txid"],agent["utxo_index"]))
            if cur.rowcount!=1: raise TransitionError("availability UTXO already consumed")
            self.db.execute("UPDATE agents SET status='ASSIGNED',utxo_txid=NULL,utxo_index=NULL,updated_at=? WHERE agent_id=?",(int(time.time()),agent_id))
            result={"agent_id":agent_id,"status":"ASSIGNED","assignment_id":assignment_id}
            self.db.execute("INSERT INTO operations VALUES(?,?,?,?,?)",(assignment_id,digest({"agent_id":agent_id}),"AGENT-ASSIGNMENT",canonical_json(result).decode(),int(time.time())))
            self.db.execute("COMMIT"); return result
        except Exception: self.db.execute("ROLLBACK"); raise
    def call_utxos(self,call_id): return [dict(r) for r in self.db.execute("SELECT txid,output_index,phase,payload,spent_by FROM utxos WHERE call_id=? ORDER BY phase",(call_id,))]
    def call_events(self,call_id): return [dict(r) for r in self.db.execute("SELECT sequence,event_id,event_type,payload,previous_hash,event_hash FROM call_events WHERE call_id=? ORDER BY sequence",(call_id,))]
    def ots_status(self,call_id): return [dict(r) for r in self.db.execute("SELECT phase,manifest_hash,status FROM ots_outbox WHERE call_id=? ORDER BY phase",(call_id,))]
