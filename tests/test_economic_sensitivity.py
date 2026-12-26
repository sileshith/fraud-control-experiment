import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from economic_sensitivity import expectations

class EconomicSensitivityTest(unittest.TestCase):
    def setUp(self):
        self.c = dict(completion_control=.95, completion_treatment=.945, high_risk_share=.3,
                      fraud_probability_low=.02, fraud_probability_high=1/15,
                      relative_loss_reduction=.2, attempts_poisson_mean=3,
                      revenue_per_completion=10, loss_mean=100)

    def test_hand_calculated_expectations(self):
        result = expectations(self.c)
        self.assertAlmostEqual(result['revenue0'], 38)
        self.assertAlmostEqual(result['loss0'], 3.4)
        self.assertAlmostEqual(result['revenue_delta'], -.2)
        self.assertAlmostEqual(result['loss_saving'], .68)
        self.assertAlmostEqual(result['proxy_delta'], .48)

    def test_hypothetical_does_not_change_config(self):
        result = expectations(self.c, .95 * (1 - .019))
        self.assertAlmostEqual(result['completion_delta'], -.01805)
        self.assertAlmostEqual(result['revenue_delta'], -.722)
        self.assertAlmostEqual(result['proxy_delta'], -.042)
        self.assertEqual(self.c['completion_treatment'], .945)

    def test_rejects_invalid_inputs(self):
        for name, value in [('loss_mean', -1), ('high_risk_share', 1.1), ('completion_control', float('nan'))]:
            with self.subTest(name=name), self.assertRaises(ValueError):
                expectations({**self.c, name: value})

if __name__ == '__main__':
    unittest.main()
