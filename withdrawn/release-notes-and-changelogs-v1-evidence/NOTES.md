# release-notes-and-changelogs, Round 1 held-out set (v1): pass

Evidence only. Round 1 tested the initial draft (`v1`, `skill_hash` `f2da4a16556461a9`) on blind held-out suite A (`suite_hash` `5e05258dbdfad658`), written before any skill text existed.

- Antigravity-tested: generator `agy:gemini-flash-next`, judge `agy:gpt-6.3-astra-medium`, installed mode (global user skills were available to both arms), 3 samples per arm, 10 tasks, seed 0, 2026-12-26.
- Loaded-only result: with 5 wins, without 3 losses, 2 ties over 10 tasks; mean rubric `4.729` with, `4.343` without (`+0.386`, plain pass). Skill loaded in 30 of 30 with-skill samples.
- Preserved here because Round 2 (`10 / 0 / 0`, `+0.972`) tested v2 on a fresh 10-task suite B whose rubrics were written knowing the general craft defects observed in Round 1. Scores from different judges are not compared directly.
