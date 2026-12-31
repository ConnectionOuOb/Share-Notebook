#!/usr/bin/env python3
"""Fail the build when notebook docs have broken local links or leftover hazards."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKIP_DIRS = {".git", ".github"}
MD_LINK = re.compile(r"(!?\[[^\]]*\]\()([^)]+)\)")
HTML_SRC = re.compile(r"""<(?:img|a)\s[^>]*(?:src|href)=["']([^"']+)["']""", re.I)
BANNED = (
    "Connection2Peter/ConnectionNotebook",
    "docs.anaconda.com/free/anaconda/install",
)
PROMPT_MARKERS = (
    "User instruction:",
    "严禁繁体",
    "嚴禁繁體",
)


def iter_markdown() -> list[Path]:
    files: list[Path] = []
    for path in ROOT.rglob("*.md"):
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        files.append(path)
    return files


def is_external(target: str) -> bool:
    return target.startswith(("http://", "https://", "mailto:", "#"))


def local_target(source: Path, raw: str) -> Path | None:
    target = raw.strip().split()[0].strip("<>")
    if not target or is_external(target):
        return None
    target = target.split("#", 1)[0]
    if not target:
        return None
    return (source.parent / target).resolve()


def main() -> int:
    errors: list[str] = []

    if (ROOT / "LICENSE").exists() or (ROOT / "LICENSE.md").exists():
        errors.append("LICENSE file must not be invented for this repository")

    for path in iter_markdown():
        text = path.read_text(encoding="utf-8")
        rel = path.relative_to(ROOT).as_posix()

        for banned in BANNED:
            if banned in text:
                errors.append(f"{rel}: stale reference {banned}")

        for marker in PROMPT_MARKERS:
            if marker in text:
                errors.append(f"{rel}: prompt text must not be committed")

        for match in list(MD_LINK.finditer(text)) + list(HTML_SRC.finditer(text)):
            raw = match.group(2) if match.re is MD_LINK else match.group(1)
            resolved = local_target(path, raw)
            if resolved is None:
                continue
            try:
                resolved.relative_to(ROOT)
            except ValueError:
                errors.append(f"{rel}: link escapes repository: {raw}")
                continue
            if not resolved.exists():
                errors.append(f"{rel}: missing local target {raw}")

    if errors:
        print("docs-check failed:")
        for item in errors:
            print(f"  - {item}")
        return 1

    print(f"docs-check passed ({len(iter_markdown())} markdown files)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
