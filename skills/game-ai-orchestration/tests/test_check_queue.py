import copy,sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
from check_queue import check,instant
NOW=instant("2026-12-29T18:35:00+08:00")
def row(id="T1",state="ready"):
    return {"id":id,"task_kind":"LOCAL","status":state,"goal":"deliver tested artifact","owner":"assigned owner","deliverable":"versioned archive","acceptance":[{"criterion":"entry path verified","verified":False}],"evidence":[],"next_action":"check first artifact","last_update":"2026-12-29T18:30:00+08:00","next_check":"2026-12-29T18:35:00+08:00","deadline":None,"lane":"lane-"+id,"dependencies":[],"attempts":[]}
class QueueTests(unittest.TestCase):
    def test_ready(self):self.assertEqual(check([row()],NOW)["actions"][0]["action"],"ready_for_owner")
    def test_duplicate(self):self.assertFalse(check([row(),row()],NOW)["valid"])
    def test_unverified_complete(self):self.assertFalse(check([row(state="complete")],NOW)["valid"])
    def test_complete_with_artifact(self):
        x=row(state="complete");x["acceptance"][0]["verified"]=True;x["evidence"]=[{"kind":"independent_test","reference":"report"}];self.assertTrue(check([x],NOW)["valid"])
    def test_active_lane_conflict(self):
        a,b=row(state="running"),row("T2","running");b["lane"]=a["lane"];self.assertFalse(check([a,b],NOW)["valid"])
    def test_block_no_recovery(self):self.assertFalse(check([row(state="blocked")],NOW)["valid"])
    def test_external_wait_receipt(self):
        x=row(state="external_wait");x["recovery"]="check authorized channel";self.assertFalse(check([x],NOW)["valid"]);x["evidence"]=[{"kind":"send_receipt","reference":"id"}];self.assertTrue(check([x],NOW)["valid"])
    def test_same_failed_route_no_change(self):
        x=row();x["attempts"]=[{"route":"connector","outcome":"permission_required","evidence":"403"},{"route":"connector","outcome":"permission_required","evidence":"403"}];self.assertFalse(check([x],NOW)["valid"]);x["attempts"][1]["changed_condition"]="owner authorized new connection";self.assertTrue(check([x],NOW)["valid"])
    def test_unmet_dep(self):
        a,b=row("T1"),row("T2","running");b["dependencies"]=["T1"];self.assertFalse(check([a,b],NOW)["valid"])
    def test_deadline(self):
        x=row();x["deadline"]="2026-12-29T18:34:00+08:00";self.assertIn("deadline_due",[a["action"] for a in check([x],NOW)["actions"]])
    def test_due_check(self):self.assertEqual(check([row(state="running")],NOW)["actions"][0]["action"],"check_now")
    def test_other_lane_independent(self):self.assertTrue(check([row("T1","running"),row("T2","running")],NOW)["valid"])
    def test_unresolved_terminal_and_ready_rejected(self):
        for state in ("complete","cancelled","ready"):
            for key,val in (("uncertain_effect",True),("stale_lease",{"token":"stale"}),("lease",{"token":"active"})):
                with self.subTest(state=state,key=key):
                    x=row(state=state);x["acceptance"][0]["verified"]=True;x["evidence"]=[{"kind":"authoritative_readback","reference":"fictional"}];x[key]=val
                    r=check([x],NOW);self.assertFalse(r["valid"]);self.assertEqual(r["actions"],[])
    def test_reconciled_terminal_fields_clear(self):
        for state in ("complete","cancelled","ready"):
            x=row(state=state);x["acceptance"][0]["verified"]=True;x["evidence"]=[{"kind":"authoritative_readback","reference":"fictional"}];x.update(lease=None,stale_lease=None,uncertain_effect=False)
            self.assertTrue(check([x],NOW)["valid"])
    def test_direct_claim_cannot_bypass_unresolved(self):
        from lease_gate import claim
        for key,val in (("uncertain_effect",True),("stale_lease",{"token":"stale"})):
            x=row();x[key]=val
            with self.subTest(key=key):
                with self.assertRaises(ValueError):claim([x],x["id"],"worker",NOW)
    def test_direct_claim_rejects_unresolved_completed_dependency(self):
        from lease_gate import claim
        x,y=row("T1","complete"),row("T2","ready");x["acceptance"][0]["verified"]=True;x["evidence"]=[{"kind":"authoritative_readback","reference":"fictional"}];x["uncertain_effect"]=True;y["dependencies"]=["T1"]
        with self.assertRaises(ValueError):claim([x,y],y["id"],"worker",NOW)
    def test_finish_cannot_clear_unresolved_effect_by_declaration(self):
        from lease_gate import claim,finish
        x=row();rows,tok=claim([x],x["id"],"worker",NOW);rows[0]["uncertain_effect"]=True
        a=[{"criterion":"entry path verified","verified":True}];e=[{"kind":"verified_artifact","reference":"fictional"}]
        with self.assertRaises(ValueError):finish(rows,x["id"],tok,NOW,a,e)
if __name__=="__main__":unittest.main()
