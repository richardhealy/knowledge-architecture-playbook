"""Checks on Mistakes to avoid (spec item 8). Run: python3 -m unittest discover tests

The spec asks this section to give the enterprise GenAI pilot-failure
statistic. These tests keep the Big-bang rollout item honest: it has to
state figures, every figure has to sit next to a source link, and the
sources have to be web links over https.
"""

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLAYBOOK = ROOT / "playbook.md"

LINK_RE = re.compile(r"\[([^\]]+)\]\(([^)\s]+)\)")
PERCENT_RE = re.compile(r"\b\d{1,3}%")


def section(text: str, heading: str) -> str:
    """Return the body under a markdown heading, up to the next heading of the same or higher level."""
    match = re.search(rf"^(#+) {re.escape(heading)}\s*$", text, re.MULTILINE)
    if not match:
        raise AssertionError(f"no heading '{heading}'")
    level = len(match.group(1))
    rest = text[match.end():]
    end = re.search(rf"^#{{1,{level}}} ", rest, re.MULTILINE)
    return rest[: end.start()] if end else rest


def bullet(body: str, lead: str) -> str:
    """Return the list item that starts with `lead`."""
    for line in body.splitlines():
        if line.startswith(f"- {lead}"):
            return line
    raise AssertionError(f"no list item starting '{lead}'")


def sentences(text: str) -> list[str]:
    """Split on full stops that end a sentence, ignoring the ones inside link targets."""
    plain = LINK_RE.sub(lambda m: f"[{m.group(1)}](LINK)", text)
    return [s for s in re.split(r"(?<=\.)\s+", plain) if s]


class HelperTests(unittest.TestCase):
    def test_bullet_finds_the_item(self):
        body = "- One thing.\n- Big-bang rollout. Text.\n- Other."
        self.assertEqual(bullet(body, "Big-bang rollout"), "- Big-bang rollout. Text.")

    def test_sentences_keep_links_whole(self):
        text = "It is 30% ([a](https://x.example/a.b.c)). Next one."
        self.assertEqual(sentences(text), ["It is 30% ([a](LINK)).", "Next one."])


class PilotFailureFigureTests(unittest.TestCase):
    def setUp(self):
        mistakes = section(PLAYBOOK.read_text(encoding="utf-8"), "Mistakes to avoid")
        self.item = bullet(mistakes, "Big-bang rollout")

    def test_the_item_states_figures(self):
        self.assertGreaterEqual(len(PERCENT_RE.findall(self.item)), 2)

    def test_the_item_links_its_sources_over_https(self):
        links = LINK_RE.findall(self.item)
        self.assertGreaterEqual(len(links), 2)
        for text, target in links:
            with self.subTest(link=target):
                self.assertTrue(target.startswith("https://"), target)
                self.assertTrue(text.strip())

    def test_every_figure_has_a_source_in_its_sentence(self):
        for sentence in sentences(self.item):
            if PERCENT_RE.search(sentence):
                with self.subTest(sentence=sentence[:60]):
                    self.assertIn("](LINK)", sentence)

    def test_the_item_says_when_the_figures_are_from(self):
        self.assertRegex(self.item, r"\b20\d\d\b")


if __name__ == "__main__":
    unittest.main()
