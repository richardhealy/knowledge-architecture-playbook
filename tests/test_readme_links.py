"""Checks on README.md's links. Run: python3 -m unittest discover tests"""

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"

# Markdown inline links: [text](target). Titles and angle brackets are not used here.
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")


def relative_links(text: str) -> list[str]:
    """Return the link targets that point into the repository."""
    targets = []
    for target in LINK_RE.findall(text):
        has_scheme = re.match(r"^[a-z][a-z0-9+.-]*:", target, re.IGNORECASE)
        if has_scheme or target.startswith("#"):
            continue  # web or mail link, or an anchor on the same page
        targets.append(target.split("#", 1)[0])
    return targets


class RelativeLinksTests(unittest.TestCase):
    def test_web_links_and_anchors_are_skipped(self):
        text = "[a](https://example.com) [b](#status) [c](mailto:x@example.com) [d](playbook.md#roadmap)"
        self.assertEqual(relative_links(text), ["playbook.md"])


class ReadmeTests(unittest.TestCase):
    def setUp(self):
        self.text = README.read_text(encoding="utf-8")

    def test_every_relative_link_points_to_a_file_in_the_repository(self):
        links = relative_links(self.text)
        self.assertTrue(links)
        for target in links:
            with self.subTest(link=target):
                self.assertTrue(
                    (ROOT / target).exists(), f"README links to missing {target}"
                )

    def test_links_to_the_documents_and_the_project_record(self):
        links = set(relative_links(self.text))
        for name in ("playbook.md", "worked-example.md", "PROGRESS.md", "CHANGELOG.md"):
            with self.subTest(doc=name):
                self.assertIn(name, links)

    def test_links_the_dossier(self):
        self.assertIn(
            "docs/dossier/knowledge-architecture-playbook-dossier.pdf",
            set(relative_links(self.text)),
        )

    def test_has_status_and_known_limits_sections(self):
        headings = re.findall(r"^## (.+)$", self.text, re.MULTILINE)
        self.assertIn("Status", headings)
        self.assertIn("Known limits", headings)


if __name__ == "__main__":
    unittest.main()
