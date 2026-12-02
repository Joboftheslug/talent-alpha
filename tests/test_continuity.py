"""Saved settings and memory are portable without arbitrary writes or data loss."""

import json
import subprocess
import sys
from pathlib import Path

import pytest
from test_targets import run as configure
from test_targets import target

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "skills/talent-alpha/scripts/continuity.py"


def cli(*args):
    return subprocess.run(
        [sys.executable, str(SCRIPT), *map(str, args)],
        capture_output=True,
        text=True,
        check=False,
    )


def saved_workspace(path):
    path.mkdir()
    assert configure(path, [target(), target("SALES-01")]).returncode == 0
    memory = {
        "schema_version": 1,
        "seen_events": {
            "filing-1": {"first_seen_at": "2026-12-02T09:00:00Z", "company": "Example"}
        },
        "last_run_at": "2026-12-02T09:00:00Z",
    }
    (path / "talent-alpha-state-ENG-01.json").write_text(json.dumps(memory))
    (path / ".env").write_text("PRIVATE=never-export")
    return memory


def export_bundle(tmp_path):
    source = tmp_path / "original"
    memory = saved_workspace(source)
    bundle = tmp_path / "history.json"
    result = cli("export", "--work-dir", source, "--out", bundle)
    assert result.returncode == 0, result.stderr
    return source, bundle, memory


def restore(
    bundle, destination, organization="Example Co", roles=("ENG-01", "SALES-01")
):
    args = [
        "restore",
        "--bundle",
        bundle,
        "--work-dir",
        destination,
        "--organization",
        organization,
    ]
    for role in roles:
        args.extend(["--role", role])
    return cli(*args)


def test_round_trip_preserves_profile_roles_and_seen_ids_without_secrets(tmp_path):
    source, bundle, memory = export_bundle(tmp_path)
    dest = tmp_path / "new session with spaces"
    result = restore(bundle, dest)
    assert result.returncode == 0, result.stderr
    assert (dest / "onepromptman-profile.md").read_bytes() == (
        source / "onepromptman-profile.md"
    ).read_bytes()
    assert json.loads((dest / "talent-alpha-state-ENG-01.json").read_text()) == memory
    assert not (dest / ".env").exists()
    assert set(json.loads(bundle.read_text())["files"]) == {
        "onepromptman-profile.md",
        "talent-alpha-targets.json",
        "talent-alpha-state-ENG-01.json",
        "talent-alpha-state-SALES-01.json",
    }
    # A missing per-role memory becomes an explicit empty state.
    assert (
        json.loads((dest / "talent-alpha-state-SALES-01.json").read_text())[
            "seen_events"
        ]
        == {}
    )


@pytest.mark.parametrize(
    "organization,roles",
    [("Someone Else", ("ENG-01", "SALES-01")), ("Example Co", ("DIFFERENT",))],
)
def test_wrong_target_is_rejected_before_any_restore(tmp_path, organization, roles):
    _, bundle, _ = export_bundle(tmp_path)
    dest = tmp_path / "restored"
    result = restore(bundle, dest, organization, roles)
    assert result.returncode != 0
    assert not dest.exists()


def test_existing_workspace_and_existing_bundle_are_not_overwritten(tmp_path):
    source, bundle, _ = export_bundle(tmp_path)
    before = bundle.read_bytes()
    assert cli("export", "--work-dir", source, "--out", bundle).returncode != 0
    assert bundle.read_bytes() == before
    destination = tmp_path / "existing"
    destination.mkdir()
    (destination / "keep.txt").write_text("KEEP")
    assert restore(bundle, destination).returncode != 0
    assert (destination / "keep.txt").read_text() == "KEEP"
    assert len(list(destination.iterdir())) == 1


@pytest.mark.parametrize(
    "bad_name",
    [
        "../outside.json",
        "C:/outside.json",
        "/outside.json",
        "memory\\outside.json",
        ".env",
        "CON",
        "trailing.",
    ],
)
def test_untrusted_bundle_cannot_write_unexpected_paths(tmp_path, bad_name):
    _, bundle, _ = export_bundle(tmp_path)
    data = json.loads(bundle.read_text())
    data["files"][bad_name] = "attacker"
    bundle.write_text(json.dumps(data))
    destination = tmp_path / "restored"
    assert restore(bundle, destination).returncode != 0
    assert not destination.exists()


def test_corrupt_memory_is_rejected_before_restore(tmp_path):
    _, bundle, _ = export_bundle(tmp_path)
    data = json.loads(bundle.read_text())
    data["files"]["talent-alpha-state-ENG-01.json"] = (
        '{"schema_version":1,"seen_events":[]}'
    )
    bundle.write_text(json.dumps(data))
    destination = tmp_path / "restored"
    assert restore(bundle, destination).returncode != 0
    assert not destination.exists()


def test_inspect_validates_and_displays_confirmable_target_identity(tmp_path):
    _, bundle, _ = export_bundle(tmp_path)
    result = cli("inspect", "--bundle", bundle)
    assert result.returncode == 0, result.stderr
    summary = json.loads(result.stdout)
    assert summary["organization"] == "Example Co"
    assert summary["roles"] == ["ENG-01", "SALES-01"]
    assert summary["role_details"][0]["title"] == "Test Engineer"


def test_external_state_path_is_not_read_or_exported(tmp_path):
    source = tmp_path / "source"
    source.mkdir()
    config = target()
    config["stateFile"] = "../private.json"
    assert configure(source, [config]).returncode == 0
    (tmp_path / "private.json").write_text('{"secret":"private"}')
    bundle = tmp_path / "export.json"
    assert cli("export", "--work-dir", source, "--out", bundle).returncode != 0
    assert not bundle.exists()


def test_export_restore_preserves_crlf_profile_and_history_bytes(tmp_path):
    source = tmp_path / "original"
    saved_workspace(source)
    paths = ("onepromptman-profile.md", "talent-alpha-state-ENG-01.json")
    for name in paths:
        path = source / name
        path.write_bytes(
            path.read_bytes().replace(b"\r\n", b"\n").replace(b"\n", b"\r\n")
        )
    bundle = tmp_path / "bundle.json"
    assert cli("export", "--work-dir", source, "--out", bundle).returncode == 0
    dest = tmp_path / "restored"
    assert restore(bundle, dest).returncode == 0
    for name in paths:
        assert (source / name).read_bytes() == (dest / name).read_bytes()


def test_export_refuses_a_linked_state_file(tmp_path):
    source = tmp_path / "source"
    saved_workspace(source)
    state = source / "talent-alpha-state-ENG-01.json"
    outside = tmp_path / "external.json"
    outside.write_bytes(state.read_bytes())
    state.unlink()
    try:
        state.symlink_to(outside)
    except OSError:
        pytest.skip("OS does not permit symlink creation")
    bundle = tmp_path / "export.json"
    result = cli("export", "--work-dir", source, "--out", bundle)
    assert result.returncode != 0
    assert "symlink" in result.stderr
    assert not bundle.exists()


def test_organization_parentheses_are_preserved_in_bundle_identity(tmp_path):
    source = tmp_path / "source"
    source.mkdir()
    config = target()
    config["companyName"] = "Example (UK) Ltd"
    (source / "onepromptman-profile.md").write_text(
        "## Organization\nname: Example (UK) Ltd (stated by user)\n"
    )
    assert configure(source, [config]).returncode == 0
    bundle = tmp_path / "export.json"
    result = cli("export", "--work-dir", source, "--out", bundle)
    assert result.returncode == 0, result.stderr
    assert json.loads(bundle.read_text())["organization"] == "Example (UK) Ltd"


@pytest.mark.parametrize(
    "state_name",
    [
        "talent-alpha-n8n-config.json",
        "talent-alpha-n8n-config-SALES-01.json",
        "./TALENT-ALPHA-N8N-CONFIG-eng-01.JSON",
    ],
)
def test_restore_rejects_state_aliases_of_generated_configs(tmp_path, state_name):
    _, bundle, _ = export_bundle(tmp_path)
    data = json.loads(bundle.read_text())
    registry = json.loads(data["files"]["talent-alpha-targets.json"])
    registry["targets"][0]["stateFile"] = state_name
    data["files"]["talent-alpha-targets.json"] = json.dumps(registry)
    data["files"]["onepromptman-profile.md"] = data["files"][
        "onepromptman-profile.md"
    ].replace("state_file: talent-alpha-state-ENG-01.json", "state_file: " + state_name)
    data["files"][state_name] = data["files"].pop("talent-alpha-state-ENG-01.json")
    bundle.write_text(json.dumps(data))
    destination = tmp_path / "restored"
    result = restore(bundle, destination)
    assert result.returncode != 0
    assert not destination.exists()


@pytest.mark.parametrize(
    "state_name",
    [
        "talent-alpha-n8n-config.json",
        "talent-alpha-n8n-config-SALES-01.json",
        "TALENT-ALPHA-N8N-CONFIG-eng-01.JSON",
    ],
)
def test_activation_rejects_generated_config_state_alias_before_writes(
    tmp_path, state_name
):
    source = tmp_path / "source"
    saved_workspace(source)
    profile = source / "onepromptman-profile.md"
    before = profile.read_bytes()
    history = source / state_name
    history.write_text('{"schema_version":1,"seen_events":{},"last_run_at":null}')
    preserved = history.read_bytes()
    configs = [target(), target("SALES-01")]
    configs[0]["stateFile"] = state_name
    result = configure(source, configs)
    assert result.returncode != 0
    assert profile.read_bytes() == before
    assert history.read_bytes() == preserved
