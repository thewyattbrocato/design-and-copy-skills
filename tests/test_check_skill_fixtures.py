import json
import unittest

from helpers import TempRoot, load_script, run_main

mod = load_script("check_skill_fixtures")


def task(prompt, rubric=("Criterion.",), tid="t0"):
    return {"id": tid, "kind": "critique", "prompt": prompt, "rubric": list(rubric)}


class ExtractTest(unittest.TestCase):
    def test_names_numbers_and_quotes_are_extracted(self):
        found = mod.extract('Design a page for a scheduling tool called Tidewell. Kettle & Co sells 420 people '
                            'a "Welcome back to the whole studio" plan for $12,480 or 4.2% off, opening at 4:40.')
        for expected in ("Tidewell", "Kettle & Co", "420 people", "Welcome back to the whole studio", "$12,480", "4.2%", "4:40"):
            self.assertIn(expected, found)

    def test_generic_words_and_common_design_values_are_not_extracted(self):
        text = ("Design a settings page. Use 14px body text, 16px inputs, line height 1.5, 12 columns, 50% width, "
                "160px thumbnail, 1280px wide, 3000 px cover, 0:00 start, 30 days notice, in 2024 we saw 1,240 hits and a 2% change, a Cancel and a Save button, and a Profile section. Show the Profile and profile.")
        self.assertEqual(mod.extract(text), [])

    def test_sentence_starts_are_not_names(self):
        self.assertEqual(mod.extract("Critique this. Our team agrees. Notifications are noisy."), [])

    def test_series_paths_and_pixels(self):
        found = mod.extract("Opened: 120, 135, 128, 150 on /v1/refunds in a 1337px frame.")
        for expected in ("120, 135, 128", "135, 128, 150", "/v1/refunds", "1337px"):
            self.assertIn(expected, found)

    def test_code_in_quotes_is_ignored(self):
        self.assertEqual(mod.extract("x = 'a rather long (quoted) code string'"), [])

    def test_widened_backtick_acronym_label_wordcount_and_boolean_extracts(self):
        text = (
            "Highlight as 'Lead QA Reviewer'. A faint badge labeled `Audit check` sits on top. "
            "Reviewers write at least 40 words per item. "
            "Clicking Activate pops a 3-second toast reading `Fix errors before activating`. "
            "Flat `AND`/`OR` combinators hide `(A AND B) OR (C AND D)` vs `A AND (B OR C) AND D`. "
            "Respect `prefers-reduced-motion: reduce` and `Segoe UI`."
        )
        found = mod.extract(text)
        for expected in (
            "Lead QA Reviewer",
            "Audit check",
            "40 words",
            "Fix errors before activating",
            "(A AND B) OR (C AND D)",
            "A AND (B OR C) AND D",
        ):
            self.assertIn(expected, found)
        self.assertNotIn("prefers-reduced-motion: reduce", found)
        self.assertNotIn("Segoe UI", found)


class CheckTest(unittest.TestCase):
    def setUp(self):
        self.t = TempRoot().__enter__()
        self.addCleanup(self.t.__exit__, None, None, None)

    def write_tasks(self, suite, tasks):
        rel = "evals/demo/tasks.json" if suite == "dev" else "evals/demo/heldout/tasks.json"
        self.t.write(rel, json.dumps(tasks))

    def check(self, *extra):
        import contextlib
        import io
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = mod.main(["--root", str(self.t.root), *extra])
        return code, out.getvalue()

    def test_empty_or_missing_skills_pass(self):
        self.write_tasks("heldout", [task("A tool called Tidewell.")])
        code, out = self.check()
        self.assertEqual(code, 0, out)
        self.assertIn("0 errors, 0 warnings", out)
        self.t.write("skills/.gitkeep", "")
        self.assertEqual(self.check()[0], 0)
        self.assertEqual(run_main(mod, self.t.root)[0], 0)

    def test_no_evals_passes(self):
        self.t.write("skills/demo/SKILL.md", "Anything at all.")
        self.assertEqual(self.check()[0], 0)

    def test_heldout_hit_fails_with_file_and_line(self):
        self.write_tasks("heldout", [task("Critique the page for a tool called Tidewell.", tid="held-1")])
        self.t.write("skills/demo/references/x.md", "# Notes\n\nFirst line.\nFor example Tidewell shows five sections.\n")
        code, out = self.check()
        self.assertEqual(code, 1)
        self.assertIn("error: skills/demo/references/x.md:4: 'Tidewell'", out)
        self.assertIn("evals/demo/heldout/tasks.json task held-1", out)

    def test_copy_skills_folder_is_scanned(self):
        self.write_tasks("heldout", [task("Write a launch note for a tool called Tidewell.", tid="held-1")])
        self.t.write("copy-skills/demo/SKILL.md", "For example Tidewell ships on Friday.\n")
        code, out = self.check()
        self.assertEqual(code, 1)
        self.assertIn("error: copy-skills/demo/SKILL.md:1: 'Tidewell'", out)

    def test_empty_copy_skills_folder_passes(self):
        self.write_tasks("heldout", [task("Write a launch note for a tool called Tidewell.")])
        self.t.write("copy-skills/README.md", "Nothing here yet.\n")
        self.assertEqual(self.check()[0], 0)

    def test_withdrawn_folder_is_scanned(self):
        self.write_tasks("heldout", [task("Critique the page for a tool called Tidewell.", tid="held-1")])
        self.t.write("withdrawn/demo/SKILL.md", "For example Tidewell shows five sections.\n")
        code, out = self.check()
        self.assertEqual(code, 1)
        self.assertIn("error: withdrawn/demo/SKILL.md:1: 'Tidewell'", out)

    def test_dev_hit_warns_and_strict_fails(self):
        self.write_tasks("dev", [task("A watchlist shows about 25 rows at once.", tid="dev-1")])
        self.t.write("skills/demo/SKILL.md", "Keep 25 rows visible.\n")
        code, out = self.check()
        self.assertEqual(code, 0)
        self.assertIn("warning: skills/demo/SKILL.md:1: '25 rows'", out)
        self.assertEqual(self.check("--strict")[0], 1)

    def test_rubric_text_is_checked_and_matching_is_whole_token(self):
        self.write_tasks("heldout", [task("Plain prompt.", rubric=['Says "week to week it never settles".'])])
        self.t.write("skills/demo/a.md", "Mentions the week to week it never settles pattern.\n")
        self.assertEqual(self.check()[0], 1)
        self.write_tasks("heldout", [task("Opened 9,420 items.")])
        self.t.write("skills/demo/a.md", "A total of 19,420 items and 9,4201 other.\n")
        self.assertEqual(self.check()[0], 0)

    def test_bare_integer_percent_only_flags_same_skill(self):
        self.write_tasks("heldout", [task("Retention drops by 23% after minute two.", tid="held-pct")])
        self.t.write("skills/other/SKILL.md", "Keep margins around 23% of the frame.\n")
        self.assertEqual(self.check()[0], 0)
        self.t.write("skills/demo/SKILL.md", "Avoid a 23% drop after minute two.\n")
        code, out = self.check()
        self.assertEqual(code, 1)
        self.assertIn("error: skills/demo/SKILL.md:1: '23%'", out)

    def test_frozen_cross_skill_exceptions_are_exact(self):
        rel_skill = "skills/video-continuity-and-storyboarding/references/story-bible-and-plates.md"
        rel_task = "evals/visual-structure-and-color-scripting/heldout/tasks.json"
        self.t.write(rel_task, json.dumps([task("A short film called Parcel 44.", tid="vscs-h07-parcel44-genre-pivot-choose")]))
        self.t.write(rel_skill, "Parcel cylinder prop.\n")
        self.assertEqual(self.check()[0], 0)
        # Same fixture in the skill under test or in any other file still fails.
        self.t.write("skills/other/SKILL.md", "Parcel cylinder prop.\n")
        self.assertEqual(self.check()[0], 1)

    def test_clock_time_fixtures_match_case_insensitively(self):
        self.write_tasks("heldout", [task("Opens at 4:00 AM and closes at 12:30 PM.", tid="clock-case")])
        self.t.write("skills/demo/a.md", "Shift runs 4:00 am to 12:30 pm.\n")
        code, out = self.check()
        self.assertEqual(code, 1)
        self.assertIn("4:00 AM", out)
        self.assertIn("12:30 PM", out)

    def test_widened_five_overlap_cases_are_flagged(self):
        self.write_tasks("heldout", [
            task("Do not crown 'Lead QA Reviewer'. Badge labeled `Audit check`. Write at least 40 words.", tid="h1"),
            task("Toast reading `Fix errors before activating`. Flat `AND`/`OR` hides `(A AND B) OR (C AND D)` vs `A AND (B OR C) AND D`.", tid="h2"),
        ])
        self.t.write("skills/demo/a.md", (
            "Never show `Lead QA Reviewer` or \"Audit check\" or 40 words.\n"
            "Skip toasts like `\"Fix errors before activating\"`.\n"
            "Clarify `(A AND B) OR (C AND D)` and `A AND (B OR C) AND D`.\n"
        ))
        code, out = self.check()
        self.assertEqual(code, 1)
        for expected in (
            "Lead QA Reviewer",
            "Audit check",
            "40 words",
            "Fix errors before activating",
            "(A AND B) OR (C AND D)",
            "A AND (B OR C) AND D",
        ):
            self.assertIn(expected, out)

    def test_word_count_ignores_cross_skill_and_speaking_rates(self):
        self.assertEqual(mod.extract("Pace narration at 130-150 words per minute."), [])
        self.assertEqual(mod.extract("Speak at 120 words per second or 150 words per hour."), [])
        self.assertIn("150 words", mod.extract("Answer in 150 words or fewer."))
        self.write_tasks("heldout", [
            task("Answer in 150 words or fewer.", tid="h-cap"),
            task("Pace narration at 160 words per minute.", tid="h-rate"),
        ])
        self.t.write("skills/other/SKILL.md", "Keep summaries under 150 words.\n")
        self.t.write("skills/demo/SKILL.md", "Pace narration at 130-150 words per minute. Require 160 words per item.\n")
        self.assertEqual(self.check()[0], 0)
        self.t.write("skills/demo/references/r.md", "Require at least 150 words per item.\n")
        code, out = self.check()
        self.assertEqual(code, 1)
        self.assertIn("150 words", out)
        self.assertNotIn("160 words", out)

    def test_label_cued_phrases_scope_to_same_skill_regardless_of_case(self):
        text = 'Show a badge labeled "READ ONLY" and a pill labeled "Q3 Audit" plus "Lead QA Reviewer".'
        found = mod.extract(text)
        for expected in ("READ ONLY", "Q3 Audit", "Lead QA Reviewer"):
            self.assertIn(expected, found)
        self.write_tasks("heldout", [task(text, tid="h-label")])
        self.t.write("skills/other/SKILL.md", "Use READ ONLY and Q3 Audit badges.\n")
        self.assertEqual(self.check()[0], 0)
        self.t.write("skills/demo/SKILL.md", "Use READ ONLY and Q3 Audit badges.\n")
        code, out = self.check()
        self.assertEqual(code, 1)
        self.assertIn("READ ONLY", out)
        self.assertIn("Q3 Audit", out)
        self.t.write("skills/other/SKILL.md", "Crown a Lead QA Reviewer.\n")
        code, out = self.check()
        self.assertEqual(code, 1)
        self.assertIn("Lead QA Reviewer", out)

    def test_count_fixtures_remain_cross_skill(self):
        self.write_tasks("heldout", [task("Dashboard displays 420 people.", tid="h-count")])
        self.t.write("skills/other/SKILL.md", "Avoid showing 420 people in one view.\n")
        code, out = self.check()
        self.assertEqual(code, 1)
        self.assertIn("420 people", out)

    def test_list_prints_fixtures(self):
        self.write_tasks("heldout", [task("A tool called Tidewell.")])
        code, out = self.check("--list")
        self.assertEqual(code, 0)
        self.assertIn("'Tidewell'", out)
        self.assertIn("1 fixtures from 1 task files", out)


if __name__ == "__main__":
    unittest.main()
