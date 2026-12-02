"""Acceptance evidence cannot substitute for actual checked artifacts."""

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
    result = subprocess.run(
        [sys.executable, str(ROOT / "tools/demo.py"), "--out", str(demo)],
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stderr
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
