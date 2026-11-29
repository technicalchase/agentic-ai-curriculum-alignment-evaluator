"""
schemas.py — Pydantic data models for the Agentic AI Curriculum Alignment Evaluator.

All models are validated on construction. Invalid inputs are rejected rather
than silently coerced, keeping every accepted result grounded in real data.

Data dictionary sources:
  IBM SkillsBuild Sprint One POC Technical Charter (Randall, 2026), Section 2.
  IBM SkillsBuild Sprint Two Technical Charter (Randall, 2026), Section 3.
"""

from __future__ import annotations

from enum import Enum
from typing import Any, Dict, List, Optional

from pydantic import BaseModel, Field, model_validator


# ---------------------------------------------------------------------------
# Enumerations
# ---------------------------------------------------------------------------

class BloomLevel(str, Enum):
    """Revised Bloom's Taxonomy levels (Anderson & Krathwohl, 2001)."""
    REMEMBER   = "Remember"
    UNDERSTAND = "Understand"
    APPLY      = "Apply"
    ANALYZE    = "Analyze"
    EVALUATE   = "Evaluate"
    CREATE     = "Create"


class AlignmentStatus(str, Enum):
    """Single-profile alignment verdict for one EvaluationResult."""
    ALIGNED                  = "Aligned"
    MISALIGNED               = "Misaligned"
    INSUFFICIENT_INFORMATION = "Insufficient_Information"


class AttributionLabel(str, Enum):
    """Paired diagnostic attribution label (non-causal)."""
    DESIGN_LIMITATION        = "Consistent_With_Design_Limitation"
    CONTEXTUAL_ASSUMPTION    = "Consistent_With_Contextual_Assumption"
    INSUFFICIENT_INFORMATION = "Insufficient_Information"


class FeedbackCondition(str, Enum):
    """
    Assigned experimental feedback condition (Sprint Two).

    Aligned   — feedback matches the institutional curriculum profile.
    Misaligned — feedback assumes a different instructional context.
    Incomplete — feedback is technically present but omits key scaffolding.
    """
    ALIGNED    = "Aligned"
    MISALIGNED = "Misaligned"
    INCOMPLETE = "Incomplete"


class LearnerCondition(str, Enum):
    """
    Synthetic learner condition (Sprint Two, §2).

    Normal — expected prerequisite knowledge present.
    Gap    — a specified prerequisite has not been mastered.
    Lapse  — prerequisite previously demonstrated but temporarily inaccessible.
    """
    NORMAL = "Normal"
    GAP    = "Gap"
    LAPSE  = "Lapse"


class ValidationStatus(str, Enum):
    """
    Evidence status for an InstitutionalProfile (Sprint Two Data Dictionary).

    Synthetic         — Sprint One profiles not grounded in primary sources.
    Document_Grounded — grounded in curriculum documents (Exhibits A–E).
    Expert_Reviewed   — subsequently validated by subject-matter expert.
    """
    SYNTHETIC          = "Synthetic"
    DOCUMENT_GROUNDED  = "Document_Grounded"
    EXPERT_REVIEWED    = "Expert_Reviewed"


# ---------------------------------------------------------------------------
# Sub-models (Sprint One)
# ---------------------------------------------------------------------------

class RuleItem(BaseModel):
    """A single curriculum rule with a verifiable identifier."""
    rule_id: str = Field(..., description="Unique identifier used for citation verification.")
    text:    str = Field(..., description="Human-readable rule text.")


class DiagnosticClaim(BaseModel):
    """
    A grounded claim supporting an alignment assessment.

    Every cited_id must be verified by the critic before the claim is accepted.
    If verification fails after two retries the containing EvaluationResult is
    downgraded to Insufficient_Information.
    """
    claim_text: str       = Field(..., description="Specific observation about alignment or mismatch.")
    cited_ids:  List[str] = Field(..., min_length=1, description="Exact rule_id or scenario_id values.")


# ---------------------------------------------------------------------------
# Sprint Two sub-models
# ---------------------------------------------------------------------------

class SourceReference(BaseModel):
    """
    A single evidence record linking a curriculum claim to its source.

    Sprint Two Data Dictionary — InstitutionalProfile.source_references.
    """
    evidence_id:    str            = Field(..., description="Unique identifier, e.g. 'A1-L28'.")
    exhibit:        str            = Field(..., description="Exhibit label, e.g. 'A1', 'B1', 'E1'.")
    source:         str            = Field(..., description="Document title or URL.")
    passage:        str            = Field(..., description="Quoted or paraphrased supporting passage.")
    dimension:      str            = Field(..., description="Curriculum dimension (1–7) this evidence supports.")
    classification: str            = Field(..., description="Documented / Inferred / Hypothetical / Unresolved.")
    date_accessed:  Optional[str]  = Field(None, description="ISO-8601 date if web source.")


class KnowledgeExpectation(BaseModel):
    """
    A single prerequisite or competency expectation linked to curriculum evidence.

    Sprint Two Data Dictionary — InstitutionalProfile.expected_prior_knowledge.
    """
    expectation_id:  str       = Field(..., description="Unique identifier.")
    description:     str       = Field(..., description="What the student is expected to know or be able to do.")
    evidence_ids:    List[str] = Field(default_factory=list, description="Supporting SourceReference evidence_id values.")
    bloom_level:     Optional[BloomLevel] = Field(None, description="Revised Bloom's level if determinable.")
    classification:  str       = Field("Documented", description="Documented / Inferred / Hypothetical / Unresolved.")


class InstructionalStageEntry(BaseModel):
    """
    One entry in the documented or inferred instructional sequence.

    Sprint Two Data Dictionary — InstitutionalProfile.instructional_stage.
    """
    stage_ref:      str            = Field(..., description="Lecture, class, or week reference, e.g. 'L28', 'Class 2', 'W2'.")
    topic:          str            = Field(..., description="Topic introduced at this stage.")
    evidence_id:    Optional[str]  = Field(None, description="Supporting SourceReference evidence_id.")
    classification: str            = Field("Documented", description="Documented / Inferred / Hypothetical.")


class KnowledgeState(BaseModel):
    """
    The knowledge and recall state for a synthetic learner agent.

    Sprint Two Data Dictionary — AgentProfile.knowledge_state / recall_state.
    """
    has_prerequisite:   bool          = Field(..., description="Whether the agent possesses the required prerequisite knowledge.")
    can_recall:         bool          = Field(..., description="Whether the agent can currently access and apply that knowledge.")
    gap_description:    Optional[str] = Field(None, description="What specific prerequisite is absent (Gap condition).")
    lapse_description:  Optional[str] = Field(None, description="What was previously demonstrated but is temporarily inaccessible (Lapse condition).")
    prior_demonstration: Optional[str] = Field(None, description="Configured synthetic learning history for lapse condition.")


class OutcomeScores(BaseModel):
    """
    Rubric scores for one agent interaction (Sprint Two §4.2).

    Scores are simulation proxies, not measures of actual learner behaviour.
    """
    reasoning_quality:    int = Field(..., ge=0, le=3, description="0–3: quality of reasoning in agent response.")
    revision_attempt:     int = Field(..., ge=0, le=2, description="0–2: whether agent attempted revision (0=none,1=partial,2=full).")
    clarification_sought: int = Field(..., ge=0, le=1, description="0–1: whether agent requested clarification.")
    response_relevance:   int = Field(..., ge=0, le=3, description="0–3: relevance of response to feedback.")


# ---------------------------------------------------------------------------
# Primary models (Sprint One — unchanged)
# ---------------------------------------------------------------------------

class InstitutionalProfile(BaseModel):
    """
    A synthetic curriculum profile for one institution.

    Sprint Two extends this model with source_references, validation_status,
    expected_prior_knowledge, instructional_stage, educational_values, and
    task_scope fields (all optional with defaults for Sprint One compatibility).

    structural_rules and socio_communicative_norms are intentionally kept
    separate so that the evaluator can distinguish curricular failures from
    communication-preference mismatches.
    """
    profile_id:                str                            = Field(..., description="Unique fixture identifier.")
    institution_name:           str                            = Field(..., description="Human-readable institution name.")
    structural_rules:           List[RuleItem]                 = Field(..., description="Verifiable curricular rules, prerequisites, and formal proof standards.")
    socio_communicative_norms:  List[RuleItem]                 = Field(..., description="Cultural/communicative expectations (isolated from structural rules).")
    bloom_baseline_level:       BloomLevel                     = Field(..., description="Testable pedagogical target from Revised Bloom's Taxonomy.")
    # Sprint Two extensions (all optional — Sprint One profiles omit these)
    validation_status:          ValidationStatus               = Field(ValidationStatus.SYNTHETIC, description="Evidence status of this profile.")
    source_references:          List[SourceReference]          = Field(default_factory=list, description="Evidence records linking claims to curriculum sources.")
    expected_prior_knowledge:   List[KnowledgeExpectation]     = Field(default_factory=list, description="Expected prerequisite knowledge, linked to evidence.")
    instructional_stage:        List[InstructionalStageEntry]  = Field(default_factory=list, description="Documented or inferred instructional sequence.")
    educational_values:         List[str]                      = Field(default_factory=list, description="Institutional educational priorities and values.")
    task_scope:                 Optional[Dict[str, Any]]        = Field(None, description="Task boundary description (domain anchor, notation, etc.).")
    feedback_constraints:       Optional[Dict[str, Any]]        = Field(None, description="Constraints on what feedback should address for this context.")

    def all_rule_ids(self) -> set[str]:
        """Return every rule_id defined in this profile."""
        ids: set[str] = set()
        for r in self.structural_rules:
            ids.add(r.rule_id)
        for r in self.socio_communicative_norms:
            ids.add(r.rule_id)
        return ids


# ---------------------------------------------------------------------------
# Sprint Two: IBM Granite / watsonx.ai model provenance
# ---------------------------------------------------------------------------

class ModelCallRecord(BaseModel):
    """
    Complete provenance record for one IBM Granite inference call.

    Stored alongside every model-generated ai_feedback_text so the benchmark
    can be reproduced, audited, and cited in the research record.

    Sprint Two Data Dictionary — RunMetadata extension (Randall, 2026, §3).
    """
    execution_id:   str       = Field(..., description="SHA-256 digest of model_id + prompt, truncated to 16 hex chars.")
    model_id:       str       = Field(..., description="Fully-qualified IBM model identifier.")
    scenario_id:    str       = Field(..., description="Scenario this call was generated for.")
    prompt:         str       = Field(..., description="Full prompt sent to Granite.")
    generated_text: str       = Field(..., description="Raw text returned by the model before any post-processing.")
    temperature:    float     = Field(..., ge=0.0, le=1.0, description="Generation temperature.")
    max_new_tokens: int       = Field(..., gt=0, description="Token budget.")
    stop_sequences: List[str] = Field(default_factory=list, description="Stop tokens used.")
    watsonx_url:    str       = Field(..., description="watsonx.ai endpoint used.")
    project_id:     str       = Field(..., description="watsonx.ai project GUID.")
    timestamp_utc:  str       = Field(..., description="ISO-8601 UTC timestamp of the API call.")
    duration_ms:    int       = Field(..., ge=0, description="Wall-clock time for the API round-trip in milliseconds.")
    fallback_used:  bool      = Field(False, description="True when the fallback model substituted the primary.")


class FeedbackScenario(BaseModel):
    """
    One synthetic evaluation fixture.

    The EE problem, student_attempt, and ai_feedback_text are held constant
    across all institutional profiles in a comparison run.

    Sprint Two adds feedback_condition and model_call_record.
    """
    scenario_id:              str              = Field(..., description="Unique test case ID anchored to the COMPSCI 250 EE problem.")
    student_attempt:          str              = Field(..., description="Synthetic student regular expression or proof snippet.")
    ai_feedback_text:         str              = Field(..., description="AI feedback held constant across all profiles.")
    expected_umass_alignment:  AlignmentStatus = Field(..., description="Pre-defined expected alignment for UMass profile.")
    expected_japan_alignment:  AlignmentStatus = Field(..., description="Pre-defined expected alignment for Japan profile.")
    expected_attribution:      AttributionLabel = Field(..., description="Pre-defined expected paired attribution label.")
    is_negative_control:       bool            = Field(False, description="True when profiles should not differ in alignment outcome.")
    # Sprint Two extensions
    feedback_condition:        Optional[FeedbackCondition] = Field(None, description="Assigned experimental feedback condition.")
    model_call_record:         Optional[ModelCallRecord]   = Field(None, description="IBM Granite inference provenance. None for hand-authored fixtures.")


class EvaluationResult(BaseModel):
    """
    Single-profile alignment result for one (scenario, profile) pair.
    """
    scenario_id:       str                   = Field(..., description="Paired feedback scenario identifier.")
    profile_id:        str                   = Field(..., description="Institutional profile evaluated in this run.")
    alignment_status:  AlignmentStatus        = Field(..., description="Single-profile alignment assessment.")
    claims:            List[DiagnosticClaim]  = Field(default_factory=list, description="Grounded claims supporting the assessment.")
    retry_count:       int                   = Field(0, ge=0, le=2, description="Number of citation retries performed (0–2).")


class PairedAttributionResult(BaseModel):
    """
    Cross-profile comparison result for one scenario (Sprint One).
    """
    scenario_id:              str              = Field(..., description="Paired feedback scenario identifier (N=10).")
    umass_result:             EvaluationResult = Field(..., description="Institutional evaluation under Profile A (umass_cs250).")
    japan_result:             EvaluationResult = Field(..., description="Institutional evaluation under Profile B (japan_discrete_math).")
    paired_attribution_label: AttributionLabel = Field(..., description="Non-causal paired attribution label.")
    paired_rationale:         str              = Field(..., description="Cross-profile synthesis explaining the attribution hypothesis.")

    @model_validator(mode="after")
    def scenario_ids_match(self) -> "PairedAttributionResult":
        if self.umass_result.scenario_id != self.scenario_id:
            raise ValueError("umass_result.scenario_id must match scenario_id")
        if self.japan_result.scenario_id != self.scenario_id:
            raise ValueError("japan_result.scenario_id must match scenario_id")
        return self


class BenchmarkReport(BaseModel):
    """
    Top-level output saved to results/benchmark_report.json (Sprint One).
    """
    paired_results:                  List[PairedAttributionResult]
    single_profile_correct:          int
    single_profile_total:            int
    single_profile_accuracy:         float
    paired_attribution_correct:      int
    paired_attribution_total:        int
    paired_attribution_accuracy:     float
    negative_control_summary:        str
    single_profile_target_met:       bool
    paired_attribution_target_met:   bool
    cross_profile_difference_found:  bool
    all_citations_valid:             bool


# ---------------------------------------------------------------------------
# Sprint Two: Learner agent models
# ---------------------------------------------------------------------------

class AgentProfile(BaseModel):
    """
    Configuration for one synthetic learner agent.

    15 agents = 5 instructional contexts × 3 learner conditions.
    Sprint Two Data Dictionary — AgentProfile (Randall, 2026, §3).
    """
    agent_id:            str             = Field(..., description="Unique agent identifier, e.g. 'agent_us_normal'.")
    profile_id:          str             = Field(..., description="Linked InstitutionalProfile.profile_id.")
    learner_condition:   LearnerCondition = Field(..., description="Normal / Gap / Lapse.")
    knowledge_state:     KnowledgeState  = Field(..., description="Current knowledge and recall state.")
    learning_goal:       str             = Field(..., description="What the agent is trying to accomplish in the interaction.")
    interaction_history: List[str]       = Field(default_factory=list, description="Recorded prior interactions (synthetic learning history).")
    context_note:        Optional[str]   = Field(None, description="Curriculum grounding note for this agent.")


class AgentInteractionResult(BaseModel):
    """
    Recorded output from one synthetic learner agent interaction.

    Sprint Two Data Dictionary — AgentInteractionResult (Randall, 2026, §3).
    """
    agent_id:               str           = Field(..., description="Agent that produced this result.")
    scenario_id:            str           = Field(..., description="Scenario the agent was responding to.")
    feedback_condition:     FeedbackCondition = Field(..., description="Feedback condition the agent encountered.")
    feedback_interpretation: str          = Field(..., description="Agent's interpretation of the feedback received.")
    agent_response:         str           = Field(..., description="Agent's response or revision attempt.")
    clarification_requested: bool         = Field(False, description="Whether the agent requested clarification.")
    outcome_scores:         OutcomeScores = Field(..., description="Rubric scores for this interaction.")
    model_call_record:      Optional[ModelCallRecord] = Field(None, description="Granite provenance if response was model-generated.")


class CrossContextResult(BaseModel):
    """
    Comparative result across all agents for one scenario.

    Sprint Two Data Dictionary — CrossContextResult (Randall, 2026, §3).
    """
    scenario_id:         str                        = Field(..., description="Scenario identifier.")
    feedback_condition:  FeedbackCondition           = Field(..., description="Feedback condition applied.")
    agent_results:       List[AgentInteractionResult] = Field(..., description="One entry per agent (up to 15).")
    attribution_label:   AttributionLabel            = Field(..., description="Sprint One diagnostic label applied at scenario level.")
    comparative_rationale: str                       = Field(..., description="Cross-profile synthesis explaining observed differences.")


class RunMetadata(BaseModel):
    """
    Execution metadata for one benchmark run.

    Sprint Two Data Dictionary — RunMetadata (Randall, 2026, §3).
    """
    execution_id:         str             = Field(..., description="Unique run identifier (UUID).")
    timestamp_utc:        str             = Field(..., description="ISO-8601 UTC start timestamp.")
    model_configuration:  Dict[str, Any]  = Field(..., description="Model ID, temperature, max_new_tokens, endpoint, project_id.")
    prompt_version:       str             = Field(..., description="Prompt template version identifier.")
    scenario_fixture:     str             = Field(..., description="Path to scenario fixture file used.")
    profiles_used:        List[str]       = Field(..., description="profile_id values evaluated in this run.")
    agents_used:          List[str]       = Field(..., description="agent_id values evaluated in this run.")
    total_evaluations:    int             = Field(..., ge=0, description="Total (scenario × agent) evaluations completed.")
    sprint_one_regression: bool           = Field(False, description="True when Sprint One regression was also run.")
    notes:                Optional[str]   = Field(None, description="Free-text notes about this run.")


class Sprint2BenchmarkReport(BaseModel):
    """
    Top-level Sprint Two benchmark output.

    Saved to results/sprint2_benchmark_report.json.
    """
    run_metadata:                    RunMetadata
    cross_context_results:           List[CrossContextResult]
    single_profile_correct:          int
    single_profile_total:            int
    single_profile_accuracy:         float
    paired_attribution_correct:      int
    paired_attribution_total:        int
    paired_attribution_accuracy:     float
    negative_control_summary:        str
    single_profile_target_met:       bool
    paired_attribution_target_met:   bool
    cross_profile_difference_found:  bool
    all_citations_valid:             bool
    sprint_one_regression_passed:    Optional[bool] = Field(None, description="Sprint One regression result, if run.")
    human_review_pending:            int            = Field(0, description="Number of results awaiting human review.")
