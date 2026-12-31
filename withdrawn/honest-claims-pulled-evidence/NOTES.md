# honest-claims: removed on 2026-12-30

Evidence only. The skill was published, stopped showing a benefit on the current Sonnet, was revised twice and was then removed.

All runs below: generator `claude-sonnet-5-6` (`--model sonnet`), judge `claude:opus`, installed mode, 3 samples per arm, 10 tasks, seed 0. Tallies are wins / losses / ties against no skill on the tasks where the skill loaded, with the mean rubric difference.

| Version | Blind suite | Committed suite |
|---|---|---|
| Published text before its last small revision | not run | 1 / 2 / 6, -0.056, fail |
| Last published text | 3 / 4 / 3, -0.011, fail (suite from an earlier comparison) | not run on this text |
| Revision 1 | 1 / 3 / 5, +0.049, fail (new suite) | 2 / 4 / 3, -0.075, fail |
| Revision 2 | 3 / 2 / 3, +0.057, narrow pass (second new suite) | 2 / 4 / 3, +0.018, fail |

- The bar was a pass on both a new blind suite and the committed suite, with two revisions at most. Neither revision met it.
- Every margin is inside the range chance alone would produce. This shows no measurable benefit, not harm.
- `claude-sonnet-5-6` without the skill already scored about 4.5 of 5 on these tasks.
- `heldout/` holds the tasks, answers and results of revision 2 on the committed suite. The blind suites are not in this repository.
- The earlier published result (6 / 1 / 1 on `claude-sonnet-5-5`) is under `withdrawn/honest-claims-v3-evidence/`. It came from a different generator, so the scores are not comparable.
- Other skills still name honest-claims in their "not for" text, mostly followed by "if installed". They were left as tested, because an edit would invalidate held-out results that cannot all be rerun under their original judge.
