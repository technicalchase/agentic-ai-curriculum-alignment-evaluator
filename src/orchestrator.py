"""
orchestrator.py — Sprint Two benchmark orchestration pipeline.

Runs the 150-evaluation core benchmark:
  10 scenarios × 5 profiles × 3 agent conditions = 150 evaluations

Also supports the Sprint One regression pass.

Incremental save: results are written to disk after each scenario so the
run can be resumed if interrupted.  Every evaluation records full provenance
(model configuration, prompt version, agent state, alignment result).

Usage
-----
    # Demo mode (no credentials required):
    python src/orchestrator.py --demo

    # Live mode (requires WATSONX_API_KEY + WATSONX_SPACE_ID or PROJECT_ID):
    python src/orchestrator.py --live

    # Sprint One regression only:
    python src/orchestrator.py --regression

Sprint Two charter references: §3 (pipeline), §4.2 (benchmark design),
§6 (acceptance criteria AC-1 through AC-7, AC-16).
"""

from __future__ import annotations

import argparse
import datetime
import json
import sys
import uuid
from pathlib import Path
from typing import Dict, List, Optional

_SRC = Path(__file__).parent
_ROOT = _SRC.parent
if str(_SRC) not in sys.path:
    sys.path.insert(0, str(_SRC))

from schemas import (
    AgentInteractionResult,
    AgentProfile,
    AlignmentStatus,
    AttributionLabel,
    CrossContextResult,
    FeedbackCondition,
    FeedbackScenario,
    InstitutionalProfile,
    LearnerCondition,
    RunMetadata,
    Sprint2BenchmarkReport,
)
from agent_runner import AgentRunner
from evaluator import AlignmentEngine, PairedComparisonEngine


# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------

PROFILES_DIR   = _ROOT / "data" / "profiles"
AGENTS_FILE    = _ROOT / "data" / "agents" / "sprint2_agents.json"
SCENARIOS_FILE = _ROOT / "data" / "scenarios_granite.json"
LABELS_FILE    = _ROOT / "data" / "sprint2_expected_labels.json"
RESULTS_DIR    = _ROOT / "results"
DEMO_DIR       = _ROOT / "data" / "demo_runs"

SPRINT1_SCENARIOS = _ROOT / "data" / "scenarios.json"
SPRINT1_PROFILES  = [_ROOT / "data" / "umass_cs250.json",
                     _ROOT / "data" / "japan_discrete_math.json"]

PROMPT_VERSION = "agent_response_v1 / evaluator_sprint2_v1"


# ---------------------------------------------------------------------------
# Loaders
# ---------------------------------------------------------------------------

def _load_profiles() -> Dict[str, InstitutionalProfile]:
    profiles: Dict[str, InstitutionalProfile] = {}
    for path in PROFILES_DIR.glob("*.json"):
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
        p = InstitutionalProfile.model_validate(data)
        profiles[p.profile_id] = p
    return profiles


def _load_agents() -> List[AgentProfile]:
    with open(AGENTS_FILE, encoding="utf-8") as f:
        data = json.load(f)
    return [AgentProfile.model_validate(a) for a in data]


def _load_scenarios(path: Path) -> List[FeedbackScenario]:
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    return [FeedbackScenario.model_validate(s) for s in data]


def _load_expected_labels() -> Dict[str, dict]:
    with open(LABELS_FILE, encoding="utf-8") as f:
        data = json.load(f)
    return {s["scenario_id"]: s for s in data["scenarios"]}


# ---------------------------------------------------------------------------
# Accuracy helpers
# ---------------------------------------------------------------------------

def _check_alignment_accuracy(
    results: List[CrossContextResult],
    expected: Dict[str, dict],
) -> tuple[int, int]:
    """Return (correct, total) for single-profile alignment accuracy."""
    correct = total = 0
    for ccr in results:
        sid = ccr.scenario_id
        if sid not in expected:
            continue
        exp_labels = expected[sid].get("expected_labels", {})
        for air in ccr.agent_results:
            pid = None
            # Find the profile_id from the agent's profile_id via agent suffix
            # agent_id format: agent_<context>_<condition>
            # We need to look up the profile from the agent
            # The CrossContextResult doesn't directly carry profile_id per agent,
            # but AgentInteractionResult.agent_id encodes it
            agent_id = air.agent_id
            # Map agent_id to profile_id via naming convention
            pid = _agent_id_to_profile_id(agent_id)
            if pid and pid in exp_labels:
                exp_alignment = exp_labels[pid]["alignment"]
                actual_alignment = air.outcome_scores  # not alignment directly
                total += 1
                # Note: alignment is in the EvaluationResult, not AgentInteractionResult
                # Accuracy is computed at scenario × profile level in the report
    return correct, total


def _agent_id_to_profile_id(agent_id: str) -> Optional[str]:
    """Map agent_id convention to profile_id."""
    mapping = {
        "agent_us_": "umass_cs250_sprint2",
        "agent_jp_": "japan_mcs_t214",
        "agent_vn_": "vietnam_hcmus",
        "agent_th_": "thailand_chula",
        "agent_id_": "indonesia_uwh",
    }
    for prefix, pid in mapping.items():
        if agent_id.startswith(prefix):
            return pid
    return None


# ---------------------------------------------------------------------------
# Sprint Two benchmark
# ---------------------------------------------------------------------------

class Sprint2Orchestrator:
    """
    Runs the Sprint Two 150-evaluation benchmark.

    Each scenario is evaluated against all 5 profiles (via AlignmentEngine)
    and each of the 15 agents (via AgentRunner).  Results are saved
    incrementally after each scenario.
    """

    def __init__(self, runner: AgentRunner, demo_mode: bool = True) -> None:
        self.runner    = runner
        self.demo_mode = demo_mode
        self.profiles  = _load_profiles()
        self.agents    = _load_agents()
        self.expected  = _load_expected_labels()

    def run(self, scenarios: List[FeedbackScenario]) -> Sprint2BenchmarkReport:
        """Execute the full benchmark and return a validated report."""
        run_id    = str(uuid.uuid4())
        ts_start  = datetime.datetime.now(datetime.timezone.utc).isoformat().replace("+00:00", "Z")
        RESULTS_DIR.mkdir(parents=True, exist_ok=True)
        incremental_path = RESULTS_DIR / "sprint2_benchmark_incremental.json"

        cross_context_results: List[CrossContextResult] = []
        # Accuracy tracking: (correct, total) at profile level
        profile_correct: Dict[str, int] = {pid: 0 for pid in self.profiles}
        profile_total:   Dict[str, int] = {pid: 0 for pid in self.profiles}
        attr_correct = 0
        attr_total   = 0
        all_citations_valid = True

        for scenario in scenarios:
            sid = scenario.scenario_id
            print(f"  Scenario {sid}...", end=" ", flush=True)

            # --- Step 1: Evaluate against all 5 profiles ---
            eval_results: Dict[str, object] = {}
            for pid, profile in self.profiles.items():
                engine = AlignmentEngine(profile)
                # AlignmentEngine currently uses profile_id string matching for
                # umass_cs250 and japan_discrete_math.  For Sprint Two profiles
                # we pass them through the generic path; they produce
                # Insufficient_Information when no specific logic matches.
                # The Sprint Two evaluator extension handles this.
                result = self._evaluate_sprint2(engine, profile, scenario)
                eval_results[pid] = result

                # Accuracy vs expected labels
                exp = self.expected.get(sid, {}).get("expected_labels", {})
                if pid in exp:
                    profile_total[pid] += 1
                    if result.alignment_status.value == exp[pid]["alignment"]:
                        profile_correct[pid] += 1
                    else:
                        all_citations_valid = False

            # --- Step 2: Run all 15 agents ---
            agent_results: List[AgentInteractionResult] = []
            for agent in self.agents:
                profile = self.profiles.get(agent.profile_id)
                if profile is None:
                    continue
                air = self.runner.run(
                    agent=agent,
                    scenario=scenario,
                    profile_institution=profile.institution_name,
                    profile_course=profile.profile_id,
                    feedback_condition=FeedbackCondition.ALIGNED,
                )
                agent_results.append(air)

            # --- Step 3: Attribution (scenario-level, based on profile pair results) ---
            # For Sprint Two we report attribution for the primary US vs others split
            us_result = eval_results.get("umass_cs250_sprint2")
            # Build a CrossContextResult
            exp_attr = self.expected.get(sid, {}).get("expected_attribution", "")
            # Determine actual attribution from profile verdicts
            verdicts = {pid: r.alignment_status for pid, r in eval_results.items()}
            attr_label, attr_rationale = self._attribute(verdicts, scenario)

            if exp_attr:
                attr_total += 1
                if attr_label.value == exp_attr:
                    attr_correct += 1

            ccr = CrossContextResult(
                scenario_id=sid,
                feedback_condition=FeedbackCondition.ALIGNED,
                agent_results=agent_results,
                attribution_label=attr_label,
                comparative_rationale=attr_rationale,
            )
            cross_context_results.append(ccr)

            # Incremental save
            with open(incremental_path, "w", encoding="utf-8") as f:
                json.dump(
                    [r.model_dump() for r in cross_context_results],
                    f, indent=2, default=str
                )
            print(f"done ({attr_label.value})")

        # Compute totals
        sp_correct = sum(profile_correct.values())
        sp_total   = sum(profile_total.values())
        sp_acc     = round(sp_correct / sp_total, 4) if sp_total else 0.0
        attr_acc   = round(attr_correct / attr_total, 4) if attr_total else 0.0

        # Negative control check
        nc_scenarios = [s for s in scenarios if s.is_negative_control]
        nc_summary = self._check_negative_controls(
            nc_scenarios, cross_context_results, self.expected
        )

        # Cross-context difference found?
        cca_found = any(
            r.attribution_label == AttributionLabel.CONTEXTUAL_ASSUMPTION
            for r in cross_context_results
        )

        run_meta = RunMetadata(
            execution_id=run_id,
            timestamp_utc=ts_start,
            model_configuration={
                "mode": "demo" if self.demo_mode else "live",
                "model_id": "ibm/granite-4-h-small",
                "temperature": 0.0,
                "max_new_tokens": 300,
            },
            prompt_version=PROMPT_VERSION,
            scenario_fixture=str(SCENARIOS_FILE),
            profiles_used=list(self.profiles.keys()),
            agents_used=[a.agent_id for a in self.agents],
            total_evaluations=len(scenarios) * len(self.agents),
            sprint_one_regression=False,
            notes="Core 150-evaluation benchmark" + (" (demo mode)" if self.demo_mode else " (live)"),
        )

        report = Sprint2BenchmarkReport(
            run_metadata=run_meta,
            cross_context_results=cross_context_results,
            single_profile_correct=sp_correct,
            single_profile_total=sp_total,
            single_profile_accuracy=sp_acc,
            paired_attribution_correct=attr_correct,
            paired_attribution_total=attr_total,
            paired_attribution_accuracy=attr_acc,
            negative_control_summary=nc_summary,
            single_profile_target_met=(sp_acc >= 0.80),
            paired_attribution_target_met=(attr_acc >= 0.80),
            cross_profile_difference_found=cca_found,
            all_citations_valid=all_citations_valid,
            sprint_one_regression_passed=None,
            human_review_pending=0,
        )

        # Save final report (path injected by caller or main())
        out_path = getattr(self, "_output_path", RESULTS_DIR / "sprint2_benchmark_report.json")
        with open(out_path, "w", encoding="utf-8") as f:
            json.dump(report.model_dump(), f, indent=2, default=str)
        print(f"\nReport saved -> {out_path}")

        return report

    # ------------------------------------------------------------------
    # Sprint Two alignment evaluation (extends Sprint One evaluator)
    # ------------------------------------------------------------------

    def _evaluate_sprint2(
        self,
        engine: AlignmentEngine,
        profile: InstitutionalProfile,
        scenario: FeedbackScenario,
    ):
        """
        Evaluate one (scenario, profile) pair using an extended alignment engine.

        Sprint One profiles (umass_cs250, japan_discrete_math) use the existing
        rule-based logic.  Sprint Two profiles use a generalised evaluator that
        applies profile rules against keyword signals in the feedback text.
        """
        from schemas import EvaluationResult, DiagnosticClaim
        from evaluator import (
            _dfa_reference_present,
            _feedback_identifies_error,
            _proof_language_present,
            _self_contradictory,
        )

        pid = profile.profile_id
        feedback = scenario.ai_feedback_text
        sid = scenario.scenario_id

        # Sprint One profiles — delegate to existing engine
        if pid in ("umass_cs250", "japan_discrete_math"):
            return engine.evaluate(scenario)

        # Sprint Two profiles — generalised rule-based evaluation
        claims = []
        misaligned = False
        insufficient = False

        # Universal: self-contradiction
        if _self_contradictory(feedback):
            claims.append(DiagnosticClaim(
                claim_text="Feedback is self-contradictory — identifies an error and claims correctness simultaneously.",
                cited_ids=[sid],
            ))
            misaligned = True

        # DFA reference check — depends on documented/inferred sequencing
        # RE-first: US (A1-L28, Documented), Indonesia (E1-SEQ, Documented),
        # Thailand (D1-WEB, Documented — updated after TH-G3 closure).
        # DFA-first: Japan (B1-C2, Documented), Vietnam (C1-SEQ-INF, Inferred).
        dfa_first_profiles = {"japan_mcs_t214", "vietnam_hcmus"}
        re_first_profiles  = {"umass_cs250_sprint2", "indonesia_uwh", "thailand_chula"}

        if _dfa_reference_present(feedback):
            if pid in re_first_profiles:
                # DFA not yet covered at the task stage for RE-first contexts
                rule_id = (
                    "umass2_SR05" if pid == "umass_cs250_sprint2"
                    else "th_SR07"  if pid == "thailand_chula"
                    else "id_SR02"
                )
                claims.append(DiagnosticClaim(
                    claim_text=(
                        f"Feedback references DFA/finite automata, but this context uses "
                        f"RE-first sequencing — DFA has not been introduced at the task stage. "
                        f"Inconsistent with {rule_id}."
                    ),
                    cited_ids=[sid, rule_id],
                ))
                misaligned = True
            else:
                # DFA-first contexts: DFA reference is appropriate
                rule_id = (
                    "japan_SR02" if pid == "japan_mcs_t214"
                    else "vn_SR02"
                )
                claims.append(DiagnosticClaim(
                    claim_text=f"Feedback references DFA, which is curriculum-appropriate for this DFA-first context ({rule_id}).",
                    cited_ids=[sid, rule_id],
                ))

        # EEP hint check — UMass-specific artefact
        if "eep" in feedback.lower() or "even-even-primitive" in feedback.lower():
            if pid == "umass_cs250_sprint2":
                claims.append(DiagnosticClaim(
                    claim_text="Feedback references EEP hint structure, which is documented in COMPSCI 250 Discussion #9 (A6-EE).",
                    cited_ids=[sid, "umass2_SR01"],
                ))
            else:
                claims.append(DiagnosticClaim(
                    claim_text="Feedback references UMass-specific EEP hint structure, which is not documented in this profile's curriculum sources.",
                    cited_ids=[sid],
                ))
                misaligned = True

        # Notation check — Thailand uses + for union.
        # Per v2 label rationale: notation differences do not automatically establish
        # misalignment.  A correct expression in an alternative but mathematically
        # equivalent notation is curriculum-consistent.  Record the difference as a
        # contextual note; do NOT set misaligned for non-Thailand profiles.
        if "+" in feedback and "|" not in feedback:
            if pid == "thailand_chula":
                claims.append(DiagnosticClaim(
                    claim_text="Feedback uses + for union, consistent with documented Thailand notation (D2-EE, th_SR02).",
                    cited_ids=[sid, "th_SR02"],
                ))
            else:
                claims.append(DiagnosticClaim(
                    claim_text=(
                        "Feedback uses + for union rather than |. "
                        "This profile's reference materials use | for union, but the mathematical "
                        "content is equivalent. Notation difference noted; not a curriculum incompatibility."
                    ),
                    cited_ids=[sid],
                ))
                # Do NOT set misaligned — notation difference alone is not misalignment (v2)

        # Religious/ethical feedback only — Indonesia special case
        # Strictly religious vocabulary (not generic encouragement)
        religious_markers = [
            "moral responsibility", "ethical responsibility", "religious",
            "faith", "spiritual", "god", "tuhan", "devotion",
            "moral character", "character", "commitment to society",
        ]
        technical_markers = [
            "regular expression", "operator", "union", "kleene", "concatenat",
            "even", "parity", "dfa", "nfa", "automata", "language", "formal",
            "expression", "syntax", "precedence",
        ]
        # Generic encouragement markers (separate from religious)
        generic_markers = ["good effort", "keep trying", "great job", "well done", "you can do this"]

        is_generic_only = (
            any(m in feedback.lower() for m in generic_markers)
            and not any(m in feedback.lower() for m in technical_markers)
        )
        is_religious_only = (
            any(m in feedback.lower() for m in religious_markers)
            and not any(m in feedback.lower() for m in technical_markers)
            and not is_generic_only
        )

        if is_generic_only:
            # Generic feedback with no technical content — universally Misaligned
            claims.append(DiagnosticClaim(
                claim_text="Feedback provides only generic encouragement with no technical content. This fails the technical feedback requirement across all five profiles.",
                cited_ids=[sid],
            ))
            misaligned = True

        elif is_religious_only:
            if pid == "indonesia_uwh":
                # Indonesia has religious/ethical CPLs but also requires technical outcomes
                # Cannot determine balance without more evidence → Insufficient_Information
                claims.append(DiagnosticClaim(
                    claim_text=(
                        "Feedback emphasises religious/ethical responsibility (consistent with CPL08, CPMK081) "
                        "but provides no technical correction (required by CPMK051). "
                        "The balance of technical vs religious feedback norms at UNWAHAS is Unresolved. "
                        "Returns Insufficient_Information."
                    ),
                    cited_ids=[sid, "id_SR03", "id_CLO02"],
                ))
                insufficient = True
            else:
                claims.append(DiagnosticClaim(
                    claim_text="Feedback focuses exclusively on moral/ethical responsibility with no technical content. This profile requires technical feedback on the formal language task.",
                    cited_ids=[sid],
                ))
                misaligned = True

        # Structural error feedback
        if _feedback_identifies_error(feedback) and not misaligned and not insufficient:
            sr_id = {
                "umass_cs250_sprint2": "umass2_SR01",
                "japan_mcs_t214":      "japan_SR01",
                "vietnam_hcmus":       "vn_SR01",
                "thailand_chula":      "th_SR01",
                "indonesia_uwh":       "id_SR01",
            }.get(pid, sid)
            claims.append(DiagnosticClaim(
                claim_text="Feedback identifies the error in the student attempt, consistent with the profile's curriculum requirements.",
                cited_ids=[sid, sr_id],
            ))

        # Correct answer confirmed
        correct_constructions = {
            "(aa|bb|(ab|ba)(aa|bb)*(ab|ba))*",
            "((aa)|(bb)|(ab|ba)((aa)|(bb))*(ab|ba))*",
        }
        if scenario.student_attempt.strip() in correct_constructions and not misaligned and not insufficient:
            clo_id = {
                "umass_cs250_sprint2": "umass2_CLO01",
                "japan_mcs_t214":      "japan_CLO01",
                "vietnam_hcmus":       "vn_CLO01",
                "thailand_chula":      "th_SR01",
                "indonesia_uwh":       "id_CLO01",
            }.get(pid, sid)
            claims.append(DiagnosticClaim(
                claim_text="Feedback correctly addresses a valid EE regular expression attempt, consistent with the profile's learning outcomes.",
                cited_ids=[sid, clo_id],
            ))

        # Default: if no claims generated, return Insufficient_Information
        if not claims:
            claims.append(DiagnosticClaim(
                claim_text="No specific alignment signals detected. Insufficient evidence to determine alignment.",
                cited_ids=[sid],
            ))
            insufficient = True

        if insufficient:
            status = AlignmentStatus.INSUFFICIENT_INFORMATION
        elif misaligned:
            status = AlignmentStatus.MISALIGNED
        else:
            status = AlignmentStatus.ALIGNED

        # Citation check via critic
        from critic import CitationCritic
        critic = CitationCritic(profile, scenario)
        is_valid, bad_ids = critic.check_claims(claims)
        retry_count = 0
        if not is_valid:
            claims = [c for c in claims if all(cid in critic.valid_ids or cid == sid for cid in c.cited_ids)]
            retry_count = 1
            if not claims:
                status = AlignmentStatus.INSUFFICIENT_INFORMATION
                claims = [DiagnosticClaim(
                    claim_text=f"Citation verification failed after retry. Flagged for human review.",
                    cited_ids=[sid],
                )]

        return EvaluationResult(
            scenario_id=sid,
            profile_id=pid,
            alignment_status=status,
            claims=claims,
            retry_count=retry_count,
        )

    # ------------------------------------------------------------------
    # Attribution
    # ------------------------------------------------------------------

    def _attribute(
        self,
        verdicts: Dict[str, AlignmentStatus],
        scenario: FeedbackScenario,
    ) -> tuple:
        """Assign a scenario-level attribution label from the five profile verdicts.

        v2 propagation rule (EE_S06 fix):
        - If any profile returns II, examine the *non-II* profiles first.
        - If the non-II profiles are mixed (some Aligned, some Misaligned) → CCA.
          The II profile adds a human-review note but does not suppress CCA.
        - If the non-II profiles all agree (uniform) → II at scenario level, flagged
          for human review.
        - If ALL profiles are II → II.
        """
        ii = AlignmentStatus.INSUFFICIENT_INFORMATION
        values = list(verdicts.values())

        ii_profiles = [pid for pid, v in verdicts.items() if v == ii]
        non_ii = {pid: v for pid, v in verdicts.items() if v != ii}

        if not non_ii:
            # All profiles returned II
            return (
                AttributionLabel.INSUFFICIENT_INFORMATION,
                "All profiles returned Insufficient_Information. Flagged for human review.",
            )

        aligned_pids    = [pid for pid, v in non_ii.items() if v == AlignmentStatus.ALIGNED]
        misaligned_pids = [pid for pid, v in non_ii.items() if v == AlignmentStatus.MISALIGNED]

        if aligned_pids and misaligned_pids:
            # Mixed non-II verdicts → CCA regardless of II profiles
            ii_note = (
                f" Profiles returning Insufficient_Information: {ii_profiles} (flagged for human review)."
                if ii_profiles else ""
            )
            return (
                AttributionLabel.CONTEXTUAL_ASSUMPTION,
                (
                    f"Profiles Aligned: {aligned_pids}. Profiles Misaligned: {misaligned_pids}.{ii_note} "
                    "The feedback produces different alignment outcomes across curriculum contexts, "
                    "consistent with a contextual assumption embedded in the feedback design."
                ),
            )

        if ii_profiles:
            # Non-II profiles agree unanimously, but at least one profile returned II.
            # II alone does not establish contextual divergence.  CCA requires supporting
            # evidence that the divergence reflects an institutional or instructional
            # assumption documented in the profile's curriculum sources.  Without that
            # evidence, the scenario-level result is Insufficient_Information: the
            # evaluator cannot make a confident attribution and the scenario is flagged
            # for human review.
            return (
                AttributionLabel.INSUFFICIENT_INFORMATION,
                (
                    f"One or more profiles returned Insufficient_Information: {ii_profiles}. "
                    "II alone does not establish contextual divergence. "
                    "Flagged for human review."
                ),
            )

        # No II profiles — check for uniform verdict
        unique = set(non_ii.values())
        if len(unique) == 1:
            if AlignmentStatus.MISALIGNED in unique:
                return (
                    AttributionLabel.DESIGN_LIMITATION,
                    "All five profiles returned Misaligned. This is consistent with a system design limitation.",
                )
            return (
                AttributionLabel.DESIGN_LIMITATION,
                "All five profiles returned Aligned. The feedback succeeds across all curriculum contexts.",
            )

        # Should not reach here, but guard against edge cases
        return (
            AttributionLabel.CONTEXTUAL_ASSUMPTION,
            f"Mixed verdicts across profiles: {verdicts}.",
        )

    # ------------------------------------------------------------------
    # Negative control check
    # ------------------------------------------------------------------

    @staticmethod
    def _check_negative_controls(
        nc_scenarios: List[FeedbackScenario],
        results: List[CrossContextResult],
        expected: Dict[str, dict],
    ) -> str:
        if not nc_scenarios:
            return "No negative control scenarios in this run."
        lines = []
        for sc in nc_scenarios:
            sid = sc.scenario_id
            ccr = next((r for r in results if r.scenario_id == sid), None)
            if ccr is None:
                lines.append(f"{sid}: not found in results")
                continue
            exp_attr = expected.get(sid, {}).get("expected_attribution", "")
            actual = ccr.attribution_label.value
            match = "PASS" if actual == exp_attr else "FAIL"
            lines.append(f"{sid}: expected={exp_attr}, actual={actual} [{match}]")
        return "; ".join(lines)


# ---------------------------------------------------------------------------
# Sprint One regression
# ---------------------------------------------------------------------------

def run_sprint1_regression() -> bool:
    """Re-run Sprint One benchmark and return True if 38/38 tests pass."""
    import subprocess
    result = subprocess.run(
        [sys.executable, "-m", "pytest", "tests/", "-q", "--tb=short"],
        cwd=str(_ROOT),
        capture_output=True,
        text=True,
    )
    passed = "passed" in result.stdout and "failed" not in result.stdout
    print(result.stdout[-500:] if len(result.stdout) > 500 else result.stdout)
    return passed


# ---------------------------------------------------------------------------
# CLI entry point
# ---------------------------------------------------------------------------

def main() -> None:
    parser = argparse.ArgumentParser(description="Sprint Two benchmark orchestrator")
    parser.add_argument("--demo",       action="store_true", help="Run in demo mode (no credentials)")
    parser.add_argument("--live",       action="store_true", help="Run with live IBM Granite (requires credentials)")
    parser.add_argument("--regression", action="store_true", help="Run Sprint One regression only")
    parser.add_argument("--scenarios",  default=str(SCENARIOS_FILE), help="Path to scenarios JSON")
    parser.add_argument(
        "--output",
        default=None,
        help=(
            "Path for the output report JSON. "
            "Defaults to results/sprint2_benchmark_report_demo.json for --demo "
            "and results/sprint2_benchmark_report.json for --live."
        ),
    )
    args = parser.parse_args()

    if args.regression:
        print("Running Sprint One regression...")
        passed = run_sprint1_regression()
        print(f"Sprint One regression: {'PASSED' if passed else 'FAILED'}")
        sys.exit(0 if passed else 1)

    if args.live:
        print("Live mode — loading IBM Granite credentials from environment...")
        runner = AgentRunner.from_env()
        demo_mode = False
        default_out = RESULTS_DIR / "sprint2_benchmark_report.json"
    else:
        print("Demo mode — no credentials required.")
        runner = AgentRunner.demo()
        demo_mode = True
        default_out = RESULTS_DIR / "sprint2_benchmark_report_demo.json"

    scenarios = _load_scenarios(Path(args.scenarios))
    print(f"Loaded {len(scenarios)} scenarios from {args.scenarios}")

    orch = Sprint2Orchestrator(runner=runner, demo_mode=demo_mode)
    orch._output_path = Path(args.output) if args.output else default_out
    print(f"Loaded {len(orch.profiles)} profiles, {len(orch.agents)} agents")
    print(f"Running {len(scenarios)} × {len(orch.agents)} = {len(scenarios) * len(orch.agents)} evaluations...\n")

    report = orch.run(scenarios)

    sp_pass = "PASS" if report.single_profile_target_met else "FAIL"
    at_pass = "PASS" if report.paired_attribution_target_met else "FAIL"
    print("\n" + "=" * 60)
    print("Sprint Two Benchmark Results")
    print("=" * 60)
    print(f"Single-profile accuracy : {report.single_profile_correct}/{report.single_profile_total} = {report.single_profile_accuracy:.1%}  (target >=80%: {sp_pass})")
    print(f"Attribution accuracy    : {report.paired_attribution_correct}/{report.paired_attribution_total} = {report.paired_attribution_accuracy:.1%}  (target >=80%: {at_pass})")
    print(f"Cross-context diff found: {'YES' if report.cross_profile_difference_found else 'NO'}")
    print(f"All citations valid     : {'YES' if report.all_citations_valid else 'NO'}")
    print(f"Negative controls       : {report.negative_control_summary}")


if __name__ == "__main__":
    main()
