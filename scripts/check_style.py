#!/usr/bin/env python3
"""Check the playbook's house style: British spelling and no em dashes.

Run from the repository root:

    python3 scripts/check_style.py

It reads README.md, playbook.md, worked-example.md and the project dossier
(docs/dossier/dossier.md) and prints one line
per problem (file, line, what was found, what to use instead). It exits 1
if it finds anything, 0 if not. PROGRESS.md and CHANGELOG.md are left out
because they quote old wording on purpose.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

DOCS = ("README.md", "playbook.md", "worked-example.md", "docs/dossier/dossier.md")

# American -ize/-yze spellings and their British forms. Only stems that
# appear, or are likely to appear, in this playbook. Each stem matches
# with any ending (organize, organized, organization, organizational...).
AMERICAN_STEMS = {
    "organiz": "organis",
    "realiz": "realis",
    "internaliz": "internalis",
    "prioritiz": "prioritis",
    "normaliz": "normalis",
    "standardiz": "standardis",
    "optimiz": "optimis",
    "summariz": "summaris",
    "categoriz": "categoris",
    "recogniz": "recognis",
    "authoriz": "authoris",
    "centraliz": "centralis",
    "utiliz": "utilis",
    "minimiz": "minimis",
    "maximiz": "maximis",
    "customiz": "customis",
    "synchroniz": "synchronis",
    "operationaliz": "operationalis",
    "digitiz": "digitis",
    "emphasiz": "emphasis",
    "analyz": "analys",
}

AMERICAN_WORDS = {
    "behavior": "behaviour",
    "behaviors": "behaviours",
    "color": "colour",
    "colors": "colours",
    "labeled": "labelled",
    "labeling": "labelling",
    "modeling": "modelling",
    "modeled": "modelled",
    "catalog": "catalogue",
    "catalogs": "catalogues",
    "center": "centre",
    "centers": "centres",
    "favor": "favour",
    "favorable": "favourable",
    "defense": "defence",
}

STEM_RE = re.compile(
    r"\b(" + "|".join(sorted(AMERICAN_STEMS, key=len, reverse=True)) + r")[a-z]*",
    re.IGNORECASE,
)
WORD_RE = re.compile(r"\b(" + "|".join(AMERICAN_WORDS) + r")\b", re.IGNORECASE)

# An HTML comment (invisible once rendered) that exempts the next fenced block.
SKIP_MARKER = "<!-- check_style: skip-next-block -->"


def _match_case(original: str, replacement: str) -> str:
    return replacement.capitalize() if original[:1].isupper() else replacement


def check_text(text: str) -> list[tuple[int, str]]:
    """Return (line number, message) for every style problem in text.

    Fenced blocks are checked too: the Mermaid labels and the quoted
    process sheet are read as prose. The one exception is a fenced block
    whose opening fence comes straight after a line holding SKIP_MARKER,
    for quoting this checker's own output, which names the American
    spellings it found.
    """
    problems: list[tuple[int, str]] = []
    skipping = False
    previous = ""
    for number, line in enumerate(text.splitlines(), start=1):
        if skipping:
            if line.startswith("```"):
                skipping = False
            previous = line
            continue
        if line.startswith("```") and SKIP_MARKER in previous:
            skipping = True
            previous = line
            continue
        previous = line
        for _ in re.finditer("\u2014", line):
            problems.append((number, "em dash: use a colon, comma or brackets"))
        for match in STEM_RE.finditer(line):
            word = match.group(0)
            stem = match.group(1)
            british = _match_case(stem, AMERICAN_STEMS[stem.lower()]) + word[len(stem):]
            problems.append((number, f"American spelling '{word}': use '{british}'"))
        for match in WORD_RE.finditer(line):
            word = match.group(0)
            british = _match_case(word, AMERICAN_WORDS[word.lower()])
            problems.append((number, f"American spelling '{word}': use '{british}'"))
    return problems


def main(root: Path) -> int:
    found = 0
    for name in DOCS:
        path = root / name
        for number, message in check_text(path.read_text(encoding="utf-8")):
            print(f"{name}:{number}: {message}")
            found += 1
    if found:
        print(f"{found} style problem(s) found")
        return 1
    print("style check passed")
    return 0


if __name__ == "__main__":
    sys.exit(main(Path(__file__).resolve().parent.parent))
