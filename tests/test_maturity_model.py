"""Checks on the maturity model (spec item 7). Run: python3 -m unittest discover tests

The playbook defines the model as a table of dimensions by levels, and the
worked example scores Northwind Forge against it. These tests keep the two
in step: every dimension has a description at every level, and the worked
example scores exactly the playbook's dimensions with levels the model has.
"""

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLAYBOOK = ROOT / "playbook.md"
WORKED_EXAMPLE = ROOT / "worked-example.md"

DIMENSIONS = [
    "Sources mapped",
    "Metadata coverage",
    "Permission correctness",
    "Evaluation coverage",
    "Freshness",
]


def section(text: str, heading: str) -> str:
    """Return the body under a markdown heading, up to the next heading of the same or higher level."""
    match = re.search(rf"^(#+) {re.escape(heading)}\s*$", text, re.MULTILINE)
    if not match:
        raise AssertionError(f"no heading '{heading}'")
    level = len(match.group(1))
    rest = text[match.end():]
    end = re.search(rf"^#{{1,{level}}} ", rest, re.MULTILINE)
    return rest[: end.start()] if end else rest


def first_table(text: str) -> list[list[str]]:
    """Return the rows of the first markdown table in text, header first, without the divider row."""
    rows = []
    for line in text.splitlines():
        if line.startswith("|"):
            cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
            if all(re.fullmatch(r":?-+:?", cell) for cell in cells):
                continue
            rows.append(cells)
        elif rows:
            break
    if not rows:
        raise AssertionError("no table found")
    return rows


def plain(cell: str) -> str:
    return cell.replace("**", "").strip()


class PlaybookMaturityModelTests(unittest.TestCase):
    def setUp(self):
        body = section(PLAYBOOK.read_text(encoding="utf-8"), "Maturity model")
        self.rows = first_table(body)
        self.header, self.body_rows = self.rows[0], self.rows[1:]

    def test_has_four_numbered_levels(self):
        levels = [re.match(r"\d+", plain(cell)) for cell in self.header[1:]]
        self.assertEqual([m.group() if m else None for m in levels], ["1", "2", "3", "4"])

    def test_rows_are_the_five_dimensions(self):
        self.assertEqual([plain(row[0]) for row in self.body_rows], DIMENSIONS)

    def test_every_dimension_is_described_at_every_level(self):
        for row in self.body_rows:
            with self.subTest(dimension=plain(row[0])):
                self.assertEqual(len(row), len(self.header))
                for cell in row[1:]:
                    self.assertGreater(len(cell.split()), 5, f"thin cell: {cell!r}")


class WorkedExampleSelfAssessmentTests(unittest.TestCase):
    def setUp(self):
        body = section(WORKED_EXAMPLE.read_text(encoding="utf-8"), "Maturity self-assessment")
        rows = first_table(body)
        self.header, self.body_rows = rows[0], rows[1:]

    def test_scores_the_playbook_dimensions(self):
        self.assertEqual([plain(row[0]) for row in self.body_rows], DIMENSIONS)

    def test_scores_are_model_levels_and_targets_do_not_go_down(self):
        now = self.header.index("Now")
        target = self.header.index("Crawl target")
        for row in self.body_rows:
            with self.subTest(dimension=plain(row[0])):
                current, goal = int(row[now]), int(row[target])
                self.assertIn(current, range(1, 5))
                self.assertIn(goal, range(1, 5))
                self.assertGreaterEqual(goal, current)


if __name__ == "__main__":
    unittest.main()
