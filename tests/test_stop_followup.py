from pathlib import Path
import sys
import unittest
from types import SimpleNamespace
from unittest.mock import patch
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import validate_stop_followup as followup

class StopFollowupTests(unittest.TestCase):
    def setUp(self):
        self.config, _ = followup.load_config("config/simulation.json")

    def test_first_decision_stops_without_post_stop_looks(self):
        with patch.object(followup, "classify", return_value="SHIP") as classify:
            rows, result = followup.one(self.config, "MDE", 9000)
        self.assertEqual(result["status"], "OK")
        self.assertEqual(result["decision"], "SHIP")
        self.assertEqual(result["stop_look"], 1)
        self.assertEqual(len(rows), 1)
        self.assertFalse(rows[0]["after_stop"])
        self.assertEqual(classify.call_count, 1)

    def test_no_decision_evaluates_all_three_looks(self):
        with patch.object(followup, "classify", return_value=None) as classify, \
             patch.object(followup, "chisquare", return_value=SimpleNamespace(pvalue=1.0)):
            rows, result = followup.one(self.config, "AA", 9000)
        self.assertEqual(result["status"], "OK")
        self.assertEqual(result["decision"], "")
        self.assertIsNone(result["stop_look"])
        self.assertEqual([r["look"] for r in rows], [1, 2, 3])
        self.assertTrue(all(not r["after_stop"] for r in rows))
        self.assertEqual(classify.call_count, 3)

    def test_srm_invalid_is_non_action_before_estimation(self):
        with patch.object(followup, "chisquare", return_value=SimpleNamespace(pvalue=0.0)), patch.object(followup, "cuped") as estimate:
            rows, result = followup.one(self.config, "AA", 9000)
        self.assertEqual(result["status"], "SRM_INVALID")
        self.assertEqual(result["decision"], "INVALID")
        self.assertEqual(result["stop_look"], 1)
        self.assertEqual(len(rows), 1)
        estimate.assert_not_called()

    def test_unconditional_denominator_and_incomplete_errors(self):
        cases = [dict(scenario="AA", status="OK", decision="SHIP", any_cross=True),
                 dict(scenario="AA", status="SRM_INVALID", decision="INVALID", any_cross=False)]
        summary = followup.report(cases, 2)["AA"]
        self.assertEqual(summary["invalid"], 1)
        self.assertEqual(summary["ship"]["n"], 2)
        self.assertEqual(summary["ship"]["rate"], 0.5)
        self.assertEqual(summary["conditional_valid_ship"]["n"], 1)
        self.assertEqual(summary["status"], "COMPLETE")
        cases[1]["status"] = "ERROR"
        self.assertEqual(followup.report(cases, 2)["AA"]["status"], "INCOMPLETE")
        self.assertEqual(followup.report(cases[:1], 2)["AA"]["status"], "INCOMPLETE")
        self.assertIsNone(followup.report(cases, 2)["AA"]["ship"])
        self.assertIsNone(followup.report(cases[:1], 2)["AA"]["ship"])

    def test_exception_retained_as_error(self):
        with patch.object(followup, "generate", side_effect=RuntimeError("fixture failure")):
            rows, result = followup.one(self.config, "AA", 9000)
        self.assertEqual(result["status"], "ERROR")
        self.assertIn("fixture failure", result["error"])
        self.assertEqual(rows, [])

if __name__ == "__main__":
    unittest.main()
