"""Synthetic event-pipeline check against an independent SQL aggregation."""
import hashlib
import sqlite3
import sys
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
import pandas as pd
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from event_reconciliation import reconcile
from demo_analysis import analyze
from simulate import load_config
T0 = datetime(2026, 1, 1, tzinfo=timezone.utc)
SALT = "event-pipeline-fixture"
def stamp(days):
    return (T0 + timedelta(days=days)).isoformat()
def fixture(balanced_preperiod=True):
    assignments, events, labels = [], [], []
    arm_positions = {0: 0, 1: 0}
    for i in range(200):
        cid = f"fixture-{i:03d}"
        arm = int(int.from_bytes(hashlib.sha256((SALT + cid).encode()).digest(), "big") % 1000 < 500)
        assignments.append(dict(customer_id=cid, assignment=arm, enrolled_at=stamp(0), enrollment_event_id=cid+"-t0"))
        def event(suffix, day, score, completed, revenue, assigned):
            events.append(dict(event_id=cid+suffix, customer_id=cid, occurred_at=stamp(day), score_percentile=score, card_not_present=True, completed=completed, revenue=revenue, assigned_arm=assigned))
        event("-old", -61, 89, False, 0, None)
        pre_count = arm_positions[arm] % 3 if balanced_preperiod else i % 3
        arm_positions[arm] += 1
        for j in range(pre_count):
            event(f"-pre{j}", -60+j, 89, True, 8, None)
        for j, day in enumerate((0, 1, 29)):
            fraud = j == 1 and i % 3 == 0
            completed = not fraud and (i+j) % 4 != 0
            suffix = "-t0" if j == 0 else f"-post{j}"
            event(suffix, day, 90+j, completed, 10 if completed else 0, arm)
            labels.append(dict(event_id=cid+suffix, status="fraud" if fraud else "legitimate", loss=10+i%7 if fraud else 0, finalized_at=stamp(day+30)))
        event("-boundary", 30, 92, True, 10, arm)
    return assignments, events, labels
def sql_reference(assignments, events, labels):
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE a (customer_id TEXT, assignment INTEGER, enrolled_at TEXT, enrollment_event_id TEXT)")
    db.execute("CREATE TABLE e (event_id TEXT, customer_id TEXT, occurred_at TEXT, score_percentile REAL, card_not_present INTEGER, completed INTEGER, revenue REAL, assigned_arm INTEGER)")
    db.execute("CREATE TABLE l (event_id TEXT, status TEXT, loss REAL, finalized_at TEXT)")
    db.executemany("INSERT INTO a VALUES (:customer_id,:assignment,:enrolled_at,:enrollment_event_id)", assignments)
    db.executemany("INSERT INTO e VALUES (:event_id,:customer_id,:occurred_at,:score_percentile,:card_not_present,:completed,:revenue,:assigned_arm)", events)
    db.executemany("INSERT INTO l VALUES (:event_id,:status,:loss,:finalized_at)", labels)
    sql = """SELECT a.customer_id, a.assignment,
      SUM(CASE WHEN julianday(e.occurred_at) >= julianday(a.enrolled_at)-60 AND julianday(e.occurred_at) < julianday(a.enrolled_at) THEN 1 ELSE 0 END),
      SUM(CASE WHEN julianday(e.occurred_at) >= julianday(a.enrolled_at) AND julianday(e.occurred_at) < julianday(a.enrolled_at)+30 AND l.status='legitimate' THEN 1 ELSE 0 END),
      SUM(CASE WHEN julianday(e.occurred_at) >= julianday(a.enrolled_at) AND julianday(e.occurred_at) < julianday(a.enrolled_at)+30 AND l.status='legitimate' THEN e.completed ELSE 0 END),
      SUM(CASE WHEN julianday(e.occurred_at) >= julianday(a.enrolled_at) AND julianday(e.occurred_at) < julianday(a.enrolled_at)+30 AND l.status='legitimate' THEN e.revenue ELSE 0 END),
      SUM(CASE WHEN julianday(e.occurred_at) >= julianday(a.enrolled_at) AND julianday(e.occurred_at) < julianday(a.enrolled_at)+30 THEN l.loss ELSE 0 END)
      FROM a JOIN e ON a.customer_id=e.customer_id LEFT JOIN l ON e.event_id=l.event_id GROUP BY a.customer_id ORDER BY a.customer_id"""
    keys = ("customer_id", "assignment", "pre_count", "attempts", "completed", "revenue", "loss")
    return [dict(zip(keys, row)) for row in db.execute(sql)]
class EventPipelineReferenceTests(unittest.TestCase):
    def test_source_to_analysis_against_sql(self):
        a, e, l = fixture()
        rows = reconcile(a, e, l, stamp(60), SALT)
        reference = sql_reference(a, e, l)
        self.assertEqual(sorted(rows, key=lambda r: r["customer_id"]), reference)
        config, _ = load_config(ROOT / "config/simulation.json")
        config.update(salt=SALT, bootstrap_replicates=100)
        result = analyze(pd.DataFrame(rows), config, len(a))
        self.assertEqual(result["status"], "DESCRIPTIVE")
        self.assertFalse(result["decision_allowed"])
        means = pd.DataFrame(reference).groupby("assignment")["loss"].mean()
        self.assertAlmostEqual(result["baseline"]["delta"], means[1]-means[0])
    def test_preperiod_imbalance_warning_blocks_analysis(self):
        a, e, l = fixture(balanced_preperiod=False)
        rows = reconcile(a, e, l, stamp(60), SALT)
        config, _ = load_config(ROOT / "config/simulation.json")
        config.update(salt=SALT, bootstrap_replicates=100)
        result = analyze(pd.DataFrame(rows), config, len(a))
        self.assertEqual(result["status"], "BLOCKED")
        self.assertEqual(result["qa"]["status"], "WARN")
        self.assertFalse(result["decision_allowed"])
        self.assertTrue(any("pre-count balance" in warning for warning in result["qa"]["warnings"]))

    def test_immature_label_blocks_pipeline(self):
        a, e, l = fixture()
        l[0]["finalized_at"] = stamp(29)
        with self.assertRaisesRegex(ValueError, "label not mature"):
            reconcile(a, e, l, stamp(60), SALT)
if __name__ == "__main__":
    unittest.main()
