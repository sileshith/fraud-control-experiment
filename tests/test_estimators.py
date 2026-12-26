import sys
import unittest
import numpy as np
sys.path.insert(0, 'scripts')
from estimators import welch, cuped, bootstrap, completion_guardrail, revenue_guardrail

class EstimatorTest(unittest.TestCase):
    def test_hand_calculated(self):
        w = np.array([0, 0, 1, 1])
        y = np.array([1, 3, 4, 8])
        x = np.array([0, 1, 0, 1])
        r = welch(y, w)
        self.assertAlmostEqual(r['delta'], 4)
        self.assertAlmostEqual(r['se'], np.sqrt(5))
        self.assertAlmostEqual(r['df'], 25/17)
        adjusted = cuped(y, x, w)
        self.assertAlmostEqual(adjusted['theta'], 3)
        self.assertAlmostEqual(adjusted['delta'], 4)
        self.assertAlmostEqual(adjusted['se'], np.sqrt(0.5))
        g1 = completion_guardrail([1, 2, 1, 2], [1, 3, 2, 2], w)
        self.assertAlmostEqual(g1['delta'], 0)
        self.assertAlmostEqual(g1['se'], np.sqrt(0.078125))
        g2 = revenue_guardrail([10, 30, 20, 40], w)
        self.assertAlmostEqual(g2['relative'], 0.5)
        self.assertAlmostEqual(g2['se'], np.sqrt(0.8125))

    def test_fail_closed_and_reproducibility(self):
        with self.assertRaises(ValueError):
            cuped([1, 2, 3, 4], [1, 1, 1, 1], [0, 0, 1, 1])
        with self.assertRaises(ValueError):
            revenue_guardrail([0, 0, 1, 2], [0, 0, 1, 1])
        with self.assertRaises(ValueError):
            completion_guardrail([0, 0, 1, 2], [0, 0, 1, 2], [0, 0, 1, 1])
        x = np.arange(40, dtype=float)
        w = np.tile([0, 1], 20)
        y = x * 0.3 + np.sin(x)
        self.assertEqual(bootstrap(y, x, w, 100, 99), bootstrap(y, x, w, 100, 99))

if __name__ == '__main__':
    unittest.main()
