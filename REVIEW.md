# Review guide

How to review a pull request in this repository. The checks in `.github/workflows/checks.yml` already cover skill structure, links, eval file formats, fixture leaks and the generated README blocks and images, so do not repeat them by hand. Spend the review on what no check can see. [CONTRIBUTING.md](CONTRIBUTING.md) holds the rules for writers; this file is the reviewer's side of them.

## Always flag

- **Skill text copied from an eval.** A skill file that repeats a held-out task's names, numbers, quoted strings or scenario. Worked examples must use invented scenarios.
- **A skill tuned to its test.** Edits that track the held-out tasks or the judge's wording instead of the job the skill does.
- **Changed tasks, gates or stored results.** Any edit to a held-out task, a pass gate or a stored run that makes a result look better. A tie or a loss is fixed in the skill or the skill is pulled.
- **A changed skill with no rerun.** A skill that has results was edited and the pull request does not say its held-out suite was rerun under the same judge, or say why it could not be.
- **Scores compared across judges.** Any table, claim or sentence that sets results from two different judges side by side.
- **A skill doing two jobs.** The description should say when the skill applies and end with what it is not for, and the skill should point to the neighbor that owns each adjacent job.
- **Pasted or closely reworded source text.** Wording must be original. Also flag hype, emoji and filler.
- **Weakened checks.** A removed or skipped test, a loosened assertion, a check dropped from the workflow, or a change to `.no-mistakes.yaml`, `.agents/hooks.json` or `scripts/stop_hook.py` that makes them catch less. These need a stated reason in the pull request.
- **A new dependency.** Scripts and tests use the Python standard library only, CI installs nothing, and tests never call a live model.
- **Secrets or personal data.** Keys, tokens, private paths or real customer details anywhere, including stored runs.

## Usually fine, do not flag

- Em dashes and en dashes inside skill text, eval tasks and stored answers. Some skills teach them. Tooling and top-level files stay free of them, and the Stop hook checks that.
- Large diffs under `evals/*/runs/`, `evals/*/heldout/runs/` and `withdrawn/`. They are stored evidence. Check that they belong to the change, not their wording.
- Regenerated files (README tables, charts, gallery, share images, film). The `--check` steps prove they match their inputs.
- Style preferences in Python that no test or rule in this repository asks for.

## How to report

- Lead with what blocks the merge. Give a file and line for each blocking finding and say what would fix it.
- Keep blocking findings apart from suggestions, and say "no blocking findings" plainly when there are none.
- On a second look, review only what changed since the first one. Do not raise new points on lines that were not touched unless they block the merge.
- If you could not verify something, such as a rerun you had no access to, say so instead of guessing.
