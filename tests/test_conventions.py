"""Conventions that used to live only as prose in CONTRIBUTING.md, checked against the real repository.

Each test names the CONTRIBUTING.md rule it replaces. All of them pass on the tree they were written against, so
adding them changes no skill text.
"""
import ast
import json
import re
import sys
import unittest
from pathlib import Path

from helpers import SCRIPTS  # noqa: F401  (puts scripts/ on sys.path)

import validate_skills as vs  # noqa: E402
from roots import LIVE_ROOTS, skill_dirs  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")


def live_skills():
    return skill_dirs(ROOT, LIVE_ROOTS)


def body_and_description(skill_dir):
    fields, body = vs.parse_frontmatter((skill_dir / "SKILL.md").read_text(encoding="utf-8"))
    return "\n".join(body), vs.unquote(fields.get("description", ""))


class SkillTextTest(unittest.TestCase):
    def test_description_ends_with_what_it_is_not_for(self):
        """Was CONTRIBUTING.md: the description has to end with what the skill is not for."""
        for _, d in live_skills():
            _, desc = body_and_description(d)
            last = re.split(r"(?<=[.!?])\s+", desc.strip())[-1]
            self.assertRegex(last, r"(?i)\bnot for\b", f"{d.name}: last sentence of the description is not a not-for clause")

    def test_every_reference_line_says_when_to_load_it(self):
        """Was CONTRIBUTING.md: `## References`, one line per file saying when to load it."""
        for _, d in live_skills():
            body, _ = body_and_description(d)
            for line in body.splitlines():
                targets = [t for t in LINK.findall(line) if t.startswith("references/")]
                if not targets or not line.lstrip().startswith(("-", "*")):
                    continue
                rest = LINK.sub("", line).strip(" -*:")
                self.assertGreaterEqual(len(rest.split()), 4, f"{d.name}: '{line.strip()[:80]}' does not say when to load it")


# Frozen pre-existing held-out tasks whose ordinary domain wording collides with the skill slug.
# Preserved verbatim so validate_evals.py suite_hash integrity stays intact.
FROZEN_PROMPT_EXCEPTIONS = {
    ("motion-graphics", "mg-h08-guard-sober-incident-video"),
}


class EvalTasksTest(unittest.TestCase):
    def test_every_live_skill_has_a_heldout_suite(self):
        """Was CONTRIBUTING.md: every skill needs a held-out suite."""
        for _, d in live_skills():
            self.assertTrue((ROOT / "evals" / d.name / "heldout" / "tasks.json").is_file(), d.name)

    def test_heldout_prompts_do_not_name_their_skill(self):
        """Was CONTRIBUTING.md: prompts do not mention the skill."""
        for _, d in live_skills():
            path = ROOT / "evals" / d.name / "heldout" / "tasks.json"
            for task in json.loads(path.read_text(encoding="utf-8")):
                if (d.name, task["id"]) in FROZEN_PROMPT_EXCEPTIONS:
                    continue
                text = task["prompt"].lower()
                for name in (d.name, d.name.replace("-", " ")):
                    self.assertNotIn(name, text, f"{d.name}/{task['id']}: the prompt names the skill")


class ToolingTest(unittest.TestCase):
    def test_scripts_and_tests_use_the_standard_library_only(self):
        """Was CONTRIBUTING.md: keep the scripts on the standard library only."""
        local = {p.stem for folder in ("scripts", "tests") for p in (ROOT / folder).glob("*.py")}
        for folder in ("scripts", "tests"):
            for path in sorted((ROOT / folder).glob("*.py")):
                for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
                    if isinstance(node, ast.Import):
                        mods = [a.name.split(".")[0] for a in node.names]
                    elif isinstance(node, ast.ImportFrom) and node.level == 0 and node.module:
                        mods = [node.module.split(".")[0]]
                    else:
                        continue
                    for mod in mods:
                        self.assertTrue(mod in sys.stdlib_module_names or mod in local,
                                        f"{folder}/{path.name} imports '{mod}', which is not in the standard library")

    def test_ci_installs_nothing(self):
        """A fresh clone with Python 3 must run every check; CI may not install packages."""
        workflow = (ROOT / ".github/workflows/checks.yml").read_text(encoding="utf-8")
        self.assertNotRegex(workflow, r"\bpip3?\b|\bpython3? -m pip\b|requirements.*\.txt")

    def test_every_command_script_has_a_test_module(self):
        """Was CONTRIBUTING.md: every script is covered by a test module in tests/."""
        covered_elsewhere = {"activation_summary": "test_run_activation"}
        for path in sorted((ROOT / "scripts").glob("*.py")):
            if '__name__ == "__main__"' not in path.read_text(encoding="utf-8"):
                continue  # a library module, tested through the scripts that import it
            module = covered_elsewhere.get(path.stem, f"test_{path.stem}")
            self.assertTrue((ROOT / "tests" / f"{module}.py").is_file(), f"scripts/{path.name} has no tests/{module}.py")


if __name__ == "__main__":
    unittest.main()
