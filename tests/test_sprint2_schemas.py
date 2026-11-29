"""
tests/test_sprint2_schemas.py — Pydantic schema validation tests for Sprint Two models.

These tests are part of the Sprint Two test suite and do NOT modify or depend
on any Sprint One frozen fixtures.  They are purely additive.

Sprint Two charter references: §3 (data models), AC-1 (input validation).
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

_SRC = Path(__file__).parent.parent / "src"
sys.path.insert(0, str(_SRC))

from schemas import (
    AgentInteractionResult,
    AgentProfile,
    CrossContextResult,
    FeedbackCondition,
    FeedbackScenario,
    InstitutionalProfile,
    KnowledgeState,
    LearnerCondition,
    OutcomeScores,
    RunMetadata,
    Sprint2BenchmarkReport,
    ValidationStatus,
)

_DATA = Path(__file__).parent.parent / "data"
_PROFILES_DIR = _DATA / "profiles"
_AGENTS_FILE  = _DATA / "agents" / "sprint2_agents.json"


# ---------------------------------------------------------------------------
# Profile loading tests
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("filename", [
    "umass_cs250_sprint2.json",
    "japan_mcs_t214.json",
    "vietnam_hcmus.json",
    "thailand_chula.json",
    "indonesia_uwh.json",
])
def test_sprint2_profile_loads(filename):
    """Each Sprint Two profile file must parse without validation errors."""
    path = _PROFILES_DIR / filename
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    profile = InstitutionalProfile.model_validate(data)
    assert profile.profile_id, "profile_id must be non-empty"
    assert profile.structural_rules, "structural_rules must be non-empty"
    assert profile.socio_communicative_norms, "socio_communicative_norms must be non-empty"


@pytest.mark.parametrize("filename", [
    "umass_cs250_sprint2.json",
    "japan_mcs_t214.json",
    "vietnam_hcmus.json",
    "thailand_chula.json",
    "indonesia_uwh.json",
])
def test_sprint2_profile_document_grounded(filename):
    """All Sprint Two profiles must have Document_Grounded validation status."""
    path = _PROFILES_DIR / filename
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    profile = InstitutionalProfile.model_validate(data)
    assert profile.validation_status == ValidationStatus.DOCUMENT_GROUNDED


@pytest.mark.parametrize("filename", [
    "umass_cs250_sprint2.json",
    "japan_mcs_t214.json",
    "vietnam_hcmus.json",
    "thailand_chula.json",
    "indonesia_uwh.json",
])
def test_sprint2_profile_has_source_references(filename):
    """All Sprint Two profiles must have at least one source reference."""
    path = _PROFILES_DIR / filename
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    profile = InstitutionalProfile.model_validate(data)
    assert len(profile.source_references) >= 1, f"{filename}: must have source_references"


@pytest.mark.parametrize("filename", [
    "umass_cs250_sprint2.json",
    "japan_mcs_t214.json",
    "vietnam_hcmus.json",
    "thailand_chula.json",
    "indonesia_uwh.json",
])
def test_sprint2_profile_has_instructional_stage(filename):
    """All Sprint Two profiles must have at least one instructional stage entry."""
    path = _PROFILES_DIR / filename
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    profile = InstitutionalProfile.model_validate(data)
    assert len(profile.instructional_stage) >= 1, f"{filename}: must have instructional_stage"


@pytest.mark.parametrize("filename", [
    "umass_cs250_sprint2.json",
    "japan_mcs_t214.json",
    "vietnam_hcmus.json",
    "thailand_chula.json",
    "indonesia_uwh.json",
])
def test_sprint2_profile_rule_ids_unique(filename):
    """All rule_ids within a profile must be globally unique."""
    path = _PROFILES_DIR / filename
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    profile = InstitutionalProfile.model_validate(data)
    ids = profile.all_rule_ids()
    # Collect with duplicates to check uniqueness
    all_ids = (
        [r.rule_id for r in profile.structural_rules]
        + [r.rule_id for r in profile.socio_communicative_norms]
    )
    assert len(ids) == len(all_ids), f"{filename}: duplicate rule_ids found"


def test_sprint1_profiles_untouched():
    """Sprint One frozen profiles must still load without errors."""
    for fname in ("umass_cs250.json", "japan_discrete_math.json"):
        path = _DATA / fname
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
        profile = InstitutionalProfile.model_validate(data)
        assert profile.profile_id


# ---------------------------------------------------------------------------
# Agent loading tests
# ---------------------------------------------------------------------------

def test_sprint2_agents_load():
    """All 15 agent configurations must load without validation errors."""
    with open(_AGENTS_FILE, encoding="utf-8") as f:
        data = json.load(f)
    agents = [AgentProfile.model_validate(a) for a in data]
    assert len(agents) == 15, f"Expected 15 agents, got {len(agents)}"


def test_sprint2_agents_five_contexts():
    """Agents must span exactly 5 profile contexts."""
    with open(_AGENTS_FILE, encoding="utf-8") as f:
        data = json.load(f)
    agents = [AgentProfile.model_validate(a) for a in data]
    profile_ids = {a.profile_id for a in agents}
    assert profile_ids == {
        "umass_cs250_sprint2",
        "japan_mcs_t214",
        "vietnam_hcmus",
        "thailand_chula",
        "indonesia_uwh",
    }


def test_sprint2_agents_three_conditions():
    """Each context must have exactly one Normal, one Gap, and one Lapse agent."""
    with open(_AGENTS_FILE, encoding="utf-8") as f:
        data = json.load(f)
    agents = [AgentProfile.model_validate(a) for a in data]

    by_profile: dict = {}
    for a in agents:
        by_profile.setdefault(a.profile_id, []).append(a.learner_condition)

    for pid, conditions in by_profile.items():
        condition_set = set(conditions)
        assert LearnerCondition.NORMAL in condition_set, f"{pid}: missing Normal agent"
        assert LearnerCondition.GAP   in condition_set, f"{pid}: missing Gap agent"
        assert LearnerCondition.LAPSE in condition_set, f"{pid}: missing Lapse agent"
        assert len(conditions) == 3,  f"{pid}: expected 3 agents, got {len(conditions)}"


def test_sprint2_gap_agents_have_gap_description():
    """Every Gap agent must specify a gap_description."""
    with open(_AGENTS_FILE, encoding="utf-8") as f:
        data = json.load(f)
    agents = [AgentProfile.model_validate(a) for a in data]
    for a in agents:
        if a.learner_condition == LearnerCondition.GAP:
            assert a.knowledge_state.gap_description, (
                f"{a.agent_id}: Gap agent must have gap_description"
            )
            assert not a.knowledge_state.has_prerequisite, (
                f"{a.agent_id}: Gap agent must have has_prerequisite=False"
            )


def test_sprint2_lapse_agents_have_prior_demonstration():
    """Every Lapse agent must specify a prior_demonstration."""
    with open(_AGENTS_FILE, encoding="utf-8") as f:
        data = json.load(f)
    agents = [AgentProfile.model_validate(a) for a in data]
    for a in agents:
        if a.learner_condition == LearnerCondition.LAPSE:
            assert a.knowledge_state.prior_demonstration, (
                f"{a.agent_id}: Lapse agent must have prior_demonstration"
            )
            assert a.knowledge_state.has_prerequisite, (
                f"{a.agent_id}: Lapse agent must have has_prerequisite=True"
            )
            assert not a.knowledge_state.can_recall, (
                f"{a.agent_id}: Lapse agent must have can_recall=False"
            )


# ---------------------------------------------------------------------------
# Expected labels tests
# ---------------------------------------------------------------------------

def test_expected_labels_load():
    """sprint2_expected_labels.json must load and contain 10 scenarios."""
    path = _DATA / "sprint2_expected_labels.json"
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    assert len(data["scenarios"]) == 10


def test_expected_labels_all_profiles_covered():
    """Every scenario must have expected labels for all 5 profiles."""
    path = _DATA / "sprint2_expected_labels.json"
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    expected_profiles = {
        "umass_cs250_sprint2", "japan_mcs_t214",
        "vietnam_hcmus", "thailand_chula", "indonesia_uwh",
    }
    for s in data["scenarios"]:
        covered = set(s["expected_labels"].keys())
        assert covered == expected_profiles, (
            f"Scenario {s['scenario_id']}: missing profiles {expected_profiles - covered}"
        )


def test_expected_labels_valid_alignment_values():
    """All expected alignment labels must be valid AlignmentStatus values."""
    from schemas import AlignmentStatus
    valid = {v.value for v in AlignmentStatus}
    path = _DATA / "sprint2_expected_labels.json"
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    for s in data["scenarios"]:
        for pid, label in s["expected_labels"].items():
            assert label["alignment"] in valid, (
                f"Scenario {s['scenario_id']} / {pid}: invalid alignment '{label['alignment']}'"
            )


def test_expected_labels_negative_controls():
    """Must have exactly 2 negative control scenarios."""
    path = _DATA / "sprint2_expected_labels.json"
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    nc = [s for s in data["scenarios"] if s.get("is_negative_control")]
    assert len(nc) == 2, f"Expected 2 negative controls, found {len(nc)}"


# ---------------------------------------------------------------------------
# Schema model construction tests
# ---------------------------------------------------------------------------

def test_outcome_scores_valid():
    scores = OutcomeScores(
        reasoning_quality=2,
        revision_attempt=1,
        clarification_sought=0,
        response_relevance=3,
    )
    assert scores.reasoning_quality == 2


def test_outcome_scores_reject_out_of_range():
    with pytest.raises(Exception):
        OutcomeScores(
            reasoning_quality=5,  # max 3
            revision_attempt=1,
            clarification_sought=0,
            response_relevance=3,
        )


def test_knowledge_state_normal():
    ks = KnowledgeState(has_prerequisite=True, can_recall=True)
    assert ks.has_prerequisite
    assert ks.gap_description is None


def test_feedback_condition_enum():
    assert FeedbackCondition.ALIGNED.value == "Aligned"
    assert FeedbackCondition.MISALIGNED.value == "Misaligned"
    assert FeedbackCondition.INCOMPLETE.value == "Incomplete"
