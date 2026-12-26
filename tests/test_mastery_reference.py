"""Regression tests for the separate educational mastery reference.

These checks are not preregistered fraud trial validations.
"""
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import math
import unittest

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "appendices" / "examples" / "mastery_checks.py"
spec = spec_from_file_location("fraud_mastery_checks", SOURCE)
module = module_from_spec(spec)
spec.loader.exec_module(module)


class MasteryReferenceTests(unittest.TestCase):
    def test_appendix_index_links_all_thirteen(self):
        index = (ROOT / "appendices" / "README.md").read_text(encoding="utf-8")
        chapters = [
            "A_acronyms_causal_foundations.md",
            "B_power_sample_size.md",
            "C_fwl_cuped.md",
            "D_ratio_dependent_observations.md",
            "E_integrity_multiple_testing.md",
            "F_sequential_monitoring.md",
            "G_ademp_simulation_validation.md",
            "H_interference_marketplace_transfer.md",
            "I_quasi_experimental_alternatives.md",
            "J_propensity_scores.md",
            "K_double_debiased_ml.md",
            "L_industry_interview_mastery.md",
            "M_tested_implementation_employer_transfer.md",
        ]
        self.assertEqual(len(chapters), 13)
        for filename in chapters:
            with self.subTest(filename=filename):
                path = ROOT / "appendices" / filename
                self.assertTrue(path.is_file(), str(path))
                self.assertIn(filename, index)
                self.assertIn("Evidence status:", path.read_text(encoding="utf-8"))

    def test_fwl_numeric_identity(self):
        self.assertAlmostEqual(module.ols_fwl_demo(), 0.8017659952847833, places=10)

    def test_cuped(self):
        theta, delta = module.cuped_demo()
        self.assertAlmostEqual(theta, 2.001084557066202, places=10)
        self.assertTrue(math.isfinite(delta))

    def test_ratio_delta_standard_error(self):
        ratio, se = module.ratio_delta_demo()
        self.assertAlmostEqual(ratio, 5.048879347269863, places=10)
        self.assertGreater(se, 0)

    def test_power_and_invalid_inputs(self):
        self.assertEqual(module.sample_size_demo(), 252)
        for args in [{"delta": 0}, {"sigma": 0}, {"alpha": 1.0}, {"power": 0}]:
            with self.subTest(args=args):
                with self.assertRaises(AssertionError):
                    module.sample_size_demo(**args)

    def test_monte_carlo_standard_error(self):
        p, mcse = module.mcse_demo()
        self.assertEqual(p, 0.048)
        self.assertAlmostEqual(mcse, 0.006759881655768835, places=12)

    def test_aipw_known_nuisance_truth(self):
        self.assertLess(abs(module.propensity_aipw_demo() + 0.75), 0.03)

    def test_dml_partial_linear_truth(self):
        self.assertLess(abs(module.dml_partial_linear_demo() + 0.6), 0.11)

    def test_holm_bh(self):
        holm, bh = module.multiplicity_demo()
        self.assertEqual(holm, [True, True, False, False])
        self.assertEqual(bh, [True, True, False, False])


if __name__ == "__main__":
    unittest.main()
