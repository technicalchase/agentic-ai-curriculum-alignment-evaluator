"""Inspect agent knowledge_state fields to diagnose empty Normal section."""
import json

with open("data/agents/sprint2_agents.json", encoding="utf-8") as f:
    agents = json.load(f)

print("=== Agent knowledge_state fields per condition ===")
for a in agents[:6]:  # first 6 = all 3 conditions for 2 profiles
    cond = a["learner_condition"]
    ks = a.get("knowledge_state", {})
    gap   = ks.get("gap_description", "")
    lapse = ks.get("lapse_description", "")
    prior = ks.get("prior_demonstration", "")
    summary = ks.get("summary", "")
    print(f"  [{cond}] {a['agent_id']}")
    print(f"    gap_description:     {repr(gap[:70]) if gap else '(empty)'}")
    print(f"    lapse_description:   {repr(lapse[:70]) if lapse else '(empty)'}")
    print(f"    prior_demonstration: {repr(prior[:70]) if prior else '(empty)'}")
    print(f"    summary:             {repr(summary[:70]) if summary else '(empty)'}")
    print(f"    all keys:            {list(ks.keys())}")
    print()

print("=== Template renders agent-knowledge section only if: ===")
print("  gap_description  is truthy  -> Normal agent never has this")
print("  lapse_description is truthy -> Normal agent never has this")
print("  prior_demonstration is truthy -> this is the ONLY field for Normal")
print()
print("=== How many Normal agents have prior_demonstration set? ===")
normal_agents = [a for a in agents if a["learner_condition"] == "Normal"]
has_prior = [a for a in normal_agents if a.get("knowledge_state", {}).get("prior_demonstration")]
print(f"  Normal agents total:         {len(normal_agents)}")
print(f"  With prior_demonstration:    {len(has_prior)}")
print(f"  Without prior_demonstration: {len(normal_agents) - len(has_prior)}")
if has_prior:
    for a in has_prior[:3]:
        print(f"    {a['agent_id']}: {repr(a['knowledge_state']['prior_demonstration'][:80])}")
