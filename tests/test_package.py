"""Exercise the distributable package rather than checking instruction wording."""

import json
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PACKAGER = ROOT / "tools/package_plugin.py"


def build(destination, source=ROOT):
    return subprocess.run(
        [
            sys.executable,
            str(PACKAGER),
            "--source",
            str(source),
            "--out",
            str(destination),
        ],
        capture_output=True,
        text=True,
        check=False,
    )


def extracted(tmp_path):
    archive = tmp_path / "plugin.zip"
    result = build(archive)
    assert result.returncode == 0, result.stderr
    destination = tmp_path / "installed plugin with spaces"
    with zipfile.ZipFile(archive) as package:
        package.extractall(destination)
    return destination


def test_openai_package_excludes_legacy_provider_instructions(tmp_path):
    installed = extracted(tmp_path)
    assert not (installed / "docs/setup.md").exists()
    assert not (installed / "docs/sourcing-handoff.md").exists()
    assert not (installed / "n8n").exists()
    manifest = json.loads((installed / "plugin.json").read_text(encoding="utf-8"))
    assert manifest["name"] == "talent-alpha"
    for skill in ("talent-alpha", "talent-alpha-setup"):
        assert (installed / "skills" / skill / "SKILL.md").is_file()
    assert (installed / "evals/fixtures/onepromptman-profile.md").is_file()


def test_archive_runs_the_real_demo_without_checkout_or_private_data(tmp_path):
    installed = extracted(tmp_path)
    assert (installed / "plugin.json").is_file()
    assert not (installed / ".git").exists()
    assert not (installed / ".claude-plugin").exists()
    assert not (installed / ".venv").exists()
    assert not (installed / "scratch").exists()
    assert not (installed / "n8n").exists()
    output = tmp_path / "demo output"
    result = subprocess.run(
        [sys.executable, str(installed / "tools/demo.py"), "--out", str(output)],
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stdout + result.stderr
    card = json.loads((output / "content.json").read_text(encoding="utf-8"))
    assert len(card["candidates"]) == 5
    assert (output / "card.html").stat().st_size > 1000


def test_package_rejects_missing_role_brief_before_writing_zip(tmp_path):
    installed = extracted(tmp_path)
    (installed / "agents/skeptic.md").unlink()
    output = tmp_path / "bad.zip"
    result = build(output, installed)
    assert result.returncode != 0
    assert not output.exists()
    assert "skeptic" in result.stderr


def test_invalid_portable_schema_is_not_packaged(tmp_path):
    installed = extracted(tmp_path)
    path = installed / "plugin.json"
    manifest = json.loads(path.read_text())
    manifest["$schema"] = "invalid"
    path.write_text(json.dumps(manifest))
    output = tmp_path / "invalid.zip"
    result = build(output, installed)
    assert result.returncode != 0
    assert not output.exists()


def test_private_runtime_files_are_never_included_and_zip_is_not_replaced(tmp_path):
    installed = extracted(tmp_path)
    (installed / ".env").write_text("SECRET")
    (installed / "talent-alpha-targets.json").write_text('{"private":"data"}')
    (installed / "skills/talent-alpha/__pycache__").mkdir()
    (installed / "skills/talent-alpha/__pycache__/private.pyc").write_bytes(b"PRIVATE")
    output = tmp_path / "clean.zip"
    result = build(output, installed)
    assert result.returncode == 0, result.stderr
    with zipfile.ZipFile(output) as archive:
        assert ".env" not in archive.namelist()
        assert "talent-alpha-targets.json" not in archive.namelist()
        assert not any("__pycache__" in n for n in archive.namelist())
    original = output.read_bytes()
    assert build(output, installed).returncode != 0
    assert output.read_bytes() == original


def test_package_requires_the_host_runtime_reference(tmp_path):
    installed = extracted(tmp_path)
    (installed / "skills/talent-alpha/references/OPENAI_RUNTIME.md").unlink()
    result = build(tmp_path / "incomplete.zip", installed)
    assert result.returncode != 0
    assert "OPENAI_RUNTIME" in result.stderr


def test_packaged_capability_check_resolves_resources_and_external_storage(tmp_path):
    installed = extracted(tmp_path)
    source = tmp_path / "capabilities.json"
    source.write_text(
        json.dumps(
            {
                "host": "package test",
                "web_search": False,
                "independent_agents": True,
                "persistence": "session",
            }
        )
    )
    result = subprocess.run(
        [
            sys.executable,
            str(installed / "skills/talent-alpha/scripts/runtime.py"),
            "check",
            "--work-dir",
            str(tmp_path / "workspace"),
            "--capabilities",
            str(source),
            "--mode",
            "fixture",
        ],
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stdout + result.stderr
    assert Path(json.loads(result.stdout)["plugin_root"]) == installed


def test_unknown_files_are_excluded_even_inside_distributed_directories(tmp_path):
    installed = extracted(tmp_path)
    for name in (
        "skills/talent-alpha/history.json",
        "docs/recruiting-notes.md",
        "evals/fixtures/private.json",
    ):
        (installed / name).write_text("PRIVATE")
    output = tmp_path / "clean-extra.zip"
    assert build(output, installed).returncode == 0
    with zipfile.ZipFile(output) as package:
        assert not any(
            name in package.namelist()
            for name in (
                "skills/talent-alpha/history.json",
                "docs/recruiting-notes.md",
                "evals/fixtures/private.json",
            )
        )


def test_missing_demo_fixture_fails_before_archive_creation(tmp_path):
    installed = extracted(tmp_path)
    (installed / "tests/fixtures/card-accuracy/shortlist.json").unlink()
    output = tmp_path / "missing-fixture.zip"
    assert build(output, installed).returncode != 0
    assert not output.exists()


def test_concurrent_archive_creation_does_not_delete_the_other_file(
    tmp_path, monkeypatch
):
    import importlib.util

    import pytest

    spec = importlib.util.spec_from_file_location("packager", PACKAGER)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    output = tmp_path / "race.zip"
    original_exists = Path.exists
    raced = False

    def concurrent_exists(path):
        nonlocal raced
        if path == output and not raced:
            raced = True
            output.write_bytes(b"OTHER WRITER")
            return False
        return original_exists(path)

    monkeypatch.setattr(Path, "exists", concurrent_exists)
    with pytest.raises(FileExistsError):
        module.build(ROOT, output)
    assert output.read_bytes() == b"OTHER WRITER"


def test_continuity_export_cannot_write_into_installed_package(tmp_path):
    from test_continuity import saved_workspace

    installed = extracted(tmp_path)
    work = tmp_path / "settings"
    saved_workspace(work)
    output = installed / "skills/talent-alpha/history.json"
    result = subprocess.run(
        [
            sys.executable,
            str(installed / "skills/talent-alpha/scripts/continuity.py"),
            "export",
            "--work-dir",
            str(work),
            "--out",
            str(output),
        ],
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode != 0
    assert "installed plugin" in result.stderr
    assert not output.exists()


def test_runtime_blocks_missing_validation_dependency(tmp_path):
    installed = extracted(tmp_path)
    (installed / "skills/talent-alpha/scripts/validate_card.py").unlink()
    source = tmp_path / "capabilities.json"
    source.write_text(
        json.dumps(
            {
                "host": "package test",
                "web_search": True,
                "independent_agents": True,
                "persistence": "durable",
            }
        )
    )
    result = subprocess.run(
        [
            sys.executable,
            str(installed / "skills/talent-alpha/scripts/runtime.py"),
            "check",
            "--work-dir",
            str(tmp_path / "workspace"),
            "--capabilities",
            str(source),
        ],
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode != 0
    assert "validate_card.py" in result.stdout
