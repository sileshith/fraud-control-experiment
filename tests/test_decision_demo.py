import unittest
from scripts.decision_demo import classify

class DecisionTests(unittest.TestCase):
    def test_final_cases(self):
        cases = [
            ('reduction', 'pass', 'pass', 'acceptable', 'BENEFICIAL', 'DEMO_SHIP_CONDITIONAL'),
            ('reduction', 'pass', 'pass', 'unassessed', 'BENEFIT_PRACTICAL_UNCERTAIN', 'DEMO_SHIP_CONDITIONAL'),
            ('reduction', 'uncertain', 'pass', 'acceptable', 'BENEFIT_GUARDRAIL_UNCERTAIN', 'DEMO_HOLD'),
            ('reduction', 'fail', 'pass', 'acceptable', 'GUARDRAIL_UNACCEPTABLE', 'DEMO_HOLD'),
            ('none', 'pass', 'pass', 'unassessed', 'INCONCLUSIVE', 'DEMO_HOLD'),
            ('increase', 'pass', 'pass', 'unassessed', 'HARMFUL_PRIMARY', 'DEMO_HOLD'),
        ]
        for primary, g1, g2, practical, category, action in cases:
            with self.subTest(category=category):
                out = classify(True, True, 3, primary, g1, g2, practical=practical)
                self.assertEqual((out['category'], out['action'], out['deployment_allowed']), (category, action, False))

    def test_gates_and_early_looks(self):
        self.assertEqual(classify(False, True, 3, 'reduction', 'pass', 'pass')['action'], 'NO_DECISION')
        self.assertEqual(classify(True, False, 3, 'reduction', 'pass', 'pass')['category'], 'VALIDATION_PENDING')
        self.assertEqual(classify(True, True, 1, 'none', 'pass', 'pass')['action'], 'CONTINUE')
        self.assertEqual(classify(True, True, 2, 'reduction', 'uncertain', 'pass')['action'], 'CONTINUE')
        self.assertEqual(classify(True, True, 1, 'reduction', 'pass', 'pass')['action'], 'DEMO_SHIP_CONDITIONAL')
        self.assertEqual(classify(True, True, 2, 'reduction', 'pass', 'pass', harm_stop=True)['category'], 'HARM_SAFETY_STOP')

    def test_bad_statuses_fail_closed(self):
        with self.assertRaises(ValueError):
            classify('yes', True, 3, 'reduction', 'pass', 'pass')
        with self.assertRaises(ValueError):
            classify(True, True, 3, 'reduction', 'unknown', 'pass')
        with self.assertRaises(ValueError):
            classify(True, True, 3, 'reduction', 'pass', 'pass', harm_stop=True)
