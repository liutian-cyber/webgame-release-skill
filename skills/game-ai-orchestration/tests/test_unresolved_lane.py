import datetime as dt
import unittest
import lease_gate as l
from test_check_queue import row,NOW,check

class UnresolvedLaneTests(unittest.TestCase):
    def pair(self):
        a,b=row("A"),row("B")
        b["lane"]=a["lane"]
        return a,b
    def test_expired_worker_holds_lane(self):
        a,b=self.pair()
        rows,token=l.claim([a,b],"A","first",NOW,minutes=1)
        later=NOW+dt.timedelta(minutes=2)
        rows=l.expire(rows,"A",later)
        with self.assertRaises(ValueError):
            l.claim(rows,"B","second",later)
        self.assertFalse(any(x["id"]=="B" and x["action"]=="ready_for_owner" for x in check(rows,later)["actions"]))
        rows=l.reconcile_ready(rows,"A",later,"former worker verified stopped")
        rows,token=l.claim(rows,"B","second",later)
        self.assertTrue(token)
    def test_unknown_effect_holds_lane(self):
        a,b=self.pair()
        rows,token=l.claim([a,b],"A","first",NOW)
        rows=l.unknown_effect(rows,"A",token,NOW,"upload timeout")
        with self.assertRaises(ValueError):
            l.claim(rows,"B","second",NOW)
        self.assertFalse(any(x["id"]=="B" and x["action"]=="ready_for_owner" for x in check(rows,NOW)["actions"]))
    def test_unknown_effect_allows_independent_lane(self):
        a,b=row("A"),row("B")
        rows,token=l.claim([a,b],"A","first",NOW)
        rows=l.unknown_effect(rows,"A",token,NOW,"upload timeout")
        rows,token=l.claim(rows,"B","second",NOW)
        self.assertTrue(token)
    def test_active_conflicts_with_unreconciled_lane(self):
        a,b=self.pair()
        rows,token=l.claim([a,b],"A","first",NOW)
        rows=l.unknown_effect(rows,"A",token,NOW,"upload timeout")
        rows[1]["status"]="running"
        self.assertFalse(check(rows,NOW)["valid"])

class ReconcileExistingTests(unittest.TestCase):
    def test_confirmed_existing_effect_is_not_retried(self):
        a,b=row("A"),row("B");b["lane"]=a["lane"]
        rows,token=l.claim([a,b],"A","first",NOW)
        rows=l.unknown_effect(rows,"A",token,NOW,"upload timeout")
        accepted=[{"criterion":"entry path verified","verified":True}]
        result=l.reconcile_existing(rows,"A",NOW,"worker stopped",accepted,[{"kind":"authoritative_readback","reference":"official version exists"}])
        self.assertEqual(result[0]["status"],"complete")
        self.assertFalse(result[0].get("uncertain_effect"))
        self.assertFalse(result[0].get("stale_lease"))
        self.assertTrue(l.claim(result,"B","second",NOW)[1])
    def test_existing_effect_requires_authoritative_readback(self):
        rows,token=l.claim([row("A")],"A","first",NOW)
        rows=l.unknown_effect(rows,"A",token,NOW,"upload timeout")
        with self.assertRaises(ValueError):
            l.reconcile_existing(rows,"A",NOW,"stopped",[{"criterion":"entry path verified","verified":True}],[{"kind":"verified_artifact","reference":"local file only"}])
