"""Check a frozen run's observed orchestration and durable outputs.

Observation records are supplied by a human/orchestrator from the host transcript.
This checks their consistency, not the authenticity of remote execution.
"""

import argparse
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "skills/talent-alpha/scripts"


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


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
