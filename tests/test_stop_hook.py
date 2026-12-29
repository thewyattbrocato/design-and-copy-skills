"""The Stop hook: what it blocks, what it lets through, and that it can never trap an agent."""
import io
import json
import os
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path

from helpers import load_script

mod = load_script("stop_hook")
REPO = Path(__file__).resolve().parent.parent
EM, EN = "\u2014", "\u2013"
# A stand-in for scripts/validate_skills.py: fails when the file `bad-skill` exists at the root.
VALIDATOR = ("import sys\nfrom pathlib import Path\nroot = Path(sys.argv[sys.argv.index('--root') + 1])\n"
             "bad = (root / 'bad-skill').exists()\nprint('demo: missing When not to use' if bad else 'validated')\n"
             "sys.exit(1 if bad else 0)\n")


def clean_env(state_dir):
    env = {k: v for k, v in os.environ.items() if not k.startswith(("GIT_", "GITHUB_")) and k != mod.SKIP_ENV}
    env.update({"GIT_AUTHOR_NAME": "T", "GIT_AUTHOR_EMAIL": "t@example.invalid", "GIT_COMMITTER_NAME": "T",
                "GIT_COMMITTER_EMAIL": "t@example.invalid", "GIT_CONFIG_GLOBAL": os.devnull,
                "GIT_CONFIG_SYSTEM": os.devnull, mod.STATE_DIR_ENV: str(state_dir)})
    return env


class RepoCase(unittest.TestCase):
    """A clone with one commit pushed to origin/main, on a feature branch, with its own counter folder."""

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        base = Path(tmp.name)
        self.state = base / "state"
        self.state.mkdir()
        self.env = clean_env(self.state)
        self.origin, self.work = base / "origin.git", base / "work"
        self.git(base, "init", "-q", "--bare", "-b", "main", str(self.origin))
        self.git(base, "clone", "-q", str(self.origin), str(self.work))
        self.write("README.md", "# Demo\n")
        self.write("scripts/validate_skills.py", VALIDATOR)
        self.write("skills/demo/SKILL.md", f"Ranges take an en dash: 3{EN}5.\n")
        self.git(self.work, "add", ".")
        self.git(self.work, "commit", "-q", "-m", "init")
        self.git(self.work, "push", "-q", "origin", "HEAD:main")
        self.git(self.work, "checkout", "-q", "-b", "feature")

    def git(self, cwd, *args):
        subprocess.run(["git", "-c", "commit.gpgsign=false", *args], cwd=cwd, check=True, capture_output=True,
                       text=True, env=self.env)

    def write(self, rel, text):
        path = self.work / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def commit(self, message="change"):
        self.git(self.work, "add", "-A")
        self.git(self.work, "commit", "-q", "-m", message)

    def hook(self, *argv, payload=None, raw=None, env=None):
        out, err = io.StringIO(), io.StringIO()
        if raw is None:
            raw = "" if payload is None else json.dumps(payload)
        code = mod.main(["--root", str(self.work), *argv], stdin_text=raw, env=self.env if env is None else env,
                        stdout=out, stderr=err)
        return code, out.getvalue(), err.getvalue()

    def count(self):
        return mod.read_count(mod.counter_path(self.work.resolve(), self.env))


class ChecksTest(RepoCase):
    def test_nothing_changed_lets_the_stop_through_without_output(self):
        self.assertEqual(self.hook(), (0, "", ""))
        self.assertEqual(self.hook("--antigravity"), (0, "{}\n", ""))

    def test_a_clean_change_passes(self):
        self.write("scripts/tool.py", "print('fine - plain hyphen')\n")
        self.write("notes.json", '{"ok": true}\n')
        self.assertEqual(self.hook(), (0, "", ""))

    def test_an_added_em_dash_blocks_with_file_and_line(self):
        self.write("REVIEW.md", f"# Review\n\nOne {EM} two.\n")
        code, out, err = self.hook()
        self.assertEqual((code, out), (2, ""))
        self.assertIn("REVIEW.md:3: added line has an em dash", err)
        self.assertIn("failure 1 of 3", err)

    def test_an_en_dash_in_a_committed_change_blocks(self):
        self.write("tests/test_x.py", f"A = 1\nB = '2{EN}3'\n")
        self.commit()
        code, _, err = self.hook()
        self.assertEqual(code, 2)
        self.assertIn("tests/test_x.py:2: added line has an en dash", err)

    def test_only_added_lines_count_so_old_dashes_do_not_block(self):
        self.write("README.md", f"# Demo\n\nOld {EM} line.\n")
        self.commit()
        self.git(self.work, "push", "-q", "origin", "HEAD:main")
        self.write("README.md", f"# Demo\n\nOld {EM} line.\n\nNew line.\n")
        self.assertEqual(self.hook()[0], 0)

    def test_skill_text_eval_tasks_and_docs_may_use_dashes(self):
        self.write("skills/demo/SKILL.md", f"Ranges take an en dash: 3{EN}5.\nAnd 6{EN}9.\n")
        self.write("evals/demo/tasks.json", json.dumps({"prompt": f"a {EM} b"}, ensure_ascii=False))
        self.write("docs/note.md", f"a {EM} b\n")
        self.assertEqual(self.hook()[0], 0)

    def test_stored_answers_are_never_checked(self):
        self.write("evals/demo/runs/r1/answer.json", "{not json")
        self.write("evals/demo/heldout/runs/r1/tool.py", "def (:\n")
        self.write("withdrawn/old/scripts/x.py", "def (:\n")
        self.assertEqual(self.hook()[0], 0)

    def test_a_python_syntax_error_blocks(self):
        self.write("scripts/broken.py", "def broken(:\n    pass\n")
        code, _, err = self.hook()
        self.assertEqual(code, 2)
        self.assertIn("[syntax]", err)
        self.assertIn("scripts/broken.py:1: Python syntax error", err)

    def test_invalid_json_blocks(self):
        self.write(".agents/hooks.json", '{"a": 1,}\n')
        code, _, err = self.hook()
        self.assertEqual(code, 2)
        self.assertIn(".agents/hooks.json:1: invalid JSON", err)

    def test_a_deleted_file_is_not_checked(self):
        (self.work / "README.md").unlink()
        self.assertEqual(self.hook()[0], 0)

    def test_the_skill_validator_runs_when_a_skill_changed(self):
        self.write("bad-skill", "")
        self.write("skills/demo/SKILL.md", "changed\n")
        code, _, err = self.hook()
        self.assertEqual(code, 2)
        self.assertIn("[validate skills]", err)
        self.assertIn("demo: missing When not to use", err)

    def test_the_skill_validator_is_not_run_for_unrelated_changes(self):
        self.write("bad-skill", "")
        self.write("REVIEW.md", "# Review\n")
        self.assertEqual(self.hook()[0], 0)

    def test_without_origin_main_it_checks_against_head(self):
        self.git(self.work, "remote", "remove", "origin")
        self.assertEqual(self.hook()[0], 0)
        self.write("scripts/broken.py", "def broken(:\n")
        self.assertEqual(self.hook()[0], 2)

    def test_a_long_failure_list_is_clipped(self):
        self.write("NOTES.md", "".join(f"line {i} {EM}\n" for i in range(400)))
        _, _, err = self.hook()
        self.assertIn("more lines)", err)
        self.assertLessEqual(len(err), mod.MAX_REASON_CHARS + 1)


class AntigravityContractTest(RepoCase):
    def test_a_failure_is_a_continue_decision_with_exit_zero(self):
        self.write("scripts/broken.py", "def broken(:\n")
        code, out, err = self.hook("--antigravity", payload={"terminationReason": "NO_TOOL_CALL"})
        self.assertEqual(code, 0)
        answer = json.loads(out)
        self.assertEqual(answer["decision"], "continue")
        self.assertIn("scripts/broken.py:1", answer["reason"])
        self.assertEqual(answer["reason"] + "\n", err)

    def test_terminal_and_other_abnormal_endings_exit_cleanly_without_checking(self):
        self.write("scripts/broken.py", "def broken(:\n")
        for reason in ("TERMINAL_ERROR", "TERMINAL_MAX_STEPS", "USER_CANCELED", "ERROR"):
            with self.subTest(reason=reason):
                self.assertEqual(self.hook("--antigravity", payload={"terminationReason": reason}), (0, "{}\n", ""))
        self.assertEqual(self.count(), 0)

    def test_unreadable_input_lets_the_stop_through(self):
        self.write("scripts/broken.py", "def broken(:\n")
        for raw in ("{not json", "[1, 2]", '"text"'):
            with self.subTest(raw=raw):
                self.assertEqual(self.hook("--antigravity", raw=raw), (0, "{}\n", ""))

    def test_the_skip_variable_lets_the_stop_through(self):
        self.write("scripts/broken.py", "def broken(:\n")
        self.assertEqual(self.hook(env={**self.env, mod.SKIP_ENV: "1"}), (0, "", ""))


class FailureCapTest(RepoCase):
    def setUp(self):
        super().setUp()
        self.write("scripts/broken.py", "def broken(:\n")

    def test_the_cap_is_three(self):
        self.assertEqual(mod.MAX_FAILURES, 3)

    def test_three_failures_block_and_the_fourth_is_let_through(self):
        for attempt in (1, 2, 3):
            code, _, err = self.hook()
            self.assertEqual(code, 2)
            self.assertIn(f"failure {attempt} of 3", err)
        for _ in range(2):  # and it stays open until something re-arms it
            code, out, err = self.hook("--antigravity")
            self.assertEqual((code, out), (0, "{}\n"))
            self.assertIn("3 stops in a row were already blocked; allowing stop", err)
        self.assertEqual(self.count(), 3)

    def test_a_passing_run_arms_the_cap_again(self):
        for _ in range(4):
            self.hook()
        (self.work / "scripts/broken.py").unlink()
        self.assertEqual(self.hook(), (0, "", ""))
        self.assertEqual(self.count(), 0)
        self.write("scripts/broken.py", "def broken(:\n")
        code, _, err = self.hook()
        self.assertEqual(code, 2)
        self.assertIn("failure 1 of 3", err)

    def test_reset_arms_the_cap_again(self):
        for _ in range(4):
            self.hook()
        self.assertEqual(self.hook("--reset"), (0, "", ""))
        self.assertEqual(self.hook()[0], 2)

    def test_an_unwritable_counter_lets_the_stop_through(self):
        env = {**self.env, mod.STATE_DIR_ENV: str(self.state / "missing")}
        code, _, err = self.hook(env=env)
        self.assertEqual(code, 0)
        self.assertIn("cap cannot be tracked; allowing stop", err)

    def test_a_symlinked_counter_is_refused_and_left_alone(self):
        target = self.state / "victim"
        target.write_text("keep\n", encoding="utf-8")
        mod.counter_path(self.work.resolve(), self.env).symlink_to(target)
        code, _, err = self.hook()
        self.assertEqual(code, 0)
        self.assertIn("allowing stop", err)
        self.assertEqual(target.read_text(encoding="utf-8"), "keep\n")

    def test_each_worktree_has_its_own_counter(self):
        self.assertNotEqual(mod.counter_path(Path("/a"), self.env), mod.counter_path(Path("/b"), self.env))


class BoundsTest(RepoCase):
    def test_outside_a_git_work_tree_nothing_is_blocked(self):
        with tempfile.TemporaryDirectory() as plain:
            Path(plain, "broken.py").write_text("def broken(:\n", encoding="utf-8")
            out, err = io.StringIO(), io.StringIO()
            code = mod.main(["--root", plain], stdin_text="", env={**self.env, "GIT_CEILING_DIRECTORIES": plain},
                            stdout=out, stderr=err)
        self.assertEqual((code, out.getvalue()), (0, ""))
        self.assertIn("nothing blocked", err.getvalue())

    def test_a_validator_that_hangs_is_cut_off_and_lets_the_stop_through(self):
        self.write("scripts/validate_skills.py", "import time\ntime.sleep(60)\n")
        started = time.monotonic()
        code, _, err = self.hook("--timeout", "2")
        self.assertEqual(code, 0)
        self.assertIn("did not answer in time", err)
        self.assertLess(time.monotonic() - started, 15)
        self.assertEqual(self.count(), 0)

    def test_the_timeout_cannot_be_raised_past_the_hard_limit(self):
        self.assertLess(mod.HARD_LIMIT, 30)
        self.write("scripts/validate_skills.py", "import time\ntime.sleep(60)\n")
        original = mod.HARD_LIMIT
        self.addCleanup(setattr, mod, "HARD_LIMIT", original)
        mod.HARD_LIMIT = 1.0
        started = time.monotonic()
        self.assertEqual(self.hook("--timeout", "500")[0], 0)
        self.assertLess(time.monotonic() - started, 15)


class DiffParserTest(unittest.TestCase):
    def test_added_lines_are_numbered_from_the_hunk_header(self):
        patch = ("diff --git a/a.md b/a.md\n--- a/a.md\n+++ b/a.md\n@@ -1 +1,2 @@\n-old\n+new one\n+new two\n"
                 "@@ -9,0 +11 @@\n+late\n")
        self.assertEqual(mod.added_lines(patch), {"a.md": [(1, "new one"), (2, "new two"), (11, "late")]})

    def test_content_that_looks_like_a_header_stays_content(self):
        patch = "--- a/a.md\n+++ b/a.md\n@@ -0,0 +1,2 @@\n+++ b/fake.md\n+@@ -1 +1 @@\n"
        self.assertEqual(mod.added_lines(patch), {"a.md": [(1, "++ b/fake.md"), (2, "@@ -1 +1 @@")]})

    def test_deleted_and_binary_files_add_nothing(self):
        patch = ("--- a/gone.md\n+++ /dev/null\n@@ -1 +0,0 @@\n-bye\n"
                 "diff --git a/p.png b/p.png\nBinary files a/p.png and b/p.png differ\n")
        self.assertEqual(mod.added_lines(patch), {})


class WiringTest(unittest.TestCase):
    """The hook as the repository ships it. .agents/hooks.json is added by the repository owner, apart from the
    script; until it is there, the tests that read it are skipped and say so."""

    def entry(self):
        path = REPO / ".agents/hooks.json"
        if not path.is_file():
            self.skipTest(".agents/hooks.json is not in this checkout yet")
        config = json.loads(path.read_text(encoding="utf-8"))
        self.assertEqual(list(config), ["design-and-copy-skills"])
        self.assertEqual(list(config["design-and-copy-skills"]), ["Stop"])
        (entry,) = config["design-and-copy-skills"]["Stop"]
        return entry

    def test_hooks_json_runs_this_script_under_a_thirty_second_timeout(self):
        entry = self.entry()
        self.assertEqual(entry["type"], "command")
        self.assertIn("scripts/stop_hook.py", entry["command"])
        self.assertIn("--antigravity", entry["command"])
        self.assertLessEqual(entry["timeout"], 30)
        self.assertLess(mod.HARD_LIMIT, entry["timeout"])

    def test_the_registered_command_answers_in_json_on_this_repository(self):
        with tempfile.TemporaryDirectory() as state:
            env = {**os.environ, mod.STATE_DIR_ENV: state, mod.SKIP_ENV: ""}
            started = time.monotonic()
            got = subprocess.run(self.entry()["command"], shell=True, cwd=REPO / "tests", env=env, text=True,
                                 capture_output=True, input=json.dumps({"terminationReason": "TERMINAL_ERROR"}),
                                 timeout=30)
        self.assertEqual((got.returncode, got.stdout), (0, "{}\n"), got.stderr)
        self.assertLess(time.monotonic() - started, 30)

    def test_the_script_runs_as_a_program(self):
        got = subprocess.run([sys.executable, str(REPO / "scripts/stop_hook.py"), "--help"], capture_output=True, text=True)
        self.assertEqual(got.returncode, 0)
        self.assertIn("--antigravity", got.stdout)


if __name__ == "__main__":
    unittest.main()
