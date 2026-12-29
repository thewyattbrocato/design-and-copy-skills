#!/usr/bin/env python3
"""Bounded Stop hook: fast checks on what this branch changed, run when a coding agent tries to finish.

Wired into Antigravity through .agents/hooks.json (`--antigravity`: the answer is JSON on stdout and the exit code
is always 0). Without that flag it speaks the exit-code contract: 0 lets the agent stop, 2 sends it back with the
failures on stderr.

What it checks, only on files that differ from the merge base with origin/main (or from HEAD when there is no
origin/main) plus untracked files, and never on the stored answers under withdrawn/ and evals/*/runs/:
  - no em dash or en dash on a line added to tooling or top-level files (scripts/, tests/, .github/, .agents/ and
    files at the repository root); skill text, eval tasks and docs/ may use them, some skills teach them
  - changed .py files parse, changed .json files load
  - scripts/validate_skills.py passes, when a skill folder or a script changed

It never runs the unit tests or the full CI list; `python3 scripts/ci_local.py` does that before a push.

Bounded by design:
  - After MAX_FAILURES blocked stops in a row the next failing stop is let through with a notice, so an agent is
    never trapped. A passing run, a tree with nothing changed, or `--reset` arms it again.
  - The whole run is capped at HARD_LIMIT seconds, under the 30 second hook timeout. A check that cannot finish in
    time lets the stop through.
  - It lets the stop through at once when the session ended for any reason other than a normal finish (a
    terminationReason such as TERMINAL_ERROR or a user cancel), on input it cannot read, outside a git work tree,
    when the counter file cannot be written, or when DESIGN_AND_COPY_SKILLS_SKIP_STOP_HOOK=1.

Standard library only.
"""
import argparse
import ast
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
import time
from pathlib import Path

DEFAULT_ROOT = Path(__file__).resolve().parent.parent
MAX_FAILURES = 3
HARD_LIMIT = 25.0
GIT_TIMEOUT = 8.0
MAX_LINES_PER_CHECK = 12
MAX_REASON_CHARS = 2000
MAX_SCAN_BYTES = 2_000_000
SKIP_ENV = "DESIGN_AND_COPY_SKILLS_SKIP_STOP_HOOK"
STATE_DIR_ENV = "STOP_HOOK_STATE_DIR"
NORMAL_FINISH = "NO_TOOL_CALL"
DASHES = (("\u2014", "em dash"), ("\u2013", "en dash"))
# Stored model answers and renders are evidence, not source (the same folders .ignore hides from search).
EVIDENCE = re.compile(r"^(withdrawn/|evals/[^/]+/runs/|evals/[^/]+/heldout/runs/)")
DASH_FREE = ("scripts/", "tests/", ".github/", ".agents/")
VALIDATOR = "scripts/validate_skills.py"
VALIDATOR_TRIGGERS = ("skills/", "copy-skills/", "withdrawn/", "scripts/")
HUNK = re.compile(r"^@@ -\d+(?:,(\d+))? \+(\d+)(?:,(\d+))? @@")


def parse_payload(raw):
    """(payload dict, readable). Empty stdin is a readable empty payload."""
    if not raw or not raw.strip():
        return {}, True
    try:
        data = json.loads(raw)
    except ValueError:
        return {}, False
    return (data, True) if isinstance(data, dict) else ({}, False)


def ended_abnormally(payload):
    """True when the session did not finish normally: TERMINAL_* errors, cancels and anything else that is not
    the plain no-more-tool-calls finish. Blocking those would only fight a session that is already over."""
    reason = payload.get("terminationReason")
    return isinstance(reason, str) and bool(reason) and reason != NORMAL_FINISH


def run_cmd(cmd, cwd, timeout, env=None):
    """(return code, combined output), or (None, '') when it timed out or could not start."""
    if timeout <= 0:
        return None, ""
    try:
        got = subprocess.run(cmd, cwd=str(cwd), capture_output=True, text=True, timeout=timeout, env=env,
                             stdin=subprocess.DEVNULL, encoding="utf-8", errors="replace")
    except (subprocess.TimeoutExpired, OSError):
        return None, ""
    return got.returncode, "\n".join(part for part in (got.stdout.rstrip("\n"), got.stderr.strip()) if part)


def git(root, deadline, env, *args):
    cmd = ["git", "--no-optional-locks", "-c", "core.quotePath=false", "-C", str(root), *args]
    return run_cmd(cmd, root, min(GIT_TIMEOUT, deadline - time.monotonic()), env)


def added_lines(diff_text):
    """{path: [(line number, text)]} for every added line of a `git diff -U0` patch.

    Hunk sizes come from the @@ header, so an added line that itself starts with `++ ` or `@@` is still read as
    content. A file with no added text (deleted, binary, mode change) keeps an empty list."""
    found, path, old_left, new_left, lineno = {}, None, 0, 0, 0
    for line in diff_text.split("\n"):
        if old_left or new_left:
            if line.startswith("+") and new_left:
                if path is not None:
                    found[path].append((lineno, line[1:]))
                lineno += 1
                new_left -= 1
                continue
            if line.startswith("-") and old_left:
                old_left -= 1
                continue
            if line.startswith("\\"):
                continue
            old_left = new_left = 0
        if line.startswith("+++ "):
            target = line[4:].split("\t")[0]
            path = target[2:] if target.startswith("b/") else None
            if path is not None:
                found.setdefault(path, [])
            continue
        m = HUNK.match(line)
        if m:
            old_left = int(m.group(1)) if m.group(1) is not None else 1
            lineno = int(m.group(2))
            new_left = int(m.group(3)) if m.group(3) is not None else 1
    return found


def changes(root, deadline, env=None):
    """{path: [(line number, added text)]} for tracked changes since the base plus untracked files, or None when
    git cannot answer in time (not a work tree, timeout)."""
    code, _ = git(root, deadline, env, "rev-parse", "--is-inside-work-tree")
    if code != 0:
        return None
    base = "HEAD"
    code, out = git(root, deadline, env, "merge-base", "HEAD", "origin/main")
    if code == 0 and out.strip():
        base = out.strip()
    elif git(root, deadline, env, "rev-parse", "--verify", "--quiet", "HEAD^{commit}")[0] != 0:
        base = None  # a repository with no commit yet: everything is untracked or staged
    found = {}
    if base:
        code, out = git(root, deadline, env, "diff", "--no-ext-diff", "--no-color", "--no-renames", "-U0", base, "--")
        if code != 0:
            return None
        code, names = git(root, deadline, env, "diff", "--no-renames", "--name-only", "--diff-filter=d", "-z", base, "--")
        if code != 0:
            return None
        found = {p: [] for p in names.split("\0") if p}
        for path, lines in added_lines(out).items():
            if path in found:
                found[path] = lines
    code, out = git(root, deadline, env, "ls-files", "--others", "--exclude-standard", "-z")
    if code != 0:
        return None
    for path in (p for p in out.split("\0") if p):
        found[path] = whole_file_lines(root / path)
    return {p: lines for p, lines in found.items() if not EVIDENCE.match(p)}


def whole_file_lines(path):
    """Every line of an untracked text file, numbered; [] for a binary, huge or unreadable one."""
    try:
        if path.is_symlink() or not path.is_file() or path.stat().st_size > MAX_SCAN_BYTES:
            return []
        return list(enumerate(path.read_text(encoding="utf-8").split("\n"), 1))
    except (OSError, UnicodeDecodeError):
        return []


def check_dashes(changed):
    problems = []
    for path in sorted(changed):
        if "/" in path and not path.startswith(DASH_FREE):
            continue
        for lineno, text in changed[path]:
            for char, name in DASHES:
                if char in text:
                    problems.append(f"{path}:{lineno}: added line has an {name} (use a plain hyphen)")
    return problems


def check_syntax(root, changed):
    problems = []
    for rel in sorted(changed):
        path = root / rel
        if not rel.endswith((".py", ".json")) or path.is_symlink() or not path.is_file():
            continue
        try:
            text = path.read_text(encoding="utf-8")
            if rel.endswith(".py"):
                ast.parse(text, filename=rel)
            else:
                json.loads(text)
        except SyntaxError as e:
            problems.append(f"{rel}:{e.lineno or 1}: Python syntax error: {e.msg}")
        except json.JSONDecodeError as e:
            problems.append(f"{rel}:{e.lineno}: invalid JSON: {e.msg}")
        except (OSError, ValueError) as e:
            problems.append(f"{rel}: cannot read as UTF-8 text: {e}")
    return problems


def clip(lines):
    lines = [ln for ln in lines if ln.strip()]
    if len(lines) <= MAX_LINES_PER_CHECK:
        return "\n".join(lines)
    return "\n".join(lines[:MAX_LINES_PER_CHECK] + [f"... ({len(lines) - MAX_LINES_PER_CHECK} more lines)"])


def run_checks(root, timeout=HARD_LIMIT, env=None):
    """(failures, state): failures is [(label, detail)]; state is 'checked', 'nothing' (no relevant change) or
    'unknown' (git or a check could not finish, so the stop is let through)."""
    deadline = time.monotonic() + max(0.5, min(float(timeout), HARD_LIMIT))
    changed = changes(root, deadline, env)
    if changed is None:
        return [], "unknown"
    if not changed:
        return [], "nothing"
    failures = []
    for label, problems in (("em/en dashes", check_dashes(changed)), ("syntax", check_syntax(root, changed))):
        if problems:
            failures.append((label, clip(problems)))
    if (root / VALIDATOR).is_file() and any(p.startswith(VALIDATOR_TRIGGERS) for p in changed):
        code, output = run_cmd([sys.executable, "-B", str(root / VALIDATOR), "--root", str(root)], root,
                               deadline - time.monotonic(), env)
        if code is None:
            return failures, "unknown"
        if code != 0:
            failures.append(("validate skills", clip(output.splitlines())))
    return failures, "checked"


def counter_path(root, env):
    state_dir = Path(env.get(STATE_DIR_ENV) or tempfile.gettempdir())
    key = hashlib.sha256(str(root).encode("utf-8")).hexdigest()[:16]
    return state_dir / f"design-and-copy-skills-stop-hook-{key}.count"


def read_count(path):
    try:
        if path.is_symlink():
            return 0
        return max(0, int(path.read_text(encoding="utf-8").strip() or "0"))
    except (OSError, ValueError):
        return 0


def write_count(path, value):
    """True when the count was stored. A symlink is refused so the hook cannot be pointed at another file."""
    try:
        if path.is_symlink():
            return False
        path.write_text(f"{value}\n", encoding="utf-8")
        return True
    except OSError:
        return False


def clear_count(path):
    if path.exists() and not path.is_symlink():
        write_count(path, 0)


def format_reason(failures, attempt):
    parts = [f"stop-hook: checks failed (failure {attempt} of {MAX_FAILURES} before the cap). "
             "Fix the errors below, then finish again."]
    parts += [f"[{label}]\n{detail}" if detail else f"[{label}] failed" for label, detail in failures]
    text = "\n".join(parts)
    if len(text) > MAX_REASON_CHARS:
        text = text[:MAX_REASON_CHARS - 16].rstrip() + "\n... (truncated)"
    return text


def main(argv=None, stdin_text=None, env=None, stdout=None, stderr=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--antigravity", action="store_true", help="answer in Antigravity's JSON contract (always exit 0)")
    p.add_argument("--reset", action="store_true", help="clear the consecutive failure counter and exit")
    p.add_argument("--root", default=str(DEFAULT_ROOT))
    p.add_argument("--timeout", type=float, default=HARD_LIMIT, help=f"seconds; can shorten the {HARD_LIMIT:g}s cap, not extend it")
    args = p.parse_args(argv)
    env = os.environ if env is None else env
    out = sys.stdout if stdout is None else stdout
    err = sys.stderr if stderr is None else stderr

    def allow(note=None):
        if note:
            err.write(f"stop-hook: {note}\n")
        if args.antigravity:
            out.write("{}\n")
        return 0

    def block(reason):
        err.write(reason + "\n")
        if args.antigravity:
            out.write(json.dumps({"decision": "continue", "reason": reason}) + "\n")
            return 0
        return 2

    root = Path(args.root).resolve()
    counter = counter_path(root, env)
    if args.reset:
        if not write_count(counter, 0):
            err.write(f"stop-hook: cannot write {counter}\n")
            return 1
        return allow()
    if env.get(SKIP_ENV) == "1":
        return allow()
    raw = stdin_text
    if raw is None:
        raw = "" if sys.stdin is None or sys.stdin.isatty() else sys.stdin.read()
    payload, readable = parse_payload(raw)
    if not readable or ended_abnormally(payload):
        return allow()

    failures, state = run_checks(root, args.timeout, env)
    if state == "unknown":
        return allow("git or a check did not answer in time, nothing blocked.")
    if not failures:
        clear_count(counter)
        return allow()
    count = read_count(counter)
    if count >= MAX_FAILURES:
        return allow(f"checks still fail, but {MAX_FAILURES} stops in a row were already blocked; allowing stop. "
                     "Fix the failure or run `python3 scripts/stop_hook.py --reset` to arm it again.")
    if not write_count(counter, count + 1):
        return allow(f"checks fail, but {counter} cannot be written, so the {MAX_FAILURES}-failure cap cannot be "
                     "tracked; allowing stop.")
    return block(format_reason(failures, count + 1))


if __name__ == "__main__":
    sys.exit(main())
