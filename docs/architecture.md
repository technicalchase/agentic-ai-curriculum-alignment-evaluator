# Code Architecture

## Overview

The POC is implemented as a Python package with IBM Granite model integration via IBM watsonx.ai. The evaluation logic is deterministic and reproducible. The pipeline follows the design in the Sprint One and Sprint Two Technical Charters (Randall, 2026).

Sprint One implemented a two-profile pipeline. Sprint Two extended this to five institutional profiles, 15 learner agent configurations, a cross-context orchestrator, and a Flask-based research GUI.

## IBM Granite Integration

IBM Granite (`ibm/granite-4-h-small`) is integrated at the feedback generation stage — the point where AI tutor feedback is produced and then judged by the evaluator. The model is called via `ibm-watsonx-ai` SDK using a WML deployment space.

The model is **not** inside the evaluator. The evaluator remains deterministic and rule-based. Granite's role is to supply the realistic AI tutor feedback that the evaluator then judges against each institutional curriculum profile.

## Module Map

```
src/
├── schemas.py           — Pydantic data models (Sprint One + Two; includes ModelCallRecord)
├── critic.py            — CitationCritic (Step 3: citation verification; Sprint One)
├── evaluator.py         — AlignmentEngine + PairedComparisonEngine (Sprint One)
├── main.py              — Sprint One pipeline runner (--scenarios flag)
├── watsonx_adapter.py   — IBM watsonx.ai / Granite inference adapter
├── generate_feedback.py — CLI: generates Granite feedback for all benchmark scenarios
├── agent_runner.py      — Sprint Two: learner agent interaction loop + rubric scoring
├── orchestrator.py      — Sprint Two: 150-evaluation cross-context pipeline
├── app.py               — Flask 3.1 research GUI (9 routes, 6 views)
├── prompts/
│   ├── agent_response_v1.txt       — Agent state prompt template
│   └── evaluator_sprint2_v1.txt    — Evaluator prompt template
├── static/css/app.css   — GUI stylesheet
└── templates/           — Jinja2 templates (6 views + error page)
```

---

## Sprint One Pipeline

### Step 1 — Input Validation (`schemas.py`)

All data entering the pipeline is validated by Pydantic models on construction. Invalid inputs are rejected with a `ValidationError` rather than silently coerced.

| Model | Purpose |
|---|---|
| `RuleItem` | A single curriculum rule with a verifiable `rule_id` |
| `InstitutionalProfile` | Full curriculum profile (structural rules + communicative norms + Bloom level) |
| `FeedbackScenario` | One synthetic test case (student attempt + AI feedback + expected labels) |
| `DiagnosticClaim` | A grounded observation with cited identifiers |
| `EvaluationResult` | Single-profile alignment result for one (scenario, profile) pair |
| `PairedAttributionResult` | Cross-profile comparison for one scenario |
| `BenchmarkReport` | Top-level output saved to `results/` |

### Step 2 — Alignment Review (`evaluator.py` → `AlignmentEngine`)

For each (scenario, profile) pair the `AlignmentEngine` compares the `ai_feedback_text` against the profile's structural rules and communicative norms using lightweight deterministic pattern matching. The logic is fully auditable from the source code.

**UMass COMPSCI 250 rules:**
- `U-A`: Incorrect-answer feedback must identify the structural flaw (SR07).
- `U-B`: Correct-answer feedback must require or provide proof justification (SR02, SR04).
- `U-C`: Correct answer with explanation → Aligned (SR02, CLO01).
- `U-D`: Incorrect-answer feedback with structural diagnosis or proof → Aligned (SR07); hint-only → Misaligned (SR07, SR02).

**Japan Discrete Math rules (Sprint One fictional profile):**
- `J-0`: Feedback that incorrectly rejects a correct answer → Misaligned (CLO01, SR01).
- `J-A`: DFA/automata references are out-of-scope → Misaligned (SR03, SR04).
- `J-B`: Formal proof demands exceed course level → Misaligned (SR02, SR03).
- `J-C`: Error feedback in accessible language → Aligned (SR05, CLO02).
- `J-D/E`: Correct-answer confirmation (with or without explanation) → Aligned (CLO01, CLO02).

**Universal rule (both profiles):**
- `U1`: Self-contradictory feedback → Misaligned regardless of curriculum.

### Step 3 — Citation Verification (`critic.py` → `CitationCritic`)

After claims are generated, every `cited_id` in every `DiagnosticClaim` is verified against the pool of valid identifiers for the current (profile, scenario) pair. Valid identifiers are:
- `rule_id` values from `structural_rules` and `socio_communicative_norms`
- The `scenario_id` of the current scenario

If any citation is invalid, the evaluator retries up to **2 times** (stripping claims with bad citations). If the result still contains invalid citations after retries, the `EvaluationResult` is downgraded to `Insufficient_Information`.

### Step 4 — Paired Comparison (`evaluator.py` → `PairedComparisonEngine`)

The two `EvaluationResult` objects for each scenario are compared:

| UMass status | Japan status | Label |
|---|---|---|
| Misaligned | Misaligned | `Consistent_With_Design_Limitation` |
| Aligned | Aligned | `Consistent_With_Design_Limitation` |
| Aligned | Misaligned | `Consistent_With_Contextual_Assumption` |
| Misaligned | Aligned | `Consistent_With_Contextual_Assumption` |
| Either `Insufficient_Information` | — | `Insufficient_Information` |

---

## Sprint Two Pipeline

### Orchestrator (`src/orchestrator.py`)

The Sprint Two orchestrator runs 150 evaluations: 10 scenarios × 5 institutional profiles × 3 agent conditions (Normal, Gap, Lapse). It is the top-level pipeline for the P4.3 benchmark.

```
data/scenarios_sprint2.json
data/agents/sprint2_agents.json
data/profiles/*.json
        │
        ▼
orchestrator.py
  ├── load_profiles()        — 5 × InstitutionalProfile (Sprint Two schema)
  ├── load_agents()          — 15 × LearnerAgent
  ├── load_scenarios()       — 10 × FeedbackScenario
  ├── agent_runner.run()     — per (agent, scenario): state transition + rubric score
  ├── AlignmentEngine        — per (scenario, profile): alignment verdict
  ├── _attribute()           — conservative 5-rule attribution across all profiles
  └── BenchmarkReport        — results/sprint2_benchmark_report.json
```

**Attribution rule (conservative — operative in `src/orchestrator.py`):**
1. Any profile returns II + non-II profiles are mixed → CCA
2. Any profile returns II + non-II profiles unanimous → II
3. All profiles return II → II
4. No II, all agree → CDL
5. No II, profiles disagree → CCA

### Agent Runner (`src/agent_runner.py`)

Simulates learner agent responses to AI tutor feedback. Each of the 15 agents has a configured state (Normal/Gap/Lapse), a profile, a prior demonstration history, and a Pydantic-validated configuration. In demo mode, pre-recorded agent responses are used. In live mode, `ibm/granite-4-h-small` is called via `watsonx_adapter.py`.

Output: `AgentTurnResult` with `agent_response`, `clarification_requested`, and `outcome_scores` (rubric: reasoning quality, revision attempt, clarification sought, response relevance).

### Sprint Two Schemas (`src/schemas.py`)

New Pydantic models added in Sprint Two:

| Model | Purpose |
|---|---|
| `LearnerAgent` | Agent configuration (profile, state, prior history, context) |
| `AgentTurnResult` | One agent response to one feedback scenario |
| `CrossContextResult` | Per-scenario results across all 15 agents + 5 profile verdicts |
| `Sprint2BenchmarkReport` | Full 150-evaluation benchmark report |

### Research GUI (`src/app.py`)

Flask 3.1 application providing researcher access to all Sprint Two components.

| Route | View | Description |
|---|---|---|
| `/` | Landing | Project overview, quick-start links |
| `/research` | Research | Research context, framework, RQ |
| `/visuals` | Visuals | 7 approved research figures |
| `/curriculum` | Curriculum | Evidence library (5 profiles, 10 exhibit links) |
| `/simulation` | Simulation | 3 preset comparison scenarios (preloaded) |
| `/results` | Results | Benchmark report viewer |
| `/api/human_review` | API | POST: submit human review for EE_S06 |
| `/api/run_benchmark` | API | POST: trigger demo-mode benchmark run |
| `/health` | API | GET: service health check |

---

## Data Flow

### Sprint One (hand-authored scenarios)

```
data/umass_cs250.json ──────────────────────────┐
data/japan_discrete_math.json ──────────────────┤
                                                 ▼
data/scenarios.json ──────► main.py ──► AlignmentEngine × 2
                                              │
                                         CitationCritic
                                              │
                                    PairedComparisonEngine
                                              │
                                    BenchmarkReport
                                              │
                              results/benchmark_report.json
                              results/summary.txt
```

### Sprint Two — Granite feedback generation

```
data/scenarios.json (student_attempt fields)
        │
        ▼
IBM Granite (ibm/granite-4-h-small)
watsonx_adapter.py + generate_feedback.py
        │
        ▼
data/scenarios_granite.json  (ai_feedback_text + ModelCallRecord)
data/granite_call_records.json
```

### Sprint Two — 150-evaluation benchmark

```
data/scenarios_sprint2.json ─────────────────────────┐
data/agents/sprint2_agents.json ─────────────────────┤
data/profiles/*.json (5 profiles) ───────────────────┤
                                                      ▼
                                           orchestrator.py
                                                 │
                                      agent_runner.py (15 agents)
                                        IBM Granite (live) or
                                        pre-recorded (demo)
                                                 │
                                      AlignmentEngine × 5 profiles
                                                 │
                                      _attribute() (conservative)
                                                 │
                              results/sprint2_benchmark_report.json
```

### Sprint Two — Research GUI

```
src/app.py (Flask 3.1) ──► http://localhost:5000
  ├── data/profiles/                (curriculum evidence)
  ├── data/agents/                  (agent configurations)
  ├── results/sprint2_benchmark_*   (benchmark results)
  ├── docs/visuals/                 (research figures)
  └── data/human_reviews/           (POST /api/human_review)
```

---

## Benchmark Status (at sprint2-checkpoint)

| Pipeline | Scope | Status |
|---|---|---|
| Sprint One regression | 77 tests, 20 evaluations | ✓ 77/77 PASS, 20/20 accuracy |
| Sprint Two demo mode | 150 evaluations, demo responses | ✓ 50/50 single-profile, 10/10 attribution |
| Sprint Two live mode | 150 evaluations, IBM Granite | ⏸ Pending researcher approval (P4.3) |

**P4.3 checkpoint document:** `docs/p4_3_consolidated_review.md` (v4, Status: Deferred — researcher review in progress)
