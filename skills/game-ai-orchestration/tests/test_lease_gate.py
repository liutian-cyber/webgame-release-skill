import datetime as dt,sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
import lease_gate as l
now=dt.datetime.fromisoformat("2026-12-29T18:35:00+08:00")
def row(id="T",deps=None,lane="a"):
 return {"id":id,"task_kind":"LOCAL","status":"ready","lane":lane,"owner":"coordinator","dependencies":deps or [],"acceptance":[{"criterion":"actual test","verified":False}],"evidence":[]}
class LeaseTests(unittest.TestCase):
 def test_no_duplicate_lease(self):
  a,t=l.claim([row()],"T","worker",now)
  with self.assertRaises(ValueError):l.claim(a,"T","another",now)
 def test_dep(self):
  with self.assertRaises(ValueError):l.claim([row("A"),row("B",["A"])],"B","w",now)
 def test_lane(self):
  a,t=l.claim([row("A"),row("B")],"A","w",now)
  with self.assertRaises(ValueError):l.claim(a,"B","x",now)
 def test_parallel_lanes(self):
  a,t=l.claim([row("A",lane="a"),row("B",lane="b")],"A","w",now); a,u=l.claim(a,"B","v",now);self.assertNotEqual(t,u)
 def test_stale_cannot_overwrite(self):
  a,t=l.claim([row()],"T","first",now,minutes=5)
  n=now+dt.timedelta(minutes=6)
  b=l.expire(a,"T",n)
  with self.assertRaises(ValueError):l.claim(b,"T","new",n)
  b=l.reconcile_ready(b,"T",n,"old worker stopped / no effect")
  b,u=l.claim(b,"T","new",n)
  self.assertNotEqual(t,u)
  with self.assertRaises(ValueError):l.finish(b,"T",t,n,[{"criterion":"actual test","verified":True}],[{"kind":"independent_test","reference":"logged test"}])
 def test_unknown_effect(self):
  a,t=l.claim([row()],"T","worker",now);a=l.unknown_effect(a,"T",t,now,"submit timeout")
  with self.assertRaises(ValueError):l.reconcile_ready(a,"T",now,"worker stopped")
  with self.assertRaises(ValueError):l.reconcile_ready(a,"T",now,"worker stopped","verified_effect_exists")
  a=l.reconcile_ready(a,"T",now,"official provider shows no effect","verified_no_effect");self.assertEqual(a[0]["status"],"ready")
 def test_completion_rejects_no_artifact(self):
  a,t=l.claim([row()],"T","w",now)
  with self.assertRaises(ValueError):l.finish(a,"T",t,now,[{"criterion":"actual test","verified":True}],[])
 def test_completion_exact_criteria(self):
  a,t=l.claim([row()],"T","w",now)
  with self.assertRaises(ValueError):l.finish(a,"T",t,now,[{"criterion":"different","verified":True}],[{"kind":"verified_artifact","reference":"file"}])
 def test_complete_pass(self):
  a,t=l.claim([row()],"T","w",now)
  b=l.finish(a,"T",t,now,[{"criterion":"actual test","verified":True}],[{"kind":"independent_test","reference":"report"}])
  self.assertEqual(b[0]["status"],"complete")
 def test_heartbeat_stale(self):
  a,t=l.claim([row()],"T","w",now)
  with self.assertRaises(ValueError):l.heartbeat(a,"T","fake",now)
if __name__=="__main__":unittest.main()
