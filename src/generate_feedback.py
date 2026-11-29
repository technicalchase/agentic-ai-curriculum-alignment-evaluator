"""
generate_feedback.py — IBM Granite feedback generation for benchmark scenarios.

This script uses IBM watsonx.ai to call ibm/granite-13b-instruct-v2 (with
fallback to ibm/granite-13b-chat-v2) and generate realistic AI tutor feedback
for each of the 10 EE benchmark scenarios.

The generated feedback replaces the hand-authored ai_feedback_text in each
scenario and is saved as data/scenarios_granite.json alongside a full
model provenance record (data/granite_call_records.json).

The original Sprint One scenarios (data/scenarios.json) are NEVER modified.
The regression benchmark always reads from data/scenarios.json.

Architecture role
-----------------
  student_attempt (from scenarios.json)
        │
        ▼
  IBM Granite via watsonx.ai  ← THIS SCRIPT
        │
        ▼
  ai_feedback_text   stored in data/scenarios_granite.json
        │
        ▼
  AlignmentEngine (deterministic evaluator — unchanged)
        │
        ▼
  EvaluationResult / BenchmarkReport

Usage
-----
    # Requires environment variables:
    #   WATSONX_API_KEY
    #   WATSONX_PROJECT_ID
    #   WATSONX_URL       (optional)
    #   WATSONX_MODEL_ID  (optional, defaults to ibm/granite-13b-instruct-v2)

    python src/generate_feedback.py

    # Dry-run (verify credentials and prompt rendering without API calls):
    python src/generate_feedback.py --dry-run

Output files
------------
    data/scenarios_granite.json      — scenarios with Granite-generated feedback
    data/granite_call_records.json   — full ModelCallRecord provenance for each call
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

# ---------------------------------------------------------------------------
# Path setup
# ---------------------------------------------------------------------------
REPO_ROOT   = Path(__file__).resolve().parent.parent
SRC_DIR     = REPO_ROOT / "src"
DATA_DIR    = REPO_ROOT / "data"
RESULTS_DIR = REPO_ROOT / "results"

if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

from schemas import FeedbackScenario, ModelCallRecord
from watsonx_adapter import WatsonxAdapter, build_prompt


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def load_scenarios(path: Path) -> list[dict]:
    """Load raw scenario dicts (pre-validation) so we can mutate them."""
    with path.open(encoding="utf-8") as fh:
        raw = json.load(fh)
    # Strip _notes keys before returning (documentation-only)
    return [{k: v for k, v in item.items() if not k.startswith("_")} for item in raw]


def print_separator(title: str = "") -> None:
    line = "=" * 72
    if title:
        print(f"\n{line}\n  {title}\n{line}")
    else:
        print(line)


# ---------------------------------------------------------------------------
# Main generation routine
# ---------------------------------------------------------------------------

def run_generation(dry_run: bool = False) -> None:
    """
    Generate Granite feedback for all 10 benchmark scenarios.

    Parameters
    ----------
    dry_run : bool
        If True, verify credentials, render prompts, and print them without
        making any API calls.
    """
    print_separator("IBM Granite Feedback Generation — Curriculum Alignment Evaluator")
    print(f"Source scenarios : {DATA_DIR / 'scenarios.json'}")
    print(f"Output (Granite) : {DATA_DIR / 'scenarios_granite.json'}")
    print(f"Provenance log   : {DATA_DIR / 'granite_call_records.json'}")
    if dry_run:
        print("\n[DRY-RUN MODE — no API calls will be made]\n")

    # Load source scenarios
    raw_scenarios = load_scenarios(DATA_DIR / "scenarios.json")
    print(f"\nLoaded {len(raw_scenarios)} scenarios.\n")

    # Initialise adapter (validates credentials unless dry-run)
    if not dry_run:
        print("Connecting to IBM watsonx.ai …")
        adapter = WatsonxAdapter.from_env()
        print(f"  Model          : {adapter._model_id}")
        print(f"  Endpoint       : {adapter._url}")
        print(f"  Project        : {adapter._project_id[:8]}…")
    else:
        adapter = None

    generated_scenarios: list[dict] = []
    call_records:        list[dict] = []
    errors:              list[str]  = []

    print_separator("Generating feedback")

    for idx, scenario_dict in enumerate(raw_scenarios, start=1):
        sid     = scenario_dict["scenario_id"]
        attempt = scenario_dict["student_attempt"]
        prompt  = build_prompt(attempt)

        print(f"\n[{idx:2d}/10]  {sid}")
        print(f"  Student attempt : {attempt[:70]}{'…' if len(attempt) > 70 else ''}")

        if dry_run:
            print("  Prompt (first 120 chars):")
            print(f"    {prompt[:120]}…")
            # Keep the hand-authored text for dry-run output
            updated = dict(scenario_dict)
            generated_scenarios.append(updated)
            continue

        try:
            result = adapter.generate_feedback(
                student_attempt=attempt,
                scenario_id=sid,
            )
            feedback_text = result.feedback_text
            record        = result.record

            print(f"  Model           : {record.model_id}")
            print(f"  Duration        : {record.duration_ms} ms")
            print(f"  Execution ID    : {record.execution_id}")
            print(f"  Generated text  : {feedback_text[:100]}{'…' if len(feedback_text) > 100 else ''}")

            # Validate the ModelCallRecord via Pydantic before storing
            validated_record = ModelCallRecord(
                execution_id   = record.execution_id,
                model_id       = record.model_id,
                scenario_id    = record.scenario_id,
                prompt         = record.prompt,
                generated_text = record.generated_text,
                temperature    = record.temperature,
                max_new_tokens = record.max_new_tokens,
                stop_sequences = record.stop_sequences,
                watsonx_url    = record.watsonx_url,
                project_id     = record.project_id,
                timestamp_utc  = record.timestamp_utc,
                duration_ms    = record.duration_ms,
                fallback_used  = record.fallback_used,
            )

            # Build the updated scenario dict with Granite feedback + provenance
            updated = dict(scenario_dict)
            updated["ai_feedback_text"]  = feedback_text
            updated["model_call_record"] = validated_record.model_dump()

            generated_scenarios.append(updated)
            call_records.append(validated_record.model_dump())

        except Exception as exc:
            print(f"  ERROR: {exc}")
            errors.append(f"{sid}: {exc}")
            # Keep the original hand-authored text on error so the file is complete
            updated = dict(scenario_dict)
            updated["_generation_error"] = str(exc)
            generated_scenarios.append(updated)

    # -------------------------------------------------------------------
    # Save outputs
    # -------------------------------------------------------------------
    print_separator("Saving outputs")

    if not dry_run:
        # Validate every scenario parses cleanly before writing
        print("Validating generated scenarios …")
        for item in generated_scenarios:
            clean = {k: v for k, v in item.items() if not k.startswith("_")}
            try:
                FeedbackScenario.model_validate(clean)
                print(f"  ✓  {clean['scenario_id']}")
            except Exception as exc:
                print(f"  ✗  {clean.get('scenario_id', '?')}: {exc}")
                errors.append(f"Validation: {exc}")

        granite_path = DATA_DIR / "scenarios_granite.json"
        with granite_path.open("w", encoding="utf-8") as fh:
            json.dump(generated_scenarios, fh, indent=2, ensure_ascii=False)
        print(f"\nSaved: {granite_path}")

        records_path = DATA_DIR / "granite_call_records.json"
        with records_path.open("w", encoding="utf-8") as fh:
            json.dump(call_records, fh, indent=2, ensure_ascii=False)
        print(f"Saved: {records_path}")

    # -------------------------------------------------------------------
    # Summary
    # -------------------------------------------------------------------
    print_separator("Summary")
    success = len(generated_scenarios) - len(errors)
    print(f"Generated : {success}/{len(raw_scenarios)} scenarios")
    if errors:
        print(f"Errors    : {len(errors)}")
        for e in errors:
            print(f"  {e}")
    else:
        print("Errors    : none")

    if not dry_run and not errors:
        print(
            "\nNext step: run the Sprint Two benchmark using the Granite-generated scenarios:\n"
            "    python src/main.py --scenarios data/scenarios_granite.json\n"
            "\nThe Sprint One regression benchmark remains:\n"
            "    python src/main.py\n"
            "  (reads data/scenarios.json with hand-authored feedback)"
        )


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Generate IBM Granite feedback for the EE benchmark scenarios.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Render prompts and verify credentials without making API calls.",
    )
    args = parser.parse_args()
    run_generation(dry_run=args.dry_run)
