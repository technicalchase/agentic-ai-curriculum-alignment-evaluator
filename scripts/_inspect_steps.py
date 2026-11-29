"""Diagnose step content differences and scenario grid persistence."""
import sys, os
os.environ["PYTHONIOENCODING"] = "utf-8"
sys.stdout.reconfigure(encoding="utf-8")

from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
from app import app

client = app.test_client()

# --- Issue 1: steps 2/3/4 showing same content ---
print("=== Step content differences (EE_S01 selected) ===")
step_html = {}
for step in [1, 2, 3, 4]:
    r = client.get(f"/simulation?preset=preset_3&scenario=EE_S01&step={step}")
    step_html[step] = r.data.decode("utf-8")

for s in [2, 3, 4]:
    s1 = set(step_html[1].splitlines())
    sn = set(step_html[s].splitlines())
    added   = [l.strip() for l in (sn - s1) if l.strip() and "step" in l.lower()]
    removed = [l.strip() for l in (s1 - sn) if l.strip() and "step" in l.lower()]
    print(f"  Step {s} vs Step 1 (step-related lines changed): {len(added)+len(removed)}")
    for l in (added + removed)[:4]:
        print(f"    {l[:120]}")

# Key question: is any content block gated on `step`?
print()
print("=== Template step-gated blocks (looking for {% if step == N %}) ===")
with open("src/templates/agent_simulation.html", encoding="utf-8") as f:
    tmpl = f.read()

import re
step_conditions = re.findall(r'\{%[^%]*step[^%]*%\}', tmpl)
for sc in step_conditions:
    print(f"  {sc}")

# --- Issue 2: Scenario grid always present ---
print()
print("=== Scenario grid visibility per step (no scenario selected) ===")
for step in [1, 2, 3, 4]:
    r = client.get(f"/simulation?preset=preset_3&step={step}")
    html = r.data.decode("utf-8")
    print(f"  step={step}: grid={'YES' if 'scenario-grid' in html else 'NO'}, "
          f"detail={'YES' if 'scenario-detail' in html else 'NO'}, "
          f"comparison={'YES' if 'comparison-section' in html else 'NO'}")

print()
print("=== Scenario grid visibility per step (EE_S01 selected) ===")
for step in [1, 2, 3, 4]:
    r = client.get(f"/simulation?preset=preset_3&scenario=EE_S01&step={step}")
    html = r.data.decode("utf-8")
    print(f"  step={step}: grid={'YES' if 'scenario-grid' in html else 'NO'}, "
          f"detail={'YES' if 'scenario-detail' in html else 'NO'}, "
          f"comparison={'YES' if 'comparison-section' in html else 'NO'}")

# --- Issue 3: Normal learner empty <details> ---
print()
print("=== Normal agent details block output in rendered HTML ===")
r = client.get("/simulation?preset=preset_3&scenario=EE_S01&step=3")
html = r.data.decode("utf-8")
# Find all agent-detail blocks
agent_blocks = re.findall(r'<details class="agent-detail[^"]*">(.*?)</details>', html, re.DOTALL)
print(f"  Total <details class='agent-detail'> blocks: {len(agent_blocks)}")
for i, block in enumerate(agent_blocks[:3]):
    summary = re.search(r'<summary>(.*?)</summary>', block, re.DOTALL)
    agent_knowledge = re.search(r'<div class="agent-knowledge">(.*?)</div>', block, re.DOTALL)
    summary_text = re.sub(r'<[^>]+>', '', summary.group(1)).strip() if summary else "(none)"
    knowledge_text = re.sub(r'<[^>]+>', '', agent_knowledge.group(1)).strip() if agent_knowledge else "(EMPTY)"
    print(f"  Block {i+1}: summary={repr(summary_text[:60])}")
    print(f"           knowledge={repr(knowledge_text[:80])}")

# Check how many Normal blocks have empty knowledge divs
normal_blocks = [b for b in agent_blocks if re.search(r'badge-normal', b)]
empty_normal  = [b for b in normal_blocks if not re.search(r'<p>', b)]
print(f"  Normal blocks: {len(normal_blocks)}, with empty knowledge div: {len(empty_normal)}")
