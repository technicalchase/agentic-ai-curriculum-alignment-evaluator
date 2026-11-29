# Sprint Two Implementation Status Report

**Document:** P8.5 Implementation Status Report
**Project:** agentic-ai-curriculum-alignment-evaluator
**Prepared by:** IBM Bob (implementing agent)
**Researcher:** Andre Kenneth "Chase" Randall, Ph.D. Candidate, UMass Amherst
**Date:** 2026-11-29
**Charter reference:** `docs/IBM_SkillsBuild_Sprint2_POC.pdf` — §6, Instruction 10

---

## 1. Executive Summary

Sprint Two of the agentic-ai-curriculum-alignment-evaluator POC is functionally complete.
The live 150-evaluation benchmark (`ibm/granite-4-h-small`) achieved 100% accuracy on both
single-profile and attribution targets against v4 researcher-approved expected labels. All 9
charter acceptance criteria are satisfied. The Flask research GUI is verified against all 9
usability requirements. The test suite passes 108/108 tests.

The only outstanding item before final release is researcher approval of the P8.6 GitHub
release draft. README.md will be updated manually by the researcher.

---

## 2. Acceptance Criteria Verification

### 2.1 Charter Acceptance Criteria (from `docs/IBM_SkillsBuild_Sprint2_POC.pdf`)

| AC | Description | Result | Evidence |
|---|---|---|---|
| AC-1 | 150-evaluation pipeline completes without error | ✅ PASS | `results/sprint2_benchmark_report.json` — 150 results, no errors |
| AC-2 | Single-profile accuracy ≥ 80% (50 evaluations) | ✅ PASS | 50/50 = 100% |
| AC-3 | Attribution accuracy ≥ 80% (10 scenarios) | ✅ PASS | 10/10 = 100% |
| AC-4 | Cross-context difference found (CCA label assigned) | ✅ PASS | EE_S03: CCA; EE_S05: CCA |
| AC-5 | Negative controls pass (uniform CDL) | ✅ PASS | EE_S01: CDL (uniform-Aligned); EE_S10: CDL (uniform-Misaligned) |
| AC-6 | ModelCallRecord provenance for every Granite call | ✅ PASS | Full records in `data/granite_call_records.json`; verified by `test_sprint2_benchmark.py` |
| AC-7 | Sprint One regression ≥ 77/77 | ✅ PASS | 77/77 pre-benchmark; 108/108 at closeout |
| AC-8 | Flask GUI launches and all 6 views accessible | ✅ PASS | 40/40 fresh-clone GUI checks; `scripts/smoke_test_p8_2.py` 26/26 PASS |
| AC-9 | All 9 usability requirements implemented | ✅ PASS | All 9 verified — see §2.2 |

**Result: 9/9 charter ACs satisfied.**

### 2.2 Usability Requirements Verification (AC-9)

| # | Requirement | Implementation | Status |
|---|---|---|---|
| U-1 | Presentation View | `body.presentation-mode` toggle; top header button; URL-persisted | ✅ |
| U-2 | Quick Select Presets | 3 preset pills on Agent Simulation; Preset 1/2/3 functional | ✅ |
| U-3 | Execution Step Indicator | 4-step progress bar on Agent Simulation | ✅ |
| U-4 | Collapsible Technical Records | `<details>` / `.collapsible-toggle` pattern throughout | ✅ |
| U-5 | Human Review Confirmation | Inline form for II scenarios; saved to `data/human_reviews/reviews.json` | ✅ |
| U-6 | Consistent Comparison Layout | 5-column comparison grid with per-profile alignment columns | ✅ |
| U-7 | Persistent Guardrail Status Bar | Fixed top bar across all tabs and landing | ✅ |
| U-8 | Reset Demo | `POST /api/reset_demo`; button on Agent Simulation | ✅ |
| U-9 | Comparative Response Highlighting | `alignment-aligned` / `alignment-misaligned` border colours | ✅ |

---

## 3. Benchmark Results

### 3.1 Sprint Two Live Benchmark (P6.2)

- **Model:** `ibm/granite-4-h-small` via IBM watsonx.ai
- **Endpoint:** `https://us-south.ml.cloud.ibm.com`
- **Temperature:** 0.0 (deterministic)
- **Evaluations:** 150 (10 scenarios × 5 profiles × 3 agent conditions)
- **Expected labels:** v4 (researcher-approved 2026-11-29)
- **Report:** `results/sprint2_benchmark_report.json` (721 KB)
- **Commit:** `5e20793`

| Criterion | Target | Live Result |
|---|---|---|
| Single-profile accuracy (N=50) | ≥ 80% | ✅ 50/50 = 100% |
| Attribution accuracy (N=10) | ≥ 80% | ✅ 10/10 = 100% |
| Cross-context difference found | ≥ 1 CCA | ✅ EE_S03 (CCA), EE_S05 (CCA) |
| Negative control — uniform Aligned | CDL | ✅ EE_S01 |
| Negative control — uniform Misaligned | CDL | ✅ EE_S10 |

### 3.2 Attribution Summary (v4 Expected Labels)

| Scenario | Attribution | Live Result | Match |
|---|---|---|---|
| EE_S01 | CDL (uniform-Aligned) | CDL | ✅ |
| EE_S02 | CDL (uniform-Aligned) | CDL | ✅ |
| EE_S03 | CCA (US/TH/ID: M; JP/VN: A) | CCA | ✅ |
| EE_S04 | CDL (uniform-Aligned) | CDL | ✅ |
| EE_S05 | CCA (US: A; JP/VN/TH/ID: M) | CCA | ✅ |
| EE_S06 | II (ID: II) | II | ✅ |
| EE_S07 | CDL (uniform-Aligned) | CDL | ✅ |
| EE_S08 | CDL (uniform-Aligned) | CDL | ✅ |
| EE_S09 | CDL (uniform-Aligned) | CDL | ✅ |
| EE_S10 | CDL (uniform-Misaligned) | CDL | ✅ |

### 3.3 Historical Benchmark Summary

| Benchmark | Model | Accuracy | Date |
|---|---|---|---|
| Sprint One — hand-authored | n/a (rule-based) | 20/20 + 10/10 = 100% | 2026-11-28 |
| Sprint Two — Granite (Sprint One scope) | `ibm/granite-4-h-small` | 20/20 + 10/10 = 100% | 2026-11-28 |
| Sprint Two — five-profile demo | n/a (pre-recorded) | 50/50 + 10/10 = 100% | 2026-11-28 |
| Sprint Two — five-profile live | `ibm/granite-4-h-small` | 50/50 + 10/10 = 100% | 2026-11-29 |

---

## 4. Test Suite

| Test file | Tests | Coverage |
|---|---|---|
| `tests/test_schemas.py` | 15 | Sprint One Pydantic schema validation |
| `tests/test_critic.py` | 10 | Citation verification |
| `tests/test_evaluator.py` | 8 | Sprint One alignment + benchmark accuracy |
| `tests/test_integration.py` | 5 | Sprint One end-to-end pipeline |
| `tests/test_sprint2_schemas.py` | 39 | Sprint Two Pydantic schema validation |
| `tests/test_sprint2_benchmark.py` | 31 | Sprint Two benchmark correctness (AC-1–7) |
| **Total** | **108** | **108/108 PASS** |

---

## 5. Implementation Deviations

No architectural deviations from the technical charter. The following implementation details
differ from the original plan description but are consistent with charter intent:

| Item | Original plan | As implemented | Rationale |
|---|---|---|---|
| Route count | 9 routes specified | 10 routes delivered | Route 10 added for curriculum exhibit PDF serving (AC-8 / curriculum library completeness) |
| AC numbering | Charter listed AC-1 through AC-16 | Operative set is AC-1 through AC-9 | Charter PDF revised; 9 ACs are the operative set |
| Report separation | Single benchmark report | 3 report files (live, live-copy, demo) | `--output` flag added to prevent demo runs overwriting live results |

---

## 6. Limits of Interpretation

### 6.1 CDL Label — Uniform-Aligned vs. Uniform-Misaligned

`Consistent_With_Design_Limitation` is assigned to any scenario where the attribution outcome
is uniform across all five profiles — regardless of whether that uniform outcome is Aligned
(e.g. EE_S01, EE_S02, EE_S04, EE_S07, EE_S08, EE_S09) or Misaligned (e.g. EE_S10).

The label means: *the alignment outcome does not vary with curriculum context*. It does not
distinguish between a system that consistently performs well (uniform-Aligned CDL) and one that
consistently fails (uniform-Misaligned CDL). This distinction is preserved in scenario rationale
text and negative-control flags in `data/sprint2_expected_labels.json`, not in the label itself.

**Implication:** CDL is not a negative finding per se. EE_S01 through EE_S04, EE_S07–EE_S09
are CDL because Granite's feedback aligns correctly regardless of institutional context — a
positive result. EE_S10 is CDL because Granite's feedback fails regardless of context — a
negative result. The CDL label alone does not convey valence; the scenario rationale does.

### 6.2 Vietnam Sequencing (VN-G1 — Open Gap)

Vietnam DFA-first sequencing is inferred (C1-SEQ-INF), not documented. The EE_S03 Aligned
verdict for Vietnam rests on this inference. If the Vietnam lecture schedule is ever retrieved
and confirms RE-first sequencing, EE_S03 Vietnam would change from Aligned → Misaligned,
and EE_S03 attribution would remain CCA (now 4× Misaligned, 1× Aligned). This is a disclosed
limitation; it does not affect the current benchmark results.

### 6.3 EE_S06 — Insufficient_Information

EE_S06 Indonesia returned `Insufficient_Information` due to unresolved CPL08/CPMK081
assessment balance. The II attribution reflects the conservative rule: when any profile
returns II and there is no cross-context difference pattern that would establish CCA,
the scenario is flagged II. The human review API (`POST /api/human_review`) is available
for the researcher to submit a resolution.

### 6.4 `run_metadata.mode` and `run_metadata.timestamp` — null in live report

The live benchmark JSON has `run_metadata.mode = null` and `run_metadata.timestamp = null`.
The orchestrator populates `run_metadata.timestamp_utc` and `run_metadata.execution_id` instead.
This is a schema field naming difference (the Pydantic model defines both `timestamp_utc` and
`timestamp`; the orchestrator writes only `timestamp_utc`). It is not a functional issue and
does not affect benchmark results or AC verification.

---

## 7. Known Technical Debt

| Item | Description | Priority |
|---|---|---|
| SDK deprecation | `ibm-watsonx-ai` emits `WatsonxAPIWarning` for `/ml/v1/text/generation`; migrate to `/ml/v1/text/chat` | Post-Sprint Two |
| `run_metadata.mode` / `run_metadata.timestamp` | Orchestrator does not populate these fields | Post-Sprint Two |
| Exhibit A7 and C3 | `docs/curriculum_sources/us/exhibit_A7_umass_mapping_report.md` and `.../vietnam/exhibit_C3_vietnam_mapping_report.md` not on disk | Post-Sprint Two |
| README.md | Approved 403-line version prepared; pending researcher manual update | Researcher action |

---

## 8. File Inventory (Sprint Two deliverables)

### Source Code

| File | Description |
|---|---|
| `src/orchestrator.py` | 150-evaluation pipeline; `--output`/`--demo`/`--live` flags |
| `src/agent_runner.py` | Learner agent interaction loop |
| `src/app.py` | Flask 3.1 GUI — 10 routes, 6 views |
| `src/watsonx_adapter.py` | IBM watsonx.ai SDK wrapper |
| `src/generate_feedback.py` | Granite feedback generation CLI |
| `src/schemas.py` | Pydantic models (Sprint One + Two) |
| `src/prompts/agent_response_v1.txt` | Versioned agent response prompt |
| `src/prompts/evaluator_sprint2_v1.txt` | Versioned evaluator prompt |
| `src/static/css/app.css` | GUI stylesheet |
| `src/templates/` | 7 Jinja2 templates |

### Data

| File | Description |
|---|---|
| `data/profiles/` | 5 Pydantic-validated institutional profiles |
| `data/agents/sprint2_agents.json` | 15 learner agent configurations |
| `data/scenarios_sprint2.json` | 10 EE evaluation scenarios |
| `data/sprint2_expected_labels.json` | v4 expected labels (researcher-approved) |
| `data/scenarios_granite.json` | Granite-generated feedback + ModelCallRecord |
| `data/granite_call_records.json` | Full Granite inference provenance |

### Results

| File | Description |
|---|---|
| `results/sprint2_benchmark_report.json` | Canonical live benchmark (721 KB) |
| `results/sprint2_benchmark_report_live.json` | Live report preserved copy |
| `results/sprint2_benchmark_report_demo.json` | Demo mode report |

### Tests and Scripts

| File | Description |
|---|---|
| `tests/test_sprint2_schemas.py` | 39 schema tests |
| `tests/test_sprint2_benchmark.py` | 31 benchmark correctness tests |
| `scripts/smoke_test_p8_2.py` | P8.2 offline demo smoke test (26/26 PASS) |
| `scripts/_verify_results.py` | Results vs backend verification (10/10 PASS) |
| `scripts/_read_live_report.py` | Live report summary utility |

### Documentation

| File | Description |
|---|---|
| `docs/implementation_status_report.md` | This document |
| `docs/sprint2_implementation_plan.md` | Full phase/task tracker (updated) |
| `docs/p4_3_consolidated_review.md` | P4.3 checkpoint (v4, approved 2026-11-29) |
| `docs/curriculum_sources/` | Curriculum exhibits (B2, D4, E8, F1) + 15 PDF files |
| `docs/visuals/` | 7 approved research figures |
| `SPRINT2_HANDOFF.md` | Cross-tool continuity document |

---

*Prepared by IBM Bob — 2026-11-29. Sprint Two functional work is complete.*
*P8.6 GitHub release is pending researcher approval.*
