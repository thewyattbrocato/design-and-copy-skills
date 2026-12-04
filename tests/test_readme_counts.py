"""Counts typed by hand into README prose (outside the generated blocks) must match the repository.

Stale counts were fixed by hand six times (#95, #212, #219, #220, #266, #281); this makes the next one a CI failure."""
import re
import unittest
from pathlib import Path

from helpers import SCRIPTS  # noqa: F401  (puts scripts/ on sys.path)

from roots import skill_dirs  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
WORDS = {w: i for i, w in enumerate("zero one two three four five six seven eight nine ten eleven twelve".split())}


def hand_prose(text):
    """README text with every <!-- name:start --> ... <!-- name:end --> block removed."""
    return re.sub(r"<!-- ([\w:-]+):start -->.*?<!-- \1:end -->", "", text, flags=re.S)


def number(token):
    return int(token) if token.isdigit() else WORDS.get(token.lower())


class ReadmeCountsTest(unittest.TestCase):
    def setUp(self):
        self.design = [d.name for _, d in skill_dirs(ROOT, ("skills",))]
        self.copy = [d.name for _, d in skill_dirs(ROOT, ("copy-skills",))]
        self.prose = hand_prose((ROOT / "README.md").read_text(encoding="utf-8"))

    def test_total_skill_count(self):
        for m in re.finditer(r"\b(?:the|of the) (\d+) skills\b", self.prose):
            self.assertEqual(int(m.group(1)), len(self.design) + len(self.copy), m.group(0))

    def test_design_and_copy_counts(self):
        for m in re.finditer(r"\b(\d+|\w+) design skills\b", self.prose):
            if number(m.group(1)) is not None:
                self.assertEqual(number(m.group(1)), len(self.design), m.group(0))
        for m in re.finditer(r"\b(\d+|\w+) copywriting skills\b", self.prose):
            if number(m.group(1)) is not None:
                self.assertEqual(number(m.group(1)), len(self.copy), m.group(0))

    def test_copy_skills_readme_lists_every_copy_skill(self):
        text = (ROOT / "copy-skills" / "README.md").read_text(encoding="utf-8")
        m = re.search(r"(\w+) skills are here: (.+?)\.", text)
        self.assertIsNotNone(m)
        self.assertEqual(number(m.group(1)), len(self.copy))
        listed = sorted(x.strip() for x in re.split(r",| and ", m.group(2)) if x.strip())
        self.assertEqual(listed, sorted(self.copy))


if __name__ == "__main__":
    unittest.main()
