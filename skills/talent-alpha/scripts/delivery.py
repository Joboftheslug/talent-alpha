"""Preserve artifact identities and check observed delivery without rerunning a scan.

The host supplies delivery observations. This verifies local bytes and observation
consistency; it cannot independently authenticate a remote upload or user download.
"""

import argparse
import hashlib
import json
import sys
from pathlib import Path

from continuity import validate
from runtime import working_path

STATUSES = {"local_only", "preview_available", "download_available", "saved", "failed"}


def read(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def artifact(path):
    path = Path(path).resolve(strict=True)
    data = path.read_bytes()
    if not data:
        raise ValueError(f"empty artifact: {path}")
    return {"path": str(path), "sha256": hashlib.sha256(data).hexdigest()}


def check_card_file(card, bundle):
    card = Path(card)
    if card.samefile(bundle):
        raise ValueError("card must be separate from the private settings bundle")
    text = card.read_text(encoding="utf-8")
    if (
        card.suffix.lower() not in {".html", ".htm"}
        or not text.lstrip().lower().startswith("<!doctype html>")
        or 'id="scanner-report"' not in text
        or 'data-slot="run-date"' not in text
        or 'data-slot="run-id"' not in text
        or "</html>" not in text.lower()
    ):
        raise ValueError("card must be a rendered Talent Alpha HTML document")


def prepare(bundle, card, output):
    validate(read(bundle))
    artifacts = {"settings": artifact(bundle)}
    if card:
        check_card_file(card, bundle)
        artifacts["card"] = artifact(card)
    output = working_path(output)
    if output.exists() or output.is_symlink():
        raise ValueError("manifest already exists; reuse it for retries")
    manifest = {"schema_version": 1, "artifacts": artifacts}
    # Exclusive creation also protects input files, symlinks and concurrent writers.
    with output.open("x", encoding="utf-8") as stream:
        json.dump(manifest, stream, indent=2)
        stream.write("\n")
    return manifest


def check(manifest, observations):
    if not isinstance(manifest, dict) or manifest.get("schema_version") != 1:
        raise ValueError("unsupported delivery manifest")
    artifacts = manifest.get("artifacts")
    if not isinstance(artifacts, dict) or set(artifacts) not in (
        {"settings"},
        {"settings", "card"},
    ):
        raise ValueError("delivery requires settings and an optional card")
    if not isinstance(observations, dict) or not set(observations) <= set(artifacts):
        raise ValueError("observations must name only manifest artifacts")
    result = {}
    retry_files = []
    for name, original in artifacts.items():
        if not isinstance(original, dict) or set(original) != {"path", "sha256"}:
            raise ValueError(f"invalid artifact entry: {name}")
        if (
            not isinstance(original["path"], str)
            or not Path(original["path"]).is_absolute()
        ):
            raise ValueError(f"artifact path must be absolute: {name}")
        try:
            current = artifact(original["path"])
        except OSError as exc:
            raise ValueError(f"artifact unavailable: {name}: {exc}") from exc
        if current != original:
            raise ValueError(
                f"artifact changed since preparation: {name}; do not retry altered files"
            )
        observation = observations.get(name, {"status": "local_only"})
        if not isinstance(observation, dict) or set(observation) - {
            "status",
            "location",
            "detail",
            "confirmation",
        }:
            raise ValueError(f"invalid delivery observation: {name}")
        status = observation.get("status")
        if not isinstance(status, str) or status not in STATUSES:
            raise ValueError(f"unsupported delivery status: {name}")
        for field in ("location", "detail", "confirmation"):
            if field in observation and not isinstance(observation[field], str):
                raise ValueError(f"{field} must be text: {name}")
        if name == "settings" and status == "preview_available":
            raise ValueError("a settings preview is not a usable continuity download")
        if (
            status in {"preview_available", "download_available", "saved"}
            and not observation.get("location", "").strip()
        ):
            raise ValueError(f"successful delivery needs an observed location: {name}")
        if status == "saved" and not observation.get("confirmation", "").strip():
            raise ValueError(
                "saved requires explicit user or successful durable-storage confirmation"
            )
        if status == "failed" and not observation.get("detail", "").strip():
            raise ValueError("failed delivery requires a reason")
        result[name] = {**current, **observation}
        if status in {"local_only", "failed"}:
            retry_files.append(current["path"])
    validate(read(result["settings"]["path"]))
    if "card" in result:
        check_card_file(result["card"]["path"], result["settings"]["path"])
    return {
        "status": "PARTIAL" if retry_files else "DELIVERED",
        "artifacts": result,
        "settings_saved": result["settings"]["status"] == "saved",
        "retry_files": retry_files,
        "observation_source": "host/user report; remote delivery is not authenticated by this checker",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    prep = commands.add_parser("prepare")
    prep.add_argument("--bundle", type=Path, required=True)
    prep.add_argument("--card", type=Path)
    prep.add_argument("--out", type=Path, required=True)
    inspect = commands.add_parser("check")
    inspect.add_argument("--manifest", type=Path, required=True)
    inspect.add_argument("--observations", type=Path, required=True)
    args = parser.parse_args()
    try:
        if args.command == "prepare":
            report = prepare(args.bundle, args.card, args.out)
        else:
            report = check(read(args.manifest), read(args.observations))
    except (OSError, ValueError, TypeError, KeyError) as exc:
        parser.exit(1, f"delivery check failed: {exc}\n")
    print(json.dumps(report, indent=2))
    return 0  # Valid report, not proof that every delivery succeeded. Read status.


if __name__ == "__main__":
    sys.exit(main())
