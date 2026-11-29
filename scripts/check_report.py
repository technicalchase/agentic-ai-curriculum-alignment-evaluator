import json, sys
sys.path.insert(0, 'src')
with open('results/sprint2_benchmark_report.json', encoding='utf-8') as f:
    r = json.load(f)
for ccr in r['cross_context_results']:
    if ccr['scenario_id'] in ('EE_S06', 'EE_S08'):
        print(f"\n=== {ccr['scenario_id']} ==> {ccr['attribution_label']}")
        print(f"  rationale: {ccr['comparative_rationale'][:300]}")
print("\nNC summary:", r.get('negative_control_summary',''))
print("SP accuracy:", r['single_profile_accuracy'])
print("ATTR accuracy:", r['paired_attribution_accuracy'])
