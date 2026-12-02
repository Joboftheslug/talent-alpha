"""Portable release identity stays consistent."""

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_versions_agree_across_portable_manifest_module_and_readme():
    plugin = json.loads((ROOT / "plugin.json").read_text(encoding="utf-8"))
    module = re.search(
        r"^version: (\S+)$",
        (ROOT / "MODULE.yaml").read_text(encoding="utf-8"),
        re.MULTILINE,
    )
    badge = re.search(
        r"badge/version-([0-9.]+)-", (ROOT / "README.md").read_text(encoding="utf-8")
    )
    assert module and badge
    assert plugin["version"] == module[1] == badge[1]
