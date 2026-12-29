These changes preserve everything already working on the screen (pre-judgment stripping, A/B randomization on load, locked equal pane width/typography, and the 1-click Undo button for the last action) and modify only the four listed issues.

---

### 1. Anchor the `Tone & empathy` `1–5` scale

**UI changes**
- Replace the bare `1`–`5` labels with a **number + short anchor** directly visible on each radio option, paired with an always-visible 1-line behavioral definition (never hover/tooltip-only):
  - **`1` · Dismissive** — Blames, talks down, or ignores frustration; makes the customer feel unheard.
  - **`2` · Robotic** — Polite boilerplate or overly curt; misses emotional context and feels scripted.
  - **`3` · Neutral** — Respectful and clear, but flat; neither warms the interaction nor harms it.
  - **`4` · Warm** — Naturally acknowledges the issue or frustration; reassuring without sounding canned.
  - **`5` · Empathetic** — Calm, tailored care for the customer's exact situation; builds trust without over-apologizing.
- **Layout:** Keep the existing radio group in place. If rendered horizontally with room, place `number + short anchor` on each control and align a compact 5-column definition strip directly beneath it; if horizontal space is tight, stack as 5 rows (`1 · Dismissive — ...`). If the `1–5` control is scored separately for Response A and Response B, show the shared definition legend once directly under the `Tone & empathy` heading instead of duplicating it per pane.
- **Scope note:** The definitions above assume an absolute `1–5` quality rating. If this control is actually a single comparative A-vs-B axis, use symmetric anchors (`1` = `A much better`, `2` = `A slightly better`, `3` = `About equal`, `4` = `B slightly better`, `5` = `B much better`) and tag `axis_mode` accordingly.
- **Accessibility & keyboard:** Wrap in `<fieldset><legend>Tone &amp; empathy</legend>...</fieldset>`, link each `<input type="radio">` to its visible short label, point `aria-describedby` to its 1-line definition, and keep a visible `:focus-visible` ring. If number keys `1–5` are unassigned, map them when focus is not inside a text input/textarea.

**State-level changes**
- **No pre-selected default:** Initialize `tone_empathy` to `null` (or `{ a: null, b: null }` if scored per side) — never default to `3`. Block `Submit` until explicitly set; bypass this requirement for `Skip` and `Flag bad prompt`.
- **Version the rubric:** Persist `rubric_version: "tone_empathy_v2"` (and `axis_mode: "absolute_1_5" | "comparative_1_5"`) on every saved verdict so analytics keep pre-fix unanchored ratings separate from post-fix anchored ratings.
- **Draft & Undo:** Reset `tone_empathy` to `null` when loading the next pair; snapshot and restore the exact selection(s) inside `last_action` on 1-click Undo.

---

### 2. Surface `Skip` directly in the action bar

**UI changes**
- Move `Skip` out of the `...` overflow menu into a **visible, low-emphasis outlined/tertiary button** in the existing action bar, placed to the left of `Submit` with clear horizontal spacing so it never competes with `Submit` or invites misclicks.
- If `Skip` was the only item inside `...`, remove the `...` trigger entirely; otherwise leave the remaining menu items untouched.
- Keep `Skip` **enabled at all times** (never gated on `Tone & empathy` or A/B/Tie selection).
- Keep it **1-click with no confirmation modal** — the existing 1-click Undo button covers accidental skips.
- Give it an explicit accessible name (`Skip this pair`) and, only if unassigned, a non-colliding shortcut hint (e.g., `S`, ignored inside text inputs).

**State-level changes**
- Save as a distinct event: `outcome: "skipped"` with `winner: null` and `tone_empathy: null` (never recorded as a tie or blank verdict).
- **Queue routing (reviewer-level deferral):**
  - Record `analyst_id` in `item.excluded_reviewer_ids` so the pair does not immediately loop back to the same analyst in the same session.
  - Increment `item.skip_count`; keep the item eligible for a *different* analyst until `skip_count >= MAX_SKIPS` (e.g., `3`), at which point route it to `needs_adjudication` instead of cycling indefinitely.
- **Progress accounting:** Track `skipped` separately from `completed` and `flagged_invalid` (`progress: { completed, skipped, flagged_invalid, total }`).
- **Draft & Undo:** Discard any half-filled draft inputs on advance, but capture them (plus the exact `presentation_id` / A-B ordering) in `last_action` so Undo reverts `outcome: "skipped"`, removes `analyst_id` from `excluded_reviewer_ids`, decrements `skip_count`, and restores the draft without re-randomizing sides.
- **No identity leak:** Never reveal model names on skip (see Fix 3).
- **Toast copy:** `Skipped — pair moved out of your queue.` paired with the existing 1-click `Undo` control.

---

### 3. Remove post-submit model reveals

**UI changes**
- Change the post-submit toast:
  - **Remove:** `Saved! A was Mistral-7B, B was Custom-v3`
  - **Replace with:** `Saved.` (retaining the existing 1-click `Undo` button alongside it, announced via `role="status"` / `aria-live="polite"`).
- Ensure **no model name, checkpoint ID, provider label, color indicator, badge, or running per-model win count** renders anywhere in toasts, tooltips, `aria-live` announcements, DOM `data-*` attributes, or summary banners during active evaluation.
- **If the team still wants feedback/transparency:** Show only **aggregate completion status** after a batch finishes (e.g., `Batch complete — 40 rated, 3 skipped, 1 flagged`). Any item-level reveal must live outside the active eval screen behind a finalized, permanently locked read-only archive where Undo and re-scoring are disabled — and note that even post-batch reveals can teach model style tells if the same analysts judge the same model pair in future batches.

**State-level changes**
- **Strip model identities from active API responses and client state** (not just from the rendered toast):
  - `POST /eval/verdicts` returns **only**:
    ```ts
    {
      verdict_id: string;
      outcome: "verdict" | "skipped" | "invalid_prompt";
      status: "saved";
      saved_at: string;
      undo_token: string;
      progress: { completed: number; skipped: number; flagged_invalid: number; total: number };
    }
    ```
    Omit `model_a`, `model_b`, `side_mapping`, `is_swapped`, and any origin-encoding field or debug header. Keep `presentation_id -> { left_model_id, right_model_id }` strictly server-side, joined only at reporting/aggregation time.
  - Delete any `revealedModels`, `lastReveal`, `modelNames`, or `sideMap` fields from the eval client store, toast state, URL params, and analytics/error-tracking breadcrumbs (log `verdict_id` and `outcome` only).
- **Undo taint guard:** Persist `reveal_policy: "blind_no_reveal_v2"` and `revealed_to_reviewer: false` on new records. Enforce server-side: if `revealed_to_reviewer === true` (e.g., via any future archive/replay path), reject Undo or resubmission with `409 Conflict` so a revealed pair can never re-enter blind scoring.
- **Historical cutover:** Use `reveal_policy: "blind_no_reveal_v2"` (and/or a cutover timestamp) to separate pre-fix post-reveal sessions from clean blind sessions in analysis.

---

### 4. Separate `Tie` from malformed / missing-context prompts

**UI changes**
- **Keep `Tie` as one control** (do not split into `Both good` / `Both bad` as part of this polish) and attach a 1-line helper via `aria-describedby`:
  - **`Tie`** — `Equal quality on a valid prompt (equally good or equally bad).`
- **Add a separate `Flag bad prompt` button** as a quiet outlined/tertiary control next to `Skip`, visually separated from the `{A, Tie, B}` verdict group and from `Submit` so it never reads as a fourth preference option. (Optional unassigned shortcut: `F`, ignored inside text inputs.)
- Clicking `Flag bad prompt` opens a **compact inline popover** anchored to the button (not a full-screen modal; `Esc` cancels cleanly with drafts intact):
  - Single-select reason options:
    - **`Missing context`** — References an unattached order, screenshot, or prior message needed to judge.
    - **`Malformed or truncated`** — Cut off, garbled text, or raw template tokens.
    - **`Empty or non-support input`** — Blank, spam, or accidental paste.
    - **`Other`** — Any other prompt defect.
  - Optional (never required) single-line `Note` input.
  - 1-line guardrail inside the popover: *"If the prompt is simply brief or vague and a good reply would ask a clarifying question, judge the replies instead."*
  - Primary popover button: **`Confirm flag`** (disabled until one reason is selected).
- Confirming bypasses `Tone & empathy` and `A/B/Tie` validation and clears draft ratings on advance (while snapshotting them for Undo).
- **Toast copy:** `Flagged for prompt review.` paired with the existing 1-click `Undo` control (no model reveal).

**State-level changes**
- Replace the overloaded `winner` field with a **discriminated `outcome` union** enforced in TypeScript, API validation, and DB `CHECK` constraints so a prompt defect can never be saved as a tie or carry a stray tone score:
  ```ts
  type EvalRecord = {
    verdict_id: string;
    pair_id: string;
    presentation_id: string; // server-side only mapping to A/B models
    analyst_id: string;
    outcome_model: "v2";
    reveal_policy: "blind_no_reveal_v2";
    revealed_to_reviewer: false;
  } & (
    | {
        outcome: "verdict";
        winner: "a" | "b" | "tie";
        tone_empathy: 1 | 2 | 3 | 4 | 5; // or { a: 1|2|3|4|5; b: 1|2|3|4|5 }
        rubric_version: "tone_empathy_v2";
        axis_mode: "absolute_1_5" | "comparative_1_5";
        prompt_issue_reason: null;
        prompt_issue_note: null;
      }
    | {
        outcome: "skipped";
        winner: null;
        tone_empathy: null;
        rubric_version: null;
        prompt_issue_reason: null;
        prompt_issue_note: null;
      }
    | {
        outcome: "invalid_prompt";
        winner: null;
        tone_empathy: null;
        rubric_version: null;
        prompt_issue_reason:
          | "missing_context"
          | "malformed_or_truncated"
          | "empty_or_off_topic"
          | "other";
        prompt_issue_note: string | null;
      }
  );
  ```
- **Queue transition (item-level defect):** Track `item.prompt_flag_count` and add `analyst_id` to `item.excluded_reviewer_ids`. Using a configurable `PROMPT_QUARANTINE_THRESHOLD`:
  - `1` (recommended default for immediate waste reduction): transition immediately to `quarantined_prompt_review` and remove from active grading.
  - `2` (if over-flagging is a concern): transition to `needs_prompt_verification` for one independent reviewer (flagger excluded) before moving to `quarantined_prompt_review`.
- **Metrics isolation:** Exclude `outcome: "invalid_prompt"` (and `"skipped"`) from win-rate, tie-rate, Elo/Bradley-Terry, `Tone & empathy` aggregates, and quality inter-rater agreement. Report `invalid_prompt_rate` (by `prompt_issue_reason`) and `skip_rate` as separate dataset/workflow hygiene metrics.
- **Undo behavior:** Clicking Undo marks the flag record `reverted: true`, decrements `prompt_flag_count`, removes `analyst_id` from `excluded_reviewer_ids`, returns `item.status` to `active` (unless triage has already edited/locked the prompt — in which case leave state unchanged and show `Prompt already in review; undo unavailable.`), and restores the exact `presentation_id` and any prior draft selections.
- **Historical cutover:** Keep pre-cutover `Tie` rows marked as legacy (`outcome_model: "v1"` or `null`); do not retroactively guess which older ties were malformed prompts.

---

### Combined Action & State Matrix

| Action | Requires `Tone & empathy` + `A/Tie/B` | Saved `outcome` | `winner` / `tone_empathy` | Queue transition | Toast copy | Undo restores |
|---|---|---|---|---|---|---|
| **Submit** | Yes (`null` blocked) | `"verdict"` | Set (`rubric_version: "tone_empathy_v2"`) | Counted in `completed`; marked graded for analyst | `Saved.` | Same `presentation_id` + saved selections |
| **Skip** | No | `"skipped"` | `null` / `null` | `excluded_reviewer_ids` + `skip_count++` (→ `needs_adjudication` at `MAX_SKIPS`) | `Skipped — pair moved out of your queue.` | Same `presentation_id` + prior draft; rolls back skip |
| **Flag bad prompt** | No (reason required) | `"invalid_prompt"` | `null` / `null` | `prompt_flag_count++` → `quarantined_prompt_review` (or `needs_prompt_verification` if threshold `2`) | `Flagged for prompt review.` | Same `presentation_id` + prior draft; reverts flag unless triage locked |

*(None of the three actions expose model names in UI, toast, client state, or API response; server returns `409 Conflict` on Undo if `revealed_to_reviewer` is ever `true`.)*

If you want to verify the exact `absolute_1_5` vs. `comparative_1_5` polarity of `Tone & empathy` (and whether it's scored once per pair or separately for A and B), or whether Northwind prefers `PROMPT_QUARANTINE_THRESHOLD = 1` vs `2`, let me know and I can tighten the snippet to match your repo's schema directly.
