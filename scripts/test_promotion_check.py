"""Synthetic declarations; all scans are local and no promotion is executed."""
import copy
import csv
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from promotion_check import FIELDS, check, read_rows, validate_row, when

ROOT = Path(__file__).resolve().parent
VALID = read_rows(ROOT / "promotion-fixture-valid.csv")
AS_OF = when("2026-12-29T18:00:00+08:00")


def fixture(i=1, **updates):
    return {**copy.deepcopy(VALID[i][1]), **updates}


class TestPromotionRegister(unittest.TestCase):
    def assert_error(self, record, part, as_of=AS_OF):
        errors, _ = validate_row(record, as_of)
        self.assertTrue(any(part in e for e in errors), errors)

    def test_valid_register_all_synthetic(self):
        result = check(VALID, AS_OF)
        self.assertTrue(all(r["valid"] for r in result), result)
        self.assertTrue(all(r["scope"] == "SYNTHETIC" for r in result))
        self.assertTrue(all(any("SYNTHETIC DECLARATIONS ONLY" in w for w in r["warnings"]) for r in result))

    def test_duplicate_casefold_identity(self):
        rows = [(2, fixture()), (3, fixture(platform="Playgama",project_alias="synth-b",program_id="synth-share",event_instance="synth-event-1"))]
        out = check(rows, AS_OF)
        self.assertFalse(out[1]["valid"])
        self.assertTrue(any("duplicate" in e for e in out[1]["errors"]))

    def test_different_event_is_distinct(self):
        rows = [(2, fixture()), (3, fixture(event_instance="SYNTH-event-2"))]
        self.assertTrue(all(r["valid"] for r in check(rows, AS_OF)))

    def test_free_zero_amount_and_class(self):
        self.assert_error(fixture(cash_cost="UNKNOWN"), "FREE requires explicit zero")
        self.assert_error(fixture(cash_cost="1",cash_currency="USD"), "FREE requires explicit zero")
        self.assert_error(fixture(cost_class="PRICE_DISCOUNT"), "explicit zero-cost class")
        self.assert_error(fixture(cost_class="OBLIGATION"), "explicit zero-cost class")

    def test_unknown_cost_not_zero(self):
        self.assert_error(fixture(0,cost_class="UNKNOWN",cash_cost="0",cash_currency="NONE"), "UNKNOWN cost")

    def test_unverified_is_not_eligible(self):
        self.assert_error(fixture(0,eligibility="ELIGIBLE"), "unverified opportunity")
        self.assert_error(fixture(evidence_kind="PUBLIC_RULES"), "platform/account-specific")

    def test_claimable_needs_readback_and_ref(self):
        self.assert_error(fixture(verified_readback="NO"), "verified account eligibility")
        self.assert_error(fixture(evidence_ref="UNKNOWN"), "account evidence needs")

    def test_official_link_spoof_or_unknown(self):
        self.assert_error(fixture(official_source="https://playgama.com.example.invalid"), "HTTPS platform-owned")
        self.assert_error(fixture(official_source="https://playgama.com/?token=example"), "not a login/token link")
        self.assert_error(fixture(official_source="UNKNOWN"), "needs official source")

    def test_no_fixed_deadline_and_unknown_deadline(self):
        self.assertFalse(validate_row(fixture(deadline="NO_FIXED_DEADLINE"),AS_OF)[0])
        self.assert_error(fixture(deadline="UNKNOWN"), "known deadline")

    def test_expired_as_of_blocks_claimable(self):
        self.assert_error(fixture(deadline="2026-12-29T17:00:00+08:00"), "expired as of")
        self.assert_error(fixture(), "expired as of", when("2026-12-30T00:00:00+08:00"))

    def test_timestamps_require_timezone_and_nonfuture(self):
        self.assert_error(fixture(checked_at="2026-12-29T12:00:00"), "timezone-aware")
        self.assert_error(fixture(checked_at="2026-12-29T23:00:00+08:00"), "cannot be in the future")
        self.assert_error(fixture(deadline="2026-12-30T00:00:00+15:00"), "deadline: timezone-aware")

    def test_receipt_distinguishes_applied_claimed(self):
        self.assertFalse(validate_row(fixture(2),AS_OF)[0])
        self.assertFalse(validate_row(fixture(3),AS_OF)[0])
        self.assert_error(fixture(2,verified_readback="NO"), "confirmed account receipt")
        self.assert_error(fixture(3,evidence_kind="PUBLIC_RULES"), "confirmed account receipt")

    def test_historical_approval_after_deadline_not_reclaimed(self):
        self.assertFalse(validate_row(fixture(3),AS_OF)[0])
        self.assert_error(fixture(3,action_at="2026-12-29T11:00:00+08:00"), "started at/after deadline")
        self.assert_error(fixture(action_at="2026-12-29T11:00:00+08:00"), "cannot already have action_at")

    def test_pending_retains_uncertain_readback(self):
        self.assertFalse(validate_row(fixture(4),AS_OF)[0])
        self.assert_error(fixture(4,action_at="UNKNOWN"), "submitted-at")
        self.assert_error(fixture(4,evidence_kind="ACCOUNT_RECEIPT"), "account pending")

    def test_promotion_target_is_not_actual_users(self):
        self.assertFalse(validate_row(fixture(),AS_OF)[0])
        self.assert_error(fixture(actual_users="100",users_source="QA:SYNTH-clicks",users_period="SYNTH-day"), "not QA")
        self.assert_error(fixture(actual_users="100",users_source="UNKNOWN"), "require PLATFORM")

    def test_observed_zero_vs_unknown_users(self):
        self.assertFalse(validate_row(fixture(3),AS_OF)[0])
        self.assert_error(fixture(actual_users="0"), "require PLATFORM")
        self.assert_error(fixture(actual_users="UNKNOWN",users_source="PLATFORM:SYNTH-real"), "unknown users cannot")

    def test_revenue_basis_and_source_not_credit(self):
        self.assert_error(fixture(3,revenue_basis="RECEIVED"), "payout evidence")
        self.assert_error(fixture(3,revenue_basis="UNKNOWN"), "requires basis")
        self.assertFalse(validate_row(fixture(3,revenue_basis="RECEIVED",revenue_source="PAYOUT:SYNTH-bank"),AS_OF)[0])
        self.assert_error(fixture(revenue_amount="UNKNOWN",revenue_currency="USD"), "unknown revenue cannot")

    def test_negative_or_nonfinite_values(self):
        self.assert_error(fixture(promotion_target="-1"), "promotion_target")
        self.assert_error(fixture(cash_cost="NaN"), "cash_cost")
        self.assert_error(fixture(actual_users="0.5"), "actual_users")
        self.assert_error(fixture(3,revenue_amount="Infinity"), "revenue_amount")

    def test_live_cannot_declare_synthetic_evidence(self):
        self.assert_error(fixture(0,scope="LIVE",evidence_kind="SYNTHETIC_EXAMPLE"), "LIVE row cannot")

    def test_expired_state_requires_checked_deadline(self):
        self.assertFalse(validate_row(fixture(6),AS_OF)[0])
        self.assert_error(fixture(6,deadline="UNKNOWN"), "EXPIRED requires observed")

    def test_wrong_csv_headers_and_ragged_rows(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d)/"a.csv"
            for header in (list(FIELDS)+["extra"],["scope"]+list(FIELDS[1:]),list(FIELDS[:-1])):
                p.write_text(",".join(header)+"\n",encoding="utf-8")
                with self.assertRaisesRegex(ValueError,"header"):
                    read_rows(p)
            for values in (list(fixture().values())+["extra"],list(fixture().values())[:-1]):
                with p.open("w",newline="",encoding="utf-8") as f:
                    writer=csv.writer(f);writer.writerow(FIELDS);writer.writerow(values)
                with self.assertRaisesRegex(ValueError,"wrong number"):
                    read_rows(p)

    def test_header_only_and_noncanonical_field(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"a.csv";p.write_text(",".join(FIELDS)+"\n",encoding="utf-8")
            with self.assertRaisesRegex(ValueError,"no register"):
                read_rows(p)
        self.assert_error(fixture(project_alias=" SYNTH-B"),"canonical single-line")

    def test_cli_valid_invalid_declared_fixture(self):
        for name, expected in (("promotion-fixture-valid.csv",0),("promotion-fixture-invalid.csv",1)):
            out=subprocess.run([sys.executable,str(ROOT/"promotion_check.py"),str(ROOT/name),
                                "--as-of","2026-12-29T18:00:00+08:00"],capture_output=True,text=True)
            self.assertEqual(out.returncode,expected,out.stdout+out.stderr)
            result=json.loads(out.stdout)
            self.assertEqual(result["valid"],expected==0)
            self.assertIn("No actions performed",result["limitation"])


if __name__ == "__main__":
    unittest.main()
