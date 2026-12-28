#!/usr/bin/env python3
"""Audit public portfolio documentation for disallowed branding and typography."""

from __future__ import annotations

import re
import subprocess
import sys
import tempfile
import unicodedata
from pathlib import Path

REPOSITORIES = [
    "lab1-nis2-dora-risk-management",
    "lab2-multiframework-cloud-landing-zone",
    "lab3-detection-response-reporting",
    "lab4-secure-devsecops-pipeline",
    "lab5-zero-trust-iam",
    "lab6-threat-intelligence-pipeline",
    "lab7-iso27001-lead-auditor",
    "lab8-vulnerability-management",
    "lab9-togaf-enterprise-architecture",
    "lab10-cyber-diplomacy-attribution",
    "lab11-ot-ics-security-architecture",
    "lab12-international-governance-expansion",
    "lab13-data-privacy-governance",
    "lab14-it-governance-program-management",
    "lab15-algorithmic-governance",
    "lab16-cloud-security-posture",
    "lab17-software-supply-chain-security",
    "lab18-crisis-management",
    "lab19-ma-corporate-development",
    "lab20-geopolitical-country-risk",
]

INFO_SUFFIXES = {".md", ".mdx", ".rst", ".txt", ".adoc", ".html", ".yml", ".yaml"}
FORBIDDEN_ACRONYMS = re.compile(r"\b(?:AI|IA)\b")
FORBIDDEN_TERMS = re.compile(
    r"\b(?:artificial intelligence|machine learning|deep learning|"
    r"generative AI|large language models?|LLM|ChatGPT|OpenAI|Copilot|"
    r"neural networks?)\b",
    re.IGNORECASE,
)
TYPOGRAPHIC_DASHES = re.compile("[\\u2010-\\u2015\\u2212]")
PICTOGRAPH_RANGES = re.compile(
    "[\\U0001F000-\\U0001FAFF\\U00002600-\\U000027BF"
    "\\U0001FC00-\\U0001FFFF]"
)
DECORATIVE_SEPARATORS = re.compile("[\\u00B7\\u2022]")


def clone_repositories(destination: Path) -> list[tuple[str, Path]]:
    sources = [("profile", Path.cwd())]
    for name in REPOSITORIES:
        target = destination / name
        url = f"https://github.com/tr-yann/{name}.git"
        result = subprocess.run(
            ["git", "clone", "--depth", "1", url, str(target)],
            text=True,
            capture_output=True,
            check=False,
        )
        if result.returncode:
            print(f"ERROR: unable to clone {name}: {result.stderr.strip()}")
            raise SystemExit(2)
        sources.append((name, target))
    return sources


def scan_file(repository: str, root: Path, path: Path) -> list[str]:
    try:
        content = path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return [f"{repository}/{path.relative_to(root)}: invalid UTF-8"]
    errors = []
    relative = path.relative_to(root)
    content = content.lstrip("\ufeff")
    for line_number, line in enumerate(content.splitlines(), start=1):
        if FORBIDDEN_ACRONYMS.search(line) or FORBIDDEN_TERMS.search(line):
            errors.append(f"{repository}/{relative}:{line_number}: prohibited terminology")
        if TYPOGRAPHIC_DASHES.search(line):
            errors.append(f"{repository}/{relative}:{line_number}: typographic dash")
        if PICTOGRAPH_RANGES.search(line):
            errors.append(f"{repository}/{relative}:{line_number}: pictographic symbol")
        if DECORATIVE_SEPARATORS.search(line):
            errors.append(f"{repository}/{relative}:{line_number}: decorative separator")
        if any(ord(char) > 127 and (unicodedata.category(char).startswith("S") or unicodedata.category(char) == "Cf") for char in line):
            errors.append(f"{repository}/{relative}:{line_number}: non-ASCII symbol or format control")
    return errors


def main() -> int:
    errors: list[str] = []
    with tempfile.TemporaryDirectory(prefix="portfolio-content-audit-") as temp:
        sources = clone_repositories(Path(temp))
        scanned = 0
        for repository, root in sources:
            for path in root.rglob("*"):
                if not path.is_file() or path.suffix.lower() not in INFO_SUFFIXES:
                    continue
                if any(part in {".git", ".venv", "venv", "node_modules"} for part in path.parts):
                    continue
                scanned += 1
                errors.extend(scan_file(repository, root, path))

    print(f"Scanned {scanned} informational files across the profile and 20 laboratories.")
    if errors:
        print("\n".join(errors))
        print(f"\nFAILED: {len(errors)} content-policy finding(s).")
        return 1
    print("PASSED: no prohibited terminology, typographic dashes, pictographic symbols, decorative separators or non-ASCII symbols found.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
