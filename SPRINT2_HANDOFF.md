# SPRINT2_HANDOFF.md
# Sprint Two Checkpoint — Cross-Tool Continuity Document

**Repository:** agentic-ai-curriculum-alignment-evaluator
**Branch:** main
**Tag:** sprint2-checkpoint
**Prepared:** 2026-11-28
**Last updated:** 2026-11-29 (Session 5 — Final Documentation Closeout)
**Prepared by:** IBM Bob (implementing agent)
**Purpose:** Enable another coding agent (IBM Bob, OpenAI Codex, GitHub Copilot) to resume Sprint Two
development without reconstructing previous work.

---

## 1. Project Summary

This is a Python-based Agentic AI proof of concept (POC) that evaluates AI-generated educational
feedback against five international curriculum profiles. The core research question is:

> *When an AI learning system fails a learner, are we questioning the learner or questioning the system?*

The POC identifies whether feedback alignment failures are:
- `Consistent_With_Design_Limitation` (CDL) — fails uniformly regardless of curriculum context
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
| Phase 4.3 — P4.3 checkpoint | ✅ **Approved** | v4 review approved 2026-11-29 (Option A) |
| Phase 5 — Flask GUI | ✅ Complete | 10 routes, 6 views, 3 presets, human review API, PDF serving |
| Phase 5.1 — Visuals | ✅ Complete | 7 approved figures in `docs/visuals/` |
| Phase 5.5 — Benchmark correctness tests | ✅ Complete | 31 tests; 108/108 total pass |
| Phase 6 — Live benchmark (P6.1 regression + P6.2 live) | ✅ Complete | 50/50 + 10/10 = 100%/100% |
| Phase 6.5 — AC verification | ✅ Complete | All 9 charter ACs verified |
| Phase 8 — Documentation + P8.5 status report | ✅ Complete | Docs committed; release pending |

**Sprint Two closeout status:** All functional work complete. P8.6 GitHub release pending
researcher approval.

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
C3 are low-priority documentation completeness items and do not block any AC.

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

**CDL interpretation note:** `Consistent_With_Design_Limitation` applies to both uniform-Aligned
outcomes (e.g. EE_S01, EE_S02, EE_S07, EE_S08, EE_S09) and uniform-Misaligned outcomes
(e.g. EE_S10). The label means "uniform across all five profiles, not context-dependent." The
distinction between uniform-Aligned CDL and uniform-Misaligned CDL is preserved in rationale text
and negative-control flags, not in the label itself. EE_S01 and EE_S10 serve as positive/negative
controls respectively.

### 3.3 Learner Agent Configurations (Phase 3)

File: `data/agents/sprint2_agents.json` — 15 agents: 5 profiles × 3 conditions (Normal/Gap/Lapse).

All sequencing evidence:
- US RE-first: Documented (A1-L28)
- JP DFA-first: Documented (B1-C2, B1-C5)
- VN DFA-first: **Inferred** (C1-SEQ-INF — VN-G1 open gap, lecture schedule unavailable)
- TH RE-first: Documented (D1-WEB — TH-G3 closed 2026-11-28)
- ID RE-first: Documented (E1-SEQ)

### 3.4 Sprint Two Pipeline (Phase 4)

- `src/orchestrator.py` — 150-evaluation pipeline, conservative attribution rule, `--output` / `--demo` / `--live` flags
- `src/agent_runner.py` — Agent simulation loop, rubric scoring
- `src/schemas.py` — Extended with LearnerAgent, AgentTurnResult, CrossContextResult, Sprint2BenchmarkReport
- `data/scenarios_sprint2.json` — 10 EE scenarios
- `src/prompts/agent_response_v1.txt` — Agent response prompt
- `src/prompts/evaluator_sprint2_v1.txt` — Evaluator prompt

**`--output` flag (added Session 3):** Controls output path for benchmark reports.
- `--demo` defaults to `results/sprint2_benchmark_report_demo.json`
- `--live` (default) defaults to `results/sprint2_benchmark_report.json`
- `--output <path>` overrides either default

This ensures demo runs do not overwrite the canonical live report.

### 3.5 Flask Research GUI (Phase 5)

- `src/app.py` — Flask 3.1, 10 routes, 6 views
- `src/static/css/app.css` — GUI stylesheet
- `src/templates/` — Jinja2 templates (index, research, visuals, curriculum, simulation, results, error)
- `run_demo.bat` / `run_demo.sh` — Startup scripts

GUI accessible at `http://localhost:5000`. Demo mode does not require credentials.

**Route 10 (added Session 3):** `GET /curriculum_sources/<country>/<path:filename>` — serves PDF
files from `docs/curriculum_sources/`. The Curriculum & Evidence Library tab exposes View and
Download links for all 15 exhibit PDFs across 5 countries. The `EXHIBIT_FILES` mapping in
`src/app.py` lists all 15 files; `exhibit_files` is passed to the curriculum template.

### 3.6 Research Figures (Phase 5.1)

7 approved figures in `docs/visuals/`:
- figure_01: Pipeline architecture overview
- figure_02: Five-profile sequencing comparison
- figure_03: EE_S03 cross-context finding
- figure_04: EE_S05 EEP scaffold finding
- figure_05: Attribution rule decision tree
- figure_06: Benchmark summary table
- figure_07: Evidence gap classification

### 3.7 Test Suite — 108/108

| Test file | Tests | Status |
|---|---|---|
| tests/test_schemas.py | 15 | ✅ PASS |
| tests/test_critic.py | 10 | ✅ PASS |
| tests/test_evaluator.py | 8 | ✅ PASS |
| tests/test_integration.py | 5 | ✅ PASS |
| tests/test_sprint2_schemas.py | 39 | ✅ PASS |
| tests/test_sprint2_benchmark.py | 31 | ✅ PASS |
| **Total** | **108** | **✅ 108/108** |

`tests/test_sprint2_benchmark.py` (31 tests, added Session 3):
- AC-1 through AC-7: Core pipeline correctness against v4 expected labels
- Granite provenance: ModelCallRecord fields verified
- Report preservation: live/demo separation verified
- Negative controls: EE_S01 (CDL, uniform-Aligned), EE_S10 (CDL, uniform-Misaligned)

### 3.8 P4.3 Researcher Approval

Researcher approved `docs/p4_3_consolidated_review.md` (v4) on 2026-11-29 — **Option A
(approve as presented)**. This unblocked P6.1 and P6.2.

### 3.9 Live Benchmark (P6.1 + P6.2)

**P6.1 Sprint One regression:** 77/77 tests passed immediately before the live benchmark run.
No regressions.

**P6.2 Live 150-evaluation benchmark:**
- Model: `ibm/granite-4-h-small`
- Evaluations: 150 (10 scenarios × 5 profiles × 3 agent conditions)
- Single-profile accuracy: **50/50 = 100%** (target: ≥ 80%)
- Attribution accuracy: **10/10 = 100%** (target: ≥ 80%)
- Cross-context differences found: EE_S03 (CCA), EE_S05 (CCA)
- Negative controls: EE_S01 (CDL, uniform-Aligned ✓), EE_S10 (CDL, uniform-Misaligned ✓)
- Commit: `5e20793`

**Three benchmark report files preserved:**

| File | Description |
|---|---|
| `results/sprint2_benchmark_report.json` | Canonical live report (721 KB) |
| `results/sprint2_benchmark_report_live.json` | Live report preserved copy |
| `results/sprint2_benchmark_report_demo.json` | Demo mode report |

### 3.10 Acceptance Criteria Verification (P6.5)

All 9 charter ACs satisfied (from `docs/IBM_SkillsBuild_Sprint2_POC.pdf`):

| AC | Description | Status |
|---|---|---|
| AC-1 | 150-evaluation pipeline completes without error | ✅ |
| AC-2 | Single-profile accuracy ≥ 80% (50 evaluations) | ✅ 100% |
| AC-3 | Attribution accuracy ≥ 80% (10 scenarios) | ✅ 100% |
| AC-4 | Cross-context difference found (CCA label assigned) | ✅ EE_S03, EE_S05 |
| AC-5 | Negative controls pass (uniform CDL) | ✅ EE_S01, EE_S10 |
| AC-6 | ModelCallRecord provenance for every Granite call | ✅ |
| AC-7 | Sprint One regression ≥ 77/77 | ✅ 77/77 pre-benchmark; 108/108 at closeout |
| AC-8 | Flask GUI launches and all 6 views accessible | ✅ |
| AC-9 | All 9 usability requirements implemented | ✅ |

### 3.11 Curriculum Exhibit PDF Serving (P8.2 / GUI)

15 exhibit PDF files served from `docs/curriculum_sources/` via Route 10.
Smoke test script: `scripts/smoke_test_p8_2.py` — 26/26 PASS.
Results verification script: `scripts/_verify_results.py` — 10/10 PASS.

**Fresh-clone verification (against commit `1814164`):**
- 108/108 tests pass
- 40/40 GUI checks pass
- Demo separation verified (live report MD5 unchanged after demo run)

### 3.12 SDK Deprecation Notice (documented, not addressed)

`ibm-watsonx-ai` SDK emits `WatsonxAPIWarning` for the `/ml/v1/text/generation` endpoint.
All 150 live benchmark calls completed successfully despite the warning. Migration to
`/ml/v1/text/chat` is documented as a **future maintenance item** and must not be addressed
in Sprint Two.

### 3.13 Documentation Closeout (Session 5)

README.md restored to the approved 403-line version and SPRINT2_HANDOFF.md reconciled with
commit `4e8ebfa`. Both files committed in Session 5 final documentation commit.

---

## 4. Incomplete / Outstanding Tasks

### 4.1 P8.6 GitHub Release [PENDING RESEARCHER APPROVAL]

A draft of the P8.6 GitHub release notes has been prepared and presented to the researcher.
The release must not be published until the researcher provides explicit approval.

**Draft title:** `sprint2-final — Sprint Two: Five-Profile Live Benchmark Complete`
**Draft tag:** `sprint2-final`

### 4.2 README.md [RESOLVED — Session 5]

README.md restored to the approved 403-line version in Session 5 (commit following `4e8ebfa`).
The file is now current and matches the approved content.

### 4.3 Exhibit Files A7 and C3 (low priority — not blockers)

`docs/curriculum_sources/us/exhibit_A7_umass_mapping_report.md` — not on disk
`docs/curriculum_sources/vietnam/exhibit_C3_vietnam_mapping_report.md` — not on disk

These files were reviewed and approved by the researcher but were not saved before session end.
F1 references them. They can be authored from the profile JSON files and existing documentation.
These are Phase 1 documentation completeness items, not AC blockers. Post-Sprint Two only.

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

Three separate benchmark report files exist:
- `results/sprint2_benchmark_report.json` — canonical live report (see §5.5 re: `mode` field)
- `results/sprint2_benchmark_report_live.json` — live report preserved copy
- `results/sprint2_benchmark_report_demo.json` — demo mode report

Demo runs (`--demo`) write to the `_demo.json` file and do not overwrite the canonical live report.

### 5.4 Regulatory Note — Indonesia RPS

The JTI 010 RPS (Feb 2024) cites Permendikbud No. 3/2020, which was revoked by No. 53/2023 per
E3-STATUS. This discrepancy is documented and does not affect the evaluator logic (assessment
percentages sourced from the actual RPS, not the regulatory standard).

### 5.5 `run_metadata.mode` and `run_metadata.timestamp` — null in live report

Both `run_metadata.mode` and `run_metadata.timestamp` are `null` in the live benchmark JSON.
The orchestrator populates `run_metadata.timestamp_utc` and `run_metadata.execution_id` instead.
This is a schema field naming difference, not a functional issue. It is documented in
`docs/implementation_status_report.md` under limits of interpretation.

### 5.6 SDK Deprecation — `/ml/v1/text/generation`

`ibm-watsonx-ai` emits `WatsonxAPIWarning` for the `/ml/v1/text/generation` endpoint used by
`watsonx_adapter.py`. All calls completed successfully. Future maintenance: migrate to
`/ml/v1/text/chat`. Do not address in Sprint Two.

### 5.7 Python / Dependency Versions

- Python 3.11+ required (3.10 removed — watsonx.ai requires 3.11+; CI matrix updated 2026-11-29)
- Flask 3.1 (note: not Flask 2.x — some Flask 2.x syntax is incompatible)
- Pydantic v2 (note: not Pydantic v1 — schema models use v2 syntax)
- ibm-watsonx-ai >= 1.0 (for `APIClient`, `Credentials`, `ModelInference`)
- See `requirements.txt` for pinned versions

---

## 6. Current Test Results

| Test file | Tests | Status |
|---|---|---|
| tests/test_schemas.py | 15 | ✅ PASS |
| tests/test_critic.py | 10 | ✅ PASS |
| tests/test_evaluator.py | 8 | ✅ PASS |
| tests/test_integration.py | 5 | ✅ PASS |
| tests/test_sprint2_schemas.py | 39 | ✅ PASS |
| tests/test_sprint2_benchmark.py | 31 | ✅ PASS |
| **Total** | **108** | **✅ 108/108** |

No failing tests. No xfail markers. No skipped tests.

**Additional verification scripts (not part of pytest):**
- `scripts/smoke_test_p8_2.py` — 26/26 PASS (P8.2 offline demo smoke test)
- `scripts/_verify_results.py` — 10/10 PASS (results vs backend verification)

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
# Writes to results/sprint2_benchmark_report_demo.json (does NOT overwrite live report)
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

The `ibm-watsonx-ai` SDK emits `WatsonxAPIWarning` for the `/ml/v1/text/generation` endpoint.
This is a deprecation warning only; all calls complete successfully. See §5.6.

---

## 8. Deviations from Technical Charter (`docs/IBM_SkillsBuild_Sprint2_POC.pdf`)

| Charter requirement | Implementation | Deviation / Note |
|---|---|---|
| IBM Granite feedback generation | `src/generate_feedback.py` + `src/watsonx_adapter.py` | ✓ Implemented. Granite feedback stored in `data/scenarios_granite.json`. |
| 5 institutional profiles | `data/profiles/*.json` | ✓ Implemented. All 5 complete. |
| 15 learner agents (5 × 3) | `data/agents/sprint2_agents.json` | ✓ Implemented. |
| 150 evaluations (10 × 5 × 3) | `src/orchestrator.py` | ✓ Live benchmark complete: 50/50 + 10/10 = 100%/100%. |
| Conservative attribution rule | `src/orchestrator.py::_attribute()` | ✓ Implemented; researcher corrections applied 2026-11-28. |
| Flask research GUI | `src/app.py` | ✓ Implemented. 6 views, 10 routes. |
| Human review API | `POST /api/human_review` | ✓ Implemented. EE_S06 flagged. |
| Sprint One regression | `python -m pytest tests/ -q` | ✓ 108/108 at closeout. |
| ≥ 80% accuracy targets | Expected labels v4 | ✓ Live: 50/50 + 10/10 = 100%/100%. |
| Versioned prompts | `src/prompts/` | ✓ agent_response_v1.txt + evaluator_sprint2_v1.txt. |
| ModelCallRecord provenance | `src/schemas.py` | ✓ Full record per Granite call. |

**No architectural deviations.** All 9 charter ACs satisfied. Sprint Two functional work is complete.

---

## 9. Git History (Session Commits)

| Commit | Message |
|---|---|
| `8d4a718` | Add files via upload (Exhibit A5 PDF + related) |
| `93b763f` | Update CI workflow to exclude Python 3.10 |
| `40c9103` | Update Python version requirement to 3.11 |
| `cd6ca6d` | feat: add curriculum exhibit PDF serving, P8.2 smoke test, results verification |
| `5e20793` | feat: P6.2 live benchmark complete — 50/50 + 10/10 (100%/100%) |
| `191cf93` | test: P5.5 benchmark correctness tests (108/108 pass) |
| `1814164` | feat: safe demo/live benchmark output separation; reviews.json updated |
| `4e8ebfa` | docs: P8.5 implementation status report + implementation plan closeout update |

**HEAD:** `4e8ebfa` — Session 4 documentation commit; synced with `origin/main`.

---

## 10. Recommended Next Steps

### Step 1 — P8.6 GitHub Release [pending researcher approval]

Release draft has been presented. Wait for researcher to explicitly approve before publishing.

**Draft title:** `sprint2-final — Sprint Two: Five-Profile Live Benchmark Complete`
**Draft tag:** `sprint2-final`
**Target:** `main` @ HEAD after documentation commit

### Step 2 — Exhibit A7 and C3 authoring [post-Sprint Two, low priority]

After release, the following exhibit files can be authored from existing profile JSON:
- `docs/curriculum_sources/us/exhibit_A7_umass_mapping_report.md`
- `docs/curriculum_sources/vietnam/exhibit_C3_vietnam_mapping_report.md`

### Step 3 — SDK migration [future maintenance, do not address in Sprint Two]

Migrate `watsonx_adapter.py` from `/ml/v1/text/generation` to `/ml/v1/text/chat` per the
`WatsonxAPIWarning`. Requires testing against live credentials. Not a Sprint Two item.

---

## 11. File Reference — Key Documents

| Document | Path | Purpose |
|---|---|---|
| P4.3 consolidated review (v4, approved) | `docs/p4_3_consolidated_review.md` | Researcher-approved checkpoint |
| Sprint Two implementation plan | `docs/sprint2_implementation_plan.md` | Full phase/task tracker (updated) |
| Sprint Two implementation guidelines | `docs/sprint2_implementation_guidelines.md` | Technical constraints |
| Technical charter (9 ACs) | `docs/IBM_SkillsBuild_Sprint2_POC.pdf` | Authoritative requirements |
| Curriculum overview framework | `docs/Curriculum_Overview_v9.pdf` | 7 analysis dimensions |
| Evidence gap registry | `docs/curriculum_evidence_gaps.md` | All gaps classified |
| Implementation status report | `docs/implementation_status_report.md` | P8.5 — sprint closeout |
| Session handoff (previous) | `docs/session_handoff_2026-11-28.md` | Previous session's handoff |
| Expected labels v4 | `data/sprint2_expected_labels.json` | Ground-truth for benchmark |
| Live benchmark report (canonical) | `results/sprint2_benchmark_report.json` | Live-mode results |
| Live benchmark report (copy) | `results/sprint2_benchmark_report_live.json` | Preserved live results |
| Demo benchmark report | `results/sprint2_benchmark_report_demo.json` | Demo-mode results |
| Sprint Two agents | `data/agents/sprint2_agents.json` | 15 agent configurations |
| F1 comparative analysis | `docs/curriculum_sources/exhibit_F1_consolidated_comparative_analysis.md` | Cross-profile synthesis |

---

## 12. Credentials and Security

**`watsonx_config.env` is EXCLUDED from version control** (added to `.gitignore`).
It contains a live IBM Cloud API key and must never be committed.

The example template `watsonx_config.env.example` (no live secrets) is committed in its place.

Data files in `data/granite_call_records.json` contain `watsonx_url` values (endpoint URLs only —
no API keys or bearer tokens). This is safe to commit.

The `scripts/setup_watsonx_creds.py` helper generates credentials via IBM Cloud IAM — it does not
store or hard-code any credentials.

---

*This document was last updated by IBM Bob on 2026-11-29 (Session 5 — Final Documentation Closeout).
It reflects the state of the repository at commit `4e8ebfa` (Session 4 docs) plus the Session 5
final documentation commit. Sprint Two functional work is complete. P8.6 GitHub release is
pending researcher approval.*