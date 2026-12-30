"""Checks on the project dossier. Run: python3 -m unittest discover tests"""

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOSSIER_DIR = ROOT / "docs" / "dossier"
DOSSIER = DOSSIER_DIR / "dossier.md"

SECTIONS = [
    "Summary",
    "The problem",
    "The approach",
    "How it works",
    "Key decisions and trade-offs",
    "In use",
    "Quality",
    "Status and limits",
    "Stack and links",
]

IMAGE_RE = re.compile(r"!\[[^\]]*\]\(([^)\s]+)\)")


def first_mermaid_block(text: str) -> str:
    """Return the body of the first ```mermaid fenced block in text."""
    match = re.search(r"^```mermaid\n(.*?)^```", text, re.MULTILINE | re.DOTALL)
    if match is None:
        raise ValueError("no mermaid block found")
    return match.group(1)


class DossierTests(unittest.TestCase):
    def setUp(self):
        self.text = DOSSIER.read_text(encoding="utf-8")

    def test_has_the_nine_numbered_sections_in_order(self):
        headings = re.findall(r"^## (\d+)\. (.+)$", self.text, re.MULTILINE)
        self.assertEqual(
            headings, [(str(n), name) for n, name in enumerate(SECTIONS, start=1)]
        )

    def test_every_image_exists(self):
        images = IMAGE_RE.findall(self.text) + re.findall(r'<img[^>]+src="([^"]+)"', self.text)
        self.assertTrue(images)
        for target in images:
            with self.subTest(image=target):
                self.assertTrue((DOSSIER_DIR / target).exists(), f"missing {target}")

    def test_reference_architecture_matches_the_playbook(self):
        playbook = (ROOT / "playbook.md").read_text(encoding="utf-8")
        source = (DOSSIER_DIR / "diagrams" / "reference-architecture.mmd").read_text(encoding="utf-8")
        self.assertEqual(source, first_mermaid_block(playbook))


if __name__ == "__main__":
    unittest.main()
