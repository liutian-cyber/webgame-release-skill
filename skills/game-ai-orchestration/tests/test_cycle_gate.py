import unittest
from test_check_queue import row,NOW,check

class CycleTests(unittest.TestCase):
    def test_reject_dependency_cycle(self):
        a,b=row("DESIGN"),row("BUILD")
        a["dependencies"]=["BUILD"];b["dependencies"]=["DESIGN"]
        result=check([a,b],NOW)
        self.assertFalse(result["valid"])
        self.assertTrue(any("cycle" in e for e in result["errors"]))
    def test_reject_ready_lane_missing(self):
        a=row();a["lane"]=None
        self.assertFalse(check([a],NOW)["valid"])
    def test_independent_acyclic_dependencies(self):
        a,b,c=row("DESIGN"),row("ART"),row("BUILD")
        c["dependencies"]=["DESIGN","ART"]
        result=check([a,b,c],NOW)
        self.assertTrue(result["valid"])
        self.assertEqual({x["id"] for x in result["actions"]},{"DESIGN","ART"})
