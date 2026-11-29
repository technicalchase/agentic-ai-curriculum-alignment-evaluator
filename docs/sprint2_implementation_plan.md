# Sprint Two — Implementation Plan

**IBM SkillsBuild AI Experiential Learning Lab**
**Team:** Intelligent Tutors R Us | **Team Member:** Andre Kenneth Chase Randall
**Sprint start:** November 28, 2026 | **Last updated:** November 28, 2026 (Session 2 close)

---

## Status Legend

| Symbol | Meaning |
|---|---|
| ✅ | Completed and verified |
| 🔄 | In progress |
| ⏳ | Pending researcher approval or asset delivery |
| ☐ | Not yet started |
| 🚫 | Blocked — dependency unresolved |

---

## Completed Activities

| # | Activity | Status | Notes |
|---|---|---|---|
| C1 | IBM watsonx.ai access verified | ✅ | `ibm/granite-4-h-small`; WML space `2143cbb6` |
| C2 | `src/watsonx_adapter.py` | ✅ | project_id + space_id; primary + fallback model |
| C3 | `src/generate_feedback.py` | ✅ | Dry-run + live; writes `data/scenarios_granite.json` |
| C4 | `schemas.py` — `ModelCallRecord` + `FeedbackScenario.model_call_record` | ✅ | Backward-compatible optional field |
| C5 | 10/10 Granite feedback calls | ✅ | `data/granite_call_records.json` |
| C6 | Granite benchmark 20/20, 10/10, 100% | ✅ | `results/benchmark_report_scenarios_granite.json` |
| C7 | Sprint One regression confirmed | ✅ | 38/38, 20/20, 10/10 — `data/scenarios.json` unchanged |
| C8 | `requirements.txt` — `ibm-watsonx-ai>=1.9`, `flask>=3.0` | ✅ | |
| C9 | README updated (Sprint One + Granite integration) | ✅ | Granite integration, benchmark results, Quickstart |
| C10 | `docs/architecture.md` updated | ✅ | Sprint One + Two data flow |
| C11 | Directory structure created (9 directories) | ✅ | `.gitkeep` with expected filenames |
| C12 | `scripts/setup_watsonx_creds.py` | ✅ | IBM Cloud bootstrap helper |
| C13 | `watsonx_config.env` | ✅ | Configuration template, no secrets |
| C14 | All 7 research figures received | ✅ | `docs/visuals/figure_01` through `figure_07` |
| C15 | GUI landing page mockup received | ✅ | `docs/visuals/gui_landing_page_mockup.png` |
| C16 | Exhibits A2–A6, A8 received | ✅ | `docs/curriculum_sources/us/` |
| C17 | Exhibit B1 received | ✅ | `docs/curriculum_sources/japan/` |
| C18 | Exhibits C1–C2 received | ✅ | `docs/curriculum_sources/vietnam/` |
| C19 | Exhibits D1–D3 received | ✅ | `docs/curriculum_sources/thailand/` |
| C20 | Exhibits E1, E3 received | ✅ | `docs/curriculum_sources/indonesia/` |
| C21 | `docs/Curriculum_Overview_v9.pdf` received | ✅ | |
| C22 | `docs/IBM_SkillsBuild_Sprint2_POC.pdf` updated | ✅ | 16 ACs, 10 instructions |
| C23 | `docs/sprint2_implementation_guidelines.md` | ✅ | Approved November 28, 2026 |
| C24 | Researcher authorization received | ✅ | November 28, 2026 — proceed with implementation |

---

## Implementation Workplan

### Phase 1 — Curriculum Analysis and Mapping (independent of Phases 2–6)

| # | Activity | Status | Notes |
|---|---|---|---|
| P1.1 | Confirm A1: `exhibit_A_umass_cs250_lecture_schedule.pdf` = Barrington Spring 2014 | ✅ | Researcher confirmed |
| P1.2 | Read A1–A6, A8; map COMPSCI 250 against 7 dimensions | ✅ | Complete — all 7 dimensions documented |
| P1.3 | Author Exhibit A7 — UMass curriculum mapping report | ☐ | Sufficient data available |
| P1.4 | Read B1; map MCS.T214 against 7 dimensions | ✅ | Complete — B1 extracted via PyMuPDF image render (image-scanned PDF) |
| P1.5 | Author Exhibit B2 — Japan curriculum mapping report | ☐ | Sufficient data available |
| P1.6 | Read C1–C2; map CS311 + CSC14001 against 7 dimensions | ✅ | Complete — CSC14001 at C2 p.71 confirmed |
| P1.7 | Author Exhibit C3 — Vietnam curriculum mapping report | ☐ | Sufficient data available |
| P1.8 | Read D1–D3; map 2110 355 against 7 dimensions | ✅ | Complete — D1 empty PDF; D2+D3 provide full coverage |
| P1.9 | Author Exhibit D4 — Thailand curriculum mapping report | ☐ | Sufficient data available |
| P1.10 | Read E1; author Exhibit E2 (unofficial English translation) | ✅ | E1 extracted via PyMuPDF image render; full RPS documented |
| P1.11 | Author Exhibit E4 (Arts. 3,5–7,11,12 translation of Permendikbud No. 3/2020) | ☐ | E3 extracted and revocation status noted; full translation of cited articles not yet completed |
| P1.12 | Retrieve + verify Permendikbudristek No. 53/2023 → E5 | ☐ | Revocation referenced in E3; actual regulatory document not yet retrieved or reviewed |
| P1.13 | Retrieve + verify Permendiktisaintek No. 39/2025 → E6 | 🔄 | Not yet retrieved; E5 confirmation sufficient for grounding |
| P1.14 | Author Exhibit E7 — comparative regulatory analysis | ☐ | Requires P1.13 |
| P1.15 | Author Exhibit E8 — Indonesia curriculum mapping report | ☐ | Sufficient data available from E1 |
| P1.16 | Consolidated comparative analysis across 5 contexts | ☐ | Sufficient data available |
| P1.17 | Maintain `curriculum_evidence_gaps.md` throughout Phase 1 | ✅ | Phase 1 complete — all gaps classified; H-CC-01 approved |

### Phase 2 — Schema Extensions (independent; begin immediately)

| # | Activity | Status | Notes |
|---|---|---|---|
| P2.1 | Extend `schemas.py` — AgentProfile, AgentInteractionResult, CrossContextResult, RunMetadata | ✅ | All Sprint Two models validated |
| P2.2 | Add `feedback_condition` to FeedbackScenario | ✅ | FeedbackCondition enum + FeedbackScenario.feedback_condition added |
| P2.3 | Add Sprint Two InstitutionalProfile fields (optional defaults) | ✅ | source_references, validation_status, expected_prior_knowledge, instructional_stage, educational_values, task_scope, feedback_constraints |

### Phase 3 — Institutional Profiles (requires Phase 1 mapping)

| # | Activity | Status | Notes |
|---|---|---|---|
| P3.1 | `data/profiles/umass_cs250_sprint2.json` | ✅ | Document_Grounded; Sprint One `umass_cs250.json` unchanged |
| P3.2 | `data/profiles/japan_mcs_t214.json` | ✅ | Document_Grounded; DFA-first sequence confirmed from B1 |
| P3.3 | `data/profiles/vietnam_hcmus.json` | ✅ | Document_Grounded; DFA-first inferred; lecture schedule Unresolved |
| P3.4 | `data/profiles/thailand_chula.json` | ✅ | Document_Grounded; EE exercise in D2 p.9; CE discipline noted |
| P3.5 | `data/profiles/indonesia_uwh.json` | ✅ | Document_Grounded; RE-first; religious/ethical outcomes documented |
| P3.6 | Validate all 5 profiles with Pydantic | ✅ | 5/5 passed; Sprint One regression 38/38 passed |

### Phase 4 — Learner Agent Configurations (requires Phase 3)

| # | Activity | Status | Notes |
|---|---|---|---|
| P4.1 | 15 AgentProfile JSON fixtures in `data/agents/sprint2_agents.json` | ✅ | 5×3 = 15; all validated with Pydantic; v2 revisions applied |
| P4.2 | Draft `data/sprint2_expected_labels.json` | ✅ | v3 — 50 labels + 10 attributions + attribution rule; researcher corrections applied |
| P4.3 | **⏳ CHECKPOINT: Researcher approval of P4.2** | ⏳ | `docs/p4_3_consolidated_review.md` submitted; awaiting A/B/C response |

### Phase 5 — Backend Implementation

| # | Activity | Status | Notes |
|---|---|---|---|
| P5.1 | `src/agent_runner.py` | ✅ | Interaction loop, state transitions, rubric scoring, M2 model call |
| P5.2 | `src/orchestrator.py` | ✅ | 150-eval pipeline; v3 evaluator logic; 100%/100% dry-run accuracy |
| P5.3 | `src/prompts/` — versioned prompt templates | ✅ | `agent_response_v1.txt`, `evaluator_sprint2_v1.txt` |
| P5.4 | Sprint Two schema test suite (`tests/test_sprint2_schemas.py`) | ✅ | 39 tests; 77/77 combined pass |
| P5.5 | `tests/test_sprint2_benchmark.py` | ☐ | Benchmark correctness tests; not yet authored |

### Phase 6 — Benchmark Execution (requires P4.3 approval + Phase 5)

| # | Activity | Status | Notes |
|---|---|---|---|
| P6.1 | Sprint One regression pre-benchmark | ☐ | 38/38, 20/20, 10/10 — must pass before P6.2 |
| P6.2 | 150-evaluation core benchmark | 🚫 | Blocked on P4.3 researcher approval |
| P6.3 | Generate `data/demo_runs/` pre-recorded outputs | 🚫 | Blocked on P6.2 |
| P6.4 | Author `data/illustrative_samples.json` | ☐ | Insufficient_Information / failed citation cases; clearly labeled |
| P6.5 | Verify AC-1 through AC-7 and AC-16 | ☐ | Report actual results |

### Phase 7 — GUI Implementation

| # | Activity | Status | Notes |
|---|---|---|---|
| P7.1 | Flask app skeleton + landing page | ✅ | `src/app.py`; mockup-aligned; single-viewport layout |
| P7.2 | Tab 1: Research Overview | ✅ | `src/templates/research_overview.html` |
| P7.3 | Tab 2: Visual Frameworks | ✅ | `src/templates/visual_frameworks.html`; lightbox expand; Figures 1–7 |
| P7.4 | Tab 3: Curriculum & Evidence Library | ✅ | `src/templates/curriculum_library.html`; 5 profiles; evidence tables |
| P7.5 | Tab 4: Agent Simulation | ✅ | `src/templates/agent_simulation.html`; 3 presets; step indicator; comparison grid |
| P7.6 | Tab 5: Results & Analysis | ✅ | `src/templates/results_analysis.html`; attribution table; human review log |
| P7.7 | 9 usability requirements (all mandatory) | ✅ | All 9 implemented — see notes below |
| P7.8 | Human review → `data/human_reviews/reviews.json` | ✅ | POST `/api/human_review`; `data/human_reviews/` directory |
| P7.9 | **⏳ GUI CHECKPOINT: Launch for researcher review** | ⏳ | GUI launched; researcher review in progress; corrections applied |
| P7.10 | Incorporate researcher corrections | 🔄 | Three rounds applied: mockup alignment, targeted corrections, viewport layout |

**9 usability requirements status:**
1. ✅ Presentation View — top header button; `body.presentation-mode` toggle; URL-persisted
2. ✅ Quick Select Presets — 3 preset pills on Agent Simulation; Preset 1/2/3 all functional
3. ✅ Execution Step Indicator — 4-step progress bar on Agent Simulation
4. ✅ Collapsible Technical Records — `<details>` / `.collapsible-toggle` pattern throughout
5. ✅ Human Review Confirmation — inline form on Agent Simulation for II scenarios; saved to JSON
6. ✅ Consistent Comparison Layout — 5-column comparison grid with per-profile alignment columns
7. ✅ Persistent Guardrail Status Bar — fixed top bar across all tabs and landing
8. ✅ Reset Demo — `/api/reset_demo` POST; button on Agent Simulation
9. ✅ Comparative Response Highlighting — `alignment-aligned` / `alignment-misaligned` border colours on comparison columns

### Phase 8 — Startup, Documentation, Verification

| # | Activity | Status | Notes |
|---|---|---|---|
| P8.1 | `run_demo.bat` + `run_demo.sh` | ✅ | Python + Flask check; `PORT` env var support; launch message |
| P8.2 | Offline smoke test (credentials unset) | ☐ | Demo Mode does not require credentials; to be formally verified |
| P8.3 | Verify AC-8 through AC-15 | ☐ | Depends on live benchmark results (P6.2) |
| P8.4 | Update README (Sprint Two) | ☐ | Quick Access; judging criteria; actual benchmark results |
| P8.5 | Implementation Status Report | ☐ | Charter §6, Instruction 10 |
| P8.6 | GitHub release | ☐ | |
| P8.7 | Researcher records 3-min GUI video | ⏳ | Researcher action — does not block P8.1–P8.6 |
| P8.8 | Pitch deck | ⏳ | Researcher action — does not block P8.1–P8.6 |

---

## Open Questions

| # | Question | Status |
|---|---|---|
| OQ1 | A1 identity | ✅ Resolved — Barrington Spring 2014 lecture schedule confirmed |
| OQ2 | Agent count: 15 (5×3) governs | ✅ Resolved — technical charter governs |
| OQ3 | Indonesia regulatory status (E4, E5, E6) | 🔄 Revocation referenced in E3 but documents not yet retrieved or translated. E4 (No. 3/2020 articles), E5 (No. 53/2023), E6 (No. 39/2025) all pending |

---

## Researcher Approval Checkpoints

| Checkpoint | Trigger | Current status |
|---|---|---|
| sprint2_expected_labels.json (P4.3) | Before benchmark execution | ⏳ **Submitted** — `docs/p4_3_consolidated_review.md`; awaiting A/B/C response |
| GUI design approval (P7.9) | After GUI launch and researcher review | ⏳ **In review** — GUI live at http://localhost:5000; corrections applied; pending sign-off |
| New simulation assumptions | Any Hypothetical classification | ✅ No Hypothetical classifications introduced in Sprint Two |

---

## Decisions Log

| Date | Decision | Rationale |
|---|---|---|
| 2026-11-28 | GUI stack: Flask + Jinja2 | Layout control, human review POST, clean startup |
| 2026-11-28 | Agent count: 15 (5×3) | Technical charter governs over Curriculum Overview v9 (4×3) |
| 2026-11-28 | Curriculum Overview filename: `Curriculum_Overview_v9.pdf` | Confirmed from listing |
| 2026-11-28 | Figure 4 filename: `figure_04_dissertation_research_alignment.png` | Actual filename differs from earlier proposal |
| 2026-11-28 | Figure 7 filename: `figure_07_external_user_interface.png` | Actual filename differs from earlier proposal |
| 2026-11-28 | Learning lapse prior demonstration = configured synthetic learning history | Researcher clarification |
| 2026-11-28 | Pitch deck and demo video: outstanding; do not block independent activities | Researcher instruction |
| 2026-11-28 | Implementation authorized | Researcher approval received |
| 2026-11-28 | EE_S07: notation differences do not establish misalignment | Researcher correction; v3 labels |
| 2026-11-28 | EE_S06: II alone does not establish CCA; conservative attribution restored | Researcher correction; v3 labels |
| 2026-11-28 | BMC tab removed from nav; Home + 5 approved functional tabs retained | Researcher correction to implementation guidelines |
| 2026-11-28 | BMC figure uses approved `figure_03_business_model_canvas.png` | Researcher instruction: use approved visuals, not recreations |
| 2026-11-28 | Triangulation section references Figure 4; distinguishes curriculum analysis from subsequent research instruments | Researcher correction |
| 2026-11-28 | Landing page: single-viewport layout via BMC drawer + CSS compression | Researcher requirement: fit one screen at 100% zoom |
