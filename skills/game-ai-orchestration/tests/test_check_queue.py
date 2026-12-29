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
if __name__=="__main__":unittest.main()
