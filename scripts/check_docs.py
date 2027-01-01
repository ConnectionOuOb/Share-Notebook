#!/usr/bin/env python3
"""Fail the build when notebook docs have broken links, zh-CN text, or leaks."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKIP_DIRS = {".git"}
TEXT_SUFFIXES = {".md", ".yml", ".yaml", ".py", ".txt", ".json"}
MD_LINK = re.compile(r"(!?\[[^\]]*\]\()([^)]+)\)")
HTML_SRC = re.compile(r"""<(?:img|a)\s[^>]*(?:src|href)=["']([^"']+)["']""", re.I)
BANNED = (
    "Connection2Peter/ConnectionNotebook",
    "docs.anaconda.com/free/anaconda/install",
)
PROMPT_MARKERS = (
    "User instruction:",
    "\u4e25\u7981\u7e41\u4f53",
    "嚴禁繁體",
)
SECRET_PATTERNS = (
    re.compile(r"ghp_[A-Za-z0-9]{20,}"),
    re.compile(r"github_pat_[A-Za-z0-9_]{20,}"),
    re.compile(r"sk-[A-Za-z0-9]{20,}"),
    re.compile(r"AKIA[0-9A-Z]{16}"),
    re.compile(r"-----BEGIN (?:RSA |OPENSSH |EC )?PRIVATE KEY-----"),
    re.compile(r"(?i)(api[_-]?key|secret|token)\s*[:=]\s*['\"][A-Za-z0-9_\-]{16,}['\"]"),
)
DETECTOR_FILES = {
    ROOT / "scripts" / "zh_cn_chars.txt",
    ROOT / "scripts" / "zh_cn_terms.txt",
}
CHECKER_FILE = ROOT / "scripts" / "check_docs.py"
INDEX_ROOTS = ("README.md", "README.zh-TW.md")


def iter_files(suffixes: set[str] | None = None) -> list[Path]:
    files: list[Path] = []
    for path in ROOT.rglob("*"):
        if not path.is_file():
            continue
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        if suffixes is not None and path.suffix.lower() not in suffixes:
            continue
        files.append(path)
    return files


def iter_markdown() -> list[Path]:
    return [path for path in iter_files({".md"}) if ".github" not in path.parts]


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


def load_zh_cn_detector() -> tuple[set[str], tuple[str, ...]]:
    chars_path = ROOT / "scripts" / "zh_cn_chars.txt"
    terms_path = ROOT / "scripts" / "zh_cn_terms.txt"
    chars: set[str] = set()
    for line in chars_path.read_text(encoding="utf-8").splitlines():
        if not line or line.startswith("#"):
            continue
        chars.update(line.strip())
    terms = tuple(
        line.strip()
        for line in terms_path.read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.startswith("#")
    )
    if len(chars) < 1000:
        raise SystemExit("zh-CN character detector is incomplete")
    if len(terms) < 50:
        raise SystemExit("zh-CN term detector is incomplete")
    return chars, terms


def markdown_links(path: Path, text: str) -> list[str]:
    found: list[str] = []
    for match in MD_LINK.finditer(text):
        found.append(match.group(2))
    for match in HTML_SRC.finditer(text):
        found.append(match.group(1))
    return found


def reachable_markdown() -> set[Path]:
    pending = [ROOT / name for name in INDEX_ROOTS]
    seen: set[Path] = set()
    while pending:
        current = pending.pop()
        resolved = current.resolve()
        if resolved in seen or not resolved.exists():
            continue
        seen.add(resolved)
        text = resolved.read_text(encoding="utf-8")
        for raw in markdown_links(resolved, text):
            target = local_target(resolved, raw)
            if target is None or not target.exists():
                continue
            if target.suffix.lower() == ".md":
                pending.append(target)
    return seen


def main() -> int:
    errors: list[str] = []
    zh_chars, zh_terms = load_zh_cn_detector()

    if (ROOT / "LICENSE").exists() or (ROOT / "LICENSE.md").exists():
        errors.append("LICENSE file must not be invented for this repository")

    markdown_files = iter_markdown()
    reachable = reachable_markdown()

    for path in markdown_files:
        if path.resolve() not in reachable:
            errors.append(f"{path.relative_to(ROOT).as_posix()}: markdown file is not linked from the index")

    referenced_images: set[Path] = set()

    for path in iter_files(TEXT_SUFFIXES):
        rel = path.relative_to(ROOT).as_posix()
        text = path.read_text(encoding="utf-8")

        if path != CHECKER_FILE:
            for banned in BANNED:
                if banned in text:
                    errors.append(f"{rel}: stale reference {banned}")

            for marker in PROMPT_MARKERS:
                if marker in text:
                    errors.append(f"{rel}: prompt text must not be committed")

        for pattern in SECRET_PATTERNS:
            if pattern.search(text):
                errors.append(f"{rel}: leaked secret or token pattern")

        if path not in DETECTOR_FILES:
            hit_chars = sorted({ch for ch in text if ch in zh_chars})
            if hit_chars:
                preview = "".join(hit_chars[:12])
                errors.append(f"{rel}: Simplified Chinese characters: {preview}")
            for term in zh_terms:
                if term in text:
                    errors.append(f"{rel}: Simplified Chinese term: {term}")
                    break

        if path.suffix.lower() != ".md":
            continue

        for raw in markdown_links(path, text):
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
            elif resolved.suffix.lower() in {".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg"}:
                referenced_images.add(resolved)

    image_suffixes = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg"}
    for image in iter_files(image_suffixes):
        if image.resolve() not in referenced_images:
            errors.append(f"{image.relative_to(ROOT).as_posix()}: image is not referenced by any note")

    if errors:
        print("docs-check failed:")
        for item in errors:
            print(f"  - {item}")
        return 1

    print(
        "docs-check passed "
        f"({len(markdown_files)} markdown files, "
        "0 broken local links, 0 Simplified Chinese hits)"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
