"""Delivery retries verify unchanged artifacts without touching research/history."""

import json
import subprocess
import sys
from pathlib import Path

import pytest
from test_continuity import export_bundle

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "skills/talent-alpha/scripts/delivery.py"


def cli(*args):
    return subprocess.run(
        [sys.executable, str(SCRIPT), *map(str, args)],
        capture_output=True,
        text=True,
        check=False,
    )


def prepare(tmp_path, card=True):
    source, bundle, _ = export_bundle(tmp_path)
    html = tmp_path / "card.html"
    html.write_bytes((ROOT / "samples/01_Overnight_Card_SAMPLE.html").read_bytes())
    manifest = tmp_path / "delivery.json"
    args = ["prepare", "--bundle", bundle, "--out", manifest]
    if card:
        args.extend(["--card", html])
    result = cli(*args)
    assert result.returncode == 0, result.stderr
    return source, bundle, html, manifest


def check(tmp_path, manifest, observations):
    path = tmp_path / "observations.json"
    path.write_text(json.dumps(observations))
    return cli("check", "--manifest", manifest, "--observations", path)


def test_failed_transfer_retry_preserves_artifacts_and_history(tmp_path):
    source, bundle, card, manifest = prepare(tmp_path)
    files = [
        card,
        bundle,
        manifest,
        *source.glob("*.json"),
        source / "onepromptman-profile.md",
    ]
    before = {str(p): p.read_bytes() for p in files}
    result = check(
        tmp_path,
        manifest,
        {
            "card": {"status": "preview_available", "location": "chat artifact"},
            "settings": {
                "status": "failed",
                "detail": "Host authentication unavailable",
            },
        },
    )
    assert result.returncode == 0, result.stderr
    report = json.loads(result.stdout)
    assert report["status"] == "PARTIAL"
    assert report["settings_saved"] is False
    assert report["retry_files"] == [str(bundle.resolve())]
    assert report["artifacts"]["card"]["status"] == "preview_available"
    retry = check(
        tmp_path,
        manifest,
        {
            "card": {"status": "preview_available", "location": "chat artifact"},
            "settings": {"status": "download_available", "location": "chat attachment"},
        },
    )
    assert retry.returncode == 0, retry.stderr
    retry_report = json.loads(retry.stdout)
    assert retry_report["status"] == "DELIVERED"
    assert retry_report["settings_saved"] is False
    assert {str(p): p.read_bytes() for p in files} == before


def test_setup_only_saved_requires_explicit_confirmation(tmp_path):
    _, _, _, manifest = prepare(tmp_path, card=False)
    result = check(
        tmp_path,
        manifest,
        {"settings": {"status": "saved", "location": "user download"}},
    )
    assert result.returncode == 1
    assert "confirmation" in result.stderr
    result = check(
        tmp_path,
        manifest,
        {
            "settings": {
                "status": "saved",
                "location": "user download",
                "confirmation": "User confirmed file saved",
            }
        },
    )
    assert result.returncode == 0, result.stderr
    assert json.loads(result.stdout)["settings_saved"] is True


@pytest.mark.parametrize("change", ["changed", "missing"])
def test_changed_or_missing_artifact_blocks_retry(tmp_path, change):
    _, bundle, _, manifest = prepare(tmp_path)
    if change == "changed":
        bundle.write_text("changed")
    else:
        bundle.unlink()
    result = check(tmp_path, manifest, {})
    assert result.returncode == 1
    assert "artifact" in result.stderr.lower()


def test_prepare_never_overwrites_existing_files(tmp_path):
    _, bundle, card, _ = prepare(tmp_path)
    before = bundle.read_bytes()
    result = cli("prepare", "--bundle", bundle, "--card", card, "--out", bundle)
    assert result.returncode == 1
    assert bundle.read_bytes() == before


@pytest.mark.parametrize(
    "observation",
    [
        {"settings": {"status": "preview_available", "location": "preview"}},
        {"settings": {"status": "download_available"}},
        {"settings": {"status": "probably_saved"}},
        {"unknown": {"status": "saved"}},
    ],
)
def test_unsupported_or_unverifiable_success_is_rejected(tmp_path, observation):
    _, _, _, manifest = prepare(tmp_path, card=False)
    result = check(tmp_path, manifest, observation)
    assert result.returncode == 1
    assert "Traceback" not in result.stderr


@pytest.mark.parametrize(
    "kind", ["same_file", "json_named_html", "existing_manifest_alias"]
)
def test_settings_cannot_be_mistaken_for_the_public_card(tmp_path, kind):
    _, bundle, card, manifest = prepare(tmp_path)
    if kind == "same_file":
        result = cli(
            "prepare",
            "--bundle",
            bundle,
            "--card",
            bundle,
            "--out",
            tmp_path / "another.json",
        )
    elif kind == "json_named_html":
        card.write_bytes(bundle.read_bytes())
        result = cli(
            "prepare",
            "--bundle",
            bundle,
            "--card",
            card,
            "--out",
            tmp_path / "another.json",
        )
    else:
        data = json.loads(manifest.read_text())
        data["artifacts"]["card"] = data["artifacts"]["settings"]
        manifest.write_text(json.dumps(data))
        result = check(tmp_path, manifest, {})
    assert result.returncode == 1
    assert "card" in result.stderr.lower()
    assert "Traceback" not in result.stderr
