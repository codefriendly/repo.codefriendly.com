#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 CodeFriendly
# SPDX-License-Identifier: MIT
"""Check the public license report and its fail-closed fallback policy."""
import json
from pathlib import Path
import subprocess
import tempfile

renderer = Path(__file__).resolve().parents[2] / "packages/arch/strata-fm/rust-licenses.py"
with tempfile.TemporaryDirectory() as directory:
    root = Path(directory)
    (root / "rquickjs-LICENSE").write_text("Copyright DelSkayn.\nPermission grant.\n")
    (root / "Rune-LICENSE").write_text("Copyright 2026 Anomaly.\nPermission grant.\n")
    rune_rev = "13c3fb5fa7fa2832750038710c40b3d07cf7cb9c"
    rune_source = f"git+https://github.com/anomalyco/rune?rev={rune_rev}#{rune_rev}"
    report = {"licenses": [
        {"name": "MIT License", "id": "MIT", "source_path": "LICENSE",
         "text": "Copyright (c) 2024 Original Author\nPermission notice.",
         "used_by": [{"crate": {"name": "example", "version": "2.0.0"}}]},
        {"name": "MIT License", "id": "MIT", "source_path": None,
         "text": "MIT License\n\nCopyright (c) <year> <copyright holders>\n\nPermission grant.",
         "used_by": [
             {"crate": {"name": "rquickjs-core", "version": "0.15.0"}},
             {"crate": {"name": "rune", "version": "0.0.1", "source": rune_source}},
         ]},
    ]}

    def render():
        (root / "input.json").write_text(json.dumps(report))
        (root / "output.md").unlink(missing_ok=True)
        return subprocess.run(["python3", str(renderer), str(root / "input.json"),
                               str(root), str(root / "output.md")],
                              capture_output=True, text=True)

    result = render()
    assert result.returncode == 0, result.stderr
    output = (root / "output.md").read_text()
    assert "example 2.0.0" in output and "rquickjs-core 0.15.0" in output
    assert "Copyright (c) 2024 Original Author\nPermission notice." in output
    assert "Copyright DelSkayn." in output and "Copyright 2026 Anomaly." in output
    assert "Permission grant." in output and "<copyright holders>" not in output

    # Unknown crates, new exception versions and changed Git revisions must fail.
    for crate in [
        {"name": "new-dependency", "version": "1.0.3"},
        {"name": "rquickjs-core", "version": "0.15.1"},
        {"name": "rune", "version": "0.0.1", "source": rune_source + "bad"},
    ]:
        report["licenses"][1]["used_by"][0]["crate"] = crate
        result = render()
        assert result.returncode != 0 and "Unreviewed license fallback" in result.stderr
        assert not (root / "output.md").exists()

print("Strata license report checks passed.")
