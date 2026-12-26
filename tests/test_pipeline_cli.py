import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
import pandas as pd
ROOT = Path(__file__).resolve().parents[1]
class PipelineGateTest(unittest.TestCase):
    def test_corrupt_assignment_blocks_cli(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            def run(script, *args):
                return subprocess.run([sys.executable, str(ROOT / 'scripts' / script), *map(str, args)], cwd=ROOT, capture_output=True, text=True)
            made = run('simulate.py', '--n', 2000, '--observed', d / 'o.csv', '--truth', d / 't.csv', '--metadata', d / 'm.json')
            self.assertEqual(made.returncode, 0, made.stderr)
            df = pd.read_csv(d / 'o.csv')
            df.loc[0, 'assignment'] = 1 - df.loc[0, 'assignment']
            df.to_csv(d / 'bad.csv', index=False)
            qa = run('qa.py', '--input', d / 'bad.csv', '--expected-n', 2000, '--json', d / 'q.json', '--summary', d / 'q.md')
            self.assertNotEqual(qa.returncode, 0)
            self.assertEqual(json.loads((d / 'q.json').read_text())['status'], 'FAIL')
            demo = run('demo_analysis.py', '--input', d / 'bad.csv', '--expected-n', 2000, '--json', d / 'a.json', '--summary', d / 'a.md')
            self.assertNotEqual(demo.returncode, 0)
            report = json.loads((d / 'a.json').read_text())
            self.assertEqual(report['status'], 'BLOCKED')
            self.assertFalse(report['decision_allowed'])
            self.assertNotIn('baseline', report)
if __name__ == '__main__':
    unittest.main()
