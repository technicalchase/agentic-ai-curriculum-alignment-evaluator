"""
P8.2 Demo Smoke Test — IBM SkillsBuild AI Experiential Learning Lab
Verifies that all GUI routes, API endpoints and exhibit PDF routes load
correctly with IBM credentials unset (Demo Mode, no external API calls).

Run:
    python scripts/smoke_test_p8_2.py

Expected output: all checks PASS, exit code 0.
"""
import sys
import os
import json

# Ensure src/ is on the path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

# Unset all watsonx credentials — simulates a clean demo environment
for key in ("WATSONX_API_KEY", "WATSONX_SPACE_ID", "WATSONX_URL",
            "WATSONX_MODEL_ID", "WATSONX_PROJECT_ID"):
    os.environ.pop(key, None)
os.environ.setdefault("FLASK_SECRET", "smoke-test-p8-2")

from app import app  # noqa: E402  (import after path/env setup)

client = app.test_client()
failures = []


def check(label, condition, detail=""):
    status = "PASS" if condition else "FAIL"
    if not condition:
        failures.append(label)
    suffix = f"  ({detail})" if detail else ""
    print(f"  [{status}] {label}{suffix}")


print("=" * 60)
print("P8.2 Demo Smoke Test — credentials unset")
print("=" * 60)

# ------------------------------------------------------------------
# 1. All page routes return HTTP 200
# ------------------------------------------------------------------
print("\n--- Page routes ---")
page_routes = [
    ("/", "Landing page"),
    ("/research", "Research Overview"),
    ("/visuals", "Visual Frameworks"),
    ("/curriculum", "Curriculum & Evidence Library"),
    ("/simulation", "Agent Simulation (no preset)"),
    ("/simulation?preset=preset_1&step=1", "Preset 1 step 1"),
    ("/simulation?preset=preset_2&step=2", "Preset 2 step 2"),
    ("/simulation?preset=preset_3&step=3", "Preset 3 step 3"),
    ("/results", "Results & Analysis"),
    ("/bmc", "Business Model Canvas"),
    ("/simulation?presentation=1", "Presentation View"),
]
for url, label in page_routes:
    r = client.get(url)
    check(label, r.status_code == 200, f"HTTP {r.status_code}")

# ------------------------------------------------------------------
# 2. Exhibit PDF routes — spot-check one per country + A5 specifically
# ------------------------------------------------------------------
print("\n--- Exhibit PDF routes ---")
exhibit_routes = [
    "/curriculum_sources/us/exhibit_A5_umass_cs250_spring_2024_syllabus.pdf",
    "/curriculum_sources/us/exhibit_A6_randall_2024_research_paper.pdf",
    "/curriculum_sources/japan/exhibit_B1_japan_mcs_t214_syllabus.pdf",
    "/curriculum_sources/vietnam/exhibit_C1_vietnam_apcs_program_descriptions.pdf",
    "/curriculum_sources/thailand/exhibit_d2_regex_lecture.pdf",
    "/curriculum_sources/indonesia/exhibit_e1_jti010_original.pdf",
]
for url in exhibit_routes:
    r = client.get(url)
    check(url.split("/")[-1], r.status_code == 200, f"HTTP {r.status_code}")

# A5 download
r = client.get(
    "/curriculum_sources/us/exhibit_A5_umass_cs250_spring_2024_syllabus.pdf"
    "?download=1"
)
cd = r.headers.get("Content-Disposition", "")
check(
    "A5 download Content-Disposition",
    r.status_code == 200 and "attachment" in cd,
    cd,
)

# ------------------------------------------------------------------
# 3. Security checks — all must return 404
# ------------------------------------------------------------------
print("\n--- Security checks ---")
security_checks = [
    ("/curriculum_sources/admin/secret.pdf", "Disallowed country"),
    ("/curriculum_sources/us/exhibit_A.txt", "Non-PDF extension"),
    ("/curriculum_sources/us/../.github/workflows/ci.yml", "Path traversal"),
]
for url, label in security_checks:
    r = client.get(url)
    check(label, r.status_code == 404, f"HTTP {r.status_code}")

# ------------------------------------------------------------------
# 4. API endpoints
# ------------------------------------------------------------------
print("\n--- API endpoints ---")

r = client.post("/api/reset_demo")
data = json.loads(r.data)
check("POST /api/reset_demo", r.status_code == 200 and data.get("status") == "reset",
      f"HTTP {r.status_code}")

payload = json.dumps({
    "scenario_id": "EE_S06",
    "reviewer": "smoke-test-p8-2",
    "decision": "Confirm_II",
    "notes": "P8.2 automated smoke test",
})
r = client.post("/api/human_review", data=payload,
                content_type="application/json")
data2 = json.loads(r.data)
check("POST /api/human_review", r.status_code == 201 and data2.get("status") == "saved",
      f"HTTP {r.status_code}")

# 404 handler
r = client.get("/nonexistent_page")
check("404 error handler", r.status_code == 404, f"HTTP {r.status_code}")

# ------------------------------------------------------------------
# 5. Summary
# ------------------------------------------------------------------
print("\n" + "=" * 60)
if failures:
    print(f"RESULT: FAIL — {len(failures)} check(s) failed:")
    for f in failures:
        print(f"  - {f}")
    sys.exit(1)
else:
    print("RESULT: PASS — all checks passed (Demo Mode, no credentials)")
    sys.exit(0)
