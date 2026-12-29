What already works — stripping model names before judgment, randomizing A/B sides per load, locking equal pane width/typography, and offering 1-click Undo on the last saved item — stays untouched. Below are the exact UI and state-level changes for only the four listed issues.

---

### 1. Anchor the `Tone & empathy` scale

**UI change**
- Replace the bare `1`, `2`, `3`, `4`, `5` inline radios with stacked radio rows (or equal-height bordered radio cards) inside the existing `<fieldset>` / `<legend>Tone & empathy</legend>`. Keep the same number of `Tone & empathy` controls the screen already renders (per-pane or single-axis).
- **Default choice: switch to 3 behaviorally anchored tiers** (`Weak`, `Mixed`, `Strong`) so analysts stop inventing private definitions for indistinguishable middle numbers:
  - **Weak** — Ignores or dismisses the customer's stated problem or urgency; uses curt, defensive, or blaming phrasing (e.g., cites policy or refuses without acknowledging impact).
  - **Mixed** — Polite and respectful, but formulaic or miscalibrated (e.g., generic `"Sorry for the inconvenience"` that ignores the specific issue, stiff/scripted phrasing, or excessive apologizing).
  - **Strong** — Acknowledges the specific issue and impact in plain, natural language, matches urgency without over-apologizing, and stays non-defensive while stating the next step.
- Put each 1–2 line definition **directly on its radio option** — never inside a hover tooltip or external wiki link.
- Add a collapsed-by-default inline `<details>` toggle (`Boundary examples`) right under the legend with one short `Mixed vs Strong` snippet pair, reachable by mouse and keyboard.
- *If downstream reporting requires keeping 5 discrete levels*, keep 5 **only** if analysts reliably separate all 5 behaviors in calibration — and anchor **every single point** (never endpoints only):
  - `1 — Dismissive / blaming`: Blames the customer, sounds defensive or curt, or ignores stated frustration/urgency.
  - `2 — Transactional / cold`: Not rude, but zero acknowledgement of the customer's situation; reads like a raw policy dump.
  - `3 — Generic courtesy`: Boilerplate apology or opener without referencing the specific issue; neutral but flat.
  - `4 — Attentive / mostly natural`: Acknowledges the specific issue appropriately with minor stiffness, repetition, or wordiness.
  - `5 — Specific, warm, well-calibrated`: Validates the exact impact naturally, matches urgency without over-apologizing, and guides cleanly to the next step.

**UI states**
- `unselected` (initial default; never pre-selected): empty radio indicator, neutral border.
- `selected`: non-color cue (filled radio dot + stronger border + bold tier label, not tint alone).
- `validation_error`: if Submit is clicked with no selection on a judged verdict, keep focus near the fieldset and show inline helper text: `"Select a Tone & empathy level before submitting."`
- `examples_collapsed` (default) / `examples_expanded`: toggles inline boundary examples without losing current selections.

**State / schema change**
- Replace untagged `tone_empathy: 1 | 2 | 3 | 4 | 5 | null` with:
  - `tone_empathy: "weak" | "mixed" | "strong" | null` (or `1 | 2 | 3 | 4 | 5 | null` only if keeping the fully anchored 5-point variant)
  - `tone_rubric_version: "v2_3pt_anchored"` (or `"v2_5pt_anchored"`). Tag legacy rows `"v1_5pt_unanchored"` so reports never mix unanchored historical scores with anchored ones.

---

### 2. Surface `Skip` outside the `...` overflow menu

**UI change**
- Move `Skip` out of the `...` overflow menu next to `Submit`. If `Skip` was the only item in that menu, remove the `...` button completely; if unrelated secondary utilities exist (e.g., copy record ID), leave only those in it.
- Place `Skip` in a **visually quieter secondary exit row / group** separated from the primary `Submit` button (e.g., left side of the action footer or a quiet secondary row directly below the verdict controls; subtle outline or ghost button style, never visually competing with `Submit`).
- Label it `Skip` with brief inline clarification on the exit group (shared with Fix 4's `Cannot judge`): `"Skip defers this item for another pass."`

**UI states**
- `default` (always enabled while `is_saving === false`): clickable **even when winner and `Tone & empathy` are unselected** — rubric validation must never block `Skip`.
- `saving` (`is_saving === true`): disabled alongside `Submit` and `Cannot judge` to prevent double-writes.
- `saved_skip`: advances cleanly and triggers the neutral confirmation bar with the existing 1-click `Undo` (`"Skipped item #<id> — Undo"`).
- No required text box for `Skip`; optionally allow a 1-line note only if reviewers want to explain why they deferred.

**State / schema change**
- Save `Skip` as its own operational exit, completely separate from verdict fields:
  - `disposition: "skipped"`
  - `winner: null`, `tone_empathy: null`, `cannot_judge_reason: null`
  - `skip_note: string | null` (optional)
  - `counts_toward_eval: false`
  - `queue_action: "requeue_to_pool"` (eligible for another pass; never counted in model win rate, tie rate, or tone averages)
- Extend the existing Undo buffer to hold `previous_disposition: "pending"` and the analyst's `draft_snapshot` so clicking Undo returns the skipped record to its exact prior in-progress selections.

---

### 3. Remove mid-batch post-submit model reveals

**UI change**
- Replace the post-submit toast copy `"Saved! A was Mistral-7B, B was Custom-v3"` with neutral record-level confirmation keeping the existing 1-click `Undo` button:
  - Verdict saved: `"Saved item #<record_id>."` + `[Undo]`
  - Skip saved: `"Skipped item #<record_id>."` + `[Undo]`
  - Cannot judge saved: `"Flagged item #<record_id> as cannot judge."` + `[Undo]`
- Keep the confirmation cue calm, non-blocking, and visible long enough to catch a mis-click. Do not place a `"Reveal"` button, model badge, version tag, or hover tooltip on the toast or queue while the batch is open.

**UI states**
- `batch_status === "open"`: zero model identity anywhere in the client UI, toast, or Undo bar.
- `batch_status === "closed"` (all blind labels locked): model identities and aggregate win rates appear **only** in the separate post-batch review or calibration view, never inside an active judging session.
- `undone` (while `batch_status === "open"`): returns to the saved item still strictly blinded (`Response A` / `Response B`) with the **exact same A/B side assignment** as before submit so panes do not flip after Undo.

**State / API / payload change**
- **Enforce server-side, not just in toast UI**: while `batch.status !== "closed"`, omit `a_model`, `b_model`, `winner_model`, `side_mapping`, and vendor/version metadata from:
  - the pre-submit item fetch response,
  - the post-submit `POST` response,
  - client store / `localStorage` / Undo snapshot.
- Save response returns only `{ record_id, disposition, saved_at, undo_token, side_assignment_id }`.
- Keep `{ side_assignment_id, A: model_id, B: model_id }` exclusively server-side and join model names only after `batch.locked_at` is set.
- Delete the toast reveal state (`reveal_payload` / `revealed_models`) from client state completely.

---

### 4. Separate `Tie` from malformed / missing-context prompts

**UI change**
- Keep `Tie` inside the valid-prompt verdict group (`A is better` | `B is better` | `Tie`) and tighten its inline microcopy directly on the control (not hover-only):
  - `Tie` — `"Equal quality (valid prompt)"`
- Add a distinct `Cannot judge` button in the **same separated secondary exit row as `Skip`** (Fix 2), clearly apart from the winner buttons and `Submit`:
  - `Cannot judge` — `"Malformed prompt or missing context (excluded from scoring)"`
- Clicking `Cannot judge` opens a compact **inline tray** (no blocking modal) containing:
  - Required structured reason radio group:
    - `Malformed prompt` (garbled, truncated, contradictory, or unintelligible customer input)
    - `Missing context` (references a missing attachment, prior turn, ticket, or account detail not shown)
    - `Other invalid input` (requires the 1-line note to name the defect)
  - Required 1-line text input (`"What is broken or missing?"` — one concise sentence, no inflated word minimum).
  - Tray actions: `Confirm Cannot judge` and `Cancel`.
- Require a short 1-sentence rationale on **`Tie`** as well (`"Tie-breaker — why are A and B equal?"`, inline below the verdict group when `Tie` is selected). Keep rationale **optional** on `A is better` and `B is better` wins so straightforward items stay fast.

**UI states**
- `verdict === "tie"` (valid prompt):
  - Shows required 1-line tie-breaker input.
  - `Tone & empathy` remains required.
  - `Submit` stays disabled until both `Tone & empathy` and a non-empty trimmed rationale are present; attempting Submit shows inline validation text (`"Add a one-sentence tie-breaker before submitting."`).
- `exit_tray === "cannot_judge"` open:
  - Visually dims `winner` and `Tone & empathy` with `"Not required for Cannot judge"` (do **not** wipe draft values while the tray is open, so clicking `Cancel` restores the analyst's work intact).
  - `Confirm Cannot judge` stays disabled until a reason radio is chosen and the trimmed 1-line note is non-empty.
  - `Cancel` closes the tray and restores active validation on the untouched draft.
- `saved_cannot_judge`: clears draft for the saved record, advances, and triggers `"Flagged item #<record_id> as cannot judge — Undo"`. Clicking `Undo` restores `disposition: "pending"`, the prior `draft_snapshot`, and the same blinded A/B assignment.

**State / schema change**
- Split `disposition` from `winner` so `tie` never absorbs broken prompts:

```ts
type EvalSubmission =
  | {
      record_id: string;
      side_assignment_id: string;
      disposition: "judged";
      winner: "a" | "b" | "tie";
      tone_empathy: "weak" | "mixed" | "strong"; // or 1|2|3|4|5 if fully anchored
      tone_rubric_version: "v2_3pt_anchored";
      tie_schema_version: "v2_separated";
      rationale: string | null; // required non-empty when winner === "tie"; optional for "a"|"b"
      counts_toward_eval: true;
    }
  | {
      record_id: string;
      side_assignment_id: string;
      disposition: "skipped";
      winner: null;
      tone_empathy: null;
      skip_note: string | null; // optional
      counts_toward_eval: false;
      queue_action: "requeue_to_pool";
    }
  | {
      record_id: string;
      side_assignment_id: string;
      disposition: "cannot_judge";
      winner: null;
      tone_empathy: null;
      cannot_judge_reason: "malformed_prompt" | "missing_context" | "other_invalid_input";
      rationale: string; // required 1-sentence note
      counts_toward_eval: false;
      queue_action: "route_to_data_quality";
    };
```

- **Undo state contract (reusing existing 1-click Undo)**:
  ```ts
  type LastActionUndo = {
    record_id: string;
    undo_token: string;
    saved_disposition: "judged" | "skipped" | "cannot_judge";
    side_assignment_id: string; // preserved so panes never swap on Undo
    draft_snapshot: {
      winner: "a" | "b" | "tie" | null;
      tone_empathy: "weak" | "mixed" | "strong" | null;
      rationale: string;
      skip_note: string;
      cannot_judge_reason: "malformed_prompt" | "missing_context" | "other_invalid_input" | null;
    };
  };
  ```
- **Analytics & migration guardrail**: compute win rate, tie rate, and tone averages strictly over `disposition === "judged"`; report `cannot_judge` separately by `cannot_judge_reason` (input-defect volume) and `skipped` separately (deferred items). Tag pre-change ties as `tie_schema_version: "v1_unseparated"` so historical contaminated ties stay separated from clean `v2_separated` ties.
