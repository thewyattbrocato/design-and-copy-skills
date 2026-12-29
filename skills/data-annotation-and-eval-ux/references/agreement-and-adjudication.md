# Agreement and adjudication

Use this guide when designing dual-blind independent labeling, hidden QA/benchmark checks, disagreement-adjudication consoles, and dataset-export provenance metadata.

## Dual-blind independence

Agreement measured between two people who can see each other's answers is theater, not quality control.

- **Hide peer labels, rationales, and identities completely** while an item is open for independent labeling. Showing Annotator 1's pick to Annotator 2 "to save time" triggers anchoring bias: Annotator 2 disproportionately agrees with the first label, inflating measured agreement while burying real errors and unclear rules.
- **Assign duplicate items randomly across annotators** so no fixed senior/junior pair sees every overlap.
- **Track calibration independently**: when two people disagree frequently, inspect whether the guideline leaves a gray zone before assuming one person is careless.

## Benchmark and QA item hygiene

Visible QA checks change reviewer behavior immediately and destroy their diagnostic value.

- **Never display visible benchmark, canary, gold, or honeypot badges** on known QA control items inside the live labeling queue. Make benchmark records visually identical in layout, timing, metadata, and shortcut behavior to ordinary items.
- **Frame benchmark checks for calibration and coaching**, not punitive surveillance: surface missed gold items calmly in a separate review view with the rule passage attached so reviewers align on edge cases.
- **Isolate QA records in exports** via an explicit internal flag (e.g., `is_benchmark: true`, omitted from training splits unless intentionally included as seed examples).

## Fair, neutral disagreement adjudication

Adjudication exists to resolve genuine ambiguity carefully — not to rubber-stamp whichever reviewer holds a higher title.

- **Show the full source artifact clearly** at the top or primary pane with neutral highlights on referenced excerpts so the adjudicator verifies facts directly instead of trusting a summary alone.
- **Use neutral aliases with equal visual weight**: label columns `Annotator 1` and `Annotator 2` (randomized column order, matching typography and card chrome). Never display job titles, reviewer seniority ranks, decorative highlight borders, or star badges before the verdict is submitted.
- **Start the final verdict form completely neutral**: leave every final-label control unselected (or explicitly unconfirmed) rather than pre-filling one annotator's selection to "save clicks." Pre-filling biases reviewers toward inertia.
- **Expose field-level agreement vs disagreement beyond color alone**: mark each attribute with explicit text badges or icons (`Match` vs `Disagree`, check vs split glyph) alongside subtle neutral fills, and keep both annotators' short rationales directly beside their picks.
- **Require a concise adjudication rationale** citing which rule or source passage settled the conflict.

## Separating rubric ambiguity from annotator error

A disagreement does not always mean a reviewer made a mistake. Conflating all disagreements into "annotator error" hides broken guidelines and burns team trust.

Always give adjudicators an explicit **root-cause selector** separate from the final label:

- **Guideline gap (update rules)** — both picks are defensible under the current text; log this directly to the guideline backlog.
- **Reviewer slip** — the rule is clear and one selection misread it or skipped a required detail.
- **Damaged or out-of-scope source** — source record is broken, missing context, or outside taxonomy scope.

Tag exported rows with provenance (`status`: `unanimous` | `adjudicated` | `excluded_corrupted` | `guideline_gap_pending`, `guideline_version`, `root_cause`, and anonymized `annotator_count` — keeping adjudication notes linked for auditability without exposing raw reviewer identities downstream).
