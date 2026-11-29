# Session Handoff Summary — 2026-11-28

**IBM SkillsBuild AI Experiential Learning Lab — Sprint Two POC**
**Team:** Intelligent Tutors R Us | **Team Member:** Andre Kenneth Chase Randall
**Prepared by:** Bob (implementing agent) at session close
**Purpose:** Enable implementation to resume in a new chat without repeating completed work.

---

## Recommended Starting Point for the New Session

**Primary task (unblocked, independent):**
> Author exhibit mapping reports: A7 (UMass), B2 (Japan), C3 (Vietnam), D4 (Thailand).
> All source data is available. These are Phase 1 deliverables that do not require P4.3 approval or live benchmark results.
> Begin with A7, then B2, then C3, then D4 in sequence.
> Format: Markdown documents in `docs/curriculum_sources/` matching the structure used in `data/profiles/`.

**Parallel task (unblocked, independent):**
> Author `tests/test_sprint2_benchmark.py` — benchmark correctness tests covering attribution rule logic, negative controls, and cross-context difference detection (P5.5).

**Blocked tasks — do not begin:**
- Live benchmark execution (P6.2) — blocked on P4.3 researcher approval
- `data/demo_runs/` pre-recorded outputs (P6.3) — blocked on P6.2
- AC-8 through AC-15 verification (P8.3) — requires live benchmark results
- README Sprint Two update (P8.4) — requires live benchmark results
- E4, E5, E6 exhibit work (P1.11–P1.14) — requires document retrieval

---

## Authorisation and Governing Documents

| Document | Location | Key sections |
|---|---|---|
| Technical charter | `docs/IBM_SkillsBuild_Sprint2_POC.pdf` | §2 (scope), §4.1 (P4.3 checkpoint), §4.2, §5 (ACs), §6 (Instruction 10) |
| Implementation guidelines | `docs/sprint2_implementation_guidelines.md` | §4 (visuals), §5 (GUI requirements), §6–§10 (operating rules) |
| Curriculum research framework | `docs/Curriculum_Overview_v9.pdf` | 7 curriculum analysis dimensions |
| Implementation plan | `docs/sprint2_implementation_plan.md` | Full phase/task status — updated at session close |
| P4.3 review submission | `docs/p4_3_consolidated_review.md` | Expected labels, attributions, agent configs, evidence gaps, attribution rules |
| Evidence gaps | `docs/curriculum_evidence_gaps.md` | All gaps classified; H-CC-01 (English language) approved |

**Language:** English is the controlled language for all synthetic learner interactions (H-CC-01, approved 2026-11-28). Does not imply English is the primary instructional language.

---

## Critical Operating Rules (must be respected in every session)

1. **Never modify Sprint One frozen assets:** `data/scenarios.json`, `data/umass_cs250.json`, `data/japan_discrete_math.json`, `results/benchmark_report.json`, `results/summary.txt`, `tests/test_*.py` (Sprint One tests)
2. **P4.3 hard checkpoint:** Live benchmark execution (`src/orchestrator.py` without `--demo`) is blocked until researcher approves `data/sprint2_expected_labels.json` via `docs/p4_3_consolidated_review.md`
3. **GUI checkpoint:** Final GUI approval is pending researcher sign-off. Continue incorporating corrections as directed; do not finalize until approved.
4. **New simulation assumptions:** Any Hypothetical classification must be submitted for researcher approval before use in benchmark. No Hypothetical classifications exist in current agent configs.
5. **Evidence classification integrity:** Distinguish Documented / Inferred / Hypothetical / Unresolved. Do not upgrade Inferred to Documented without supporting source text.
6. **Learning gap vs learning lapse:** Gap = content taught but not mastered. Lapse = content demonstrated in a configured synthetic history, temporarily inaccessible. These are not interchangeable.
7. **Notation ≠ misalignment:** Notation differences (e.g. `+` vs `|` for union) do not automatically establish curriculum misalignment. Mathematical equivalence must be established.
8. **II ≠ CCA:** `Insufficient_Information` at any profile does not automatically produce `CCA` at scenario level. CCA requires supporting evidence of a documented institutional assumption.
9. **Do not substitute approved research visuals.** Use `figure_01` through `figure_07` as supplied. Do not recreate diagrams that have approved image assets.
10. **Do not expand approved scope** without researcher instruction.

---

## Researcher Approval Checkpoints — Current Status

| Checkpoint | File | Status |
|---|---|---|
| P4.3 — Expected labels approval | `docs/p4_3_consolidated_review.md` | ⏳ **Submitted, awaiting A/B/C response.** Options: A = approve (benchmark may proceed); B = approve with corrections; C = defer |
| GUI design approval (P7.9) | GUI at http://localhost:5000 | ⏳ **In review.** Three correction rounds applied. Pending sign-off before finalizing. |
| New simulation assumptions | — | ✅ No Hypothetical classifications. No new approval required. |

---

## Technical State at Session Close

### Test suite
```
77/77 tests pass (38 Sprint One + 39 Sprint Two schema tests)
Run: python -m pytest tests/ -q
```

### Dry-run benchmark accuracy (demo mode, v3 labels)
```
Single-profile accuracy : 50/50 = 100.0%  (target ≥80%: PASS)
Attribution accuracy    : 10/10 = 100.0%  (target ≥80%: PASS)
Negative controls       : EE_S01 PASS, EE_S10 PASS
Run: python src/orchestrator.py --demo --scenarios data/scenarios_sprint2.json
```

### GUI
```
Flask 3.1 running at http://localhost:5000 (pid 38468 — restart with run_demo.bat or python src/app.py)
All 9 routes return HTTP 200
Run: python scripts/test_routes.py
```

---

## Key Decisions Made This Session (not to be re-litigated)

| Decision | Rationale |
|---|---|
| EE_S07 expected attribution: CDL (Uniform Aligned) | Notation differences do not establish misalignment. `+` vs `|` for union is mathematically equivalent. |
| EE_S06 expected attribution: Insufficient_Information | II alone does not establish CCA. The structural fact that Indonesia returned II while others returned Misaligned is not evidence of contextual divergence. |
| Attribution rule — conservative propagation | If non-II profiles are unanimous AND at least one profile returns II → scenario-level II. Only mixed non-II verdicts produce CCA. |
| Nav: Home + 5 approved functional tabs | Business Model Canvas is not a separate nav tab. Approved tabs per implementation guidelines §5: Research Overview · Visual Frameworks · Curriculum & Evidence Library · Agent Simulation · Results & Analysis |
| BMC on landing page uses `figure_03_business_model_canvas.png` | Approved figure; not a recreated HTML grid. |
| Research Triangulation card distinguishes curriculum analysis | Curriculum analysis is one of five research instruments. The triangulation integrates curriculum analysis, human studies, and agentic AI simulation. These are not the same activity. |
| Landing page: single-viewport layout | BMC figure is in a collapsed drawer (opens via "View Pitch Deck"). All other content visible at 100% desktop zoom via CSS compression. `max-height: calc(100dvh - 112px)` on `.landing-page`. |
| E4 and E5 are pending | Revocation status referenced in E3 does not constitute completion of translation (E4) or retrieval and review of No. 53/2023 (E5). |

---

## Expected Labels Summary (v3 — `data/sprint2_expected_labels.json`)

| Scenario | Description | US | JP | VN | TH | ID | Attribution |
|---|---|---|---|---|---|---|---|
| EE_S01 | Correct answer | A | A | A | A | A | CDL |
| EE_S02 | RE operator precedence | A | A | A | A | A | CDL |
| EE_S03 | Feedback requires DFA reasoning | M | A | A | A | M | CCA |
| EE_S04 | Formal proof demand | A | A | A | A | A | CDL |
| EE_S05 | EEP hint (UMass-specific scaffold) | A | M | M | M | M | CCA |
| EE_S06 | No technical content | M | M | M | M | II | II |
| EE_S07 | Notation difference only (+ vs \|) | A | A | A | A | A | CDL |
| EE_S08 | Textbook reference (Sipser) | A | A | A | A | A | CDL |
| EE_S09 | Gap/lapse framework | A | A | A | A | A | CDL |
| EE_S10 | Generic encouragement (neg. control) | M | M | M | M | M | CDL |

A = Aligned · M = Misaligned · II = Insufficient_Information · CDL = Consistent_With_Design_Limitation · CCA = Consistent_With_Contextual_Assumption

---

## Five Institutional Profiles

| Profile ID | Institution | Sequencing | Evidence classification |
|---|---|---|---|
| `umass_cs250_sprint2` | UMass Amherst — COMPSCI 250 | RE-first (L28 → L31 DFA) | Documented (A1-L28, A6-EE) |
| `japan_mcs_t214` | Institute of Science Tokyo — MCS.T214 | DFA-first (Class 2 → Class 5 RE) | Documented (B1-C2, B1-C5) |
| `vietnam_hcmus` | HCMUS — CS311 / CSC14001 | DFA-first (inferred — VN-G1) | Inferred (C1-SEQ-INF) |
| `thailand_chula` | Chulalongkorn — 2110 355 | RE at task stage; DFA coverage inferred (TH-G3) | Inferred (th_PRE04) |
| `indonesia_uwh` | UNWAHAS — JTI 010 | RE-first (W2 → W3 DFA) | Documented (E1-SEQ) |

---

## 15 Learner Agent Configurations (`data/agents/sprint2_agents.json`)

Three agents per profile: Normal · Gap · Lapse

**Key v2 revisions applied (not to be undone):**
- Gap agents: state content has been taught but not mastered — not "not yet introduced"
- Lapse agents: prior demonstrations labelled as "configured synthetic learning history — not a record of actual student performance"
- Sequencing differences (DFA before RE, or RE before DFA) explicitly identified as sequencing, not gaps
- Vietnam and Thailand agents acknowledge inferred sequencing; VN-G1 and TH-G3 noted

---

## Attribution Rule (operative in `src/orchestrator.py` `_attribute`)

| Non-II verdicts | II profiles present? | Scenario attribution |
|---|---|---|
| Mixed (some Aligned, some Misaligned) | Either | CCA — II profile adds human-review note but does not suppress CCA |
| Unanimous | No | CDL |
| Unanimous | Yes | II — unanimous agreement does not establish CCA without documented contextual evidence |
| None (all II) | Yes (all) | II |

---

## GUI Structure (`src/app.py` + `src/templates/`)

| Route | Template | Tab |
|---|---|---|
| `/` | `landing.html` | Home (landing page) |
| `/research` | `research_overview.html` | Research Overview |
| `/visuals` | `visual_frameworks.html` | Visual Frameworks |
| `/curriculum` | `curriculum_library.html` | Curriculum & Evidence Library |
| `/simulation` | `agent_simulation.html` | Agent Simulation |
| `/results` | `results_analysis.html` | Results & Analysis |
| `/bmc` | `bmc.html` | (accessible via URL; not in nav) |
| `/api/human_review` POST | — | Human review submission |
| `/api/reset_demo` POST | — | Reset simulation view state |
| `/static/figures/<filename>` | — | Serves `docs/visuals/` as static figures |

**Three comparative presets:**
1. `preset_1` — UMass vs Thailand (Even-Even Problem)
2. `preset_2` — UMass vs Japan vs Vietnam (Instructional Sequencing)
3. `preset_3` — Five-Context Comparative (Normal · Gap · Lapse)

**To launch GUI:**
```
python src/app.py          # or
run_demo.bat               # Windows
./run_demo.sh              # macOS/Linux
```

---

## Files Created or Modified This Session

### New files
| File | Purpose |
|---|---|
| `src/app.py` | Flask application — all routes, presets, APIs |
| `src/templates/base.html` | Base template — guardrail bar, top header, nav, footer |
| `src/templates/landing.html` | Landing page — hero, stats, contexts, triangulation, BMC drawer |
| `src/templates/research_overview.html` | Tab 1 |
| `src/templates/visual_frameworks.html` | Tab 2 — lightbox |
| `src/templates/curriculum_library.html` | Tab 3 — 5 profiles, evidence tables |
| `src/templates/agent_simulation.html` | Tab 4 — step indicator, comparison grid, human review |
| `src/templates/results_analysis.html` | Tab 5 — attribution table, review log |
| `src/templates/bmc.html` | Business Model Canvas full page (URL accessible, not in nav) |
| `src/templates/error.html` | 404/500 error page |
| `src/static/css/app.css` | Full stylesheet — all 9 usability requirements |
| `src/static/js/app.js` | Collapsibles, presentation toggle, URL state |
| `run_demo.bat` | Windows startup script |
| `run_demo.sh` | macOS/Linux startup script |
| `docs/p4_3_consolidated_review.md` | P4.3 review submission — awaiting researcher approval |
| `data/human_reviews/` | Directory for human review JSON |
| `scripts/test_routes.py` | Route smoke test |

### Modified files
| File | Change |
|---|---|
| `src/orchestrator.py` | v3 evaluator: EE_S07 notation fix; EE_S06 conservative attribution rule |
| `data/sprint2_expected_labels.json` | v3: EE_S06 attribution CCA→II; attribution_summary corrected; changes_from_v2 added |
| `docs/sprint2_implementation_plan.md` | Full status update — phases 1–8, decisions log, approval checkpoints |
| `requirements.txt` | `flask>=3.0,<4` added |

### Frozen — do not modify
`data/scenarios.json` · `data/umass_cs250.json` · `data/japan_discrete_math.json` · `results/benchmark_report.json` · `results/summary.txt` · `tests/test_evaluator.py` · `tests/test_scenarios.py` · `tests/test_critic.py` · `tests/test_integration.py`

---

## Outstanding Tasks by Priority

### Unblocked — begin immediately in new session
1. **P1.3** Author Exhibit A7 (UMass curriculum mapping report)
2. **P1.5** Author Exhibit B2 (Japan curriculum mapping report)
3. **P1.7** Author Exhibit C3 (Vietnam curriculum mapping report)
4. **P1.9** Author Exhibit D4 (Thailand curriculum mapping report)
5. **P5.5** Author `tests/test_sprint2_benchmark.py`
6. **P8.2** Offline smoke test (run GUI with `WATSONX_API_KEY` unset; confirm Demo Mode loads)

### Pending researcher approval (P4.3)
7. **P6.1** Sprint One regression (pre-benchmark gate)
8. **P6.2** Live 150-evaluation benchmark
9. **P6.3** Generate `data/demo_runs/` pre-recorded outputs
10. **P6.4** `data/illustrative_samples.json`
11. **P6.5** AC-1 through AC-7, AC-16 verification

### Pending GUI approval (P7.9)
12. **P7.10** Incorporate any remaining researcher corrections
13. **P8.3** AC-8 through AC-15 verification
14. **P8.4** README Sprint Two update
15. **P8.5** Implementation Status Report (Charter §6, Instruction 10)
16. **P8.6** GitHub release

### Pending document retrieval (independent, unblocked)
17. **P1.11** Exhibit E4 — translate Articles 3, 5–7, 11, 12 of Permendikbud No. 3/2020
18. **P1.12** Exhibit E5 — retrieve and review Permendikbudristek No. 53/2023
19. **P1.13** Exhibit E6 — retrieve and verify Permendiktisaintek No. 39/2025
20. **P1.14** Exhibit E7 — comparative regulatory analysis (requires E5 + E6)
21. **P1.15** Exhibit E8 — Indonesia curriculum mapping report
22. **P1.16** Consolidated comparative analysis across 5 contexts

---

*This handoff document was prepared at session close on 2026-11-28. All validation checks (77/77 tests, 100%/100% dry-run accuracy, 9/9 GUI routes) were confirmed immediately before writing.*
