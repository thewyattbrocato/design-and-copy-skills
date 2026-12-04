# Contributing

Run `python3 scripts/ci_local.py` before every push. It runs every CI check in CI's order and says what to regenerate when something is stale. The checks own the mechanical rules (skill structure, links, eval file formats and gates, fixture leaks, generated README blocks and images): read a failing check's message rather than a doc.

What no check catches:

- A skill has one job and points to the neighboring skill that owns each adjacent job. Its description says when it applies and ends with what it is not for; keep it narrow.
- Wording is original (nothing pasted or closely paraphrased) and direct: no hype, emoji or filler. A number is a starting point and says so.
- Judgment calls read "Default X; change when Y", and rules describe observable outcomes. Depth goes in references/, each linked from SKILL.md with a line saying when to load it.
- No skill file repeats an eval task's names, numbers, quoted strings or scenario; worked examples use invented scenarios. Never tune a skill against the held-out tasks or the judge.
- Whoever writes held-out tasks does not read the skill. Prompts are realistic and never mention the skill or its rules; include guard tasks where a rule applied blindly is wrong.
- Changing a skill that has results means rerunning its held-out suite (python3 scripts/run_eval.py <name>) under the same judge; it ships only if it still passes and is not worse. A tie or loss is fixed or pulled, never fixed by editing tasks. Say in the pull request if you could not run it.
- Scores from different judges are never compared.
- Scripts use the standard library only, and tests never call a live model.
