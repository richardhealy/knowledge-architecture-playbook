"""Checks on Platform and technology selection (spec item 4). Run: python3 -m unittest discover tests

The platform section names products, limits and prices, which change faster
than the rest of the playbook. These tests keep it honest about that: it has
to say when it was last checked, link the vendor pages it was checked
against, use Microsoft's current name for its search service, and state the
hybrid-search limit of S3 Vectors wherever it recommends the store.
"""

import re
import unittest
from datetime import date, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLAYBOOK = ROOT / "playbook.md"
WORKED_EXAMPLE = ROOT / "worked-example.md"

LINK_RE = re.compile(r"\[([^\]]+)\]\(([^)\s]+)\)")
CHECKED_RE = re.compile(r"last checked on (\d{1,2} [A-Z][a-z]+ \d{4})")


def section(text: str, heading: str) -> str:
    """Return the body under a markdown heading, up to the next heading of the same or higher level."""
    match = re.search(rf"^(#+) {re.escape(heading)}\s*$", text, re.MULTILINE)
    if not match:
        raise AssertionError(f"no heading '{heading}'")
    level = len(match.group(1))
    rest = text[match.end():]
    end = re.search(rf"^#{{1,{level}}} ", rest, re.MULTILINE)
    return rest[: end.start()] if end else rest


def checked_date(body: str) -> date:
    """Return the date in the section's "last checked on D Month YYYY" line."""
    match = CHECKED_RE.search(body)
    if not match:
        raise AssertionError("no 'last checked on D Month YYYY' line")
    return datetime.strptime(match.group(1), "%d %B %Y").date()


class HelperTests(unittest.TestCase):
    def test_checked_date_reads_a_british_date(self):
        self.assertEqual(checked_date("Prices were last checked on 1 January 2027, against"), date(2027, 1, 1))

    def test_checked_date_needs_the_line(self):
        with self.assertRaises(AssertionError):
            checked_date("Products as they stood in June 2026.")


class PlatformSectionTests(unittest.TestCase):
    def setUp(self):
        self.body = section(PLAYBOOK.read_text(encoding="utf-8"), "Platform and technology selection")

    def test_section_says_when_it_was_checked(self):
        checked = checked_date(self.body)
        self.assertGreaterEqual(checked, date(2027, 1, 1))
        self.assertLessEqual(checked, date.today())

    def test_section_links_vendor_pages_over_https(self):
        urls = [url for _, url in LINK_RE.findall(self.body)]
        self.assertGreaterEqual(len(urls), 2)
        for url in urls:
            self.assertTrue(url.startswith("https://"), url)

    def test_microsoft_search_uses_the_current_name(self):
        for text in (self.body, WORKED_EXAMPLE.read_text(encoding="utf-8")):
            bare = re.findall(r"(?<!\()Azure AI Search(?!\))", text)
            self.assertEqual(bare, [], "say 'Foundry IQ (Azure AI Search)', Microsoft's current name")
        self.assertIn("Foundry IQ (Azure AI Search)", self.body)

    def test_s3_vectors_comes_with_its_hybrid_search_limit(self):
        self.assertIn("S3 Vectors", self.body)
        self.assertRegex(self.body, r"S3 Vectors[^\n]*no hybrid")

    def test_worked_example_squares_hybrid_retrieval_with_s3_vectors(self):
        example = WORKED_EXAMPLE.read_text(encoding="utf-8")
        self.assertIn("Keep retrieval hybrid", example)
        self.assertRegex(example, r"S3 Vectors, which supports semantic search only")


if __name__ == "__main__":
    unittest.main()
