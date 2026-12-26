import hashlib
import sys
import unittest
import numpy as np
import pandas as pd
sys.path.insert(0, "scripts")
from simulate import generate, load_config

class SimulatorTest(unittest.TestCase):
    def test_reproducibility_and_consistency(self):
        c, _ = load_config("config/simulation.json")
        a, t = generate(c, 2000, rep=3)
        b, u = generate(c, 2000, rep=3)
        pd.testing.assert_frame_equal(a, b)
        pd.testing.assert_frame_equal(t, u)
        self.assertEqual(list(a.columns), ["customer_id", "assignment", "pre_count", "attempts", "completed", "revenue", "loss"])
        self.assertTrue(a.customer_id.is_unique)
        self.assertTrue((a.loss >= 0).all())
        self.assertTrue(((a.completed >= 0) & (a.completed <= a.attempts)).all())
        for col in ("loss", "completed", "revenue"):
            np.testing.assert_allclose(a[col], np.where(a.assignment == 1, t[col + "1"], t[col + "0"]))
        recomputed = [int.from_bytes(hashlib.sha256((c["salt"] + k).encode()).digest(), "big") % 1000 < 500 for k in a.customer_id]
        np.testing.assert_array_equal(a.assignment, recomputed)
        _, null = generate(c, 2000, rep=4, reduction=0)
        np.testing.assert_array_equal(null.loss0, null.loss1)
        self.assertFalse(a.customer_id.equals(generate(c, 2000, rep=4)[0].customer_id))

    def test_nested_occurrence_mechanism(self):
        c, _ = load_config('config/simulation.json')
        _, truth = generate(c, 20000, rep=3, reduction=0.2)
        self.assertTrue((truth.loss1 <= truth.loss0).all())
        positive = truth.loss1 > 0
        self.assertTrue(positive.any())
        np.testing.assert_array_equal(truth.loc[positive, 'loss1'], truth.loc[positive, 'loss0'])
        self.assertTrue(((truth.loss0 > 0) & (truth.loss1 == 0)).any())
        _, full = generate(c, 2000, rep=3, reduction=1)
        self.assertTrue((full.loss1 == 0).all())

if __name__ == "__main__":
    unittest.main()
