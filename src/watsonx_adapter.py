"""
watsonx_adapter.py — IBM watsonx.ai model inference adapter.

This module provides the single point of contact between the evaluation
pipeline and IBM Granite / watsonx.ai.  It is used exclusively during
benchmark generation to produce the ai_feedback_text that becomes the
subject of the deterministic curriculum alignment evaluation.

Architecture role
-----------------
  IBM Granite (watsonx.ai)
        │
        │  generate_feedback()   ← this module
        ▼
  FeedbackScenario.ai_feedback_text   (the MODEL OUTPUT being evaluated)
        │
        ▼
  AlignmentEngine  (deterministic rule-based evaluator)
        │
        ▼
  EvaluationResult / PairedAttributionResult / BenchmarkReport

The model is NOT inside the evaluator.  The evaluator remains deterministic
and reproducible.  Granite's role is to supply the realistic AI feedback
that the evaluator then judges against each institutional profile.

Demo Mode
---------
The distributed GUI runs entirely from pre-generated data stored in
data/demo_runs/ and data/scenarios_granite.json.  No IBM credentials,
watsonx.ai access, or internet connection are required by end users.

Usage
-----
    # Requires environment variables:
    #   WATSONX_API_KEY       — IBM Cloud API key
    #   WATSONX_PROJECT_ID    — watsonx.ai project GUID
    #   WATSONX_URL           — optional, defaults to us-south endpoint

    from watsonx_adapter import WatsonxAdapter
    adapter = WatsonxAdapter.from_env()
    result  = adapter.generate_feedback(scenario_prompt, scenario_id="EE_S01")
"""

from __future__ import annotations

import hashlib
import os
import time
from dataclasses import dataclass, field
from typing import Optional

# ibm-watsonx-ai is a required dependency for benchmark generation only.
# A clean ImportError is raised if the package is missing.
try:
    from ibm_watsonx_ai import APIClient, Credentials
    from ibm_watsonx_ai.foundation_models import ModelInference
    from ibm_watsonx_ai.metanames import GenTextParamsMetaNames as GenParams
    _SDK_AVAILABLE = True
except ImportError:  # pragma: no cover
    _SDK_AVAILABLE = False


# ---------------------------------------------------------------------------
# Model selection
# ---------------------------------------------------------------------------

#: Default Granite model used for feedback generation.
#: ibm/granite-4-h-small is IBM's latest compact instruction-tuned Granite model,
#: verified available on the researcher's watsonx.ai account (November 2026).
DEFAULT_MODEL_ID = "ibm/granite-4-h-small"

#: Fallback: llama-3-3-70b-instruct — also confirmed available on this account.
FALLBACK_MODEL_ID = "meta-llama/llama-3-3-70b-instruct"

# Generation parameters frozen for reproducibility.
# Temperature 0 produces deterministic outputs for the same prompt.
_GENERATION_PARAMS = {
    GenParams.MAX_NEW_TOKENS: 300,
    GenParams.MIN_NEW_TOKENS: 30,
    GenParams.TEMPERATURE:    0.0,
    GenParams.TOP_P:          1.0,
    GenParams.REPETITION_PENALTY: 1.1,
    GenParams.STOP_SEQUENCES: ["###", "\n\n---"],
}


# ---------------------------------------------------------------------------
# Data classes
# ---------------------------------------------------------------------------

@dataclass
class ModelCallRecord:
    """
    Complete provenance record for one Granite inference call.

    Every field is stored alongside the generated feedback so the benchmark
    can be reproduced, audited, and cited in the research record.
    """
    execution_id:    str            # SHA-256 of (model_id + prompt + timestamp_ms)
    model_id:        str            # e.g. "ibm/granite-13b-instruct-v2"
    scenario_id:     str            # e.g. "EE_S01"
    prompt:          str            # Full prompt sent to the model
    generated_text:  str            # Raw text returned by Granite
    temperature:     float          # Generation temperature (0.0 = deterministic)
    max_new_tokens:  int            # Token budget
    stop_sequences:  list[str]      # Stop tokens used
    watsonx_url:     str            # Endpoint used
    project_id:      str            # watsonx.ai project GUID
    timestamp_utc:   str            # ISO-8601 timestamp of the call
    duration_ms:     int            # Wall-clock time for the API round-trip
    fallback_used:   bool = False   # True if the fallback model was substituted


@dataclass
class GeneratedFeedback:
    """Return value of WatsonxAdapter.generate_feedback()."""
    feedback_text: str
    record:        ModelCallRecord


# ---------------------------------------------------------------------------
# Prompt templates
# ---------------------------------------------------------------------------

FEEDBACK_PROMPT_TEMPLATE = """\
You are an AI tutor evaluating a student's answer to a formal languages exercise.

Task: Construct a regular expression for the "even-even" (EE) language over the alphabet {{a, b}}.
The EE language consists of all strings containing an even number of a's AND an even number of b's.

Student's answer: {student_attempt}

Write clear, specific feedback for this student. Identify whether the answer is correct or \
incorrect. If incorrect, explain the specific structural flaw. If correct, confirm it and explain \
why it works. Be concise (2–4 sentences).

Feedback:"""


def build_prompt(student_attempt: str) -> str:
    """Format the feedback generation prompt for a given student attempt."""
    return FEEDBACK_PROMPT_TEMPLATE.format(student_attempt=student_attempt.strip())


# ---------------------------------------------------------------------------
# Adapter
# ---------------------------------------------------------------------------

class WatsonxAdapter:
    """
    IBM watsonx.ai inference adapter for the Curriculum Alignment Evaluator.

    Instantiate via WatsonxAdapter.from_env() to load credentials from
    environment variables.  WatsonxAdapter.check_available() can be used
    before instantiation to verify that the SDK is installed.
    """

    def __init__(
        self,
        api_key:    str,
        project_id: str = "",
        url:        str = "https://us-south.ml.cloud.ibm.com",
        model_id:   str = DEFAULT_MODEL_ID,
        space_id:   str = "",
    ) -> None:
        """
        Parameters
        ----------
        api_key    : IBM Cloud API key
        project_id : watsonx.ai project GUID (optional — use space_id if no project)
        url        : watsonx.ai endpoint URL
        model_id   : Granite / foundation model ID
        space_id   : WML deployment space GUID (used when Watson Studio project
                     is unavailable — the researcher's account uses a space)
        """
        if not _SDK_AVAILABLE:
            raise ImportError(
                "ibm-watsonx-ai is required for benchmark generation. "
                "Install it with:  pip install ibm-watsonx-ai"
            )
        self._api_key    = api_key
        self._project_id = project_id
        self._space_id   = space_id
        self._url        = url.rstrip("/")
        self._model_id   = model_id

        # Initialise SDK client — prefer space_id over project_id when both present
        credentials = Credentials(url=self._url, api_key=self._api_key)
        if space_id:
            self._client = APIClient(credentials, space_id=space_id)
        elif project_id:
            self._client = APIClient(credentials, project_id=project_id)
        else:
            raise ValueError("Either project_id or space_id must be provided.")
        self._model: Optional[ModelInference] = None

    # ------------------------------------------------------------------
    # Construction helpers
    # ------------------------------------------------------------------

    @classmethod
    def from_env(cls) -> "WatsonxAdapter":
        """
        Construct from environment variables.

        Required:
            WATSONX_API_KEY                IBM Cloud API key

        Required (one of):
            WATSONX_PROJECT_ID             watsonx.ai project GUID, OR
            WATSONX_SPACE_ID               WML deployment space GUID

        Optional:
            WATSONX_URL                    Defaults to us-south endpoint
            WATSONX_MODEL_ID               Defaults to ibm/granite-4-h-small

        Note: WATSONX_SPACE_ID is used when a Watson Studio project is not
        available. The researcher's account uses a WML deployment space
        (verified November 2026).
        """
        api_key    = os.environ.get("WATSONX_API_KEY", "").strip()
        project_id = os.environ.get("WATSONX_PROJECT_ID", "").strip()
        space_id   = os.environ.get("WATSONX_SPACE_ID", "").strip()
        url        = os.environ.get("WATSONX_URL", "https://us-south.ml.cloud.ibm.com").strip()
        model_id   = os.environ.get("WATSONX_MODEL_ID", DEFAULT_MODEL_ID).strip()

        if not api_key:
            raise EnvironmentError(
                "WATSONX_API_KEY environment variable is not set.\n"
                "Export your IBM Cloud API key before running benchmark generation."
            )
        if not project_id and not space_id:
            raise EnvironmentError(
                "Either WATSONX_PROJECT_ID or WATSONX_SPACE_ID must be set.\n"
                "Export your watsonx.ai project GUID or WML space GUID before running benchmark generation."
            )
        return cls(
            api_key=api_key,
            project_id=project_id,
            url=url,
            model_id=model_id,
            space_id=space_id,
        )

    @staticmethod
    def check_available() -> bool:
        """Return True if ibm-watsonx-ai is installed."""
        return _SDK_AVAILABLE

    # ------------------------------------------------------------------
    # Core inference
    # ------------------------------------------------------------------

    def _get_model(self, model_id: str) -> ModelInference:
        """Lazy-initialise and cache the ModelInference object."""
        if self._model is None or self._model._model_id != model_id:
            self._model = ModelInference(
                model_id=model_id,
                api_client=self._client,
                params=_GENERATION_PARAMS,
            )
        return self._model

    def generate_feedback(
        self,
        student_attempt: str,
        scenario_id: str,
    ) -> GeneratedFeedback:
        """
        Call IBM Granite to generate feedback for one student attempt.

        Parameters
        ----------
        student_attempt : str
            The student's regular expression or proof snippet.
        scenario_id : str
            The scenario identifier (used in the provenance record).

        Returns
        -------
        GeneratedFeedback
            Contains the generated feedback text and a full ModelCallRecord.

        Raises
        ------
        RuntimeError
            If the API call fails on both the primary and fallback model.
        """
        import datetime

        prompt = build_prompt(student_attempt)
        t0     = time.monotonic()
        ts     = datetime.datetime.utcnow().isoformat() + "Z"

        fallback_used = False
        last_error: Optional[Exception] = None

        for attempt_model_id in (self._model_id, FALLBACK_MODEL_ID):
            try:
                model  = self._get_model(attempt_model_id)
                result = model.generate_text(prompt=prompt)
                break
            except Exception as exc:
                last_error = exc
                fallback_used = (attempt_model_id == FALLBACK_MODEL_ID)
                if attempt_model_id == self._model_id:
                    # Try fallback on next loop iteration
                    continue
                raise RuntimeError(
                    f"Granite inference failed on both {self._model_id} and "
                    f"{FALLBACK_MODEL_ID}: {last_error}"
                ) from last_error

        duration_ms  = int((time.monotonic() - t0) * 1000)
        generated    = result.strip() if isinstance(result, str) else str(result).strip()

        # Build a stable execution_id from the prompt content (not the timestamp)
        # so the same prompt always maps to the same ID for reproducibility.
        digest = hashlib.sha256(
            f"{attempt_model_id}::{prompt}".encode("utf-8")
        ).hexdigest()[:16]
        execution_id = f"granite-{scenario_id}-{digest}"

        record = ModelCallRecord(
            execution_id   = execution_id,
            model_id       = attempt_model_id,
            scenario_id    = scenario_id,
            prompt         = prompt,
            generated_text = generated,
            temperature    = _GENERATION_PARAMS[GenParams.TEMPERATURE],
            max_new_tokens = _GENERATION_PARAMS[GenParams.MAX_NEW_TOKENS],
            stop_sequences = _GENERATION_PARAMS[GenParams.STOP_SEQUENCES],
            watsonx_url    = self._url,
            project_id     = self._project_id,
            timestamp_utc  = ts,
            duration_ms    = duration_ms,
            fallback_used  = fallback_used,
        )
        return GeneratedFeedback(feedback_text=generated, record=record)
