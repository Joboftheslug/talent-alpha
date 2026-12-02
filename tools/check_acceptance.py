"""Check a frozen run's observed orchestration and durable outputs.

Observation records are supplied by a human/orchestrator from the host transcript.
This checks their consistency, not the authenticity of remote execution.
"""

import argparse
import datetime
import json
import os
import subprocess
import sys
import tempfile
from email.utils import parsedate_to_datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "skills/talent-alpha/scripts"


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def timestamp(value):
    result = datetime.datetime.fromisoformat(value.replace("Z", "+00:00"))
    if result.utcoffset() != datetime.timedelta(0):
        raise ValueError("build observations and history timestamps must use UTC")
    return result


def verify_dates(work, observed, card, state):
    evaluation = datetime.date(2026, 9, 7)
    if card["run"].get("evaluation_date") != evaluation.isoformat():
        raise ValueError("card evaluation_date differs from the fixture")
    expected_note = "WARN: 3d; funding news: 7d; ages as of 2026-09-07"
    if card["run"]["window_note"] != expected_note:
        raise ValueError("source windows and evaluation date differ from the fixture")
    raw = {e["event_id"]: e for e in read(work / "fixtures/raw_events.json")}
    for candidate in card["candidates"]:
        published = raw[candidate["id"]]["published_at"]
        day = datetime.datetime.fromisoformat(published.replace("Z", "+00:00")).date()
        age = (evaluation - day).days
        label = "today" if age == 0 else f"{age}d ago"
        window = 7 if candidate["event_type"] == "funding_distress" else 3
        if (
            not 0 <= age <= window
            or candidate["age_days"] != age
            or candidate["event_age_label"] != label
        ):
            raise ValueError(f"incorrect event age/window: {candidate['id']}")
    start = timestamp(observed["build_started_at"])
    finish = timestamp(observed["build_finished_at"])
    if finish < start:
        raise ValueError("build observation interval is reversed")
    # Engine timestamps have whole-second precision; observations may include fractions.
    lower = start.replace(microsecond=0)
    upper = finish.replace(microsecond=0)
    generated = parsedate_to_datetime(card["run"]["run_date"])
    recorded = timestamp(state["last_run_at"])
    if (
        generated.utcoffset() != datetime.timedelta(0)
        or not lower <= generated <= recorded <= upper
    ):
        raise ValueError(
            "generated/history timestamps fall outside observed build interval"
        )
    initial = read(work / "fixtures/talent-alpha-state.json")["seen_events"]
    for candidate in card["candidates"]:
        if candidate["id"] not in initial:
            seen = timestamp(state["seen_events"][candidate["id"]]["first_seen_at"])
            if not lower <= seen <= upper:
                raise ValueError(
                    "new history timestamp falls outside observed build interval"
                )
    cutoff = recorded - datetime.timedelta(days=30)
    for event_id, entry in initial.items():
        old = timestamp(entry["first_seen_at"]) < cutoff
        if (event_id in state["seen_events"]) == old:
            raise ValueError(
                "history pruning must use actual processing time, not evaluation date"
            )
    html = (work / "run/overnight_card.html").read_text(encoding="utf-8")
    if (
        "Generated" not in html
        or card["run"]["run_date"] not in html
        or expected_note not in html
    ):
        raise ValueError(
            "HTML must label generation time and evaluation date separately"
        )


def verify(work):
    observed = read(work / "acceptance.json")
    if observed.get("schema_version") != 1 or not observed.get("host"):
        raise ValueError("missing host observation record")
    if observed.get("mode") != "fixture" or observed.get("run_date") != "2026-09-07":
        raise ValueError("this verifier requires the frozen 2026-09-07 fixture")
    if observed.get("web_calls") != 0 or observed.get("checked_build_exit") != 0:
        raise ValueError("fixture requires no network and a successful checked build")
    names = ("scanner", "advocate", "skeptic", "critic_advocate", "critic_skeptic")
    contexts = [observed["contexts"][key] for key in names]
    if (
        any(not isinstance(c, str) or not c.strip() for c in contexts)
        or len(set(contexts)) != 5
    ):
        raise ValueError("five distinct fresh agent contexts are required")
    for judge in ("advocate", "skeptic"):
        if observed["critics"][judge] != "PASS":
            raise ValueError("both verdicts must pass independent criticism")
        laps = observed["repair_laps"][judge]
        if type(laps) is not int or not 0 <= laps <= 2:
            raise ValueError("at most two repair laps are allowed")
    run = work / "run"
    card = read(run / "content.json")
    state = read(work / "talent-alpha-state.json")
    ids = {c["id"] for c in card["candidates"]}
    if not ids or not ids <= set(state["seen_events"]):
        raise ValueError("shown and held IDs must be recorded in history")
    verify_dates(work, observed, card, state)

    def command(script, *args):
        result = subprocess.run(
            [sys.executable, str(SCRIPTS / script), *map(str, args)],
            capture_output=True,
            text=True,
            check=False,
            env={**os.environ, "LOG_FILE": "", "LOG_LEVEL": "ERROR"},
        )
        if result.returncode:
            raise ValueError(result.stdout + result.stderr)
        return result.stdout

    command(
        "validate_card.py",
        "check",
        "--card",
        run / "content.json",
        "--pull",
        work / "fixtures",
        "--max-shown",
        "10",
    )
    command("render.py", "verify", "--doc", run / "overnight_card.html")
    # Re-run the actual dedupe, not a claimed count. Do not mutate the saved history.
    before = (work / "talent-alpha-state.json").read_bytes()
    with tempfile.TemporaryDirectory(prefix="repeat-", dir=work) as folder:
        expected_html = Path(folder) / "expected.html"
        command(
            "render.py",
            "render",
            "--template",
            ROOT
            / "skills/talent-alpha/references/templates/overnight_card.template.html",
            "--content",
            run / "content.json",
            "--out",
            expected_html,
            "--strict",
        )
        if expected_html.read_text(encoding="utf-8") != (
            run / "overnight_card.html"
        ).read_text(encoding="utf-8"):
            raise ValueError(
                "HTML differs from deterministic rendering of the checked card"
            )
        repeated = Path(folder) / "events.json"
        command(
            "state.py",
            "dedupe",
            "--events",
            work / "fixtures/raw_events.json",
            "--state",
            work / "talent-alpha-state.json",
            "--as-of",
            "2026-09-07",
            "--out",
            repeated,
        )
        if read(repeated) != []:
            raise ValueError("repeat dedupe returned unprocessed fixture events")
    if (work / "talent-alpha-state.json").read_bytes() != before:
        raise ValueError("dedupe changed history")
    return f"acceptance consistent: {len(ids)} recorded; repeat dedupe: 0 new. Host observations require transcript review."


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workspace", type=Path, required=True)
    args = parser.parse_args()
    try:
        print(verify(args.workspace.resolve()))
    except (OSError, ValueError, KeyError, TypeError) as exc:
        parser.exit(1, f"acceptance failed: {exc}\n")


if __name__ == "__main__":
    main()
