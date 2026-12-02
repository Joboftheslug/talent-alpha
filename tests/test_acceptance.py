"""Acceptance evidence cannot substitute for actual checked artifacts."""

import datetime
import json
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "tools/check_acceptance.py"


def run(work):
    return subprocess.run(
        [sys.executable, str(SCRIPT), "--workspace", str(work)],
        capture_output=True,
        text=True,
        check=False,
    )


@pytest.fixture
def evidence(tmp_path):
    # Synthetic observations for testing the verifier, never host acceptance.
    demo = tmp_path / "demo"
    started = datetime.datetime.now(datetime.timezone.utc).isoformat()
    result = subprocess.run(
        [sys.executable, str(ROOT / "tools/demo.py"), "--out", str(demo)],
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stderr
    finished = datetime.datetime.now(datetime.timezone.utc).isoformat()
    work = tmp_path / "acceptance"
    work.mkdir()
    shutil.copytree(demo / "inputs", work / "fixtures")
    shutil.copytree(demo / "inputs", work / "run")
    for source, target in [
        ("content.json", "run/content.json"),
        ("card.html", "run/overnight_card.html"),
        ("state.json", "talent-alpha-state.json"),
    ]:
        shutil.copy2(demo / source, work / target)
    observed = {
        "schema_version": 1,
        "host": "synthetic test only",
        "mode": "fixture",
        "run_date": "2026-09-07",
        "web_calls": 0,
        "contexts": {
            k: "fresh-" + k
            for k in (
                "scanner",
                "advocate",
                "skeptic",
                "critic_advocate",
                "critic_skeptic",
            )
        },
        "critics": {"advocate": "PASS", "skeptic": "PASS"},
        "repair_laps": {"advocate": 0, "skeptic": 0},
        "checked_build_exit": 0,
        "build_started_at": started,
        "build_finished_at": finished,
    }
    (work / "acceptance.json").write_text(json.dumps(observed))
    return work


def test_valid_evidence_checks_real_card_state_and_repeat_dedupe(evidence):
    result = run(evidence)
    assert result.returncode == 0, result.stdout + result.stderr
    assert "5 recorded" in result.stdout
    assert "repeat dedupe: 0 new" in result.stdout


@pytest.mark.parametrize(
    "mutation",
    [
        "shared_context",
        "critic_returned",
        "too_many_repairs",
        "build_failed",
        "network",
        "missing_state",
        "bad_html",
    ],
)
def test_incomplete_or_contradictory_evidence_fails(evidence, mutation):
    path = evidence / "acceptance.json"
    data = json.loads(path.read_text())
    if mutation == "shared_context":
        data["contexts"]["skeptic"] = data["contexts"]["advocate"]
    elif mutation == "critic_returned":
        data["critics"]["skeptic"] = "RETURNED"
    elif mutation == "too_many_repairs":
        data["repair_laps"]["advocate"] = 3
    elif mutation == "build_failed":
        data["checked_build_exit"] = 1
    elif mutation == "network":
        data["web_calls"] = 1
    elif mutation == "missing_state":
        (evidence / "talent-alpha-state.json").write_text('{"seen_events":{}}')
    elif mutation == "bad_html":
        (evidence / "run/overnight_card.html").write_text("TBD")
    path.write_text(json.dumps(data))
    result = run(evidence)
    assert result.returncode != 0
    assert "acceptance failed:" in result.stderr


@pytest.mark.parametrize(
    "mutation", ["evaluation_date", "age", "window", "generated_at", "history_time"]
)
def test_date_evidence_is_checked_against_actual_artifacts(evidence, mutation):
    card_path = evidence / "run/content.json"
    card = json.loads(card_path.read_text())
    if mutation == "evaluation_date":
        card["run"]["evaluation_date"] = "2026-09-06"
    elif mutation == "age":
        card["candidates"][0]["age_days"] = 99
    elif mutation == "window":
        card["run"]["window_note"] = "ages as of 2026-09-06"
    elif mutation == "generated_at":
        card["run"]["run_date"] = "Mon, 07 Sep 2026 00:00:00 GMT"
    elif mutation == "history_time":
        path = evidence / "talent-alpha-state.json"
        data = json.loads(path.read_text())
        data["last_run_at"] = "2026-09-07T00:00:00Z"
        path.write_text(json.dumps(data))
    card_path.write_text(json.dumps(card))
    result = run(evidence)
    assert result.returncode == 1
    assert "acceptance failed:" in result.stderr


def test_generated_header_and_evaluation_date_are_distinct(evidence):
    card = json.loads((evidence / "run/content.json").read_text())
    assert card["run"].get("evaluation_date") == "2026-09-07"
    html = (evidence / "run/overnight_card.html").read_text(encoding="utf-8")
    assert "Generated" in html
    assert card["run"]["run_date"] in html
    assert "ages as of 2026-09-07" in html


def test_date_strings_without_the_actual_card_cannot_pass_acceptance(evidence):
    card = json.loads((evidence / "run/content.json").read_text())
    (evidence / "run/overnight_card.html").write_text(
        "Generated " + card["run"]["run_date"] + " " + card["run"]["window_note"]
    )
    result = run(evidence)
    assert result.returncode == 1
    assert "HTML" in result.stderr
