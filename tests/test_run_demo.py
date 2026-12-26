import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]

class DemoReproductionTests(unittest.TestCase):
    def test_missing_parent_and_collision(self):
        with tempfile.TemporaryDirectory() as temp:
            out = Path(temp) / "absent" / "demo"
            env = dict(os.environ, PYTHON=sys.executable)
            cmd = ["bash", str(ROOT / "scripts/run_demo.sh"), str(out)]
            first = subprocess.run(cmd, cwd=ROOT, env=env, capture_output=True, text=True)
            self.assertEqual(first.returncode, 0, first.stdout + first.stderr)
            manifest = (out / "manifest.txt").read_bytes()
            self.assertTrue((out / "analysis.json").is_file())
            second = subprocess.run(cmd, cwd=ROOT, env=env, capture_output=True, text=True)
            self.assertNotEqual(second.returncode, 0)
            self.assertEqual((out / "manifest.txt").read_bytes(), manifest)

if __name__ == "__main__":
    unittest.main()
