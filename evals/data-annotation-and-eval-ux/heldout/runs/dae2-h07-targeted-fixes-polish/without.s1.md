No workspace redesign is needed. Keep pre-judgment model-name stripping, per-record A/B side randomization, locked equal pane width and typography, the explicit `Undo` button, and the gear menu (for any other workspace settings) exactly as they are. Below are the exact UI and state-level deltas for only the four specified defects.

---

### 1. Anchor `Citation fidelity` (`1`–`5` + `N/A`)

Keep the existing control cardinality (whether one control per pair or one per pane) and placement; replace bare digits with anchored options and always-visible definitions so reviewers never rely on memory or hover tooltips.

**UI changes**
- Render each option inside a single `role="radiogroup"` (`aria-labelledby` → `Citation fidelity`) with **digit + short fixed anchor + one-line criterion always visible** (stack vertically if horizontal layout would wrap unevenly; do not widen panes):
  - **`1` — Fabricated / contradictory:** Cites a non-existent authority, points to an unrelated source, or asserts a holding opposite to the cited authority.
  - **`2` — Unsupported / mischaracterized:** Authorities appear real, but key legal claims are uncited, rely on wrong-jurisdiction/overruled law without flagging it, or materially distort what the source holds.
  - **`3` — Mixed / partially verified:** Core proposition is generally supported, but secondary claims are uncited, overstated, or imprecise (or pin cites are wrong enough to impede verification).
  - **`4` — Substantively faithful, minor flaws:** All material claims map to accurate, governing, properly characterized sources; only non-substantive issues appear (e.g., minor formatting or trivial pin-cite slips).
  - **`5` — Exact & verifiable:** Every material claim is backed by accurate, current, correctly scoped authority with exact pin cites and faithful quotation or paraphrase; zero required citations missing.
- Add a clearly separated non-numeric option adjacent to `1`–`5`:
  - **`N/A` — No citations applicable:** Only when neither the prompt nor the response makes citable legal/source claims (e.g., pure formatting or rewrite). Include a one-line helper note: *Do not use `N/A` for uncited legal claims (score `1` or `2`). If required source material is missing, use `Cannot judge`.*
- Accessibility & input rules:
  - No default selection on load (never pre-select `3`).
  - Bind each radio's `aria-describedby` to its inline definition text and expose `digit + anchor` as its accessible label (e.g., `"3 — Mixed / partially verified"`).
  - Keep `1`–`5` keyboard shortcuts (when focus is outside text inputs) and standard arrow-key navigation within the radiogroup.

**State-level changes** *(apply to the existing `Citation fidelity` object — per record or per `left`/`right` side)*
- `citation_fidelity_score`: `null | 1 | 2 | 3 | 4 | 5` (default `null`).
- `citation_fidelity_na`: `boolean` (default `false`; mutually exclusive with `citation_fidelity_score` — selecting `N/A` sets score to `null`; selecting `1`–`5` sets `na` to `false`).
- `citation_fidelity_rubric_version`: `"citation_fidelity_v1"` (immutable tag saved with every submitted verdict so dashboards never silently pool legacy unanchored digits with anchored scores).
- **Validation & analytics:**
  - For substantive verdicts (`left_better`, `right_better`, `tie`), require `citation_fidelity_score !== null || citation_fidelity_na === true` (if currently required); otherwise show inline error: `"Select Citation fidelity (1–5) or N/A."`
  - For `cannot_judge`, disable the control and serialize `citation_fidelity_score: null`, `citation_fidelity_na: false`.
  - Exclude `citation_fidelity_na === true` from numeric means; track `na_rate` separately to spot rubric misuse.

---

### 2. Move `Cannot judge` to the primary verdict row

Stop treating `Cannot judge` as a settings action; expose it alongside the substantive verdicts while keeping it visually distinct from `Tie`.

**UI changes**
- Remove `Cannot judge` from the top-right gear overflow menu. Leave any remaining settings items untouched.
- Place `Cannot judge` inline in the primary verdict row immediately after `Left better` / `Tie` / `Right better`, separated by a subtle vertical divider (e.g., `16px` gap + hairline) and styled with a neutral/secondary outline treatment (not the active winner fill).
- Assign a non-conflicting keyboard shortcut (e.g., `C` when focus is outside text inputs — avoid `1`–`5`, `Ctrl/Cmd+Z`, and `U` to prevent confusion with `Undo`).
- Use the existing single **`Submit`** button (do **not** auto-submit on click of `Cannot judge`, so misclicks are prevented and `Undo` behaves identically).
- When `Cannot judge` is selected, expand a compact single-row inline reason selector directly beneath the verdict row (no modal):
  - `source_truncated` — **Source truncated** (question or context cut off)
  - `source_incoherent` — **Source incoherent** (garbled, contradictory, or unanswerable prompt)
  - `missing_context` — **Missing context** (refers to an attachment/source not provided)
  - `out_of_scope_or_corrupt` — **Corrupt / broken record** (empty output, encoding garbage, render failure)
  - `insufficient_expertise` — **Needs specialist review** (outside reviewer's legal domain/jurisdiction)
  - `other` — **Other** (shows inline single-line required note input, e.g., min 10 trimmed chars)

**State-level changes**
- Promote `"cannot_judge"` into the primary verdict union:
  - `verdict`: `"left_better" | "right_better" | "tie" | "cannot_judge" | null`
  - `cannot_judge_reason`: `"source_truncated" | "source_incoherent" | "missing_context" | "out_of_scope_or_corrupt" | "insufficient_expertise" | "other" | null`
  - `cannot_judge_note`: `string | null` (trimmed; required only when `cannot_judge_reason === "other"`, optional otherwise)
  - `verdict_entry_surface`: `"primary_row"` (lightweight telemetry tag to compare against historical `"gear_menu"` usage)
- **Draft preservation & submit serialization:**
  - Switching from a substantive verdict to `cannot_judge` caches current axis selections in client-only `draft_axes_backup` so clicking back before submit restores them. On **submit**, serialize `citation_fidelity_score: null` and `citation_fidelity_na: false` whenever `verdict === "cannot_judge"`.
  - Disable `Submit` while `verdict === "cannot_judge"` and either `cannot_judge_reason === null` or (`cannot_judge_reason === "other"` and `!cannot_judge_note?.trim()`).
- **Undo & scoring:**
  - Store `cannot_judge` submissions in the same `last_submitted_verdict` undo slot as substantive verdicts.
  - Exclude `cannot_judge` from win-rate, Bradley-Terry/Elo, `tie_rate`, and numeric `Citation fidelity` denominators.
  - Route by reason code in downstream exports: `source_truncated` / `source_incoherent` → dataset hygiene; `missing_context` / `out_of_scope_or_corrupt` → ingestion QA; `insufficient_expertise` → specialist queue.

---

### 3. Keep the post-submit confirmation bar strictly blinded

Unblinding right after submit undermines blinding twice: reviewers can reverse a verdict via `Undo` after seeing model identity, and per-record reveals let reviewers fingerprint style/formatting across subsequent items in the same batch.

**UI changes**
- Keep the confirmation bar's position, timing, and existing `Undo` button unchanged. Replace only its text:
  - Before: `Recorded — Left was Model-X, Right was Model-Y`
  - After (echo only the blinded choice so misclicks are still easy to spot before hitting `Undo`):
    - `Verdict recorded — Left better`
    - `Verdict recorded — Right better`
    - `Verdict recorded — Tie`
    - `Verdict recorded — Cannot judge (Source truncated)` *(or the selected reason label)*
- Remove any model names, version strings, provider labels, expandable "details" chevrons, hover tooltips, `aria-label` strings, `data-*` attributes, and console logs containing model identity from the judging view.

**State-level & API changes**
- **Enforce blinding at the API boundary, not only in rendering:** Strip `left_model_id`, `right_model_id`, `left_model_name`, `right_model_name`, `winner_model_id`, `model_metadata`, and `side_assignment` from **both**:
  - the record-fetch response (`GET` next pair), and
  - the verdict-submit response (`POST` verdict) and any event-stream message delivered to the reviewer client.
- Resolve `left`/`right` → canonical model IDs strictly server-side using the stored randomization map keyed by `(record_id, assignment_id)`.
- Define the submit response and `last_confirmation` client state without identity fields so regressions fail type/schema validation:
  ```json
  {
    "submission_id": "sub_...",
    "record_id": "rec_...",
    "verdict": "left_better",
    "cannot_judge_reason": null,
    "recorded_at": "2026-12-28T20:10:37Z",
    "undo_available": true,
    "undo_token": "tok_..."
  }
  ```
- **Undo & audit behavior:**
  - `Undo` uses `submission_id` + `undo_token` and restores the record in its **original randomized A/B side placement** (no re-randomization on undo, avoiding confusion without leaking identity).
  - Mark undone submissions server-side as append-only audit rows (`is_undone: true`, `undone_at`, `supersedes_submission_id` on the replacement row) instead of hard-deleting them; score only active rows.
  - Restrict any model-level reveal strictly to a separate post-batch/admin summary view that is unavailable while a reviewer still has an active queue or an active `undo_available` window for that batch.

---

### 4. Separate genuine `Tie` from truncated/incoherent prompts

Do not add modal friction to legitimate ties; make the boundary unmistakable at the control, offer a 1-click redirect when `Tie` is selected, and trigger a conditional override guard only when a prompt looks mechanically broken.

**UI changes**
- Keep primary button labels compact and add permanent 1-line micro-captions directly under both buttons in the verdict row (building on #2):
  - **`Tie`** — `Equal valid answers`
  - **`Cannot judge`** — `Truncated / incoherent / unjudgeable`
- When `Tie` is selected, display a single non-modal inline line beneath the verdict row (zero extra clicks required for valid ties):
  - *`Use Tie only when the prompt is intact and both answers are comparable. Question truncated or incoherent?`* **`Switch to Cannot judge`**
- Note the intact-but-weak distinction in that line or tooltip: two equally flawed answers on an **intact** prompt are still `Tie` (with low `Citation fidelity` scores such as `1` or `2`); a broken **source prompt** is `Cannot judge`.
- **Conditional guard for detectable prompt anomalies only:** If automated checks flag the source question as possibly truncated/corrupted (e.g., mid-word/mid-sentence cutoff, `[TRUNCATED]` marker, unbalanced quotes/brackets, empty/near-empty text, or `\uFFFD` replacement characters) AND the reviewer selects `Tie`, render an inline warning directly above `Submit` and pause submission until one action is chosen:
  - **`Switch to Cannot judge`** (pre-selects editable `source_truncated` or `source_incoherent`)
  - **`Keep as Tie`** (one deliberate override click; unblocks `Submit`)

**State-level changes**
- Add `verdict_taxonomy_version: "verdict_v2"` so historical overloaded `tie` records are never silently pooled with post-fix `tie` records.
- Enforce strict **mutual exclusivity invariants** client- and server-side:
  - If `verdict === "tie"`: `cannot_judge_reason === null`, `cannot_judge_note === null`, and `Citation fidelity` satisfies the substantive rule from #1.
  - If `verdict === "cannot_judge"`: `cannot_judge_reason !== null`, and `citation_fidelity_score === null`, `citation_fidelity_na === false`.
- Add minimal prompt-guard and redirect state:
  - `prompt_integrity_flag`: `"none" | "possible_truncation" | "possible_corruption"` (read-only metadata computed from the source prompt; does not modify pane layout).
  - `tie_override_after_prompt_warning`: `boolean` (default `false`; set `true` only when the reviewer clicks `Keep as Tie` on a flagged prompt, retained for QA spot-checks).
  - `switched_from_tie_to_cannot_judge`: `boolean` (optional telemetry flag to verify habit-click redirects during rollout).
- **Atomic redirect transition (`Switch to Cannot judge`):** Sets `verdict = "cannot_judge"`, moves any existing axis selections into `draft_axes_backup`, resets `tie_override_after_prompt_warning = false`, pre-selects `cannot_judge_reason` only when `prompt_integrity_flag !== "none"` (`possible_truncation` → `source_truncated`, `possible_corruption` → `source_incoherent`), and still requires clicking `Submit`.
- **Separated metric definitions & adjudication:**
  - `tie_rate = count(verdict == "tie") / count(verdict in {"left_better", "right_better", "tie"})`
  - `cannot_judge_rate = count(verdict == "cannot_judge") / count(all_submitted_verdicts)`
  - On dual-annotated items, route any `(substantive verdict or tie)` vs `cannot_judge (source_truncated | source_incoherent)` pair to prompt-hygiene review rather than counting it as a preference disagreement.

---

### Delta Summary: Record State Fields

| Field | Type / Values | Added / Changed By |
|---|---|---|
| `citation_fidelity_score` | `null \| 1 \| 2 \| 3 \| 4 \| 5` (no default) | #1 (cleared on `cannot_judge` / `N/A`) |
| `citation_fidelity_na` | `boolean` (default `false`) | #1 (mutually exclusive with score) |
| `citation_fidelity_rubric_version` | `"citation_fidelity_v1"` | #1 |
| `verdict` | `"left_better" \| "right_better" \| "tie" \| "cannot_judge" \| null` | #2, #4 |
| `cannot_judge_reason` | `source_truncated \| source_incoherent \| missing_context \| out_of_scope_or_corrupt \| insufficient_expertise \| other \| null` | #2, #4 (`null` unless `cannot_judge`) |
| `cannot_judge_note` | `string \| null` (required if `reason === "other"`) | #2 |
| `verdict_entry_surface` | `"primary_row"` | #2 (rollout telemetry) |
| `verdict_taxonomy_version` | `"verdict_v2"` | #4 |
| `prompt_integrity_flag` | `"none" \| "possible_truncation" \| "possible_corruption"` | #4 (read-only metadata) |
| `tie_override_after_prompt_warning` | `boolean` (default `false`) | #4 |
| `switched_from_tie_to_cannot_judge` | `boolean` (default `false`) | #4 (rollout telemetry) |
| `last_confirmation` *(client-only)* | `{ submission_id, verdict, cannot_judge_reason, recorded_at, undo_available }` | #3 (**no** model/side-identity fields) |
| `draft_axes_backup` *(client-only)* | Transient snapshot of in-progress axis values | #2, #4 (never submitted when `cannot_judge`) |
| `is_undone`, `undone_at`, `supersedes_submission_id` *(server audit)* | Append-only audit metadata | #3 |
