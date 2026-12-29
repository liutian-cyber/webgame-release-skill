import copy,json,unittest
from pathlib import Path
from traffic_check import decide,validate
F=json.loads(Path(__file__).with_name("traffic-fixture.json").read_text())
class TestTraffic(unittest.TestCase):
    def test_low_sample(self):
        x=decide(F[0]);self.assertTrue(x["valid"]);self.assertIn("ctr: insufficient sample for rate threshold",x["actions"])
        self.assertEqual(x["rates"]["qualified_share"],0.0)
    def test_unaligned(self):
        x=decide(F[1]);self.assertIsNone(x["rates"]["ctr"]);self.assertEqual(x["rates"]["qualified_share"],.15)
        self.assertFalse(any("listing" in a for a in x["actions"]))
    def test_null_counts(self):
        r=copy.deepcopy(F[0]);r["metrics"]["clicks"]=None
        self.assertIsNone(decide(r)["rates"]["ctr"])
    def test_invalid_nested_count(self):
        r=copy.deepcopy(F[0]);r["metrics"]["clicks"]=99
        self.assertFalse(decide(r)["valid"])
    def test_unknown_field(self):
        r=copy.deepcopy(F[0]);r["email"]="not allowed"
        self.assertFalse(decide(r)["valid"])
    def test_currency_required(self):
        r=copy.deepcopy(F[0]);r["metrics"]["estimated_revenue"]=1
        self.assertFalse(decide(r)["valid"])
    def test_no_release_claim(self):
        r=decide(F[1]);self.assertTrue(any("player entry" in a for a in r["actions"]))
        self.assertTrue(any("NOT LIVE" in a for a in r["actions"]))
    def test_bool_count_rejected(self):
        r=copy.deepcopy(F[0]);r["metrics"]["launches"]=True;self.assertFalse(decide(r)["valid"])
    def test_threshold_action(self):
        r=copy.deepcopy(F[0]);r["metrics"]["impressions"]=101
        self.assertTrue(any("listing" in a for a in decide(r)["actions"]))
    def test_invalid_state_shape(self):
        r=copy.deepcopy(F[0]);r["state"]=[];self.assertFalse(decide(r)["valid"])
    def test_noncanonical_date(self):
        r=copy.deepcopy(F[0]);r["day"]="20261228";self.assertFalse(decide(r)["valid"])
    def test_offset_bound(self):
        r=copy.deepcopy(F[0]);r["utc_offset"]="+14:01";self.assertFalse(decide(r)["valid"])
    def test_nonfinite(self):
        r=copy.deepcopy(F[0]);r["metrics"]["average_seconds"]=float("nan");self.assertFalse(decide(r)["valid"])
    def test_missing_source(self):
        r=copy.deepcopy(F[0]);del r["source_kind"];self.assertFalse(decide(r)["valid"])
if __name__=="__main__":unittest.main()
