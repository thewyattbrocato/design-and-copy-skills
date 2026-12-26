# agent-interface-design guard tightening: failed fresh-set evidence (change pulled)

Tasks written by an independent blind writer who had not read the skill or existing evals, committed before the skill text was edited (squash-merged in [PR #3](https://github.com/thewyattbrocato/design-and-copy-skills/pull/3), `4e2d52ac`). Run once on a candidate guard-tightening edit to `skills/agent-interface-design/` (generator `claude-sonnet-5-6`, judge `claude:opus`, installed mode, 3 samples, seed 0): **FAIL** — loaded-only `1` win / `2` losses / `5` ties over `8` of `9` tasks (`23` of `27` samples), mean rubric `4.469` against `4.504` (`-0.035`).

What happened:
- `claude-sonnet-5-6` baseline scored `4.504` overall (`4.59` mean across the 6 core tasks), producing `1/0/5` on core tasks (`aid-r2-outbound-followup-critique` `+0.33`).
- On `aid-r2-guard-wordcap-safety-setup`, the edit fixed word-cap and safety-question compliance (`4.50` vs `4.38`, `+0.12` rubric), but lost pairwise because baseline explicitly mentioned refund proof/verification thresholds.
- On `aid-r2-guard-single-decision-archive`, the with-skill arm still added unrequested features (`3.69` vs `4.12`, `-0.44`).
- `aid-r2-guard-polish-v1-spec` did not load (`0/3` samples).

Because the edit failed the fresh blind held-out gate, the edits to `skills/agent-interface-design/` were reverted (`git checkout HEAD -- skills/agent-interface-design/`) and this failed run is archived here honestly.
