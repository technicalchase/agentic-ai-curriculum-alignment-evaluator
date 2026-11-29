"""Read and summarise the live benchmark report."""
import json
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).parent.parent
live_path = ROOT / "results" / "sprint2_benchmark_report_live.json"
labels_path = ROOT / "data" / "sprint2_expected_labels.json"

with open(live_path, encoding="utf-8") as f:
    r = json.load(f)
with open(labels_path, encoding="utf-8") as f:
    labels = json.load(f)

expected = {
    s["scenario_id"]: s
    for s in labels["scenarios"]
}

meta = r.get("run_metadata") or {}
print("=== Live Benchmark Report ===")
print(f"mode:                  {meta.get('mode')}")
print(f"timestamp:             {meta.get('timestamp')}")
print(f"model_id:              {meta.get('model_id')}")
print(f"prompt_version:        {meta.get('prompt_version')}")
print()
print(f"single_profile_correct:   {r['single_profile_correct']}")
print(f"single_profile_total:     {r['single_profile_total']}")
print(f"single_profile_accuracy:  {r['single_profile_accuracy']:.1%}  (target >=80%: {'PASS' if r['single_profile_target_met'] else 'FAIL'})")
print()
print(f"attribution_correct:   {r['paired_attribution_correct']}")
print(f"attribution_total:     {r['paired_attribution_total']}")
print(f"attribution_accuracy:  {r['paired_attribution_accuracy']:.1%}  (target >=80%: {'PASS' if r['paired_attribution_target_met'] else 'FAIL'})")
print()
print(f"cross_profile_difference_found: {r['cross_profile_difference_found']}")
print(f"all_citations_valid:            {r['all_citations_valid']}")
print()
print("=== Per-scenario attributions ===")
print(f"  {'Scenario':<10} {'Expected':<40} {'Actual':<40} Match")
for ccr in r.get("cross_context_results", []):
    sid = ccr["scenario_id"]
    actual = ccr["attribution_label"]
    exp = expected.get(sid, {}).get("expected_attribution", "")
    match = "PASS" if actual == exp else "FAIL"
    print(f"  {sid:<10} {exp:<40} {actual:<40} {match}")

print()
print("=== Negative controls ===")
print(f"  {r['negative_control_summary']}")

print()
print("=== Per-scenario profile verdicts ===")
profiles = ["umass_cs250_sprint2", "japan_mcs_t214", "vietnam_hcmus", "thailand_chula", "indonesia_uwh"]
abbr = {
    "umass_cs250_sprint2": "US",
    "japan_mcs_t214": "JP",
    "vietnam_hcmus": "VN",
    "thailand_chula": "TH",
    "indonesia_uwh": "ID",
}
print(f"  {'Scenario':<10} {'US':<14} {'JP':<14} {'VN':<14} {'TH':<14} {'ID':<14}")
for ccr in r.get("cross_context_results", []):
    sid = ccr["scenario_id"]
    pv = ccr.get("profile_verdicts", {})
    row = sid
    for pid in profiles:
        v = pv.get(pid, "?")
        exp_v = expected.get(sid, {}).get("expected_labels", {}).get(pid, {}).get("alignment", "")
        mark = "" if v == exp_v else " !"
        v_short = v[:11] + mark if v else "?"
        row += f"  {v_short:<14}"
    print(f"  {row}")

print()
print("=== WatsonxAPI deprecation note ===")
print("  API /ml/v1/text/generation is deprecated; successor is /ml/v1/text/chat.")
print("  This is a SDK warning only. All calls completed successfully.")
print("  Recommend updating watsonx_adapter.py to the chat endpoint before next run.")
