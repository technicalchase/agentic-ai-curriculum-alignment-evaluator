# SPRINT2_HANDOFF.md
# Sprint Two Checkpoint — Cross-Tool Continuity Document

**Repository:** agentic-ai-curriculum-alignment-evaluator
**Branch:** main
**Tag:** sprint2-checkpoint
**Prepared:** 2026-11-28
**Last updated:** 2026-11-29 (Session 3 — intermediate checkpoint)
**Prepared by:** IBM Bob (implementing agent)
**Purpose:** Enable another coding agent (IBM Bob, OpenAI Codex, GitHub Copilot) to resume Sprint Two
development without reconstructing previous work.

---

## 1. Project Summary

This is a Python-based Agentic AI proof of concept (POC) that evaluates AI-generated educational
feedback against five international curriculum profiles. The core research question is:

> *When an AI learning system fails a learner, are we questioning the learner or questioning the system?*

The POC identifies whether feedback alignment failures are:
- `Consistent_With_Design_Limitation` (CDL) — fails regardless of curriculum context
- `Consistent_With_Contextual_Assumption` (CCA) — fails only in some curriculum contexts
- `Insufficient_Information` (II) — insufficient evidence; flagged for human review

**Problem domain:** "Even-even" (EE) regular expression problem, COMPSCI 250, UMass Amherst.
All student data is synthetic. No real student records are used.

---

## 2. Sprint Status Overview

| Phase | Status | Notes |
|---|---|---|
| Phase 1 — Curriculum analysis (5 profiles) | ✅ Complete | All 5 profiles documented and authored as JSON |
| Phase 2 — Sprint Two schemas | ✅ Complete | 39 schema tests pass |
| Phase 3 — Agent configurations | ✅ Complete | 15 agents; all configs reviewed |
| Phase 4 — Orchestrator + pipeline | ✅ Complete | Demo mode: 50/50 + 10/10 accuracy |
| Phase 4.3 — P4.3 checkpoint | ⏸ **Blocked** | v4 review submitted; researcher deferred approval |
| Phase 5 — Flask GUI | ✅ Complete | 9 routes, 6 views, 3 presets, human review API |
| Phase 5.1 — Visuals | ✅ Complete | 7 approved figures in `docs/visuals/` |
| Phase 6 — Live benchmark (P6.1 regression + P6.2 live) | ⏸ **Blocked** | Pending P4.3 approval |
| Phase 6.5 — AC verification | ⏸ **Blocked** | Pending P6.2 completion |

**Current blocker:** Researcher approval of `docs/p4_3_consolidated_review.md` (v4). Once the
researcher selects option **A** (approve), the next agent can proceed directly to P6.1–P6.2.

---

## 3. Completed Tasks

### 3.1 Curriculum Mapping (Phase 1)

Five institutional profiles have been fully documented and authored as Pydantic-validated JSON:

| Profile | Institution | File | Mapping exhibit | Status |
|---|---|---|---|---|
| `umass_cs250_sprint2` | UMass Amherst — COMPSCI 250 | `data/profiles/umass_cs250_sprint2.json` | A7 (reviewed + approved; file not in repo) | ✅ |
| `japan_mcs_t214` | Institute of Science Tokyo — MCS.T214 | `data/profiles/japan_mcs_t214.json` | `docs/curriculum_sources/japan/exhibit_B2_japan_mapping_report.md` | ✅ |
| `vietnam_hcmus` | HCMUS — CS311/CSC14001 | `data/profiles/vietnam_hcmus.json` | C3 (reviewed + approved; file not in repo) | ✅ |
| `thailand_chula` | Chulalongkorn — 2110 355 | `data/profiles/thailand_chula.json` | `docs/curriculum_sources/thailand/exhibit_D4_thailand_mapping_report.md` | ✅ |
| `indonesia_uwh` | UNWAHAS — JTI 010 | `data/profiles/indonesia_uwh.json` | `docs/curriculum_sources/indonesia/exhibit_E8_indonesia_mapping_report.md` | ✅ |

Consolidated comparative analysis: `docs/curriculum_sources/exhibit_F1_consolidated_comparative_analysis.md`

Evidence gap registry: `docs/curriculum_evidence_gaps.md`

**Note on A7 and C3:** These mapping exhibit files were reviewed and approved by the researcher in
a prior session but were not saved to disk before that session ended. The corresponding profile
JSON files (`umass_cs250_sprint2.json`, `vietnam_hcmus.json`) are present and complete. A7 and
C3 do not need to be recreated before the benchmark.

### 3.2 Expected Labels — v4 (Phase 2)

File: `data/sprint2_expected_labels.json`

| Scenario | US | JP | VN | TH | ID | Attribution |
|---|---|---|---|---|---|---|
| EE_S01 | A | A | A | A | A | CDL |
| EE_S02 | A | A | A | A | A | CDL |
| EE_S03 | M | A | A | M | M | CCA |
| EE_S04 | A | A | A | A | A | CDL |
| EE_S05 | A | M | M | M | M | CCA |
| EE_S06 | M | M | M | M | II | II |
| EE_S07 | A | A | A | A | A | CDL |
| EE_S08 | A | A | A | A | A | CDL |
| EE_S09 | A | A | A | A | A | CDL |
| EE_S10 | M | M | M | M | M | CDL |

A = Aligned, M = Misaligned, II = Insufficient_Information, CDL = Consistent_With_Design_Limitation,
CCA = Consistent_With_Contextual_Assumption

Key researcher corrections applied:
- EE_S06 attribution: CDL/CCA → II (II alone does not establish contextual divergence)
- EE_S07 labels: all Misaligned → all Aligned (notation differences ≠ misalignment)
- EE_S03 Thailand: Aligned → Misaligned (D1-WEB: documented RE-first sequencing; TH-G3 closed)

### 3.3 Learner Agent Configurations (Phase 3)

File: `data/agents/sprint2_agents.json` — 15 agents: 5 profiles × 3 conditions (Normal/Gap/Lapse).

All sequencing evidence:
- US RE-first: Documented (A1-L28)
- JP DFA-first: Documented (B1-C2, B1-C5)
- VN DFA-first: **Inferred** (C1-SEQ-INF — VN-G1 open gap, lecture schedule unavailable)
- TH RE-first: Documented (D1-WEB — TH-G3 closed 2026-11-28)
- ID RE-first: Documented (E1-SEQ)

### 3.4 Sprint Two Pipeline (Phase 4)

- `src/orchestrator.py` — 150-evaluation pipeline, conservative attribution rule
- `src/agent_runner.py` — Agent simulation loop, rubric scoring
- `src/schemas.py` — Extended with LearnerAgent, AgentTurnResult, CrossContextResult, Sprint2BenchmarkReport
- `data/scenarios_sprint2.json` — 10 EE scenarios
- `src/prompts/agent_response_v1.txt` — Agent response prompt
- `src/prompts/evaluator_sprint2_v1.txt` — Evaluator prompt

Demo-mode benchmark run: `results/sprint2_benchmark_report.json` (2026-11-28T23:14:07Z)
Result: 50/50 single-profile accuracy, 10/10 attribution accuracy, both negative controls pass.

### 3.5 Flask Research GUI (Phase 5)

- `src/app.py` — Flask 3.1, 9 routes, 6 views
- `src/static/css/app.css` — GUI stylesheet
- `src/templates/` — Jinja2 templates (index, research, visuals, curriculum, simulation, results, error)
- `run_demo.bat` / `run_demo.sh` — Startup scripts

GUI accessible at `http://localhost:5000`. Demo mode does not require credentials.

### 3.6 Research Figures (Phase 5.1)

7 approved figures in `docs/visuals/`:
- figure_01: Pipeline architecture overview
- figure_02: Five-profile sequencing comparison
- figure_03: EE_S03 cross-context finding
- figure_04: EE_S05 EEP scaffold finding
- figure_05: Attribution rule decision tree
- figure_06: Benchmark summary table
- figure_07: Evidence gap classification

### 3.7 Test Suite

All 77 tests pass (`python -m pytest tests/ -q`):
- Sprint One: test_schemas.py, test_critic.py, test_evaluator.py, test_integration.py (38 tests)
- Sprint Two: test_sprint2_schemas.py (39 tests)

---

## 4. Incomplete / Outstanding Tasks

### 4.1 BLOCKED — Pending Researcher Approval (P4.3)

**File:** `docs/p4_3_consolidated_review.md` (v4)
**Status:** Deferred — researcher review in progress (as of 2026-11-28)

The P4.3 checkpoint must be approved before any live benchmark work can proceed. The reviewer
must respond with one of:
- **A — Approve as presented** → next agent proceeds to P6.1 then P6.2
- **B — Approve with corrections** → implement corrections, re-submit
- **C — Defer** → wait (current status)

### 4.2 P6.1 — Sprint One Regression (not yet run at checkpoint)

```bash
python -m pytest tests/ -q
```

Must show 77/77 before the live benchmark. As of this checkpoint: 77/77 ✓.
Run again immediately before P6.2 to confirm no regressions.

### 4.3 P6.2 — Live 150-Evaluation Benchmark (blocked)

```bash
# Set credentials first (see Section 7 — watsonx.ai requirements)
python src/orchestrator.py --scenarios data/scenarios_sprint2.json
```

**Expected output:** `results/sprint2_benchmark_report.json` (live mode, not demo mode)
**Accuracy targets:** ≥ 80% single-profile (50 evaluations) + ≥ 80% attribution (10 scenarios)
**Previous demo-mode result:** 50/50 + 10/10 = 100%/100%

### 4.4 P6.5 — Acceptance Criteria Verification (blocked pending P6.2)

After the live benchmark, verify 16 ACs from `docs/IBM_SkillsBuild_Sprint2_POC.pdf`:
- AC-1 through AC-7: Core pipeline correctness
- AC-8 through AC-15: GUI functionality (can be verified now — GUI is complete)
- AC-16: Sprint One regression (77/77)

AC-8 through AC-15 and AC-16 can be verified without the live benchmark. The next agent may
optionally run AC verification for completed components while awaiting approval.

### 4.5 Exhibit Files A7 and C3 (low priority — not blockers)

`docs/curriculum_sources/us/exhibit_A7_umass_mapping_report.md` — not on disk  
`docs/curriculum_sources/vietnam/exhibit_C3_vietnam_mapping_report.md` — not on disk

These files were reviewed and approved by the researcher but were not saved before session end.
F1 references them. They can be authored from the profile JSON files and existing documentation.
**Do not recreate these until after the live benchmark is complete.**

---

## 5. Known Issues and Technical Dependencies

### 5.1 VN-G1 — Vietnam Lecture Schedule (open, acknowledged)

Vietnam DFA-first sequencing is **inferred** (C1-SEQ-INF), not documented. The EE_S03 Aligned
verdict for Vietnam cannot be verified against a lecture schedule. This is a disclosed limitation
recorded in the expected labels file and P4.3 review. It does not block the benchmark.

**Impact:** If Vietnam sequencing is ever documented as RE-first, EE_S03 Vietnam would change
from Aligned → Misaligned, and EE_S03 attribution would remain CCA (now 4× Misaligned, 1× Aligned).

### 5.2 EE_S06 — Human Review Required

EE_S06 expected attribution is `Insufficient_Information`. The Indonesia profile returned II
(CPL08/CPMK081 balance unresolved). The human review API (`POST /api/human_review`) in the GUI
is available for the researcher to submit a review.

### 5.3 Demo Mode vs Live Mode

The benchmark report at `results/sprint2_benchmark_report.json` was produced in **demo mode**.
Demo mode uses pre-recorded agent responses; it does not call IBM Granite. The report metadata
shows `"mode": "demo"`. The live benchmark will produce a separate report with `"mode": "live"`
and actual Granite-generated agent responses.

### 5.4 Regulatory Note — Indonesia RPS

The JTI 010 RPS (Feb 2024) cites Permendikbud No. 3/2020, which was revoked by No. 53/2023 per
E3-STATUS. This discrepancy is documented and does not affect the evaluator logic (assessment
percentages sourced from the actual RPS, not the regulatory standard).

### 5.5 Python / Dependency Versions

- Python 3.11+ required (3.10 removed — watsonx.ai requires 3.11+; CI matrix updated 2026-11-29)
- Flask 3.1 (note: not Flask 2.x — some Flask 2.x syntax is incompatible)
- Pydantic v2 (note: not Pydantic v1 — schema models use v2 syntax)
- ibm-watsonx-ai >= 1.0 (for `APIClient`, `Credentials`, `ModelInference`)
- See `requirements.txt` for pinned versions

---

## 6. Current Test Results

```
$ python -m pytest tests/ -q
...77 passed in 0.18s
```

| Test file | Tests | Status |
|---|---|---|
| tests/test_schemas.py | 15 | ✅ PASS |
| tests/test_critic.py | 10 | ✅ PASS |
| tests/test_evaluator.py | 8 | ✅ PASS |
| tests/test_integration.py | 5 | ✅ PASS |
| tests/test_sprint2_schemas.py | 39 | ✅ PASS |
| **Total** | **77** | **✅ 77/77** |

No failing tests. No xfail markers. No skipped tests.

---

## 7. watsonx.ai Integration Requirements

### 7.1 Credential Setup

The live benchmark requires IBM Cloud credentials. `watsonx_config.env` is excluded from version
control (see `.gitignore`). Use `watsonx_config.env.example` as the template:

```bash
cp watsonx_config.env.example watsonx_config.env
# Edit watsonx_config.env with your credentials
```

Required environment variables:

| Variable | Description |
|---|---|
| `WATSONX_API_KEY` | IBM Cloud API key (IAM) |
| `WATSONX_SPACE_ID` | WML deployment space ID (or use `WATSONX_PROJECT_ID`) |
| `WATSONX_URL` | Endpoint URL (default: `https://us-south.ml.cloud.ibm.com`) |
| `WATSONX_MODEL_ID` | Model ID (default: `ibm/granite-4-h-small`) |

Credential bootstrap helper: `python scripts/setup_watsonx_creds.py`

### 7.2 Integration Points

| File | Purpose | Live / Demo |
|---|---|---|
| `src/watsonx_adapter.py` | Low-level IBM watsonx.ai SDK wrapper | Live only |
| `src/generate_feedback.py` | Generate AI tutor feedback for all 10 scenarios | Live only |
| `src/agent_runner.py` | Agent response generation (Granite) | Live and Demo |
| `src/orchestrator.py` | Full 150-evaluation pipeline | Live and Demo |

### 7.3 Demo Mode (no credentials required)

```bash
python src/orchestrator.py --demo --scenarios data/scenarios_sprint2.json
python src/app.py  # GUI runs in demo mode automatically if credentials are absent
```

### 7.4 Known watsonx.ai Behaviour

Granite (`ibm/granite-4-h-small`) at temperature 0.0 is deterministic per prompt. All calls use:
- `max_new_tokens`: 300
- `temperature`: 0.0
- Stop sequences as defined in `watsonx_adapter.py`

Granite consistently misidentified the correct EE expression across EE_S01, EE_S02, EE_S07 in
the Sprint One scope Granite benchmark (`data/scenarios_granite.json`). This is the expected
CDL finding — it is a design limitation, not a curriculum-context issue.

---

## 8. Deviations from Technical Charter (`docs/IBM_SkillsBuild_Sprint2_POC.pdf`)

| Charter requirement | Implementation | Deviation / Note |
|---|---|---|
| IBM Granite feedback generation | `src/generate_feedback.py` + `src/watsonx_adapter.py` | ✓ Implemented. Granite feedback stored in `data/scenarios_granite.json`. |
| 5 institutional profiles | `data/profiles/*.json` | ✓ Implemented. All 5 complete. |
| 15 learner agents (5 × 3) | `data/agents/sprint2_agents.json` | ✓ Implemented. |
| 150 evaluations (10 × 5 × 3) | `src/orchestrator.py` | ✓ Demo mode complete; live mode blocked at P4.3. |
| Conservative attribution rule | `src/orchestrator.py::_attribute()` | ✓ Implemented; researcher corrections applied 2026-11-28. |
| Flask research GUI | `src/app.py` | ✓ Implemented. 6 views, 9 routes. |
| Human review API | `POST /api/human_review` | ✓ Implemented. EE_S06 flagged. |
| Sprint One regression | `python -m pytest tests/ -q` | ✓ 77/77 at checkpoint. |
| ≥ 80% accuracy targets | Expected labels v4 | ✓ Demo: 50/50 + 10/10. Live: pending. |
| Versioned prompts | `src/prompts/` | ✓ agent_response_v1.txt + evaluator_sprint2_v1.txt. |
| ModelCallRecord provenance | `src/schemas.py` | ✓ Full record per Granite call. |

**No architectural deviations.** All 16 ACs addressable. Live benchmark execution is the only
remaining Charter obligation that is not yet satisfied — it requires P4.3 approval.

---

## 9. Recommended Next Steps (Priority Order)

### Step 1 — Obtain P4.3 researcher approval [BLOCKER]

The researcher is reviewing `docs/p4_3_consolidated_review.md` (v4). Wait for one of:
- **A — Approve** → proceed to Step 2
- **B — Approve with corrections** → implement corrections, then Step 2
- **C — Defer** → remain paused

### Step 2 — Sprint One regression (P6.1) [~1 min]

```bash
python -m pytest tests/ -q
# Must show: 77 passed
```

If any test fails, do not proceed to Step 3. Diagnose and fix.

### Step 3 — Dry-run against v4 labels (P6.1 supplement) [~1 min]

```bash
python src/orchestrator.py --demo --scenarios data/scenarios_sprint2.json
```

Verify that `results/sprint2_benchmark_report.json` shows 50/50 + 10/10. This confirms the
orchestrator logic is consistent with v4 expected labels (which include the EE_S03 Thailand
Aligned → Misaligned change). Expected result: no change from previous demo run.

### Step 4 — Live 150-evaluation benchmark (P6.2) [~5–10 min, requires credentials]

```bash
export WATSONX_API_KEY=<key>
export WATSONX_SPACE_ID=<space-id>
python src/orchestrator.py --scenarios data/scenarios_sprint2.json
```

**Acceptance criteria:**
- Single-profile accuracy ≥ 80% (40/50)
- Attribution accuracy ≥ 80% (8/10)
- Cross-context difference found (EE_S03 and/or EE_S05)
- Both negative controls pass (EE_S01, EE_S10)
- Sprint One regression still 77/77

If live accuracy falls below 80%, do not adjust expected labels. Record the results as-is and
flag for researcher review. The expected labels (v4) are researcher-approved; they are not adjusted
to match Granite output.

### Step 5 — AC-1 through AC-16 verification (P6.5) [~15 min]

Review `docs/IBM_SkillsBuild_Sprint2_POC.pdf` for all 16 acceptance criteria. AC-8 through AC-15
(GUI) and AC-16 (regression) can be verified now. AC-1 through AC-7 (pipeline correctness) require
the live benchmark report.

### Step 6 — Optional: author A7 and C3 exhibit files [low priority]

After the live benchmark is complete and ACs are verified:
- `docs/curriculum_sources/us/exhibit_A7_umass_mapping_report.md`
- `docs/curriculum_sources/vietnam/exhibit_C3_vietnam_mapping_report.md`

These are Phase 1 documentation completeness items. They are not required for any AC.

---

## 10. File Reference — Key Documents

| Document | Path | Purpose |
|---|---|---|
| P4.3 consolidated review (v4) | `docs/p4_3_consolidated_review.md` | Researcher approval checkpoint |
| Sprint Two implementation plan | `docs/sprint2_implementation_plan.md` | Full phase/task tracker |
| Sprint Two implementation guidelines | `docs/sprint2_implementation_guidelines.md` | Technical constraints |
| Technical charter (16 ACs) | `docs/IBM_SkillsBuild_Sprint2_POC.pdf` | Authoritative requirements |
| Curriculum overview framework | `docs/Curriculum_Overview_v9.pdf` | 7 analysis dimensions |
| Evidence gap registry | `docs/curriculum_evidence_gaps.md` | All gaps classified |
| Session handoff (previous) | `docs/session_handoff_2026-11-28.md` | Previous session's handoff |
| Expected labels v4 | `data/sprint2_expected_labels.json` | Ground-truth for benchmark |
| Demo benchmark report | `results/sprint2_benchmark_report.json` | Demo-mode results |
| Sprint Two agents | `data/agents/sprint2_agents.json` | 15 agent configurations |
| F1 comparative analysis | `docs/curriculum_sources/exhibit_F1_consolidated_comparative_analysis.md` | Cross-profile synthesis |

---

## 11. Credentials and Security

**`watsonx_config.env` is EXCLUDED from version control** (added to `.gitignore` at this checkpoint).
It contains a live IBM Cloud API key and must never be committed.

Before this checkpoint:
- `watsonx_config.env` was untracked (not committed, not ignored)
- It has now been added to `.gitignore`

The example template `watsonx_config.env.example` (no live secrets) is committed in its place.

Data files in `data/granite_call_records.json` contain `watsonx_url` values (endpoint URLs only —
no API keys or bearer tokens). This is safe to commit.

The `scripts/setup_watsonx_creds.py` helper generates credentials via IBM Cloud IAM — it does not
store or hard-code any credentials.

---

*This document was prepared by IBM Bob on 2026-11-28 to support Sprint Two continuity across
AI development tools. It reflects the state of the repository at the sprint2-checkpoint tag.*
