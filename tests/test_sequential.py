import sys
import unittest
from unittest.mock import patch
import pandas as pd
sys.path.insert(0, 'scripts')
import validate_sequential as v
from simulate import load_config

class SequentialTest(unittest.TestCase):
    def test_policy_branches(self):
        good = dict(meets_margin=True, delta=0.0, se=0.01)
        bad = dict(meets_margin=False, delta=-0.04, se=0.01)
        self.assertEqual(v.classify(-3.71, 3.71, good, good, 1), 'SHIP')
        self.assertEqual(v.classify(-4, 3.71, bad, good, 1), 'HARM')
        self.assertIsNone(v.classify(0, 3.71, good, good, 1))
        self.assertEqual(v.classify(2, 1.993, good, good, 3), 'INVESTIGATE')
        self.assertEqual(v.classify(0, 1.993, good, bad, 3), 'HOLD')

    def test_determinism_and_fail_closed(self):
        c, _ = load_config('config/simulation.json')
        rows, r = v.one(c, 'MDE', 2000)
        again, r2 = v.one(c, 'MDE', 2000)
        self.assertEqual(r['status'], 'OK')
        self.assertEqual((rows, r), (again, r2))
        self.assertEqual(len(rows), 3)
        self.assertEqual([x['after_stop'] for x in rows], [x['look'] > r['stop_look'] for x in rows])
        with patch.object(v, 'generate', return_value=(pd.DataFrame(dict(assignment=[0]*300)), None)):
            _, invalid = v.one(c, 'AA', 2000)
        self.assertEqual(invalid['status'], 'SRM_INVALID')
        with patch.object(v, 'cuped', return_value=dict(delta=float('nan'), se=1, theta=0)):
            _, error = v.one(c, 'AA', 2000)
        self.assertEqual(error['status'], 'ERROR')
        self.assertIn('non-finite', error['error'])
        self.assertEqual(v.report([error], 1)['AA']['status'], 'INCOMPLETE')
        self.assertEqual(v.report([error], 1)['AA']['errors'], 1)
