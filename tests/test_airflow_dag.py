import importlib.util
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock
ROOT = Path(__file__).resolve().parents[1]
@unittest.skipUnless(importlib.util.find_spec("airflow"), "Airflow not installed")
class AirflowDemoTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        spec = importlib.util.spec_from_file_location("synthetic_batch", ROOT / "dags" / "synthetic_batch.py")
        cls.mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(cls.mod)
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name).resolve()
        (self.root / "scripts").mkdir()
        (self.root / "scripts" / "run_demo.sh").write_text('set -eu\nmkdir "$1"\ntest -x "$PYTHON"\ntouch "$1/ran"\n')
    def test_manual_and_collision_fail_closed(self):
        self.assertIsNone(self.mod.dag.schedule_interval)
        self.assertEqual(self.mod.dag.get_task("generate_qa_describe").retries, 0)
        with mock.patch.dict(os.environ, {"FRAUD_PROJECT_ROOT": str(self.root), "FRAUD_DEMO_PYTHON": sys.executable}):
            out = Path(self.mod.synthetic_batch(run_id="../../untrusted-id"))
            self.assertEqual(out.parent, self.root / "outputs" / "airflow_demo")
            self.assertTrue((out / "ran").is_file())
            with self.assertRaises(subprocess.CalledProcessError):
                self.mod.synthetic_batch(run_id="../../untrusted-id")
    def test_missing_configuration_fails(self):
        with mock.patch.dict(os.environ, {}, clear=True):
            with self.assertRaises(KeyError):
                self.mod.synthetic_batch(run_id="missing")
