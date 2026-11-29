"""
_smoke_gui.py — Route and figure smoke test for the Flask GUI.
Run from repo root: .venv\Scripts\python.exe scripts\_smoke_gui.py
"""
import json, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
from app import app, FIGURES, _load_report

client = app.test_client()
errors = []

# --- Figure routes ---
print("=== Figure routes ===")
for fig in FIGURES:
    r = client.get(f"/static/figures/{fig['filename']}")
    size = len(r.data)
    status = "OK" if r.status_code == 200 and size > 1000 else "FAIL"
    print(f"  [{status}] {fig['filename']}: HTTP {r.status_code} ({size} bytes)")
    if status == "FAIL":
        errors.append(f"Figure {fig['filename']}: {r.status_code}")

# --- Main routes ---
print("\n=== Main routes ===")
for route in ["/", "/research", "/visuals", "/curriculum", "/simulation", "/results", "/bmc"]:
    r = client.get(route)
    status = "OK" if r.status_code == 200 else "FAIL"
    print(f"  [{status}] {route}: HTTP {r.status_code}")
    if status == "FAIL":
        errors.append(f"Route {route}: {r.status_code}")

# --- Simulation presets ---
print("\n=== Simulation presets ===")
for preset in ["preset_1", "preset_2", "preset_3"]:
    for step in [1, 2, 3, 4]:
        r = client.get(f"/simulation?preset={preset}&step={step}")
        status = "OK" if r.status_code == 200 else "FAIL"
        print(f"  [{status}] preset={preset} step={step}: HTTP {r.status_code}")
        if status == "FAIL":
            errors.append(f"Preset {preset} step {step}: {r.status_code}")

# --- Scenario detail for all 10 scenarios (preset_3) ---
print("\n=== Scenario detail (preset_3, 10 scenarios) ===")
with open("data/sprint2_expected_labels.json", encoding="utf-8") as f:
    labels = json.load(f)
for s in labels.get("scenarios", []):
    sid = s["scenario_id"]
    r = client.get(f"/simulation?preset=preset_3&scenario={sid}&step=3")
    status = "OK" if r.status_code == 200 else "FAIL"
    print(f"  [{status}] scenario={sid}: HTTP {r.status_code}")
    if status == "FAIL":
        errors.append(f"Scenario {sid}: {r.status_code}")

# --- Report summary ---
print("\n=== Benchmark report ===")
report = _load_report()
mode = report["run_metadata"]["model_configuration"]["mode"]
sp   = report["single_profile_accuracy"]
at   = report["paired_attribution_accuracy"]
tot  = report["run_metadata"]["total_evaluations"]
print(f"  mode:                      {mode}")
print(f"  single_profile_accuracy:   {sp} ({report['single_profile_correct']}/{report['single_profile_total']})")
print(f"  paired_attribution_accuracy: {at} ({report['paired_attribution_correct']}/{report['paired_attribution_total']})")
print(f"  total_evaluations:         {tot}")
print(f"  cross_profile_difference_found: {report['cross_profile_difference_found']}")
print(f"  all_citations_valid:       {report['all_citations_valid']}")

# --- Summary ---
print()
if errors:
    print(f"FAIL — {len(errors)} issue(s):")
    for e in errors:
        print(f"  - {e}")
    sys.exit(1)
else:
    print("ALL CHECKS PASSED")
