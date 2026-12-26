"""Synthetic fixture-only event reconciliation. Not a production data adapter."""
import hashlib
import math
from datetime import datetime, timedelta, timezone

def timestamp(value):
    try:
        dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except (AttributeError, TypeError, ValueError) as exc:
        raise ValueError("invalid timestamp") from exc
    if dt.tzinfo is None or dt.utcoffset() is None:
        raise ValueError("timestamp must include timezone")
    return dt.astimezone(timezone.utc)

def number(value, name):
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value) or value < 0:
        raise ValueError("invalid " + name)
    return value

def arm_for(salt, customer_id):
    return int.from_bytes(hashlib.sha256((salt + customer_id).encode()).digest(), "big") % 1000 < 500

def reconcile(assignments, events, labels, cutoff, salt):
    """Return customer-level synthetic rows, or fail before returning any rows.

    This only checks supplied records. It cannot establish source completeness,
    realistic labels, or validity for a real decision.
    """
    end = timestamp(cutoff)
    if not isinstance(salt, str) or not salt:
        raise ValueError("nonempty salt required")
    roster = {}
    for a in assignments:
        cid = a["customer_id"]
        if not isinstance(cid, str) or not cid or cid in roster:
            raise ValueError("duplicate or empty customer")
        if type(a["assignment"]) is not int or a["assignment"] not in (0, 1) or a["assignment"] != int(arm_for(salt, cid)):
            raise ValueError("assignment mismatch")
        enrolled = timestamp(a["enrolled_at"])
        if end < enrolled + timedelta(days=60):
            raise ValueError("customer not mature")
        roster[cid] = (a, enrolled)
    if not roster:
        raise ValueError("empty roster")
    by_id, by_customer = {}, {cid: [] for cid in roster}
    for event in events:
        eid, cid = event["event_id"], event["customer_id"]
        if not isinstance(eid, str) or not eid or eid in by_id or cid not in roster:
            raise ValueError("duplicate event or unknown customer")
        when = timestamp(event["occurred_at"])
        if when > end:
            raise ValueError("future event")
        score = number(event["score_percentile"], "score")
        if score > 100 or type(event["card_not_present"]) is not bool or type(event["completed"]) is not bool:
            raise ValueError("invalid event fields")
        number(event["revenue"], "revenue")
        a, enrolled = roster[cid]
        logged = event["assigned_arm"]
        if when >= enrolled:
            if type(logged) is not int or logged != a["assignment"]:
                raise ValueError("assignment changed or missing")
        elif logged is not None:
            raise ValueError("pre-enrollment assignment present")
        by_id[eid] = (event, when)
        by_customer[cid].append((event, when))
    final = {}
    for label in labels:
        eid = label["event_id"]
        if eid not in by_id or eid in final:
            raise ValueError("duplicate or unknown label")
        event, when = by_id[eid]
        _, enrolled = roster[event["customer_id"]]
        if not enrolled <= when < enrolled + timedelta(days=30):
            raise ValueError("label outside exposure window")
        finalized = timestamp(label["finalized_at"])
        if finalized < when + timedelta(days=30) or finalized > end:
            raise ValueError("label not mature at cutoff")
        if label["status"] not in ("fraud", "legitimate"):
            raise ValueError("unknown label status")
        loss = number(label["loss"], "loss")
        if label["status"] == "legitimate" and loss != 0:
            raise ValueError("legitimate label has loss")
        final[eid] = label
    rows = []
    for cid, (a, enrolled) in roster.items():
        history = by_customer[cid]
        eligible = sorted((when, e["event_id"]) for e, when in history if e["card_not_present"] and 90 <= e["score_percentile"] < 98)
        if len(eligible) > 1 and eligible[0][0] == eligible[1][0]:
            raise ValueError("ambiguous first eligible timestamp")
        if not eligible or eligible[0] != (enrolled, a["enrollment_event_id"]):
            raise ValueError("first eligible event mismatch")
        window = [e for e, when in history if enrolled <= when < enrolled + timedelta(days=30)]
        if any(e["event_id"] not in final for e in window):
            raise ValueError("missing final label")
        legitimate = [e for e in window if final[e["event_id"]]["status"] == "legitimate"]
        rows.append({"customer_id": cid, "assignment": a["assignment"],
                     "pre_count": sum(enrolled - timedelta(days=60) <= when < enrolled for _, when in history),
                     "attempts": len(legitimate), "completed": sum(e["completed"] for e in legitimate),
                     "revenue": sum(e["revenue"] for e in legitimate),
                     "loss": sum(final[e["event_id"]]["loss"] for e in window)})
    return rows
