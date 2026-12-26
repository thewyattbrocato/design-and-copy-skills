# ui-polish-pass held-out run before the page-and-focus reference

Evidence only. This is the earlier held-out result for ui-polish-pass (2026-10-27), replaced in place when the page-and-focus access reference was added and the held-out suite was rerun (squashed into commit `31ef465f`).

- Generator Sonnet, judge Opus, installed mode, 3 samples per arm, 10 tasks, 2026-10-27, suite_hash 9691a58d2b29bb24 (the tasks and rubrics are unchanged in the rerun).
- Loaded-only: with 7 wins, without 2, 0 ties over 9 tasks; mean rubric 3.867 with, 3.5 without. All samples: 7 / 3 / 0. Gate: pass.
- Cross-model check, Haiku (the `secondary` block): loaded-only 2 / 0 / 2 over 4 tasks, mean rubric 3.159 with, 2.892 without; all samples 4 / 3 / 3.
- Only results.json is retained; the generated answers and judgments from that intermediate run were not kept after the pre-release squash into commit `31ef465f`.
