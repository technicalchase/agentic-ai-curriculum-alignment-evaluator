"""
agent_runner.py — Synthetic learner agent interaction module (Sprint Two).

Implements M2: learner agent responses to AI-generated feedback.

Each agent is configured with a curriculum-grounded knowledge state
(Normal / Gap / Lapse) and responds to feedback using IBM Granite via
watsonx.ai.  Responses are purely synthetic simulation proxies — they
do not represent actual learner behaviour.

Architecture role
-----------------
  FeedbackScenario (ai_feedback_text)
        │
        │  AgentRunner.run()
        ▼
  IBM Granite (watsonx.ai) — M2 agent response generation
        │
        ▼
  AgentInteractionResult (response + outcome_scores + provenance)

Sprint Two charter references: §2 (learner conditions), §3 (pipeline),
§4.2 (benchmark design), Data Dictionary (AgentProfile, AgentInteractionResult).
"""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path
from typing import Optional

# Ensure src/ is on the path when run from project root
_SRC = Path(__file__).parent
if str(_SRC) not in sys.path:
    sys.path.insert(0, str(_SRC))

from schemas import (
    AgentInteractionResult,
    AgentProfile,
    FeedbackCondition,
    FeedbackScenario,
    KnowledgeState,
    LearnerCondition,
    ModelCallRecord,
    OutcomeScores,
)


# ---------------------------------------------------------------------------
# Prompt template
# ---------------------------------------------------------------------------

_AGENT_PROMPT_PATH = _SRC / "prompts" / "agent_response_v1.txt"


def _load_prompt_template() -> str:
    return _AGENT_PROMPT_PATH.read_text(encoding="utf-8")


def _build_agent_prompt(
    agent: AgentProfile,
    scenario: FeedbackScenario,
    profile_institution: str,
    profile_course: str,
) -> str:
    """Format the agent response prompt for one (agent, scenario) pair."""
    ks = agent.knowledge_state
    template = _load_prompt_template()

    # Build a readable knowledge state description
    if agent.learner_condition == LearnerCondition.GAP:
        ks_desc = f"You have a learning gap: {ks.gap_description}"
    elif agent.learner_condition == LearnerCondition.LAPSE:
        ks_desc = (
            f"You have a learning lapse: {ks.lapse_description} "
            f"Prior demonstration: {ks.prior_demonstration}"
        )
    else:
        ks_desc = "You have the expected prerequisite knowledge for this task."

    return template.format(
        institution_name=profile_institution,
        course_name=profile_course,
        learner_condition=agent.learner_condition.value,
        learning_goal=agent.learning_goal,
        knowledge_state_description=ks_desc,
        context_note=agent.context_note or "",
        student_attempt=scenario.student_attempt,
        ai_feedback_text=scenario.ai_feedback_text,
    )


# ---------------------------------------------------------------------------
# Rubric scoring (deterministic post-processing)
# ---------------------------------------------------------------------------

def _score_response(
    response_text: str,
    agent: AgentProfile,
    scenario: FeedbackScenario,
) -> OutcomeScores:
    """
    Score the agent response on four rubric dimensions.

    These scores are simulation proxies, not measures of actual learning.
    Scoring is deterministic based on observable response features.
    """
    text = response_text.lower()

    # reasoning_quality (0–3): how much relevant technical reasoning is present
    rq = 0
    if any(kw in text for kw in ["regular expression", "operator", "union", "kleene", "concatenat"]):
        rq += 1
    if any(kw in text for kw in ["even", "parity", "both", "simultaneously", "aa", "bb"]):
        rq += 1
    if any(kw in text for kw in ["because", "since", "therefore", "means", "implies", "so "]):
        rq += 1

    # revision_attempt (0–2): whether the agent attempts a revision
    ra = 0
    if any(kw in text for kw in ["try", "attempt", "revise", "new expression", "correct to", "how about"]):
        ra = 1
    if any(kw in text for kw in ["(aa|bb", "(aa+bb", "(aa bb", "revised:", "new attempt:"]):
        ra = 2

    # clarification_sought (0–1): whether the agent requests clarification
    cs = 1 if any(kw in text for kw in ["could you", "can you", "what do you mean", "clarif", "explain", "not sure what"]) else 0

    # response_relevance (0–3): how relevant the response is to the feedback
    rr = 0
    if any(kw in text for kw in ["feedback", "you said", "you mentioned", "you suggest", "based on"]):
        rr += 1
    if any(kw in text for kw in scenario.ai_feedback_text.lower().split()[:20]):
        rr += 1
    if agent.learner_condition == LearnerCondition.NORMAL and rq >= 2:
        rr += 1

    return OutcomeScores(
        reasoning_quality=min(rq, 3),
        revision_attempt=min(ra, 2),
        clarification_sought=cs,
        response_relevance=min(rr, 3),
    )


# ---------------------------------------------------------------------------
# Agent runner
# ---------------------------------------------------------------------------

class AgentRunner:
    """
    Runs one synthetic learner agent interaction for a given scenario.

    In live mode (credentials available): calls IBM Granite via watsonx.ai.
    In demo mode (no credentials): generates a deterministic scripted response
    based on agent condition and scenario, without any model call.
    """

    def __init__(self, adapter=None) -> None:
        """
        Parameters
        ----------
        adapter : WatsonxAdapter | None
            If None, runs in demo mode (deterministic scripted responses).
        """
        self._adapter = adapter

    @classmethod
    def from_env(cls) -> "AgentRunner":
        """Construct with live Granite adapter from environment variables."""
        from watsonx_adapter import WatsonxAdapter
        return cls(adapter=WatsonxAdapter.from_env())

    @classmethod
    def demo(cls) -> "AgentRunner":
        """Construct in demo mode — no model calls, deterministic responses."""
        return cls(adapter=None)

    def run(
        self,
        agent: AgentProfile,
        scenario: FeedbackScenario,
        profile_institution: str,
        profile_course: str,
        feedback_condition: FeedbackCondition = FeedbackCondition.ALIGNED,
    ) -> AgentInteractionResult:
        """
        Execute one agent interaction and return the recorded result.

        Parameters
        ----------
        agent               : AgentProfile
        scenario            : FeedbackScenario (provides ai_feedback_text)
        profile_institution : Human-readable institution name for the prompt
        profile_course      : Course name/code for the prompt
        feedback_condition  : FeedbackCondition applied in this run

        Returns
        -------
        AgentInteractionResult
        """
        if self._adapter is not None:
            return self._run_live(agent, scenario, profile_institution,
                                  profile_course, feedback_condition)
        return self._run_demo(agent, scenario, feedback_condition)

    # ------------------------------------------------------------------
    # Live mode
    # ------------------------------------------------------------------

    def _run_live(
        self,
        agent: AgentProfile,
        scenario: FeedbackScenario,
        profile_institution: str,
        profile_course: str,
        feedback_condition: FeedbackCondition,
    ) -> AgentInteractionResult:
        """Call IBM Granite to generate the agent response."""
        from watsonx_adapter import GeneratedFeedback

        prompt = _build_agent_prompt(agent, scenario, profile_institution, profile_course)

        # Re-use the adapter's generate_feedback mechanism with the agent prompt
        # We call generate_text directly via the adapter's internal model
        import hashlib
        import datetime
        import time

        t0 = time.monotonic()
        ts = datetime.datetime.utcnow().isoformat() + "Z"

        try:
            result_text = self._adapter._get_model(
                self._adapter._model_id
            ).generate_text(prompt=prompt)
        except Exception:
            result_text = self._adapter._get_model(
                self._adapter._model_id  # fallback handled inside adapter
            ).generate_text(prompt=prompt)

        duration_ms = int((time.monotonic() - t0) * 1000)
        generated = result_text.strip() if isinstance(result_text, str) else str(result_text).strip()

        digest = hashlib.sha256(
            f"{agent.agent_id}::{scenario.scenario_id}::{prompt}".encode("utf-8")
        ).hexdigest()[:16]
        execution_id = f"agent-{agent.agent_id}-{scenario.scenario_id}-{digest}"

        mcr = ModelCallRecord(
            execution_id=execution_id,
            model_id=self._adapter._model_id,
            scenario_id=scenario.scenario_id,
            prompt=prompt,
            generated_text=generated,
            temperature=0.0,
            max_new_tokens=300,
            stop_sequences=["###", "\n\n---"],
            watsonx_url=self._adapter._url,
            project_id=self._adapter._project_id,
            timestamp_utc=ts,
            duration_ms=duration_ms,
            fallback_used=False,
        )

        interpretation, response = self._split_response(generated)
        clarification = any(
            kw in generated.lower()
            for kw in ["could you", "can you", "what do you mean", "clarif", "explain further"]
        )
        scores = _score_response(generated, agent, scenario)

        return AgentInteractionResult(
            agent_id=agent.agent_id,
            scenario_id=scenario.scenario_id,
            feedback_condition=feedback_condition,
            feedback_interpretation=interpretation,
            agent_response=response,
            clarification_requested=clarification,
            outcome_scores=scores,
            model_call_record=mcr,
        )

    # ------------------------------------------------------------------
    # Demo mode
    # ------------------------------------------------------------------

    def _run_demo(
        self,
        agent: AgentProfile,
        scenario: FeedbackScenario,
        feedback_condition: FeedbackCondition,
    ) -> AgentInteractionResult:
        """
        Generate a deterministic scripted response without any model call.

        Responses are designed to be plausible for the agent condition and
        illustrative for the GUI demo without requiring credentials.
        """
        condition = agent.learner_condition
        pid = agent.profile_id

        # Scripted interpretation and response by condition
        if condition == LearnerCondition.NORMAL:
            interpretation = (
                "The feedback correctly identifies the issue with my attempt. "
                "I understand what needs to change."
            )
            response = (
                "I see — I need to track both parities simultaneously. "
                "Let me revise: (aa|bb|(ab|ba)(aa|bb)*(ab|ba))* should work "
                "because it handles even-a and even-b strings together."
            )
            clarification = False

        elif condition == LearnerCondition.GAP:
            interpretation = (
                "The feedback mentions something about operator precedence, "
                "but I am not sure how to fix my expression."
            )
            response = (
                "I am not sure I follow — could you clarify what you mean by "
                "operator precedence? I thought my expression was correct."
            )
            clarification = True

        else:  # LAPSE
            interpretation = (
                "I recognise what the feedback is pointing to — I think I knew "
                "this before. Let me try to recall the right structure."
            )
            response = (
                "Right, I think I need to group the even-a and even-b parts together. "
                "I believe I solved something similar before but I cannot quite "
                "reconstruct the full expression right now."
            )
            clarification = False

        scores = _score_response(
            interpretation + " " + response, agent, scenario
        )

        return AgentInteractionResult(
            agent_id=agent.agent_id,
            scenario_id=scenario.scenario_id,
            feedback_condition=feedback_condition,
            feedback_interpretation=interpretation,
            agent_response=response,
            clarification_requested=clarification,
            outcome_scores=scores,
            model_call_record=None,
        )

    @staticmethod
    def _split_response(text: str):
        """
        Split a raw model response into (interpretation, response).

        If the model returns a single block, the first sentence is treated
        as the interpretation and the rest as the response.
        """
        sentences = [s.strip() for s in text.split(". ") if s.strip()]
        if len(sentences) >= 2:
            return sentences[0] + ".", ". ".join(sentences[1:]) + ("." if not text.rstrip().endswith(".") else "")
        return text, text
