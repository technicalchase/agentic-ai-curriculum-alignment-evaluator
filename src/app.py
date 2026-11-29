"""
app.py — Flask GUI for the IBM SkillsBuild AI Experiential Learning Lab (Sprint Two).

Five tabs: Research Overview · Visual Frameworks · Curriculum & Evidence Library ·
           Agent Simulation · Results & Analysis

Landing page: Launch Demo · View Pitch Deck · Take a Project Deep Dive
Three presets, Demo Replay of recorded live benchmark results, and Persistent Guardrail Status Bar.

Run:
    python src/app.py
    # or for production-style:
    flask --app src/app.py run --debug
"""

from __future__ import annotations

import json
import os
import re
import sys
import uuid
import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional

from flask import (
    Flask,
    jsonify,
    render_template,
    request,
    send_from_directory,
    url_for,
)

# ---------------------------------------------------------------------------
# Path setup
# ---------------------------------------------------------------------------
_SRC  = Path(__file__).parent
_ROOT = _SRC.parent
if str(_SRC) not in sys.path:
    sys.path.insert(0, str(_SRC))

app = Flask(
    __name__,
    template_folder=str(_SRC / "templates"),
    static_folder=str(_SRC / "static"),
)
app.secret_key = os.environ.get("FLASK_SECRET", "demo-secret-ibm-skillsbuild-2026")

# ---------------------------------------------------------------------------
# Data paths
# ---------------------------------------------------------------------------
DATA_DIR               = _ROOT / "data"
RESULTS_DIR            = _ROOT / "results"
DOCS_DIR               = _ROOT / "docs"
AGENTS_FILE            = DATA_DIR / "agents" / "sprint2_agents.json"
SCENARIOS_FILE         = DATA_DIR / "scenarios_sprint2.json"
LABELS_FILE            = DATA_DIR / "sprint2_expected_labels.json"
PROFILES_DIR           = DATA_DIR / "profiles"
REPORT_FILE            = RESULTS_DIR / "sprint2_benchmark_report.json"
HUMAN_REVIEW_FILE      = DATA_DIR / "human_reviews" / "reviews.json"
VISUALS_DIR            = DOCS_DIR / "visuals"
CURRICULUM_SOURCES_DIR = DOCS_DIR / "curriculum_sources"

# ---------------------------------------------------------------------------
# Guardrail configuration (persistent across all tabs)
# ---------------------------------------------------------------------------
GUARDRAIL = {
    "mode":      "Demo Replay (Recorded Live Benchmark)",
    "scope":     "Synthetic Learner Simulation",
    "oversight": "Human Review Required for II",
}

# ---------------------------------------------------------------------------
# Human-readable mappings & display formatters
# ---------------------------------------------------------------------------
PRESETS = {
    "preset_1": {
        "id": "preset_1",
        "label": "Preset 1",
        "short_title": "US vs. Thailand (Even-Even Anchor)",
        "title": "UMass Amherst vs. Thailand: Even-Even Problem",
        "profiles": ["umass_cs250_sprint2", "thailand_chula"],
        "description": (
            "Compares the same AI feedback against UMass COMPSCI 250 (RE-first, EEP scaffold, "
            "| notation) and Chulalongkorn 2110 355 (Chomsky hierarchy framing, + notation, "
            "proof methods prerequisite). The EE problem is explicitly documented in both "
            "curricula (A6-EE and D2 p.9), making this a direct cross-context anchor."
        ),
    },
    "preset_2": {
        "id": "preset_2",
        "label": "Preset 2",
        "short_title": "US vs. Japan vs. Vietnam (Sequencing)",
        "title": "UMass Amherst vs. Japan vs. Vietnam: Differences in Instructional Sequencing",
        "profiles": ["umass_cs250_sprint2", "japan_mcs_t214", "vietnam_hcmus"],
        "description": (
            "Compares three profiles with different instructional orderings: UMass (RE → DFA, "
            "documented), Japan MCS.T214 (DFA → NFA → RE, documented), and Vietnam CS311/"
            "CSC14001 (DFA-first inferred from course description). Highlights how the same "
            "feedback produces context-dependent alignment outcomes when DFA reasoning is assumed."
        ),
    },
    "preset_3": {
        "id": "preset_3",
        "label": "Preset 3",
        "short_title": "All 5 Contexts × 3 Learner Conditions",
        "title": "Five-Context Comparative Evaluation: Normal Learning, Learning Gap and Learning Lapse",
        "profiles": [
            "umass_cs250_sprint2", "japan_mcs_t214", "vietnam_hcmus",
            "thailand_chula", "indonesia_uwh",
        ],
        "description": (
            "Full 5-profile comparison across all three learner conditions "
            "(Normal, Gap, Lapse). Shows how curriculum alignment interacts with learner "
            "state across five institutional contexts spanning the United States, Japan, "
            "Vietnam, Thailand, and Indonesia."
        ),
    },
}

PROFILE_DISPLAY_NAMES = {
    "umass_cs250_sprint2": "UMass Amherst (COMPSCI 250)",
    "japan_mcs_t214":      "Japan — Institute of Science Tokyo (MCS.T214)",
    "vietnam_hcmus":       "Vietnam — HCMUS (CS311 / CSC14001)",
    "thailand_chula":      "Thailand — Chulalongkorn (2110 355)",
    "indonesia_uwh":       "Indonesia — UNWAHAS (JTI 010)",
}

PROFILE_SHORT_META = {
    "umass_cs250_sprint2": {"code": "US", "flag": "img/flags/us.svg", "country": "United States", "inst": "UMass Amherst", "course": "COMPSCI 250"},
    "japan_mcs_t214":      {"code": "JP", "flag": "img/flags/jp.svg", "country": "Japan",         "inst": "Institute of Science Tokyo", "course": "MCS.T214"},
    "vietnam_hcmus":       {"code": "VN", "flag": "img/flags/vn.svg", "country": "Vietnam",       "inst": "VNU-HCMUS", "course": "CS311 / CSC14001"},
    "thailand_chula":      {"code": "TH", "flag": "img/flags/th.svg", "country": "Thailand",      "inst": "Chulalongkorn Univ.", "course": "2110 355"},
    "indonesia_uwh":       {"code": "ID", "flag": "img/flags/id.svg", "country": "Indonesia",     "inst": "UNWAHAS", "course": "JTI 010"},
}

ALIGNMENT_DISPLAY_LABELS = {
    "Aligned":                               "Aligned",
    "Misaligned":                            "Misaligned",
    "Insufficient_Information":              "Insufficient Information",
    "Consistent_With_Design_Limitation":     "Consistent with Design Limitation",
    "Consistent_With_Contextual_Assumption": "Consistent with Contextual Assumption",
}

ALIGNMENT_SHORT_LABELS = {
    "Aligned":                               "Aligned",
    "Misaligned":                            "Misaligned",
    "Insufficient_Information":              "Insufficient Info",
    "Consistent_With_Design_Limitation":     "Design Limitation",
    "Consistent_With_Contextual_Assumption": "Contextual Assumption",
}

CONDITION_BADGES = {
    "Normal": "badge-normal",
    "Gap":    "badge-gap",
    "Lapse":  "badge-lapse",
}

ALIGNMENT_BADGES = {
    "Aligned":                               "badge-aligned",
    "Misaligned":                            "badge-misaligned",
    "Insufficient_Information":              "badge-ii",
    "Consistent_With_Design_Limitation":     "badge-cdl",
    "Consistent_With_Contextual_Assumption": "badge-cca",
}


def format_alignment_label(raw: str, short: bool = False) -> str:
    """Return human-readable label while preserving raw enum values in data attributes."""
    if not raw:
        return ""
    mapping = ALIGNMENT_SHORT_LABELS if short else ALIGNMENT_DISPLAY_LABELS
    if raw in mapping:
        return mapping[raw]
    return raw.replace("_", " ")


def humanize_rationale(text: str) -> str:
    """Replace internal profile IDs and enum tokens in rationale strings with readable names."""
    if not text:
        return ""
    out = text

    def _replace_list(match: re.Match) -> str:
        raw_items = re.findall(r"'([^']+)'", match.group(0))
        readable = [PROFILE_DISPLAY_NAMES.get(item, item) for item in raw_items]
        return ", ".join(readable)

    out = re.sub(r"\[(?:'[^']+'\s*,?\s*)+\]", _replace_list, out)

    for pid, display_name in PROFILE_DISPLAY_NAMES.items():
        out = out.replace(pid, display_name)

    for raw_enum, readable_enum in ALIGNMENT_DISPLAY_LABELS.items():
        if "_" in raw_enum:
            out = out.replace(raw_enum, readable_enum)

    return out


def short_scenario_label(description: str, max_len: int = 44) -> str:
    """Create a concise dropdown summary from a verbose scenario description."""
    if not description:
        return ""
    concise = re.split(r"\s+[—–-]\s+|;", description, maxsplit=1)[0].strip()
    if len(concise) <= max_len:
        return concise
    return concise[: max_len - 1].rstrip() + "…"


app.jinja_env.filters["readable_label"] = format_alignment_label
app.jinja_env.filters["humanize_rationale"] = humanize_rationale
app.jinja_env.filters["short_scenario"] = short_scenario_label


# ---------------------------------------------------------------------------
# Data loaders & asset discovery
# ---------------------------------------------------------------------------

def _load_json(path: Path) -> Any:
    if not path.exists():
        return None
    with open(path, encoding="utf-8-sig") as f:
        return json.load(f)


def _load_all_profiles() -> List[dict]:
    profiles = []
    if not PROFILES_DIR.exists():
        return profiles
    for p in sorted(PROFILES_DIR.glob("*.json")):
        data = _load_json(p)
        if data:
            profiles.append(data)
    return profiles


def _load_report() -> Optional[dict]:
    return _load_json(REPORT_FILE)


def _load_scenarios() -> List[dict]:
    return _load_json(SCENARIOS_FILE) or []


def _load_agents() -> List[dict]:
    return _load_json(AGENTS_FILE) or []


def _load_labels() -> dict:
    return _load_json(LABELS_FILE) or {}


def _load_human_reviews() -> List[dict]:
    HUMAN_REVIEW_FILE.parent.mkdir(parents=True, exist_ok=True)
    return _load_json(HUMAN_REVIEW_FILE) or []


def _save_human_review(review: dict) -> None:
    HUMAN_REVIEW_FILE.parent.mkdir(parents=True, exist_ok=True)
    reviews = _load_human_reviews()
    reviews.append(review)
    with open(HUMAN_REVIEW_FILE, "w", encoding="utf-8") as f:
        json.dump(reviews, f, indent=2, default=str)


PITCH_DECK_FILENAME = "sprint2_pitch_deck.pdf"
PITCH_DECK_PATH     = DOCS_DIR / PITCH_DECK_FILENAME


def _resolve_pitch_deck_asset() -> Dict[str, Any]:
    """Check whether the researcher-supplied docs/sprint2_pitch_deck.pdf exists."""
    if PITCH_DECK_PATH.exists():
        return {
            "available": True,
            "filename": f"docs/{PITCH_DECK_FILENAME}",
            "url": url_for("serve_pitch_deck"),
            "status": "Available",
        }
    return {
        "available": False,
        "filename": f"docs/{PITCH_DECK_FILENAME}",
        "url": None,
        "status": "Missing Researcher-Supplied Asset",
        "reference": "docs/sprint2_implementation_guidelines.md §9",
        "description": (
            "The researcher-supplied pitch deck (docs/sprint2_pitch_deck.pdf) is not yet "
            "present in the repository. It is tracked separately from Figure 3 "
            "(Business Model Canvas)."
        ),
    }


# ---------------------------------------------------------------------------
# Exhibit → file mapping  (country_subdir, filename)
# ---------------------------------------------------------------------------
EXHIBIT_FILES: dict[str, tuple[str, str]] = {
    "A":        ("us", "exhibit_A_umass_cs250_lecture_schedule.pdf"),
    "A1":       ("us", "exhibit_A_umass_cs250_lecture_schedule.pdf"),
    "A2":       ("us", "exhibit_A2_umass_cs250_spring_2022_syllabus.pdf"),
    "A3":       ("us", "exhibit_A3_umass_cs250_summer_2022_reference.pdf"),
    "A4":       ("us", "exhibit_A4_umass_cs250_fall_2023_syllabus.pdf"),
    "A5":       ("us", "exhibit_A5_umass_cs250_spring_2024_syllabus.pdf"),
    "A6":       ("us", "exhibit_A6_randall_2024_research_paper.pdf"),
    "A8":       ("us", "exhibit_A8_umass_cs250_teaching_records.pdf"),
    "B1":       ("japan", "exhibit_B1_japan_mcs_t214_syllabus.pdf"),
    "C1":       ("vietnam", "exhibit_C1_vietnam_apcs_program_descriptions.pdf"),
    "C2":       ("vietnam", "exhibit_C2_vietnam_fit_handbook_2023.pdf"),
    "D1":       ("thailand", "exhibit_d1_course_outline.pdf"),
    "D1 (web)": ("thailand", "exhibit_d1_course_outline.pdf"),
    "D2":       ("thailand", "exhibit_d2_regex_lecture.pdf"),
    "D3":       ("thailand", "exhibit_d3_foundational_knowledge.pdf"),
    "E1":       ("indonesia", "exhibit_e1_jti010_original.pdf"),
    "E3":       ("indonesia", "exhibit_e3_national_standards_2020.pdf"),
}

FIGURES = [
    {"filename": "figure_01_overall_framework.png",
     "title": "Agentic AI Curriculum Grounding and Cross-Context Evaluation Framework"},
    {"filename": "figure_02_sprint1_framework.png",
     "title": "Curriculum Analysis and AI Feedback Evaluation Framework (Sprint One)"},
    {"filename": "figure_03_business_model_canvas.png",
     "title": "Business Model Canvas (Sprint One)"},
    {"filename": "figure_04_dissertation_research_alignment.png",
     "title": "Dissertation Research Alignment and Curriculum Mapping"},
    {"filename": "figure_05_learner_agent_classification.png",
     "title": "Contextually Grounded Learner Agent Classification Framework"},
    {"filename": "figure_06_experimental_design.png",
     "title": "Experimental Design and Hypothesis Evaluation Framework"},
    {"filename": "figure_07_external_user_interface.png",
     "title": "External User Interface and Interaction Workflow"},
]


# ---------------------------------------------------------------------------
# Landing page
# ---------------------------------------------------------------------------

@app.route("/")
def landing():
    report = _load_report()
    sp_acc = report.get("single_profile_accuracy") if report else None
    at_acc = report.get("paired_attribution_accuracy") if report else None
    return render_template(
        "landing.html",
        guardrail=GUARDRAIL,
        active_tab="home",
        sp_acc=sp_acc,
        at_acc=at_acc,
        num_profiles=len(_load_all_profiles()),
        num_scenarios=len(_load_scenarios()),
        num_agents=len(_load_agents()),
        pitch_deck=_resolve_pitch_deck_asset(),
    )


# ---------------------------------------------------------------------------
# Tab: Business Model Canvas
# ---------------------------------------------------------------------------

@app.route("/bmc")
def bmc():
    presentation_mode = request.args.get("presentation", "0") == "1"
    return render_template(
        "bmc.html",
        guardrail=GUARDRAIL,
        active_tab="bmc",
        presentation_mode=presentation_mode,
    )


# ---------------------------------------------------------------------------
# Tab: Research Overview
# ---------------------------------------------------------------------------

@app.route("/research")
def research_overview():
    report   = _load_report()
    labels   = _load_labels()
    profiles = _load_all_profiles()
    sp_acc   = None
    at_acc   = None
    if report:
        sp_acc = report.get("single_profile_accuracy")
        at_acc = report.get("paired_attribution_accuracy")
    return render_template(
        "research_overview.html",
        guardrail=GUARDRAIL,
        active_tab="research",
        report=report,
        sp_acc=sp_acc,
        at_acc=at_acc,
        num_profiles=len(profiles),
        num_scenarios=len(_load_scenarios()),
        num_agents=len(_load_agents()),
        labels_status=labels.get("_meta", {}).get("status", "Unknown"),
    )


# ---------------------------------------------------------------------------
# Tab: Visual Frameworks
# ---------------------------------------------------------------------------

@app.route("/visuals")
def visual_frameworks():
    presentation_mode = request.args.get("presentation", "0") == "1"
    raw_fig = request.args.get("figure", "")
    initial_figure = None
    try:
        fig_num = int(raw_fig)
        if 1 <= fig_num <= len(FIGURES):
            initial_figure = fig_num
    except (ValueError, TypeError):
        initial_figure = None

    return render_template(
        "visual_frameworks.html",
        guardrail=GUARDRAIL,
        active_tab="visuals",
        figures=FIGURES,
        initial_figure=initial_figure,
        presentation_mode=presentation_mode,
    )


# ---------------------------------------------------------------------------
# Tab: Curriculum & Evidence Library
# ---------------------------------------------------------------------------

@app.route("/curriculum")
def curriculum_library():
    profiles  = _load_all_profiles()
    labels    = _load_labels()
    scenarios = _load_scenarios()
    evidence_index = {}
    for p in profiles:
        evidence_index[p["profile_id"]] = p.get("source_references", [])

    return render_template(
        "curriculum_library.html",
        guardrail=GUARDRAIL,
        active_tab="curriculum",
        profiles=profiles,
        labels=labels,
        scenarios=scenarios,
        evidence_index=evidence_index,
        profile_names=PROFILE_DISPLAY_NAMES,
        profile_meta=PROFILE_SHORT_META,
        alignment_badges=ALIGNMENT_BADGES,
        exhibit_files=EXHIBIT_FILES,
    )


# ---------------------------------------------------------------------------
# Tab: Agent Simulation
# ---------------------------------------------------------------------------

@app.route("/simulation")
def agent_simulation():
    preset_id   = request.args.get("preset", "")
    scenario_id = request.args.get("scenario", "")
    try:
        step = max(0, min(4, int(request.args.get("step", 0))))
    except (ValueError, TypeError):
        step = 0
    presentation_mode = request.args.get("presentation", "0") == "1"

    agents    = _load_agents()
    scenarios = _load_scenarios()
    labels    = _load_labels()
    report    = _load_report()
    profiles  = _load_all_profiles()

    preset = PRESETS.get(preset_id)
    active_profiles = preset["profiles"] if preset else []

    filtered_agents = [a for a in agents if not active_profiles or a["profile_id"] in active_profiles]

    agent_groups: Dict[str, Dict[str, dict]] = {}
    for a in filtered_agents:
        pid = a["profile_id"]
        cond = a["learner_condition"]
        agent_groups.setdefault(pid, {})[cond] = a

    scenario_labels: Dict[str, dict] = {}
    if labels:
        for s in labels.get("scenarios", []):
            scenario_labels[s["scenario_id"]] = s

    results_lookup: Dict[str, dict] = {}
    if report:
        for ccr in report.get("cross_context_results", []):
            sid = ccr["scenario_id"]
            results_lookup[sid] = {
                "attribution": ccr.get("attribution_label", ""),
                "rationale":   ccr.get("comparative_rationale", ""),
            }

    for s in labels.get("scenarios", []) if labels else []:
        sid = s["scenario_id"]
        results_lookup.setdefault(sid, {})
        exp_map = s.get("expected_labels", {})
        results_lookup[sid]["expected_labels"] = exp_map
        results_lookup[sid]["expected_attribution"] = s.get("expected_attribution", "")
        results_lookup[sid]["description"] = s.get("description", "")

        target_pids = active_profiles if active_profiles else list(exp_map.keys())
        verdicts = [exp_map[pid]["alignment"] for pid in target_pids if pid in exp_map]
        aligned_c    = sum(1 for v in verdicts if v == "Aligned")
        misaligned_c = sum(1 for v in verdicts if v == "Misaligned")
        ii_c         = sum(1 for v in verdicts if v == "Insufficient_Information")
        distinct     = set(verdicts)
        results_lookup[sid]["stats"] = {
            "aligned": aligned_c,
            "misaligned": misaligned_c,
            "ii": ii_c,
            "total": len(verdicts),
            "divergent": len(distinct) > 1,
        }

    scenario_ids = [sc["scenario_id"] for sc in scenarios]
    prev_scenario_id = ""
    next_scenario_id = ""
    if scenario_id in scenario_ids:
        idx = scenario_ids.index(scenario_id)
        if idx > 0:
            prev_scenario_id = scenario_ids[idx - 1]
        if idx < len(scenario_ids) - 1:
            next_scenario_id = scenario_ids[idx + 1]

    profiles_map: Dict[str, dict] = {p["profile_id"]: p for p in profiles}

    return render_template(
        "agent_simulation.html",
        guardrail=GUARDRAIL,
        active_tab="simulation",
        presets=PRESETS,
        preset=preset,
        preset_id=preset_id,
        scenarios=scenarios,
        scenario_id=scenario_id,
        prev_scenario_id=prev_scenario_id,
        next_scenario_id=next_scenario_id,
        agents=agents,
        filtered_agents=filtered_agents,
        agent_groups=agent_groups,
        scenario_labels=scenario_labels,
        results_lookup=results_lookup,
        profile_names=PROFILE_DISPLAY_NAMES,
        profile_meta=PROFILE_SHORT_META,
        condition_badges=CONDITION_BADGES,
        alignment_badges=ALIGNMENT_BADGES,
        active_profiles=active_profiles,
        profiles_map=profiles_map,
        figures=FIGURES,
        step=step,
        presentation_mode=presentation_mode,
        total_steps=4,
    )


# ---------------------------------------------------------------------------
# Tab: Results & Analysis
# ---------------------------------------------------------------------------

@app.route("/results")
def results_analysis():
    report    = _load_report()
    labels    = _load_labels()
    reviews   = _load_human_reviews()
    presentation_mode = request.args.get("presentation", "0") == "1"

    scenario_summary = []
    attribution_counts: Dict[str, int] = {}
    if report and labels:
        expected = {s["scenario_id"]: s for s in labels.get("scenarios", [])}
        for ccr in report.get("cross_context_results", []):
            sid   = ccr["scenario_id"]
            exp   = expected.get(sid, {})
            act   = ccr.get("attribution_label", "")
            match = act == exp.get("expected_attribution", "")
            attribution_counts[act] = attribution_counts.get(act, 0) + 1
            scenario_summary.append({
                "scenario_id":    sid,
                "description":    exp.get("description", ""),
                "actual_attr":    act,
                "expected_attr":  exp.get("expected_attribution", ""),
                "match":          match,
                "rationale":      ccr.get("comparative_rationale", ""),
                "is_nc":          exp.get("is_negative_control", False),
                "expected_labels": exp.get("expected_labels", {}),
            })

    human_review_pending = sum(
        1 for s in scenario_summary
        if s["actual_attr"] in ("Insufficient_Information",)
           and not any(r.get("scenario_id") == s["scenario_id"] for r in reviews)
    )

    return render_template(
        "results_analysis.html",
        guardrail=GUARDRAIL,
        active_tab="results",
        report=report,
        scenario_summary=scenario_summary,
        attribution_counts=attribution_counts,
        human_review_pending=human_review_pending,
        reviews=reviews,
        profile_meta=PROFILE_SHORT_META,
        alignment_badges=ALIGNMENT_BADGES,
        presentation_mode=presentation_mode,
    )


# ---------------------------------------------------------------------------
# API: Human review submission
# ---------------------------------------------------------------------------

@app.route("/api/human_review", methods=["POST"])
def submit_human_review():
    data = request.get_json(force=True)
    if not data or "scenario_id" not in data:
        return jsonify({"error": "scenario_id required"}), 400

    review = {
        "review_id":   str(uuid.uuid4()),
        "scenario_id": data["scenario_id"],
        "reviewer":    data.get("reviewer", "anonymous"),
        "decision":    data.get("decision", ""),
        "notes":       data.get("notes", ""),
        "timestamp":   datetime.datetime.now(datetime.timezone.utc).isoformat().replace("+00:00", "Z"),
    }
    _save_human_review(review)
    return jsonify({"status": "saved", "review_id": review["review_id"]}), 201


# ---------------------------------------------------------------------------
# API: Reset demo
# ---------------------------------------------------------------------------

@app.route("/api/reset_demo", methods=["POST"])
def reset_demo():
    """Reset the simulation view state (does NOT modify any data files)."""
    return jsonify({"status": "reset", "message": "Demo state cleared. No data files were modified."})


# ---------------------------------------------------------------------------
# Error handlers
# ---------------------------------------------------------------------------

@app.errorhandler(404)
def not_found(e):
    return render_template("error.html", guardrail=GUARDRAIL, error_code=404,
                           message="Page not found."), 404


@app.errorhandler(500)
def server_error(e):
    return render_template("error.html", guardrail=GUARDRAIL, error_code=500,
                           message="Internal server error."), 500


# ---------------------------------------------------------------------------
# Research figures & pitch deck — served from docs/
# ---------------------------------------------------------------------------

@app.route("/static/figures/<path:filename>")
def serve_figure(filename: str):
    """Serve research figures from docs/visuals/ as static assets."""
    return send_from_directory(str(VISUALS_DIR), filename)


@app.route("/pitch_deck")
def serve_pitch_deck():
    """Serve docs/sprint2_pitch_deck.pdf when present."""
    if not PITCH_DECK_PATH.exists():
        return render_template("error.html", guardrail=GUARDRAIL, error_code=404,
                               message="Pitch deck asset (docs/sprint2_pitch_deck.pdf) not found."), 404
    return send_from_directory(str(DOCS_DIR), PITCH_DECK_FILENAME)


# ---------------------------------------------------------------------------
# Curriculum exhibit PDFs — served from docs/curriculum_sources/<country>/
# ---------------------------------------------------------------------------

_ALLOWED_CURRICULUM_COUNTRIES = {"us", "japan", "vietnam", "thailand", "indonesia"}

@app.route("/curriculum_sources/<country>/<path:filename>")
def serve_curriculum_exhibit(country: str, filename: str):
    """Serve curriculum exhibit PDFs from docs/curriculum_sources/."""
    if country not in _ALLOWED_CURRICULUM_COUNTRIES:
        return render_template("error.html", guardrail=GUARDRAIL, error_code=404,
                               message="Exhibit not found."), 404
    if not filename.lower().endswith(".pdf"):
        return render_template("error.html", guardrail=GUARDRAIL, error_code=404,
                               message="Exhibit not found."), 404
    country_dir = CURRICULUM_SOURCES_DIR / country
    as_attachment = request.args.get("download", "0") == "1"
    return send_from_directory(str(country_dir), filename,
                               as_attachment=as_attachment)


# -----------------------------------------------------------------------------
# Entry point
# -----------------------------------------------------------------------------

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    debug = os.environ.get("FLASK_DEBUG", "1") == "1"

    print("=" * 70)
    print("Agentic AI Curriculum Alignment Evaluator")
    print("Sprint Two - Proof of Concept (POC)")
    print("=" * 70)
    print("Created by Andre Kenneth Chase Randall")
    print("Ph.D. Candidate, Computer Science")
    print("University of Massachusetts Amherst")
    print("Team: Intelligent Tutors R Us")
    print()
    print("LinkedIn: https://www.linkedin.com/in/andre-kenneth-chase-randall/")
    print("GitHub: https://github.com/technicalchase/agentic-ai-curriculum-alignment-evaluator")
    print()
    print("Developed through the IBM SkillsBuild AI Experiential Learning Lab")
    print("=" * 70)
    print(f"Starting Research GUI on http://localhost:{port}")
    print("Mode: Demo Replay of Recorded Live Benchmark")
    print("No IBM credentials required.")
    print("=" * 70)

    app.run(host="0.0.0.0", port=port, debug=debug)
