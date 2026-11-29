"""Results vs backend verification — called by verify_demo_results check."""
import sys
import os
import json

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
for key in ("WATSONX_API_KEY", "WATSONX_SPACE_ID", "WATSONX_URL",
            "WATSONX_MODEL_ID"):
    os.environ.pop(key, None)
os.environ.setdefault("FLASK_SECRET", "verify-test")

from app import app, _load_report, _load_labels  # noqa: E402

report = _load_report()
labels = _load_labels()

print("Backend report mode:", report.get("mode"))
print("Backend timestamp :", report.get("timestamp"))
print("single_profile_accuracy     :", report.get("single_profile_accuracy"))
print("paired_attribution_accuracy :", report.get("paired_attribution_accuracy"))
print()

exp_attr = {s["scenario_id"]: s["expected_attribution"]
            for s in labels.get("scenarios", [])}
act_attr = {ccr["scenario_id"]: ccr["attribution_label"]
            for ccr in report.get("cross_context_results", [])}

failures = []
print("Attribution match (expected vs actual):")
for sid in sorted(exp_attr):
    expected = exp_attr[sid]
    actual = act_attr.get(sid, "MISSING")
    ok = expected == actual
    if not ok:
        failures.append(sid)
    mark = "PASS" if ok else "FAIL"
    print(f"  [{mark}] {sid}: expected={expected!r}  actual={actual!r}")

print()
client = app.test_client()
r = client.get("/results")
html = r.data.decode("utf-8", errors="replace")

# Template truncates 'Consistent_With_' prefix for display brevity.
# Verify the displayed truncated form (what the researcher sees).
print("Attribution labels in /results HTML (displayed form):")
label_failures = []
for attr in set(act_attr.values()):
    displayed = attr.replace("Consistent_With_", "")
    present = displayed in html
    if not present:
        label_failures.append(attr)
    mark = "PASS" if present else "FAIL"
    print(f"  [{mark}] {attr!r} -> displayed as {displayed!r}")

sp = str(report.get("single_profile_accuracy", ""))
at = str(report.get("paired_attribution_accuracy", ""))
sp_ok = sp in html
at_ok = at in html
print()
sp_mark = "PASS" if sp_ok else "FAIL"
at_mark = "PASS" if at_ok else "FAIL"
print(f"  [{sp_mark}] single_profile_accuracy ({sp!r}) in HTML")
print(f"  [{at_mark}] paired_attribution_accuracy ({at!r}) in HTML")

print()
if failures or label_failures or not sp_ok or not at_ok:
    print("RESULT: FAIL")
    sys.exit(1)
else:
    print("RESULT: PASS — displayed results match backend records")
    sys.exit(0)
