"""
test_sprint2_benchmark.py — P5.5 benchmark correctness tests.

Verifies the canonical live benchmark report
(results/sprint2_benchmark_report.json) against:
  - Charter acceptance criteria AC-1 through AC-7
  - Expected labels v4 (data/sprint2_expected_labels.json)
  - Granite call provenance (model_call_record on every agent_result)
  - Citation validity flag
  - Report structure and coverage

These tests are read-only: they assert against the committed report.
They do not re-run the benchmark or modify any data files.

Sprint Two Technical Charter references:
  §4.2  Benchmark design (150 evaluations, conservative attribution rule)
  §6    AC-1 through AC-7, AC-16
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest

# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------

ROOT = Path(__file__).parent.parent
REPORT_PATH  = ROOT / "results" / "sprint2_benchmark_report.json"
LABELS_PATH  = ROOT / "data" / "sprint2_expected_labels.json"
DEMO_PATH    = ROOT / "results" / "sprint2_benchmark_report_demo.json"
LIVE_PATH    = ROOT / "results" / "sprint2_benchmark_report_live.json"

EXPECTED_PROFILES = {
    "umass_cs250_sprint2",
    "japan_mcs_t214",
    "vietnam_hcmus",
    "thailand_chula",
    "indonesia_uwh",
}
EXPECTED_CONDITIONS = {"Normal", "Gap", "Lapse"}
VALID_ALIGNMENT     = {"Aligned", "Misaligned", "Insufficient_Information"}
VALID_ATTRIBUTION   = {
    "Consistent_With_Design_Limitation",
    "Consistent_With_Contextual_Assumption",
    "Insufficient_Information",
}
NEGATIVE_CONTROLS   = {"EE_S01", "EE_S10"}


@pytest.fixture(scope="module")
def report():
    with open(REPORT_PATH, encoding="utf-8") as f:
        return json.load(f)


@pytest.fixture(scope="module")
def labels():
    with open(LABELS_PATH, encoding="utf-8") as f:
        return json.load(f)


@pytest.fixture(scope="module")
def expected_attribution(labels):
    return {s["scenario_id"]: s["expected_attribution"] for s in labels["scenarios"]}


# ---------------------------------------------------------------------------
# AC-1: Schema checks — report structure
# ---------------------------------------------------------------------------

class TestAC1SchemaChecks:
    def test_report_has_required_top_level_keys(self, report):
        required = {
            "run_metadata", "cross_context_results",
            "single_profile_correct", "single_profile_total",
            "single_profile_accuracy",
            "paired_attribution_correct", "paired_attribution_total",
            "paired_attribution_accuracy",
            "negative_control_summary",
            "single_profile_target_met", "paired_attribution_target_met",
            "cross_profile_difference_found", "all_citations_valid",
        }
        assert required.issubset(set(report.keys()))

    def test_cross_context_results_count(self, report):
        assert len(report["cross_context_results"]) == 10

    def test_each_ccr_has_15_agent_results(self, report):
        for ccr in report["cross_context_results"]:
            assert len(ccr["agent_results"]) == 15, (
                f"{ccr['scenario_id']}: expected 15 agent results, got {len(ccr['agent_results'])}"
            )

    def test_total_agent_results_is_150(self, report):
        total = sum(len(ccr["agent_results"]) for ccr in report["cross_context_results"])
        assert total == 150

    def test_each_ccr_has_attribution_label(self, report):
        for ccr in report["cross_context_results"]:
            assert ccr["attribution_label"] in VALID_ATTRIBUTION, (
                f"{ccr['scenario_id']}: invalid attribution {ccr['attribution_label']!r}"
            )

    def test_run_metadata_has_prompt_version(self, report):
        meta = report.get("run_metadata") or {}
        assert meta.get("prompt_version"), "run_metadata.prompt_version is empty"

    def test_run_metadata_has_execution_id(self, report):
        meta = report.get("run_metadata") or {}
        assert meta.get("execution_id"), "run_metadata.execution_id is empty"


# ---------------------------------------------------------------------------
# AC-2: Citation checks — all_citations_valid
# ---------------------------------------------------------------------------

class TestAC2CitationChecks:
    def test_all_citations_valid_flag(self, report):
        assert report["all_citations_valid"] is True


# ---------------------------------------------------------------------------
# AC-3: Configuration coverage — 15 agents, 5 profiles, 3 conditions
# ---------------------------------------------------------------------------

class TestAC3ConfigurationCoverage:
    def test_all_15_agent_ids_present_per_scenario(self, report):
        for ccr in report["cross_context_results"]:
            agent_ids = {ar["agent_id"] for ar in ccr["agent_results"]}
            assert len(agent_ids) == 15, (
                f"{ccr['scenario_id']}: expected 15 unique agent IDs, got {len(agent_ids)}"
            )

    def test_all_five_profiles_covered(self, report):
        """Every agent_id must map to one of the five profile codes."""
        profile_codes = {"us", "jp", "vn", "th", "id"}
        for ccr in report["cross_context_results"]:
            codes_seen = set()
            for ar in ccr["agent_results"]:
                # agent_id format: agent_<code>_<condition>
                parts = ar["agent_id"].split("_")
                if len(parts) >= 2:
                    codes_seen.add(parts[1])
            assert codes_seen == profile_codes, (
                f"{ccr['scenario_id']}: profile codes found {codes_seen}, expected {profile_codes}"
            )

    def test_all_three_conditions_covered(self, report):
        """Every scenario must have Normal, Gap, and Lapse for every profile."""
        profile_codes = {"us", "jp", "vn", "th", "id"}
        condition_codes = {"normal", "gap", "lapse"}
        for ccr in report["cross_context_results"]:
            for pcode in profile_codes:
                conditions_seen = set()
                for ar in ccr["agent_results"]:
                    parts = ar["agent_id"].split("_")
                    if len(parts) >= 3 and parts[1] == pcode:
                        conditions_seen.add(parts[2])
                assert conditions_seen == condition_codes, (
                    f"{ccr['scenario_id']} profile={pcode}: "
                    f"conditions {conditions_seen}, expected {condition_codes}"
                )


# ---------------------------------------------------------------------------
# AC-5: Alignment accuracy >= 80%
# ---------------------------------------------------------------------------

class TestAC5AlignmentAccuracy:
    def test_single_profile_accuracy_meets_target(self, report):
        assert report["single_profile_target_met"] is True

    def test_single_profile_accuracy_value(self, report):
        assert report["single_profile_accuracy"] >= 0.80

    def test_single_profile_correct_and_total(self, report):
        assert report["single_profile_total"] == 50
        assert report["single_profile_correct"] == 50


# ---------------------------------------------------------------------------
# AC-6: Attribution accuracy >= 80%
# ---------------------------------------------------------------------------

class TestAC6AttributionAccuracy:
    def test_attribution_accuracy_meets_target(self, report):
        assert report["paired_attribution_target_met"] is True

    def test_attribution_accuracy_value(self, report):
        assert report["paired_attribution_accuracy"] >= 0.80

    def test_attribution_correct_and_total(self, report):
        assert report["paired_attribution_total"] == 10
        assert report["paired_attribution_correct"] == 10

    def test_all_attributions_match_expected_labels(self, report, expected_attribution):
        for ccr in report["cross_context_results"]:
            sid = ccr["scenario_id"]
            actual = ccr["attribution_label"]
            expected = expected_attribution[sid]
            assert actual == expected, (
                f"{sid}: expected {expected!r}, got {actual!r}"
            )


# ---------------------------------------------------------------------------
# AC-7: Comparative evaluation — CCA found, negative controls pass
# ---------------------------------------------------------------------------

class TestAC7ComparativeEvaluation:
    def test_cross_profile_difference_found(self, report):
        assert report["cross_profile_difference_found"] is True

    def test_cca_scenarios_present(self, report):
        cca_found = [
            ccr["scenario_id"]
            for ccr in report["cross_context_results"]
            if ccr["attribution_label"] == "Consistent_With_Contextual_Assumption"
        ]
        assert len(cca_found) >= 1, "No CCA scenarios found in report"
        assert "EE_S03" in cca_found
        assert "EE_S05" in cca_found

    def test_negative_controls_are_cdl(self, report):
        for ccr in report["cross_context_results"]:
            if ccr["scenario_id"] in NEGATIVE_CONTROLS:
                assert ccr["attribution_label"] == "Consistent_With_Design_Limitation", (
                    f"{ccr['scenario_id']}: negative control returned "
                    f"{ccr['attribution_label']!r}, expected CDL"
                )

    def test_ii_scenario_present(self, report):
        ii_found = [
            ccr["scenario_id"]
            for ccr in report["cross_context_results"]
            if ccr["attribution_label"] == "Insufficient_Information"
        ]
        assert "EE_S06" in ii_found


# ---------------------------------------------------------------------------
# Granite call provenance (model_call_record on every agent_result)
# ---------------------------------------------------------------------------

class TestGraniteProvenance:
    def test_every_agent_result_has_model_call_record(self, report):
        missing = []
        for ccr in report["cross_context_results"]:
            for ar in ccr["agent_results"]:
                if not ar.get("model_call_record"):
                    missing.append(f"{ccr['scenario_id']}:{ar['agent_id']}")
        assert not missing, f"Missing model_call_record for: {missing}"

    def test_every_model_call_record_has_model_id(self, report):
        missing = []
        for ccr in report["cross_context_results"]:
            for ar in ccr["agent_results"]:
                mcr = ar.get("model_call_record") or {}
                if not mcr.get("model_id"):
                    missing.append(f"{ccr['scenario_id']}:{ar['agent_id']}")
        assert not missing, f"Missing model_id in model_call_record for: {missing}"

    def test_every_model_call_record_has_timestamp(self, report):
        missing = []
        for ccr in report["cross_context_results"]:
            for ar in ccr["agent_results"]:
                mcr = ar.get("model_call_record") or {}
                if not mcr.get("timestamp_utc"):
                    missing.append(f"{ccr['scenario_id']}:{ar['agent_id']}")
        assert not missing, f"Missing timestamp_utc in model_call_record for: {missing}"

    def test_every_model_call_has_generated_text(self, report):
        missing = []
        for ccr in report["cross_context_results"]:
            for ar in ccr["agent_results"]:
                mcr = ar.get("model_call_record") or {}
                if not mcr.get("generated_text"):
                    missing.append(f"{ccr['scenario_id']}:{ar['agent_id']}")
        assert not missing, f"Missing generated_text in model_call_record for: {missing}"

    def test_temperature_is_zero(self, report):
        """All calls must use temperature=0.0 (deterministic per charter)."""
        non_zero = []
        for ccr in report["cross_context_results"]:
            for ar in ccr["agent_results"]:
                mcr = ar.get("model_call_record") or {}
                if mcr.get("temperature") != 0.0:
                    non_zero.append(f"{ccr['scenario_id']}:{ar['agent_id']} temp={mcr.get('temperature')}")
        assert not non_zero, f"Non-zero temperature calls: {non_zero}"


# ---------------------------------------------------------------------------
# Report preservation — both demo and live files must exist
# ---------------------------------------------------------------------------

class TestReportPreservation:
    def test_demo_report_exists(self):
        assert DEMO_PATH.exists(), f"Demo report not found: {DEMO_PATH}"

    def test_live_report_exists(self):
        assert LIVE_PATH.exists(), f"Live report not found: {LIVE_PATH}"

    def test_demo_and_live_are_distinct(self):
        assert DEMO_PATH.stat().st_size != LIVE_PATH.stat().st_size, (
            "Demo and live reports are identical size — may be the same file"
        )

    def test_live_report_larger_than_demo(self):
        """Live report contains 150 Granite call records; demo does not."""
        assert LIVE_PATH.stat().st_size > DEMO_PATH.stat().st_size
