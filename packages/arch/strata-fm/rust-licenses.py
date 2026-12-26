#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Render cargo-about JSON. Reject unreviewed generic license fallbacks."""
import json
from pathlib import Path
import sys
import tomllib

report = json.loads(Path(sys.argv[1]).read_text())
sources = Path(sys.argv[2])
output = ["# Rust dependency licenses\n",
          "Generated from the locked native dependency graph. Bundled assets and "
          "UnRAR have separate notices in THIRD_PARTY_LICENSES.md and data/licenses/.\n"]

# Cargo-about only looks in each crate, not at the Git workspace root.
workspace_notices = {
    "git+https://github.com/anomalyco/rune?rev=13c3fb5fa7fa2832750038710c40b3d07cf7cb9c"
    "#13c3fb5fa7fa2832750038710c40b3d07cf7cb9c": sources / "Rune-LICENSE",
    "git+https://github.com/anomalyco/darkline?rev=be156f0c90627089b7357d31c599dba8fcf87c0b"
    "#be156f0c90627089b7357d31c599dba8fcf87c0b": sources / "Darkline-LICENSE-MIT",
}


def reviewed_notice(crate):
    if crate.get("source") in workspace_notices:
        return workspace_notices[crate["source"]]
    if (crate["name"], crate["version"]) == ("rquickjs-core", "0.15.0"):
        return sources / "rquickjs-LICENSE"
    if crate.get("source") is None and crate.get("manifest_path"):
        manifest = Path(crate["manifest_path"])
        if manifest.is_absolute() and manifest.is_relative_to(Path.cwd()):
            license = tomllib.loads(manifest.read_text())["package"].get("license")
            if license == {"workspace": True}:
                return Path("LICENSE")
    return None


for license in report["licenses"]:
    crates = [entry["crate"] for entry in license["used_by"]]
    output.append(f"## {license['name']}\n")
    for crate in crates:
        output.append(f"- {crate['name']} {crate['version']}\n")
    if license["source_path"] is not None:
        output.append(f"\n```text\n{license['text']}\n```\n")
        continue
    notices = {}
    for crate in crates:
        notice = reviewed_notice(crate) if license["id"] == "MIT" else None
        if notice is None:
            sys.exit(f"Unreviewed license fallback: {(crate['name'], crate['version'])}. "
                     "Add verified notices before building.")
        notices.setdefault(notice, []).append(crate["name"])
    for notice, names in notices.items():
        output.append(f"\n### {', '.join(names)}\n\n```text\n{notice.read_text()}\n```\n")

Path(sys.argv[3]).write_text("\n".join(output))
