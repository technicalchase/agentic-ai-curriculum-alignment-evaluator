"""Check task_scope.topic field across all profiles."""
import json, glob, sys
sys.stdout.reconfigure(encoding="utf-8")
for f in sorted(glob.glob("data/profiles/*.json")):
    with open(f, encoding="utf-8") as fh:
        p = json.load(fh)
    ts = p.get("task_scope", {})
    keys = list(ts.keys()) if ts else []
    topic = ts.get("topic", "(none)")[:80] if ts else "(none)"
    pid = p["profile_id"]
    print(f"{pid}: task_scope.keys={keys}")
    print(f"  topic: {topic!r}")
