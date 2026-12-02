"""The runtime gate reports missing real host capabilities and safe storage."""

import json
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "skills/talent-alpha/scripts/runtime.py"


def check(tmp_path, *, mode="live", workspace=None, **overrides):
    capabilities = {
        "host": "Codex test",
        "web_search": True,
        "independent_agents": True,
        "persistence": "session",
        "model_ids": [],
    }
    capabilities.update(overrides)
    source = tmp_path / "capabilities.json"
    source.write_text(json.dumps(capabilities), encoding="utf-8")
    return subprocess.run(
        [
            sys.executable,
            str(SCRIPT),
            "check",
            "--work-dir",
            str(workspace or tmp_path / "working folder"),
            "--capabilities",
            str(source),
            "--mode",
            mode,
        ],
        capture_output=True,
        text=True,
        check=False,
    )


def test_reports_resources_and_export_route_using_actual_python(tmp_path):
    result = check(tmp_path)
    assert result.returncode == 0, result.stderr
    report = json.loads(result.stdout)
    assert report["status"] == "READY"
    assert Path(report["python"]).resolve() == Path(sys.executable).resolve()
    assert Path(report["plugin_root"]) == ROOT
    assert report["continuity"] == "export_restore"
    assert Path(report["work_dir"]).is_dir()


@pytest.mark.parametrize("flag", ["web_search", "independent_agents"])
def test_missing_live_capability_is_blocked_without_workspace_write(tmp_path, flag):
    result = check(tmp_path, **{flag: False})
    assert result.returncode == 1
    report = json.loads(result.stdout)
    assert report["status"] == "BLOCKED"
    assert flag in " ".join(report["blockers"])
    assert not (tmp_path / "working folder").exists()


def test_fixture_needs_agents_but_no_search(tmp_path):
    result = check(tmp_path, mode="fixture", web_search=False)
    assert result.returncode == 0, result.stderr
    result = check(tmp_path, mode="fixture", web_search=False, independent_agents=False)
    assert result.returncode == 1


def test_setup_can_use_local_storage_without_search_or_agents(tmp_path):
    result = check(tmp_path, mode="setup", web_search=False, independent_agents=False)
    assert result.returncode == 0, result.stderr
    assert json.loads(result.stdout)["live_scan_ready"] is False


def test_rejects_strings_that_pretend_to_be_capability_booleans(tmp_path):
    result = check(tmp_path, web_search="false")
    assert result.returncode == 1
    assert "boolean" in result.stdout


def test_cannot_write_runtime_data_into_installed_skills(tmp_path):
    result = check(tmp_path, workspace=ROOT / "skills/runtime-data")
    assert result.returncode == 1
    assert "installed" in result.stdout
    assert not (ROOT / "skills/runtime-data").exists()


def test_non_directory_storage_is_blocked_without_traceback(tmp_path):
    destination = tmp_path / "not-a-directory"
    destination.write_text("KEEP")
    result = check(tmp_path, workspace=destination)
    assert result.returncode == 1
    assert json.loads(result.stdout)["status"] == "BLOCKED"
    assert "Traceback" not in result.stderr
    assert destination.read_text() == "KEEP"
