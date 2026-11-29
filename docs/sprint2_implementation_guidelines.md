# Sprint Two — Supplemental Implementation Guidelines

**IBM SkillsBuild AI Experiential Learning Lab**
**Team:** Intelligent Tutors R Us
**Team Member:** Andre Kenneth Chase Randall
**Version:** 1.0 — Approved November 28, 2026
**Status:** Approved by researcher. Do not modify without researcher authorization.

---

## Purpose

This document records the approved supplemental implementation requirements for Sprint Two. It is an extension of the Sprint Two Technical Charter (`docs/IBM_SkillsBuild_Sprint2_POC.pdf`) and the Curriculum Overview (`docs/Curriculum_Overview_v9.pdf`). It does not replace either document.

Where these guidelines conflict with the technical charter, the technical charter governs. Where the technical charter is silent, these guidelines apply. Where a matter requires a research or methodological decision, implementation pauses for researcher approval.

---

## 1. Sprint One Preservation

Retain all Sprint One files, benchmark fixtures and results without modification.

**Frozen Sprint One assets — never modify:**

| Asset | Path |
|---|---|
| Sprint One scenarios | `data/scenarios.json` |
| UMass profile (original) | `data/umass_cs250.json` |
| Japan profile (original) | `data/japan_discrete_math.json` |
| Sprint One benchmark report | `results/benchmark_report.json` |
| Sprint One summary | `results/summary.txt` |
| Sprint One test suite (38 tests) | `tests/` |

Sprint Two configurations write to separate files. Sprint One regression (38/38, 20/20, 10/10) must pass before any Sprint Two benchmark result is accepted.

---

## 2. Curriculum Analysis

Apply the seven curriculum analysis dimensions from `docs/Curriculum_Overview_v9.pdf` consistently across all five instructional contexts:

1. Curriculum Structure
2. AI and Computing Content
3. Learning Progression
4. Industry and Workforce Alignment
5. Local and Institutional Context
6. AI Readiness Indicators
7. Signals of Educational Values

For each context, document: foundational knowledge and expected prerequisites; instructional sequencing and learning progression; course learning outcomes and expected competencies; assessment requirements and instructional expectations; institutional values and educational priorities; practical application and workforce preparation; relevant instructional and disciplinary differences.

**Evidence classification:** Documented / Inferred / Hypothetical / Unresolved. Mark each curriculum claim accordingly. Submit new simulation assumptions to researcher before benchmark execution.

**Evidence record fields (per Curriculum Overview):** institution and country; program and course; source title and URL or file; date accessed; stated learning outcome; prerequisite or sequence; relevant dimension; exact supporting passage; interpretation; unresolved questions.

---

## 3. Exhibit Responsibilities

### Exhibit A — United States (UMass Amherst, COMPSCI 250)

| Exhibit | Description | Responsibility |
|---|---|---|
| A1 | Barrington Spring 2014 lecture schedule | Researcher supplied — confirm filename |
| A2 | Spring 2022 grounding course documentation | Researcher supplied ✓ |
| A3 | Summer 2022 supporting documentation | Researcher supplied ✓ |
| A4 | Fall 2023 course syllabus | Researcher supplied ✓ |
| A5 | Spring 2024 course syllabus | Researcher supplied ✓ |
| A6 | Randall (2024) doctoral consortium paper | Researcher supplied ✓ |
| A7 | UMass Amherst curriculum mapping report | **Bob** |
| A8 | Teaching experience and enrollment documentation | Researcher supplied ✓ |

Use Spring 2022 as grounding course. Use Barrington lecture sequence (Lectures 28, 30, 31, 33) as primary instructional framework. Document ChatGPT/AI tool restrictions where identified. Retain distinction between cumulative enrollment (981) and direct engagement (~123 hours).

**Note:** Exhibit A1 file not yet confirmed in `docs/curriculum_sources/us/`. The file `exhibit_A_umass_cs250_lecture_schedule.pdf` is present — confirm this is A1 with researcher.

### Exhibit B — Japan (Institute of Science Tokyo, MCS.T214)

| Exhibit | Description | Responsibility |
|---|---|---|
| B1 | Official 2026 course syllabus | Researcher supplied ✓ |
| B2 | Japan curriculum mapping report | **Bob** |

### Exhibit C — Vietnam (HCMUS, CS311 + CSC14001)

| Exhibit | Description | Responsibility |
|---|---|---|
| C1 | APCS Program Descriptions | Researcher supplied ✓ |
| C2 | FIT Course Information Handbook 2023 | Researcher supplied ✓ |
| C3 | Vietnam curriculum mapping report | **Bob** |

Do not establish a primary/secondary course hierarchy or assume one-to-one equivalency between CS311 and CSC14001. Treat Vietnamese textbook sequencing as inferred, not documented, instructional order.

### Exhibit D — Thailand (Chulalongkorn University, 2110 355)

| Exhibit | Description | Responsibility |
|---|---|---|
| D1 | Official course outline | Researcher supplied ✓ |
| D2 | Regular Expression lecture (EE exercise on p.9) | Researcher supplied ✓ |
| D3 | Foundational knowledge lecture | Researcher supplied ✓ |
| D4 | Thailand curriculum mapping report | **Bob** |

Document disciplinary differences between Computer Engineering (Chulalongkorn) and Computer Science (UMass). The EE exercise on D2 p.9 is a direct one-to-one domain anchor.

### Exhibit E — Indonesia (Universitas Wahid Hasyim, JTI 010)

| Exhibit | Description | Responsibility |
|---|---|---|
| E1 | Original Indonesian course outline | Researcher supplied ✓ |
| E2 | English translation of E1 | **Bob** |
| E3 | 2020 National Higher Education Standards | Researcher supplied ✓ |
| E4 | English translation of relevant provisions from E3 | **Bob** |
| E5 | 2023 replacement regulation (Permendikbudristek No. 53/2023) | **Bob** |
| E6 | 2025 replacement regulation (Permendiktisaintek No. 39/2025) | **Bob** |
| E7 | Comparative regulatory analysis (E3–E6) | **Bob** |
| E8 | Indonesia curriculum mapping report | **Bob** |

Official source for E3: https://peraturan.bpk.go.id/Details/163703/permendikbud-no-3-tahun-2020

Retrieve and verify official versions of E5 and E6. Examine religious/moral/ethical educational expectations across the three regulations. Distinguish historical from current requirements. Document inconsistent assessment entries without incorporating them into learner configurations. Do not generalize institutional expectations to individual student beliefs.

---

## 4. Research Visuals (Figures 1–7)

All seven figures have been supplied. Filenames confirmed in `docs/visuals/`:

| Figure | Approved Title | Confirmed Filename |
|---|---|---|
| 1 | Agentic AI Curriculum Grounding and Cross Context Evaluation Framework | `figure_01_overall_framework.png` |
| 2 | Curriculum Analysis and AI Feedback Evaluation Framework (Sprint One) | `figure_02_sprint1_framework.png` |
| 3 | Business Model Canvas (Sprint One) | `figure_03_business_model_canvas.png` |
| 4 | Dissertation Research Alignment and Curriculum Mapping | `figure_04_dissertation_research_alignment.png` |
| 5 | Contextually Grounded Learner Agent Classification Framework | `figure_05_learner_agent_classification.png` |
| 6 | Experimental Design and Hypothesis Evaluation Framework | `figure_06_experimental_design.png` |
| 7 | External User Interface and Interaction Workflow | `figure_07_external_user_interface.png` |

Also present: `gui_landing_page_mockup.png` — GUI implementation reference, not a numbered research figure.

Do not substitute approved visuals. Do not add triangulation illustrations to every figure. Verify visual readability in both standard GUI and Presentation View.

---

## 5. GUI Requirements

**Technology stack:** Flask + Jinja2 (approved recommendation). One additional dependency: `flask>=3.0,<4`.

**Landing page access buttons:** Launch Demo · View Pitch Deck · Take a Project Deep Dive

**Five navigation tabs:** Research Overview · Visual Frameworks · Curriculum & Evidence Library · Agent Simulation · Results & Analysis

**Three comparative presets:**
1. UMass Amherst vs. Thailand: Even-Even Problem
2. UMass Amherst vs. Japan vs. Vietnam: Differences in Instructional Sequencing
3. Five Context Comparative Evaluation: Normal Learning, Learning Gap and Learning Lapse

**Nine required usability features (all mandatory):** Presentation View · Quick Select Presets (3) · Execution Step Indicator · Collapsible Technical Records · Human Review Confirmation · Consistent Comparison Layout · Persistent Guardrail Status Bar · Reset Demo · Comparative Response Highlighting

**GUI Approval Checkpoint:** Launch GUI for researcher review. Incorporate corrections before finalizing. Do not replace approved research visuals without authorization.

---

## 6. Benchmark Requirements

**Core benchmark (mandatory):** 150 evaluations — 10 scenarios × 5 contexts × 3 learner conditions.
**Extended benchmark (optional):** 450 evaluations — core × 3 feedback conditions.
**Sprint One regression (mandatory):** Must pass 38/38, 20/20, 10/10 before Sprint Two benchmark begins.

**Benchmark Approval Checkpoint:** Submit expected alignment labels, diagnostic labels, scoring criteria, learner configurations and negative controls for researcher review before executing the core benchmark.

Expected labels must be established independently of evaluator outputs. Do not modify expected labels after benchmark execution. Document failed runs, retries and unresolved outcomes. Report actual results against acceptance criteria. Where model substitution becomes necessary, document the change and distinguish results from different configurations.

---

## 7. IBM Model Integration

**M1 — Feedback generation:** `ibm/granite-4-h-small` via `src/watsonx_adapter.py`. Already implemented and verified. 10/10 Granite call records in `data/granite_call_records.json`.

**M2 — Learner agent response generation:** Same model/adapter. To be implemented in `src/agent_runner.py`. Records stored in `data/agent_call_records.json`.

Demo Mode operates exclusively from pre-generated data. No IBM credentials required by external users. Implement incremental save so interrupted benchmark runs resume from last completed evaluation.

---

## 8. Demo Mode & External Accessibility

- Startup scripts: `run_demo.bat` (Windows) and `run_demo.sh` (macOS/Linux)
- Check Python prerequisites; provide installation instructions if Python not found
- Document internet access requirements for initial dependency installation
- Verify offline Demo Mode operation after initial installation
- Persistent guardrail: Mode: Demo Replay (Recorded Benchmark) · Scope: Synthetic Learner Simulation · Oversight: Human Review Required
- Human review saves to `data/human_reviews.json` — never modifies `data/demo_runs/`

---

## 9. README & Documentation

**Outstanding researcher-supplied assets** (do not block independent activities):
- Pitch deck (separate IBM SkillsBuild five-part framework document)
- Three-minute GUI demonstration video (researcher records after GUI is verified)
- Curriculum Overview exact filename: `docs/Curriculum_Overview_v9.pdf` ✓

**Generative AI Use Disclosure:** Retain approved text. Verify languages actually translated during Sprint Two before finalizing. Do not independently rewrite the approved disclosure.

**Naming conventions:** lowercase snake_case for new supporting documents. Retain `README.md` and existing approved filenames.

---

## 10. Approval Checkpoints

| Checkpoint | Trigger | Pause implementation? |
|---|---|---|
| Exhibit A1 filename confirmation | A1 file identity unconfirmed | Confirm before authoring A7 |
| sprint2_expected_labels.json | Before benchmark execution | **Yes — researcher must approve** |
| GUI approval | After GUI launch | **Yes — incorporate corrections before finalizing** |
| New simulation assumptions | Any Hypothetical classification added | **Yes — submit for researcher review** |
| Model substitution | If granite-4-h-small unavailable | **Yes — document and distinguish results** |
| Disclosure language | Before final README commit | Verify languages translated |
