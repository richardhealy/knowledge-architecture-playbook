"""Tests for scripts/check_style.py. Run: python3 -m unittest discover tests"""

import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SPEC = importlib.util.spec_from_file_location("check_style", ROOT / "scripts" / "check_style.py")
check_style = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(check_style)


class CheckTextTests(unittest.TestCase):
    def test_em_dash_is_reported_with_its_line(self):
        problems = check_style.check_text("fine line\n## Phase 0 — Assessment\n")
        self.assertEqual(problems, [(2, "em dash: use a colon, comma or brackets")])

    def test_ize_forms_are_reported_with_the_british_spelling(self):
        problems = check_style.check_text("The organization prioritized it.")
        self.assertEqual(
            [message for _, message in problems],
            [
                "American spelling 'organization': use 'organisation'",
                "American spelling 'prioritized': use 'prioritised'",
            ],
        )

    def test_capitalised_word_keeps_its_capital(self):
        problems = check_style.check_text("Normalization first.")
        self.assertEqual(problems, [(1, "American spelling 'Normalization': use 'Normalisation'")])

    def test_whole_word_list_is_checked(self):
        problems = check_style.check_text("Model the behavior.")
        self.assertEqual(problems, [(1, "American spelling 'behavior': use 'behaviour'")])

    def test_fenced_blocks_are_checked(self):
        text = "```mermaid\nA[Ingestion + normalization]\n```\n"
        self.assertEqual(len(check_style.check_text(text)), 1)

    def test_marked_block_is_skipped_and_checking_resumes_after_it(self):
        text = (
            "<!-- check_style: skip-next-block -->\n"
            "```text\n"
            "playbook.md:48: American spelling 'normalization': use 'normalisation'\n"
            "```\n"
            "The organization agreed.\n"
        )
        self.assertEqual(
            check_style.check_text(text),
            [(5, "American spelling 'organization': use 'organisation'")],
        )

    def test_marker_must_be_on_the_line_before_the_fence(self):
        text = "<!-- check_style: skip-next-block -->\n\n```text\nnormalization\n```\n"
        self.assertEqual(len(check_style.check_text(text)), 1)

    def test_british_text_and_lookalikes_pass(self):
        text = "The organisation prioritised a sized, standardised summary. En dash – and hyphen - are fine."
        self.assertEqual(check_style.check_text(text), [])


class RepositoryDocsTests(unittest.TestCase):
    def test_docs_pass_the_style_check(self):
        for name in check_style.DOCS:
            with self.subTest(doc=name):
                text = (ROOT / name).read_text(encoding="utf-8")
                self.assertEqual(check_style.check_text(text), [])


if __name__ == "__main__":
    unittest.main()
