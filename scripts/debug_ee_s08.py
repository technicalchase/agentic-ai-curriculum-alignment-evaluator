import json, sys
sys.path.insert(0, 'src')
from schemas import InstitutionalProfile, FeedbackScenario

# Check what the evaluator produces for EE_S08 on umass_cs250_sprint2 and indonesia_uwh
with open('data/profiles/umass_cs250_sprint2.json', encoding='utf-8') as f:
    us_profile = InstitutionalProfile.model_validate(json.load(f))
with open('data/profiles/indonesia_uwh.json', encoding='utf-8') as f:
    id_profile = InstitutionalProfile.model_validate(json.load(f))

scenarios = json.load(open('data/scenarios_sprint2.json', encoding='utf-8'))
ee_s08 = next(s for s in scenarios if s['scenario_id'] == 'EE_S08')
scenario = FeedbackScenario.model_validate(ee_s08)

print("EE_S08 feedback:", scenario.ai_feedback_text[:200])
print("EE_S08 attempt:", scenario.student_attempt)
print()

from evaluator import _dfa_reference_present, _feedback_identifies_error, _proof_language_present, _self_contradictory

fb = scenario.ai_feedback_text
print("dfa_ref:", _dfa_reference_present(fb))
print("identifies_error:", _feedback_identifies_error(fb))
print("proof_lang:", _proof_language_present(fb))
print("self_contradictory:", _self_contradictory(fb))
print("+ in feedback:", "+" in fb)
print("| in feedback:", "|" in fb)

# Check correct constructions
correct = {"(aa|bb|(ab|ba)(aa|bb)*(ab|ba))*", "((aa)|(bb)|(ab|ba)((aa)|(bb))*(ab|ba))*"}
print("student is correct:", scenario.student_attempt.strip() in correct)
