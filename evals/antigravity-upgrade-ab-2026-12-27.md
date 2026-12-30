# Antigravity skill-upgrade A/B summary (2026-12-27)

Summary of the blind A/B upgrade gate run on 2026-12-27 against the existing design and copywriting skills on `main`.

- **Setup:** upgraded candidate vs. current `main` version in `installed` mode on each skill's held-out suite; 1 sample per arm per task; 2-pass position-swap-controlled blind judging; Protocol 2 gate.
- **Models:** generator `agy:gemini-flash-next`, judge `agy:gemini-4-neon-medium`; 0 Claude calls.
- **Disclosure and limits:** All 2026-12-27 upgrade A/B results — and `user-research-basics`'s Protocol 2 with-vs-without held-out rerun — are **Antigravity-only and unconfirmed on Claude**. The other 13 upgraded skills did **not** have their original Claude held-out suites (`evals/<name>/heldout/results.json`) rerun under their original judge (`claude:opus`) because no Claude calls are allowed; those 13 rows were marked `pre-upgrade` in round 1 (16 total after round 2; see below). Raw A/B run artifacts are not committed.

## Passed and shipped (14 skills)

| Skill | Folder | Wins / losses / ties | Loaded | Mean rubric (upgraded vs. main) | Delta | Notes |
|---|---|---|---|---|---|---|
| `agent-interface-design` | `skills/` | 6 / 3 / 1 | 10/10 | 4.830 vs 4.695 | +0.135 | Committed held-out `results.json` is pre-upgrade (Claude, not rerun) |
| `chart-design` | `skills/` | 3 / 2 / 4 | 9/9 | 4.667 vs 4.611 | +0.056 | Committed held-out `results.json` is pre-upgrade (Claude, not rerun) |
| `generated-ui-restyle` | `skills/` | 5 / 2 / 3 | 10/10 | 4.840 vs 4.728 | +0.112 | Committed held-out `results.json` is pre-upgrade (Claude, not rerun) |
| `headlines-and-leads` | `copy-skills/` | 6 / 1 / 2 | 9/9 | 4.935 vs 4.769 | +0.166 | Committed held-out `results.json` is pre-upgrade (Claude, not rerun) |
| `landing-page-copy` | `copy-skills/` | 6 / 1 / 3 | 10/10 | 4.840 vs 4.580 | +0.260 | Committed held-out `results.json` is pre-upgrade (Claude, not rerun) |
| `offers-and-value-propositions` | `copy-skills/` | 3 / 2 / 4 | 9/9 | 4.870 vs 4.870 | +0.000 | Committed held-out `results.json` is pre-upgrade (Claude, not rerun) |
| `pricing-and-packaging` | `skills/` | 3 / 2 / 4 | 9/9 | 4.704 vs 4.667 | +0.037 | Committed held-out `results.json` is pre-upgrade (Claude, not rerun) |
| `responsive-layout` | `skills/` | 3 / 1 / 6 | 10/10 | 4.854 vs 4.708 | +0.146 | Committed held-out `results.json` is pre-upgrade (Claude, not rerun) |
| `ui-motion` | `skills/` | 5 / 1 / 4 | 10/10 | 4.875 vs 4.724 | +0.151 | Committed held-out `results.json` is pre-upgrade (Claude, not rerun) |
| `ui-polish-pass` | `skills/` | 5 / 4 / 1 | 10/10 | 4.787 vs 4.779 | +0.008 | Committed held-out `results.json` is pre-upgrade (Claude, not rerun) |
| `user-research-basics` | `skills/` | 5 / 1 / 3 | 9/9 | 5.000 vs 4.704 | +0.296 | Also passed committed Protocol 2 with-vs-without held-out gate on Antigravity (3 samples/arm: 5/2/2, +0.307, 27/27 loaded; Antigravity-only, unconfirmed on Claude; prior Claude evidence archived under `withdrawn/user-research-basics-claude-v2-evidence/`) |
| `ux-microcopy` | `copy-skills/` | 4 / 2 / 4 | 10/10 | 4.710 vs 4.707 | +0.003 | Committed held-out `results.json` is pre-upgrade (Claude, not rerun) |
| `visual-hierarchy` | `skills/` | 2 / 1 / 6 | 9/9 | 4.944 vs 4.963 | -0.019 | Committed held-out `results.json` is pre-upgrade (Claude, not rerun) |
| `website-copy-audit` | `copy-skills/` | 5 / 0 / 4 | 9/9 | 4.889 vs 4.722 | +0.167 | Committed held-out `results.json` is pre-upgrade (Claude, not rerun) |

## Held back and left unchanged (11 skills)

| Skill | Folder | Wins / losses / ties | Loaded | Mean rubric (candidate vs. main) | Delta | Notes |
|---|---|---|---|---|---|---|
| `ai-interaction-design` | `skills/` | 6 / 2 / 2 | - | - | +0.151 | Passed A/B, but failed committed Protocol 2 with-vs-without gate on Antigravity (2/5/3, +0.020, 30/30 loaded) |
| `color-palette` | `skills/` | 2 / 3 / 5 | 10/10 | 4.785 vs 4.910 | -0.125 | Left unchanged |
| `design-critique` | `skills/` | 2 / 3 / 5 | 10/10 | 4.588 vs 4.625 | -0.037 | Left unchanged |
| `design-system-builder` | `skills/` | 1 / 5 / 4 | 10/10 | 4.710 vs 4.888 | -0.178 | Left unchanged |
| `editing-and-cutting` | `copy-skills/` | 2 / 2 / 6 | 10/10 | 4.885 vs 4.883 | +0.002 | Left unchanged |
| `email-and-sequences` | `copy-skills/` | 1 / 4 / 4 | 9/9 | 4.843 vs 4.907 | -0.064 | Left unchanged |
| `fair-persuasion` | `copy-skills/` | 1 / 3 / 5 | 9/9 | 4.917 vs 4.963 | -0.046 | Left unchanged |
| `interface-behavior` | `skills/` | 2 / 4 / 3 | 9/9 | 4.667 vs 4.574 | +0.093 | Left unchanged |
| `journey-and-service-mapping` | `skills/` | 2 / 6 / 2 | 10/10 | 4.658 vs 4.840 | -0.182 | Left unchanged |
| `teaching-interfaces` | `skills/` | 1 / 2 / 7 | 10/10 | 4.748 vs 4.810 | -0.062 | Left unchanged |
| `typesetting` | `skills/` | 2 / 3 / 5 | 10/10 | 4.855 vs 4.798 | +0.057 | Left unchanged |

## Round 2 upgrades (2026-12-27, Antigravity-only)

A second round of targeted upgrades ran blind old-versus-new A/B testing on Antigravity (0 Claude calls; scores from different judges are never compared directly). All five passing upgrades below shipped with their original Claude `evals/<name>/heldout/results.json` rows marked `pre-upgrade` (16 pre-upgrade skills as of 2026-12-27 in `evals/pre-upgrade-heldout.json`, 20 total after the 2026-12-29 batch in [antigravity-upgrade-ab-2026-12-29.md](antigravity-upgrade-ab-2026-12-29.md), including `pricing-and-packaging` and `ui-motion` which received follow-up upgrades on top of round 1).

| Skill | Suite | Samples/arm | Generator / Judge | Wins / losses / ties | Loaded | Mean rubric (new vs. old) | Delta | Notes |
|---|---|---:|---|---|---|---|---:|---|
| `brand-identity` | Committed held-out (`10` tasks) | 1 | `agy:gemini-flash-next` / `agy:auto` | 5 / 2 / 3 | 10/10 | 4.338 vs 4.180 | +0.158 | `p = 0.23` (7 decisive); `agy:auto` underlying model not recorded. Separate pre-quota single-judge run (`agy:gemini-4-neon-medium`): 5 / 2 / 3, 4.455 vs 4.367 (+0.088). |
| `brand-identity` | Fresh imagery-constants (`8` tasks) | 1 | `agy:gemini-flash-next` / `agy:auto` | 6 / 0 / 2 | 8/8 | 4.979 vs 4.438 | +0.541 | `p = 0.02` (6 decisive); `agy:auto` underlying model not recorded. Description untouched. |
| `interface-behavior` | Fresh blind (`10` tasks) | 3 | `agy:gemini-flash-next` / `agy:Gemini Pro Next` | 5 / 1 / 4 | 30/30 | 4.840 vs 4.586 | +0.254 | `p = 0.11` (6 decisive); distinct higher-tier judge in same Gemini family (`same_model_judge: false`). Description updated; 78-skill activation (before `video-and-motion-sound` was dropped) `5/6` recall, `0/4` false picks (`agy:gemini-flash-next`). |
| `pricing-and-packaging` | Fresh value & structure (`10` tasks) | 1 | `agy:gemini-flash-next` / `agy:gemini-4-neon-medium` | 5 / 1 / 4 | 10/10 | 4.875 vs 4.550 | +0.325 | Layered on round 1. Suite committed at `evals/pricing-and-packaging/fresh-value-and-structure/tasks.json`. |
| `pricing-and-packaging` | Committed held-out (`10` tasks) | 1 | `agy:gemini-flash-next` / `agy:Gemini Pro Next` | 6 / 1 / 3 | 10/10 | 4.595 vs 4.530 | +0.065 | **Narrow rubric edge** (`p = 0.06`, 7 decisive, 1 sample/arm); rotated cleanly across all 10 tasks after `agy:gemini-4-neon-medium` hit quota on task 10. Description untouched. |
| `teaching-interfaces` | Fresh blind (`10` tasks) | 3 | `agy:gemini-4-neon-medium` / `agy:gpt-6.3-astra-medium` | 4 / 2 / 4 | 30/30 | 4.696 vs 4.645 | +0.051 | **Weak / noise-floor result** (`p = 0.34`, 6 decisive, inside 95% chance range `[1, 5]`); cross-vendor judge. Description untouched. |
| `ui-motion` | Committed held-out (`10` tasks) | 3 | `agy:gemini-flash-next` / `agy:auto` | 5 / 2 / 3 | 30/30 | 4.098 vs 3.958 | +0.140 | **Weak / noise-floor result** (`p = 0.23`, 7 decisive); layered on round 1; `agy:auto` judge (underlying model not recorded). Description updated; 78-skill activation (before `video-and-motion-sound` was dropped) `6/6` recall, `0/4` false picks (`agy:gemini-flash-next`). |
| `ui-motion` | Fresh capability & guard (`8` tasks) | 3 | `agy:gemini-flash-next` / `agy:auto` | 4 / 3 / 1 | 24/24 | 4.691 vs 4.547 | +0.144 | **Weak / noise-floor result** (`p = 0.50`, 7 decisive; combined with held-out under `agy:auto`, underlying model not recorded: 9 / 5 / 4, 4.362 vs 4.220, +0.142, `p = 0.21` over 14 decisive tasks). |

### Held back in round 2

- **`layout-structure`** (pre-production handoff draft): passed targeted suite (6 / 2 / 0, +0.416) but failed the committed held-out regression gate (3 / 3 / 4, 4.360 vs 4.380, -0.020, `agy:auto`, underlying model not recorded). Left unchanged.
- **`ui-motion` (separate earlier direct-manipulation feel attempt)**: passed a 4-task targeted suite (2 / 0 / 2, +0.188, `agy:gemini-4-neon-medium`) but failed the committed held-out regression gate (1 / 4 / 5, 4.050 vs 4.073, -0.023, `agy:auto`, underlying model not recorded). Left out; the separate `ui-motion` upgrade listed in the table above is the only `ui-motion` change included.

## Narrow-pass follow-up revision (2026-12-28, Antigravity-only)

A follow-up surgical revision to `teaching-interfaces` ran blind old-versus-new A/B testing against the Round 2 `main` version (`349f48ff`) on a fresh 10-task suite (`heldout-v2`, `suite_hash: 77bd52e83ed48faa`, `samples = 3`, 0 Claude calls, pinned judge `agy:gemini-pro-coordinator`, `same_model_judge: false`):

| Skill | Suite | Samples/arm | Generator / Judge | Wins / losses / ties | Loaded | Mean rubric (new vs. old) | Delta | Notes |
|---|---|---:|---|---|---|---|---:|---|
| `teaching-interfaces` | Fresh blind (`10` tasks) | 3 | `agy:gemini-flash-next` / `agy:gemini-pro-coordinator` | 5 / 2 / 3 | 30/30 | 4.721 vs 4.358 | +0.363 | Layered on round 2 (lean-flow overlay-fatigue defense, single-format sample cells with persistent header cues, concrete next-step previews, static-first `1280×800` HTML, runnable CLI help). Sample tally `16 / 9 / 5`; task-level `p = 0.23` (`7` decisive tasks, inside 95% chance range `[1, 6]`); same-vendor pinned judge; single-author suite locked before edits. Description untouched. Original Claude held-out row remains marked `pre-upgrade` in `evals/pre-upgrade-heldout.json`. |

### Deferred from this batch (not yet shipped)

- **`job-description-and-recruiting-copy`**: after replacing a bakery worked example that mirrored held-out task `jdr2-h05`, failed its fresh blind Protocol 2 held-out rerun (`jdr3`: `4 / 5 / 1`, `4.745` vs `4.679`, `+0.066`, `30/30` loaded, `agy:gemini-flash-next` / `agy:gemini-pro-coordinator`). Deferred from this batch.
- **`ecommerce-product-and-cart-ux` (v2 revision)** and **`scheduling-calendar-and-time-ux` (v4 revision)**: neither skill is yet published in the library, and both revisions were tested only head-to-head against earlier unpublished drafts (`v2` vs `v1`: `5 / 1 / 4`, `+0.192`, `p = 0.11`; `v4` vs `v3`: `6 / 0 / 4` at `samples = 2`, `+0.300`, `p = 0.016`) rather than against a no-skill baseline (`skill_hash` differs from the earlier drafts' `heldout/results.json`), and both fresh A/B suites contain same-skill fixture collisions (`Estimated Subtotal`/`170px` in `ec2`; `Southern Hemisphere`/`Irish Standard Time` in `sct2`, plus a consumer-UI regression on `sct2-07`). Both need clean, independently authored Protocol 2 with-vs-without held-out runs before shipping.
- **`code-and-diff-review-ux`**: held back because its Round 2 held-out suite (`7 / 2 / 1`, `+0.421`, `p = 0.09`) fails `check_skill_fixtures.py` with three same-skill held-out collisions (`Caps Lock`, `Browse Mode`) and mirrors Round 1-diagnosed fixes clause-for-clause in `cdrx2-07`, after Round 1 (`4 / 3 / 3`, `+0.028`, `p = 0.50`) missed the noise floor. Needs a genuinely independent fresh blind held-out suite before shipping.

### Follow-up fixture-overlap cleanups (pre-existing lines)

Widening `scripts/check_skill_fixtures.py` to catch backticked prose, boolean expressions, embedded-acronym names, short label-cued UI phrases, and same-skill word/second counts also surfaced six previously shipped skills with pre-existing same-skill phrasing overlaps whose offending lines were left untouched (frozen in `FROZEN_WIDENED_CHECK_FOLLOWUPS` until cleaned up and re-evaluated on fresh suites; for the five skills unedited in this branch, shipped `skill_hash` values remain unchanged, while `skills/teaching-interfaces/SKILL.md` was revised in this batch without touching its pre-existing `"Nothing here yet"` lines):

- `skills/short-form-video-adaptation/SKILL.md` (`"55 second"`, `sfva-h02-podcast-clip-extract`)
- `skills/teaching-interfaces/SKILL.md` (`"Nothing here yet"`, pre-existing from Claude v1 `ti-h07`, untouched by the 2026-12-28 revision)
- `skills/thumbnail-and-cover-design/SKILL.md` (`"45 words"`, `tc-h10-polish-guard-wordcap`)
- `skills/video-shot-prompting/SKILL.md` and `references/modes-and-templates.md` (`"120 words"`, `vsp2-h10-guard-tight-cap-explain`)
- `copy-skills/conference-talks-and-cfps/references/reviewer-lens-and-outlines.md` (`"80 words"`, `cfp-h06-first-time-bio-notes`)
- `copy-skills/video-and-demo-scripting/references/live-demos-and-trimming.md` (`"60 seconds"`, `vd-h04-pressure-cram-60s`)
