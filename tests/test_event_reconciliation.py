import copy
import unittest
from datetime import datetime, timedelta, timezone
from scripts.event_reconciliation import arm_for, reconcile

SALT = "fixture:"
T0 = datetime(2026, 1, 1, tzinfo=timezone.utc)
def stamp(days):
    return (T0 + timedelta(days=days)).isoformat()

def fixture():
    ids = ["toy-a", "toy-b"]
    arms = [int(arm_for(SALT, c)) for c in ids]
    assignments = [{"customer_id": c, "assignment": x, "enrolled_at": stamp(0), "enrollment_event_id": eid}
                   for c, x, eid in zip(ids, arms, ["en", "b-en"])]
    def event(eid, cid, days, score, cnp, completed, revenue, arm):
        return {"event_id": eid, "customer_id": cid, "occurred_at": stamp(days), "score_percentile": score,
                "card_not_present": cnp, "completed": completed, "revenue": revenue, "assigned_arm": arm}
    events = [event("old", ids[0], -61, 95, False, True, 5, None),
              event("pre", ids[0], -60, 98, True, True, 7, None),
              event("en", ids[0], 0, 90, True, True, 20, arms[0]),
              event("later", ids[0], 1, 98, True, False, 0, arms[0]),
              event("end", ids[0], 30, 90, True, True, 99, arms[0]),
              event("b-en", ids[1], 0, 95, True, False, 0, arms[1])]
    labels = [{"event_id": "en", "status": "legitimate", "loss": 0, "finalized_at": stamp(30)},
              {"event_id": "later", "status": "fraud", "loss": 100, "finalized_at": stamp(31)},
              {"event_id": "b-en", "status": "fraud", "loss": 4, "finalized_at": stamp(30)}]
    return assignments, events, labels

class EventReconciliationTest(unittest.TestCase):
    def test_hand_calculated_and_order_independent(self):
        a, e, l = fixture()
        rows = reconcile(a, e, l, stamp(60), SALT)
        self.assertEqual(rows, [
            {"customer_id": "toy-a", "assignment": a[0]["assignment"], "pre_count": 1,
             "attempts": 1, "completed": 1, "revenue": 20, "loss": 100},
            {"customer_id": "toy-b", "assignment": a[1]["assignment"], "pre_count": 0,
             "attempts": 0, "completed": 0, "revenue": 0, "loss": 4}])
        self.assertEqual(rows, reconcile(a, list(reversed(e)), list(reversed(l)), stamp(60), SALT))

    def test_reject_incomplete_or_inconsistent_records(self):
        def duplicate_event(a, e, l): e.append(copy.deepcopy(e[0]))
        def duplicate_roster(a, e, l): a.append(copy.deepcopy(a[0]))
        def unknown_customer(a, e, l): e[0]["customer_id"] = "unknown"
        def switched_arm(a, e, l): e[3]["assigned_arm"] = 1 - a[0]["assignment"]
        def bad_hash(a, e, l): a[0]["assignment"] = 1 - a[0]["assignment"]
        def earlier_eligible(a, e, l): e[1]["score_percentile"] = 90
        def tie(a, e, l):
            other = copy.deepcopy(e[2]); other["event_id"] = "tie"; e.append(other)
        def missing(a, e, l): l.pop()
        def duplicate_label(a, e, l): l.append(copy.deepcopy(l[0]))
        def early_label(a, e, l): l[1]["finalized_at"] = stamp(30)
        def future_label(a, e, l): l[1]["finalized_at"] = stamp(61)
        def negative_loss(a, e, l): l[1]["loss"] = -1
        def legitimate_loss(a, e, l): l[0]["loss"] = 1
        def unknown_status(a, e, l): l[0]["status"] = "pending"
        def outside_label(a, e, l): l.append({"event_id": "end", "status": "fraud", "loss": 1, "finalized_at": stamp(60)})
        def naive_time(a, e, l): e[0]["occurred_at"] = "2025-10-01T00:00:00"
        for change in (duplicate_event, duplicate_roster, unknown_customer, switched_arm, bad_hash,
                       earlier_eligible, tie, missing, duplicate_label, early_label, future_label, negative_loss,
                       legitimate_loss, unknown_status, outside_label, naive_time):
            with self.subTest(change=change.__name__):
                a, e, l = fixture(); change(a, e, l)
                with self.assertRaises(ValueError):
                    reconcile(a, e, l, stamp(60), SALT)

    def test_cutoff_and_missing_field_fail_closed(self):
        a, e, l = fixture()
        with self.assertRaisesRegex(ValueError, "not mature"):
            reconcile(a, e, l, stamp(59), SALT)
        del e[2]["assigned_arm"]
        with self.assertRaises(KeyError):
            reconcile(a, e, l, stamp(60), SALT)

if __name__ == "__main__":
    unittest.main()
