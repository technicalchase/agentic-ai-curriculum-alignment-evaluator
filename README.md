# agentic-ai-curriculum-alignment-evaluator

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24692233.svg)](https://doi.org/10.5281/zenodo.24692233)

Agentic AI proof of concept (POC) developed using IBM Bob and IBM Granite (via IBM watsonx.ai) to evaluate AI-generated educational feedback against five international curriculum profiles. The system uses 10 synthetic scenarios, 15 learner agent configurations, and a deterministic evaluator to identify whether alignment failures reflect curriculum context or feedback design limitations.

**Sprint Two extension:** IBM Granite (`ibm/granite-4-h-small`) generates the AI tutor feedback that is judged by the deterministic evaluator, and also drives synthetic learner agent responses during live benchmark execution. A Flask-based research GUI presents the evaluation pipeline, curriculum evidence library, and results for researcher review. The live 150-evaluation benchmark achieved **100% single-profile accuracy (50/50) and 100% attribution accuracy (10/10)** against researcher-approved v4 expected labels (P4.3 approved 2026-11-29).

## Quickstart


### Prerequisites

- [Python 3.11+](https://www.python.org/downloads/)
- [Git](https://git-scm.com/downloads) — Git for Windows, macOS, or Linux
- Terminal — Windows PowerShell, Command Prompt (CMD), or macOS/Linux Terminal
- Web browser

Python and Git must be accessible from the terminal.

No IBM account, watsonx.ai credentials, or IBM Bob subscription is required to run the GUI in demo mode.

Python package dependencies are listed in `requirements.txt`.

### Create a Virtual Environment

Run the following command from the root directory of the cloned repository. This command works in PowerShell, CMD, and macOS/Linux Terminal.

```bash
python -m venv .venv
```

### Install Dependencies

**Windows (PowerShell or CMD):**

```bash
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

**macOS/Linux:**

```bash
.venv/bin/python -m pip install -r requirements.txt
```

Virtual environment activation is not required when using these commands. No changes to PowerShell execution policies are necessary.

### Run the Sprint One regression pipeline (hand-authored scenarios)

**Windows (PowerShell or CMD):**

```bash
.\.venv\Scripts\python.exe src/main.py
```

**macOS/Linux:**

```bash
.venv/bin/python src/main.py
```

### Run the Sprint Two demo benchmark (no credentials required)

**Windows (PowerShell or CMD):**

```bash
.\.venv\Scripts\python.exe src/orchestrator.py --demo --scenarios data/scenarios_sprint2.json
```

**macOS/Linux:**

```bash
.venv/bin/python src/orchestrator.py --demo --scenarios data/scenarios_sprint2.json
```

Runs all 150 evaluations in demo mode (pre-recorded agent responses; no watsonx.ai call).
Writes results to `results/sprint2_benchmark_report_demo.json` — the canonical live report
(`results/sprint2_benchmark_report.json`) is not affected.

### Launch the research GUI

**Windows (PowerShell or CMD):**

```bash
.\.venv\Scripts\python.exe src/app.py
```

**macOS/Linux:**

```bash
.venv/bin/python src/app.py
```

Open your web browser and navigate to [http://localhost:5000](http://localhost:5000).

All six GUI views are available in demo mode. No IBM credentials are required.

Keep the terminal window open while using the GUI. Press Ctrl+C to stop the application.

### Launch the Demo

### Explore the Research Framework

The GUI provides additional views for exploring the research design, theoretical framework, curriculum evidence, and evaluation results.

- **Pitch Deck:** Select View Pitch Deck from the Home page for an overview of the problem, target users, solution, architecture, demonstration, and future directions.
- **Research Overview:** Explains the research problem, motivation, and objectives.
- **Visual Frameworks:** Presents the research figures and conceptual frameworks that guide the POC.
- **Business Model Canvas (BMC):** Presents the nine components of the proposed business model: Key Partners, Key Activities, Key Resources, Value Propositions, Customer Relationships, Channels, Customer Segments, Cost Structure, and Revenue Streams.
- **Curriculum & Evidence Library:** Provides access to curriculum mapping reports and supporting institutional evidence.
- **Research Triangulation (Visual Heuristic):** Accessible from the Agent Simulation view. Illustrates how curriculum analysis, expert interviews, classroom observations, student focus groups, and Agentic AI simulations inform the broader research.
- **Results & Analysis:** Presents the benchmark findings and cross-context comparisons.

Users can also select **Presentation View** for a focused demonstration of the POC.
From the Home page, click **Launch Demo** to open the Agent Simulation view.

The demo opens with Preset 3, which compares all five institutional contexts across three learner conditions: Normal Learning, Learning Gap, and Learning Lapse.

Select one of the 10 benchmark scenarios and follow the four steps:

1. Select Scenario
2. Inspect Profiles
3. Compare Feedback
4. Attribution & Oversight

Users can also select Preset 1 or Preset 2 to explore specific cross-context comparisons.

The demo replays recorded live benchmark results. No live API calls are made, and no IBM credentials are required.
### Run the live 150-evaluation benchmark (requires IBM watsonx.ai credentials)

**Windows (PowerShell):**

```powershell
$env:WATSONX_API_KEY = "<your-ibm-cloud-api-key>"
$env:WATSONX_SPACE_ID = "<your-wml-space-id>"
.\.venv\Scripts\python.exe src/orchestrator.py --live --scenarios data/scenarios_sprint2.json
```

**Windows (CMD):**

```cmd
set "WATSONX_API_KEY=<your-ibm-cloud-api-key>"
set "WATSONX_SPACE_ID=<your-wml-space-id>"
.\.venv\Scripts\python.exe src/orchestrator.py --live --scenarios data/scenarios_sprint2.json
```

**macOS/Linux:**

```bash
export WATSONX_API_KEY="<your-ibm-cloud-api-key>"
export WATSONX_SPACE_ID="<your-wml-space-id>"
.venv/bin/python src/orchestrator.py --live --scenarios data/scenarios_sprint2.json
```

Alternatively, use `WATSONX_PROJECT_ID` instead of `WATSONX_SPACE_ID`.

### Generate new Granite feedback (requires IBM watsonx.ai credentials)

**Windows (PowerShell):**

```powershell
$env:WATSONX_API_KEY = "<your-ibm-cloud-api-key>"
$env:WATSONX_SPACE_ID = "<your-wml-space-id>"
.\.venv\Scripts\python.exe src/generate_feedback.py
```

**Windows (CMD):**

```cmd
set "WATSONX_API_KEY=<your-ibm-cloud-api-key>"
set "WATSONX_SPACE_ID=<your-wml-space-id>"
.\.venv\Scripts\python.exe src/generate_feedback.py
```

**macOS/Linux:**

```bash
export WATSONX_API_KEY="<your-ibm-cloud-api-key>"
export WATSONX_SPACE_ID="<your-wml-space-id>"
.venv/bin/python src/generate_feedback.py
```

Calls `ibm/granite-4-h-small` for each of the 10 benchmark scenarios and writes
`data/scenarios_granite.json` and `data/granite_call_records.json`.

### Run the tests

**Windows (PowerShell or CMD):**

```bash
.\.venv\Scripts\python.exe -m pytest tests/ -v
```

**macOS/Linux:**

```bash
.venv/bin/python -m pytest tests/ -v
```

**108 tests** pass across three suites:
- 38 Sprint One tests (schemas, critic, evaluator, integration)
- 39 Sprint Two schema tests (profiles, agents, expected labels)
- 31 benchmark correctness tests covering AC-1–7 and Granite provenance (`test_sprint2_benchmark.py`)

The 77-test baseline (Sprint One + Sprint Two schema tests) is the pre-benchmark regression suite (charter AC-4).

## Solution Demonstration

The following resources provide an overview of the POC and demonstrate how the system evaluates AI generated educational feedback across five international curriculum profiles.

- **Demonstration Video:** A three-minute walkthrough of the research GUI, system capabilities, and benchmark results. [Video](https://youtu.be/2lekWh8mSRM?si=zWw05oxeqopVt6K0)
- **Demo Walkthrough:** See [Step-by-Step Walkthrough](demo/README.md) for instructions on exploring the POC.
- **Pitch Deck:** An overview of the problem, target users, proposed solution, system architecture, demonstration, and future directions. [PDF](docs/sprint2_pitch_deck.pdf)

## Research Overview

Education prepares students for the future. As AI becomes part of teaching and learning, students and educators increasingly rely on AI generated feedback. But what happens when that feedback does not match what students are taught?

A learning gap may reflect missing knowledge or skills. A learning lapse may reflect a temporary breakdown in understanding. However, the problem may also come from the AI system itself.

These challenges affect more than students. Educators need feedback that supports their teaching goals. Institutions need systems that reflect their curriculum expectations. Researchers and developers need ways to identify where AI systems fall short.

This proof of concept (POC) examines these challenges through synthetic scenarios and five international curriculum profiles covering the United States, Japan, Vietnam, Thailand, and Indonesia. It focuses on identifying whether AI feedback alignment failures reflect curriculum context differences (Consistent_With_Contextual_Assumption) or system-wide design limitations (Consistent_With_Design_Limitation).

**Research Foundation**
My research draws upon Professor Beverly P. Woolf's contributions to [Intelligent Tutoring Systems](https://www.researchgate.net/publication/232322117_Building_Intelligent_Interactive_Tutors_Student-Centered_Strategies_for_Revolutionizing_E-Learning) and Professor David A. Mix Barrington's contributions to computational complexity theory known as [Barrington's Theorem](https://dl.acm.org/doi/10.1145/12130.12131).

The evaluator draws upon institutional curriculum materials from the United States, Japan, Vietnam, Thailand and Indonesia. UMass Amherst COMPSCI 250 serves as the grounding course. Professor Barrington's instructional materials and my experience as a teaching assistant (TA) across four course offerings inform the research design.

My engagement with students both inside and beyond the classroom continues to inform my research in AI in Education.

**Core Research Question**

When an AI learning system fails a learner, are we questioning the learner or questioning the system?

## Technical Overview

The evaluator takes AI-generated feedback on the COMPSCI 250 "even-even" (EE) regular expression problem and checks whether that feedback aligns with the expectations of five institutional profiles:

| Profile ID | Institution | Sequencing | Evidence |
|---|---|---|---|
| `umass_cs250_sprint2` | UMass Amherst — COMPSCI 250 | RE-first (L28 → L31 DFA) | Documented |
| `japan_mcs_t214` | Institute of Science Tokyo — MCS.T214 | DFA-first (C2 → C5 RE) | Documented |
| `vietnam_hcmus` | HCMUS — CS311 / CSC14001 | DFA-first (inferred — VN-G1) | Inferred |
| `thailand_chula` | Chulalongkorn — 2110 355 | RE-first (D1-WEB) | Documented |
| `indonesia_uwh` | UNWAHAS — JTI 010 | RE-first (W2 → W3 DFA) | Documented |

Each feedback scenario is evaluated against all five profiles, with each of three agent conditions (Normal, Gap, Lapse), and the results are compared to assign one of three diagnostic attribution labels:

| Label | Meaning |
|---|---|
| `Consistent_With_Design_Limitation` | Feedback fails (or succeeds) regardless of curriculum context |
| `Consistent_With_Contextual_Assumption` | Feedback pattern differs across profiles, reflecting a documented institutional difference |
| `Insufficient_Information` | Evidence is insufficient; flagged for human review |

> **Important**: These labels describe possible explanations, not confirmed causes.

## System Architecture

The POC uses an Agentic AI framework to evaluate educational feedback against different curriculum expectations.

### IBM Granite Integration

IBM Granite (`ibm/granite-4-h-small`) is used at two stages of the pipeline:

1. **Tutor feedback generation** (`src/generate_feedback.py`) — Granite generates the AI tutor feedback text for each scenario, stored in `data/scenarios_granite.json` with full ModelCallRecord provenance.
2. **Learner agent simulation** (`src/agent_runner.py`) — During live benchmark execution, Granite generates each synthetic learner agent's response to the AI tutor feedback, simulating how a learner in a given profile and condition might interpret and act on that feedback.

```
Student attempt (from scenario fixture)
        │
        ▼
IBM Granite via watsonx.ai  ← src/watsonx_adapter.py + src/generate_feedback.py
  [Stage 1: tutor feedback generation]
  Model: ibm/granite-4-h-small
  Endpoint: us-south.ml.cloud.ibm.com
  Temperature: 0.0 (deterministic)
        │
        ▼
ai_feedback_text  (stored in data/scenarios_granite.json with full ModelCallRecord)
        │
        ▼
src/orchestrator.py ← 150-evaluation pipeline (5 profiles × 3 agents × 10 scenarios)
        │
IBM Granite via watsonx.ai  ← src/agent_runner.py
  [Stage 2: learner agent simulation — live mode only]
  15 agent configurations × 10 scenarios = 150 Granite calls
        │
AlignmentEngine (deterministic rule-based evaluator)
        │
EvaluationResult / CrossContextResult / BenchmarkReport
```

Every Granite call is recorded in a `ModelCallRecord` (Pydantic-validated) containing: `execution_id`, `model_id`, `prompt`, `generated_text`, `temperature`, `max_new_tokens`, `stop_sequences`, `watsonx_url`, `timestamp_utc`, and `duration_ms`.

The evaluation pipeline itself remains deterministic — Granite supplies the AI tutor feedback text (Stage 1) and simulates learner agent responses during live execution (Stage 2); the curriculum alignment judgment is fully rule-based and reproducible.

### Sprint Two Components

- **`src/orchestrator.py`** — 150-evaluation pipeline; five-profile cross-context evaluator with conservative attribution rule
- **`src/agent_runner.py`** — Learner agent interaction loop; state transitions, rubric scoring, model call integration
- **`src/app.py`** — Flask 3.1 research GUI (10 routes, 6 views, 3 comparison presets, human review API, curriculum exhibit PDF serving)
- **`src/prompts/`** — Versioned prompt templates (`agent_response_v1.txt`, `evaluator_sprint2_v1.txt`)
- **`data/profiles/`** — Five Pydantic-validated institutional profiles (Sprint Two)
- **`data/agents/sprint2_agents.json`** — 15 learner agent configurations (5 profiles × 3 conditions)
- **`data/scenarios_sprint2.json`** — 10 Sprint Two evaluation scenarios
- **`data/sprint2_expected_labels.json`** — v4 expected labels (50 single-profile + 10 attribution)

See [`docs/architecture.md`](docs/architecture.md) for full component descriptions and data flow diagrams.

### Data Dictionary

The [Data Dictionary](docs/data_dictionary.md) explains the information used by the system. It includes field definitions, data types, and validation rules.

## IBM Bob Development and Support

This POC is developed through the IBM SkillsBuild AI Experiential Learning Lab using IBM Bob as the primary AI development tool.

IBM Bob supports the project through its software development capabilities:

- **Plan Mode:** Helps organize the system design and development steps.
- **Agent Mode:** Supports Python code generation, testing, and debugging.
- **Ask Mode:** Helps explain code and answer technical questions.
- **Documentation:** Supports the development of clear technical documents.
- **Code Review:** Helps identify errors and improve the implementation.

For more information, see the [IBM Bob IDE Documentation](https://bob.ibm.com/docs/ide).

## Related Publications

This POC builds on my previous research in AI in Education, adaptive feedback, software engineering, and responsible AI.

My six peer reviewed publications provide background for the research framework. Each examines a challenge that helps explain why we need to evaluate AI systems and not just their users.

See [Related Publications](docs/related_publications.md) for publication titles, references, and links.

## Program Milestone Checkpoint

This project originated from the **IBM AI Experiential Learning Lab US Fall 2026 Mid-Program Milestone Checkpoint**, submitted as the formal program entry point before Sprint One development began.

> **Historical artifact:** [`docs/IBM_MidProgram_CheckPoint_Sumary.pdf`](docs/IBM_MidProgram_CheckPoint_Sumary.pdf)

For a detailed account of how the checkpoint's research problem, proposed solution, and value proposition informed the PoC's design and implementation, see [`docs/poc_design_rationale.md`](docs/poc_design_rationale.md).



## Project Structure

```
├── data/
│   ├── umass_cs250.json                    # Sprint One: UMass COMPSCI 250 profile (frozen)
│   ├── japan_discrete_math.json            # Sprint One: fictional Japan profile (frozen)
│   ├── scenarios.json                      # Sprint One: 10 hand-authored scenarios (frozen)
│   ├── scenarios_granite.json              # IBM Granite-generated feedback + ModelCallRecord
│   ├── granite_call_records.json           # Full IBM Granite inference provenance
│   ├── scenarios_sprint2.json              # Sprint Two: 10 EE scenarios
│   ├── sprint2_expected_labels.json        # v4 expected labels (50 single-profile + 10 attribution)
│   ├── profiles/                           # 5 Sprint Two institutional profiles (Pydantic-validated)
│   │   ├── umass_cs250_sprint2.json
│   │   ├── japan_mcs_t214.json
│   │   ├── vietnam_hcmus.json
│   │   ├── thailand_chula.json
│   │   └── indonesia_uwh.json
│   ├── agents/
│   │   └── sprint2_agents.json             # 15 agent configs (5 profiles × 3 conditions)
│   ├── human_reviews/                      # Human review submissions (POST /api/human_review)
│   └── demo_runs/                          # Pre-recorded benchmark outputs for demo mode
├── src/
│   ├── schemas.py                          # Pydantic models (Sprint One + Two)
│   ├── critic.py                           # CitationCritic (Sprint One)
│   ├── evaluator.py                        # AlignmentEngine + PairedComparisonEngine (Sprint One)
│   ├── main.py                             # Sprint One pipeline runner
│   ├── watsonx_adapter.py                  # IBM watsonx.ai / Granite inference adapter
│   ├── generate_feedback.py                # CLI: Granite feedback generation
│   ├── agent_runner.py                     # Sprint Two: learner agent interaction loop
│   ├── orchestrator.py                     # Sprint Two: 150-evaluation pipeline
│   ├── app.py                              # Flask 3.1 research GUI
│   ├── prompts/                            # Versioned prompt templates
│   │   ├── agent_response_v1.txt
│   │   └── evaluator_sprint2_v1.txt
│   ├── static/css/app.css                  # GUI stylesheet (9 usability requirements)
│   └── templates/                          # Jinja2 templates (6 views + error page)
├── scripts/
│   ├── setup_watsonx_creds.py              # IBM Cloud credential bootstrap helper
│   ├── smoke_test_p8_2.py                  # P8.2 demo smoke test — 26/26 PASS
│   ├── _verify_results.py                  # Results vs backend verification — 10/10 PASS
│   ├── test_routes.py                      # GUI route smoke test
│   ├── check_report.py                     # Benchmark report inspection utility
│   └── debug_ee_s08.py                     # EE_S08 scenario debug utility
├── tests/
│   ├── conftest.py                         # Shared pytest fixtures
│   ├── test_schemas.py                     # Sprint One schema tests (15 tests)
│   ├── test_critic.py                      # Citation verification tests (10 tests)
│   ├── test_evaluator.py                   # Sprint One alignment + accuracy tests (8 tests)
│   ├── test_integration.py                 # Sprint One integration tests (5 tests)
│   ├── test_sprint2_schemas.py             # Sprint Two schema tests (39 tests)
│   └── test_sprint2_benchmark.py           # Benchmark correctness tests — AC-1–7 (31 tests)
├── results/
│   ├── benchmark_report.json               # Sprint One results (frozen)
│   ├── summary.txt                         # Sprint One human-readable report (frozen)
│   ├── benchmark_report_scenarios_granite.json  # Granite benchmark results
│   ├── summary_scenarios_granite.txt            # Granite benchmark report
│   ├── sprint2_benchmark_report.json       # Sprint Two live benchmark — canonical
│   ├── sprint2_benchmark_report_live.json  # Sprint Two live benchmark — preserved copy
│   └── sprint2_benchmark_report_demo.json  # Sprint Two demo-mode results — preserved
├── docs/
│   ├── architecture.md                     # System architecture (Sprint One + Two)
│   ├── curriculum_evidence_gaps.md         # Evidence gap registry (all gaps classified)
│   ├── curriculum_sources/                 # Curriculum exhibits (A7–E8, F1)
│   ├── exhibit_images/                     # Supporting exhibit images
│   ├── visuals/                            # Approved research figures (figure_01–figure_07)
│   ├── p4_3_consolidated_review.md         # P4.3 checkpoint — v4, approved 2026-11-29
│   ├── session_handoff_2026-11-28.md       # Session handoff document
│   ├── sprint2_implementation_guidelines.md
│   ├── sprint2_implementation_plan.md      # Full phase/task status
│   ├── IBM_SkillsBuild_Sprint2_POC.pdf     # Technical charter (9 ACs, 9 usability requirements)
│   ├── Curriculum_Overview_v9.pdf          # Curriculum analysis framework
│   └── [Sprint One docs]
├── demo/
│   └── README.md
├── run_demo.bat                            # Windows startup script
├── run_demo.sh                             # macOS/Linux startup script
├── watsonx_config.env.example             # Configuration template (see note below)
└── SPRINT2_HANDOFF.md                     # Cross-tool continuity document
```

> **Credentials note:** `watsonx_config.env` is excluded from version control (`.gitignore`). Copy `watsonx_config.env.example` and populate with your own IBM Cloud credentials. Never commit a file containing a live API key.

## Benchmark Results

### Sprint One — Hand-authored scenarios (regression baseline, frozen)

| Criterion | Target | Result |
|---|---|---|
| Single-profile alignment accuracy (N=20) | ≥ 80% | ✓ 20/20 = 100% |
| Paired attribution accuracy (N=10) | ≥ 80% | ✓ 10/10 = 100% |
| Cross-profile difference found | ≥ 1 | ✓ Yes |
| All citations valid | 100% | ✓ Yes |

### Sprint Two — IBM Granite-generated scenarios (`ibm/granite-4-h-small`, Sprint One scope)

| Criterion | Target | Result |
|---|---|---|
| Single-profile alignment accuracy (N=20) | ≥ 80% | ✓ 20/20 = 100% |
| Paired attribution accuracy (N=10) | ≥ 80% | ✓ 10/10 = 100% |
| Cross-profile difference found | ≥ 1 | ✓ Yes |
| All citations valid | 100% | ✓ Yes |

### Sprint Two — Five-profile benchmark (demo mode, v4 labels)

> Pre-benchmark validation using pre-recorded agent responses; no watsonx.ai calls.
> Report: `results/sprint2_benchmark_report_demo.json`

| Criterion | Target | Result |
|---|---|---|
| Single-profile accuracy (N=50) | ≥ 80% | ✓ 50/50 = 100% |
| Attribution accuracy (N=10) | ≥ 80% | ✓ 10/10 = 100% |
| Cross-context difference found | ≥ 1 | ✓ Yes (EE_S03: CCA; EE_S05: CCA) |
| Negative controls | Both pass | ✓ EE_S01 (CDL), EE_S10 (CDL) |

### Sprint Two — Five-profile live benchmark (`ibm/granite-4-h-small`, v4 labels)

> Live execution using IBM Granite via watsonx.ai. P4.3 approved 2026-11-29.
> Report: `results/sprint2_benchmark_report.json` (canonical), `results/sprint2_benchmark_report_live.json` (preserved copy)

| Criterion | Target | Result |
|---|---|---|
| Single-profile accuracy (N=50) | ≥ 80% | ✓ **50/50 = 100%** |
| Attribution accuracy (N=10) | ≥ 80% | ✓ **10/10 = 100%** |
| Cross-context difference found | ≥ 1 | ✓ Yes — EE_S03 (CCA), EE_S05 (CCA) |
| Negative controls | Both pass | ✓ EE_S01 (CDL, Uniform Aligned); EE_S10 (CDL, Uniform Misaligned) |
| All citations valid | Yes | ✓ Yes |
| Sprint One regression | 77/77 | ✓ 77/77 (Python 3.13.1, pytest 9.2.0) |
| Human review flag | EE_S06 II | ✓ Flagged — pending researcher review |

## Pipeline Architecture

```
Sprint One (2 profiles):
  data/scenarios.json ──► main.py ──► AlignmentEngine × 2 ──► PairedComparisonEngine

Sprint Two (5 profiles × 3 agent conditions × 10 scenarios = 150 evaluations):
  data/scenarios_sprint2.json ──► orchestrator.py
                                        │
                               agent_runner.py (15 agents)
                                        │
                               AlignmentEngine × 5 profiles
                                        │
                               _attribute() (conservative rule)
                                        │
                               results/sprint2_benchmark_report.json

GUI:
  src/app.py ──► Flask 3.1 ──► http://localhost:5000
                   ├── / (landing)
                   ├── /research
                   ├── /visuals
                   ├── /curriculum
                   ├── /simulation (3 presets)
                   └── /results
```

## Ethical Boundaries

- No real student data is used. All scenarios, student responses, and feedback are synthetic.
- Sprint One Japan profile is fictional and does not represent any actual institution.
- Sprint Two profiles are grounded in publicly available curriculum documents; learner agents are synthetic.
- The system does not grade students or send feedback to learners.
- Results are for researcher review only.

## Responsible Use and Dual Use Considerations
This POC identifies limitations in AI generated educational feedback and examines how curriculum context influences feedback alignment. However, dual use potential exists for this software. The same capabilities that help us identify and address challenges in AI in Education can also be used to exploit them.

Potential misuse includes:
- Exploiting learning gaps and learning lapses.
- Reinforcing bias through learner profiles.
- Generating misleading educational feedback.
- Manipulating curriculum alignment evaluations.
- Misrepresenting institutional or cultural differences.
- Undermining learner confidence and independent reasoning.

These examples highlight potential risks rather than identified system vulnerabilities. Synthetic learner agents simulate learning conditions. Benchmark results reflect performance within controlled evaluation scenarios.

Evaluation results support the examination of system behavior rather than rank learners, institutions, or countries. Responsible use prioritizes privacy, fairness, trust, human agency, environmental awareness, and human oversight.

This POC seeks to identify system limitations and instructional assumptions to better serve learners rather than exploit their vulnerabilities.

## Generative AI Use Disclosure

Generative AI tools were used to support research documentation, editing, formatting, and software development. In Sprint Two, AI assists with document translation and information extraction. This includes translating selected documents from Japanese, Vietnamese, Thai, and Indonesian into English. Some source documents made available in English do not require translation.

**IBM Bob** serves as the primary AI development environment for this POC through the IBM SkillsBuild AI Experiential Learning Lab. IBM Bob supports system planning, Python code development, testing, debugging, and documentation. Its Plan, Agent, and Ask modes support the development process.

The researcher developed the theoretical argument, framework design, source selection, and substantive analysis. The researcher takes full responsibility for the research design, evaluation, findings, and content of this project. Sprint Two uses AI generated responses as synthetic experimental data. These responses are not evidence of actual student behavior.

### IBM SkillsBuild Support

The IBM SkillsBuild AI Experiential Learning Lab provides access to IBM Bob and a structured opportunity to develop and evaluate this POC.

This support connects doctoral research with practical software development. It helps examine how Agentic AI can identify differences between AI generated educational feedback and curriculum expectations.

## Citation and Research Reuse

This research software artifact includes formal citation metadata and ORCID attribution to support research reproducibility, academic citation and permanent archival through [Zenodo](https://doi.org/10.5281/zenodo.24692233).

I invite researchers, developers and industry professionals to explore, cite and build upon this work to advance their own research and innovation.

## Author and Acknowledgments

### Author

**Andre Kenneth "Chase" Randall**  
Ph.D. Candidate, Computer Science  
Manning College of Information and Computer Sciences  
University of Massachusetts Amherst

**Research Interests:** AI in Education, Intelligent Tutoring Systems (ITS), automata theory, machine learning, software engineering, and human computer interaction (HCI).

### Research Profiles

- **ORCID:** [Researcher Profile](https://orcid.org/0000-0002-3971-3775)
- **Google Scholar:** [Publications and Citations](https://scholar.google.com/citations?user=JCRyybgAAAAJ&hl=en)
- **GitHub:** [@technicalchase](https://github.com/technicalchase)
- **LinkedIn:** [Professional Profile](https://www.linkedin.com/in/andre-kenneth-chase-randall/)
- ** ResearchGate:** [Professional Profile](https://www.researchgate.net/profile/Andre-Kenneth-Chase-Randall)

### Acknowledgments

I huge thank you goes to the [UMass Amherst Graduate to University of Massachusetts Amherst Graduate School](https://www.umass.edu/graduate/) for awarding me a $10,000 research stipend to help offset the costs of my international fieldwork via a [dissertation grant](https://www.umass.edu/graduate/grants-and-fellowships/umass-grants-and-fellowships/dissertation-fieldwork-grants) along with awarding me a stipend to supporting this dissertation via the [Spaulding-Smith Fellowship](https://www.umass.edu/graduate/office-inclusion-engagement/spaulding-smith-fellowship). 

I acknowledge **IBM** and the **IBM SkillsBuild AI Experiential Learning Lab** for providing access to IBM Bob and supporting the development of this POC. Also, I acknowledge support from Kayleen Helms, PhD, the Spaulding Smith Fellowship funded by the UMass Graduate School, the National GEM Consortium, and the Intel Scholars Program. Special thanks to the **IBM SkillsBuild team** for their guidance and technical support during the development of this POC.

I extend my gratitude to Professor [David A. Mix Barrington](https://www.cics.umass.edu/about/directory/david-mix-barrington) and the COMPSCI 250 students with whom I worked. Special thanks to [Kabir Israni](https://www.linkedin.com/in/kabirisrani/), [Shravan Janga]( https://www.linkedin.com/in/shravan-janga/) and [Jasmine V. Ngo](https://www.linkedin.com/in/jasminevngo/), former students whom I later had the privilege of serving as their PhD Mentor through the CICS Careers Undergraduate Research Volunteers (URV) program.

Also, I acknowledge Mogaka Osebe (Sam), Sabrina Zaman Ishita and Professor Ivon Arroyo for their contributions to the initial pilot project that helped inform my subsequent research in AI in Education.

The opinions, findings, conclusions, and recommendations expressed in this project reflect my research and do not necessarily represent the views of the supporting organizations.
