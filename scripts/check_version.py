#!/usr/bin/env python3
"""Validate repository edition metadata. The manuscript is deliberately unversioned."""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SEMVER = re.compile(
    r"^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)"
    r"(?:-((?:0|[1-9]\d*|\d*[A-Za-z-][0-9A-Za-z-]*)"
    r"(?:\.(?:0|[1-9]\d*|\d*[A-Za-z-][0-9A-Za-z-]*))*))?"
    r"(?:\+([0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*))?$"
)

def main() -> int:
    errors: list[str] = []
    version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
    if not SEMVER.fullmatch(version):
        errors.append(f"VERSION must be a valid SemVer 2.0.0 value: {version!r}")
    changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    if f"## [{version}]" not in changelog:
        errors.append(f"CHANGELOG.md lacks a release entry for {version}")
    citation = (ROOT / "CITATION.cff").read_text(encoding="utf-8")
    if f'version: "{version}"' not in citation and f"version: '{version}'" not in citation:
        errors.append(f"CITATION.cff version differs from {version}")
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    if f"**Stable research edition:** [v{version}]" not in readme:
        errors.append("README.md stable release link does not match VERSION")
    source = (ROOT / "paper/main.tex").read_text(encoding="utf-8")
    if re.search(r"\b(?:release|repository edition|paper version)\s*:?\s*v?" + re.escape(version) + r"\b", source, re.I):
        errors.append("Do not insert repository SemVer into the manuscript")
    pdf = ROOT / "paper/cross-layer-alignment.pdf"
    if not pdf.exists() or pdf.stat().st_size < 1024 or pdf.read_bytes()[:5] != b"%PDF-":
        errors.append("Missing or invalid committed reader PDF")
    if errors:
        for error in errors:
            print(f"FAIL: {error}", file=sys.stderr)
        return 1
    print(f"PASS: SemVer {version}; changelog, citation, README, and reader PDF consistent")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
