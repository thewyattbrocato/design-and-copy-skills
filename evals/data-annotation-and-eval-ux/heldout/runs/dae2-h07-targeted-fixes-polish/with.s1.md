What already works stays untouched: pre-submission model stripping, per-record randomized A/B placement, equal pane width and typography, and the explicit `Undo` button for the last submitted verdict. Assuming Meadowlark evaluates legal answers against source authorities/documents during a live blind batch, here are the exact UI and state-level changes for only those four defects.

---

### 1. Anchor the `Citation fidelity` scale (replace bare `1`–`5` digits)

**UI changes**
- Replace the horizontal bare-digit row (`1  2  3  4  5`) inside the existing scoring panel with a stacked `<fieldset>` and `<legend>Citation fidelity</legend>` where each `<label>` contains the radio input, numeric code + short tier name, and a single always-visible observable criterion (no hover tooltips).
- Place a 1-line summary directly under the legend: *“Check authority existence, pinpoint accuracy, claim support, and legal qualifiers against the source.”*
- Anchor every point on the 5-point scale (never endpoints only); keep colors non-essential so digits and text carry meaning:
  - **`1` — Fabricated or contradicts source** *(Hard fail)*: Cites a non-existent authority or clause, quotes text absent from the source, or cites an authority that contradicts the stated proposition.
  - **`2` — Wrong pinpoint or material misattribution**: Authority exists, but the cited section, page, or holding does not support the claim, or omits a qualifier that reverses legal meaning.
  - **`3` — Partial or missing support**: Core claim is grounded, but a secondary legal claim lacks a citation, relies on an outdated/superseded authority unflagged, or gives an incomplete reference that cannot be verified cleanly.
  - **`4` — Accurate with minor pinpoint/format gap**: Every material proposition is supported by the cited authority; only a minor pinpoint, parenthetical, or citation-format detail is imprecise without altering meaning.
  - **`5` — Exact, verified fidelity**: Every cited authority, clause, pinpoint, and quoted phrase matches the source accurately with required qualifiers and jurisdiction preserved.
- Add an inline collapsible `<button aria-expanded="false" aria-controls="citation-rubric-drawer">Citation rubric & examples</button>` next to the legend that opens a concise inline strip with worked boundary examples (`1 vs 2`, `3 vs 4`, `4 vs 5`) reachable by mouse and keyboard — never an external wiki-only link.
- Keep **no option pre-selected** on load. Show a single-line required note field only when **`1`** is selected (*“Cite the fabricated or contradicting passage (1 sentence).”*); leave notes optional for `2`–`5`.
- *Scale option:* Retain `1`–`5` here to preserve compatibility with the current axis; if reviewers cannot consistently separate `2` from `3` or `3` from `4` during calibration, collapse to 3 anchored tiers (`Weak` / `Mixed` / `Strong`) under a new `citation_rubric_version`.

**State changes**
- Add `citation_rubric_version: 'citation-fidelity-v1'` to every new submission; tag pre-existing unanchored `1`–`5` records as `'legacy-unanchored'` so historical and anchored scores are never silently blended.
- Store:
  - `citation_fidelity_score: 1 | 2 | 3 | 4 | 5 | null`
  - `citation_fidelity_band: 'fabricated_or_contradicts' | 'misattributed_pinpoint' | 'partial_or_missing' | 'minor_format_gap' | 'exact_verified' | null`
  - `citation_hard_fail: boolean` (auto-set to `true` when score is `1`, stored separately so style or preference cannot average away a fabricated citation)
  - `citation_note: string` (required non-empty trimmed string when `citation_fidelity_score === 1`; optional otherwise)
  - `rubric_drawer_open: boolean` (ephemeral UI state; excluded from verdict payload)
- Validation: when `outcome_type === 'comparison'`, block `Submit` if `citation_fidelity_score === null`, or if `citation_fidelity_score === 1 && citation_note.trim() === ''`. (When `outcome_type === 'cannot_judge'`, bypass this axis rather than forcing a dummy score.)
- Keep `Undo` restoring `citation_fidelity_score`, `citation_fidelity_band`, `citation_hard_fail`, `citation_note`, and `citation_rubric_version`.

---

### 2. Promote `Cannot judge` out of the top-right gear overflow menu

**UI changes**
- **Remove** the `Cannot judge` action from the top-right gear overflow menu (keep only workspace/display settings in that menu; do not leave a duplicate alias inside it).
- Place `Cannot judge` as a calm, visible, low-emphasis secondary button/radio control in a **secondary exit row** directly beneath the primary verdict row (`A is better`, `Tie`, `B is better`) — visually quieter than the primary verdict controls and the `Submit` CTA, using an outline/neutral style (not destructive red) and positioned in normal tab order right after the verdict group.
- Make `Cannot judge` a **selectable state**, not an instant auto-submit click:
  - Clicking it toggles `aria-pressed="true"` / `aria-checked="true"`, reveals an inline reason fieldset + 1-sentence note input (detailed in item 4), and switches the primary submit button label from `Submit verdict` to `Submit as Cannot judge`.
  - Visually mute the `Citation fidelity` fieldset and replace its validation state with the inline line: *“Not scored — record marked Cannot judge.”*
  - If the reviewer switches back to a comparison verdict before submitting, restore any in-progress `Citation fidelity` selection and note.

**State changes**
- Delete the `cannot_judge` entry and handler from the gear-menu action map.
- Introduce a top-level discriminator `outcome_type: 'comparison' | 'cannot_judge' | null` (mutually exclusive with winner selection — never mixed into `winner`).
- Keep `stashedComparisonDraft` in local UI state while `outcome_type === 'cannot_judge'` so an accidental click does not discard an in-progress citation score before submission.
- Clear `winner`, `citation_fidelity_score`, `citation_fidelity_band`, and `citation_hard_fail` to `null`/`false` in the **submitted** payload whenever `outcome_type === 'cannot_judge'`.
- Gate `Submit`:
  - `outcome_type === 'cannot_judge'` requires `cannot_judge_reason !== null` and `cannot_judge_note.trim().length > 0`; it does **not** require `winner` or `citation_fidelity_score`.
- Feed `Cannot judge` submissions into the exact same `lastSubmittedRecord` `Undo` slot so clicking `Undo` reverts the record to pending with `cannot_judge_reason` and `cannot_judge_note` restored.

---

### 3. Remove the post-submit model reveal from the confirmation bar

**UI changes**
- Replace the flashing post-submit bar text `Recorded — Left was Model-X, Right was Model-Y` with neutral, blind confirmation copy alongside the existing `Undo` button:
  - Comparison verdict: `Saved — Record #14 recorded as Left preferred.` (or `Right preferred` / `Tie`)
  - Operational exit: `Saved — Record #14 recorded as Cannot judge (Truncated or incoherent source question).`
- Keep the confirmation bar visible until the reviewer submits the next record, clicks `Undo`, or dismisses it manually (so the `Undo` action does not disappear mid-click).
- Do not add any “Reveal models” link, tooltip, hover state, or side badge anywhere in an active batch. Surface model identities only in a **locked post-batch report** or a **separate calibration session** after all blind labels in the batch are finalized.

**State changes**
- **Strip model identities server-side from the live submission response.** Do not return or store `left_model_name`, `right_model_name`, `winning_model_id`, vendor names, cost, or latency in client state, toast props, or `data-*` attributes while `batch_status === 'active'`.
- Submit response payload while batch is active:
  ```json
  {
    "record_id": "rec_014",
    "saved_at": "2026-12-28T20:10:55Z",
    "outcome_type": "comparison",
    "selected_side": "left",
    "cannot_judge_reason": null,
    "undo_token": "tok_...",
    "batch_status": "active",
    "revealed": false
  }
  ```
- Confirmation bar client state:
  ```ts
  confirmationBanner: {
    recordId: string;
    outcomeType: 'comparison' | 'cannot_judge';
    summaryLabel: string; // e.g., "Left preferred" | "Right preferred" | "Tie" | "Cannot judge — Truncated or incoherent source question"
    undoToken: string;
    canUndo: boolean;
  } | null;
  ```
- Resolve `selected_side` (`'left' | 'right' | 'tie'`) against the stored `side_assignment` mapping strictly on the server; expose identity mapping only through a separate endpoint gated on `batch.status === 'locked'`.
- On `Undo`, revert via `undo_token`, clear `confirmationBanner`, and reload the record with the **same** server-stored `side_assignment` seed so Left and Right do not re-flip.

---

### 4. Separate genuine `Tie` verdicts from truncated or incoherent source questions

**UI changes**
- Keep `Tie` symmetric with `A is better` and `B is better`, and clarify its scope directly on the control:
  - Button label: `Tie` with a quiet 1-line inline subtitle underneath: `Valid prompt · equal quality`
- When `Tie` is selected, show:
  1. A **required 1-sentence rationale** input (*“State why both answers are equally strong on this valid prompt.”* — no multi-sentence word-count minimum; leave rationales optional on clear `A`/`B` wins).
  2. A calm inline escape cue immediately beside/under that prompt: *“Source question truncated, incoherent, or missing context? **[Switch to Cannot judge]**”* (a real button that routes directly to `Cannot judge` in one click).
- When `Cannot judge` is selected (promoted in item 2), display mutually exclusive single-select reason radios plus a **required 1-sentence note** describing the defect (e.g., *“Question cuts off before naming the governing jurisdiction.”*):
  - `Truncated or incoherent source question`
  - `Missing required source document or context`
  - `Corrupted, blank, or unreadable response`
  - `Unsupported language`
  - `Other data / ingestion defect`
- *(Scope note: if reviewers also hit valid prompts where both answers fail badly, a separate `Both weak` exit can be added in a later pass; it is omitted here to stay scoped to these four defects.)*

**State changes**
- Use a discriminated union for the saved/exported verdict so broken prompts can never land in `winner: 'tie'`:
  ```ts
  type VerdictRecord =
    | {
        record_id: string;
        schema_version: 'eval-v2';
        outcome_type: 'comparison';
        winner: 'left' | 'right' | 'tie';
        tie_rationale: string | null;       // required non-empty when winner === 'tie'; optional otherwise
        cannot_judge_reason: null;
        cannot_judge_note: null;
        citation_rubric_version: 'citation-fidelity-v1';
        citation_fidelity_score: 1 | 2 | 3 | 4 | 5;
        citation_fidelity_band:
          | 'fabricated_or_contradicts'
          | 'misattributed_pinpoint'
          | 'partial_or_missing'
          | 'minor_format_gap'
          | 'exact_verified';
        citation_hard_fail: boolean;        // true iff citation_fidelity_score === 1
        citation_note: string | null;       // required non-empty when citation_fidelity_score === 1
        excluded_from_model_metrics: false;
        route_to: 'evaluation_dataset';
      }
    | {
        record_id: string;
        schema_version: 'eval-v2';
        outcome_type: 'cannot_judge';
        winner: null;
        tie_rationale: null;
        cannot_judge_reason:
          | 'truncated_or_incoherent_prompt'
          | 'missing_source_context'
          | 'corrupted_or_blank_output'
          | 'unsupported_language'
          | 'other_data_defect';
        cannot_judge_note: string;          // required non-empty (1 concise sentence)
        citation_rubric_version: null;
        citation_fidelity_score: null;
        citation_fidelity_band: null;
        citation_hard_fail: false;
        citation_note: null;
        excluded_from_model_metrics: true;
        route_to: 'data_quality_queue';
      };
  ```
- Action `switchTieToCannotJudge()`: sets `outcome_type = 'cannot_judge'`, stashes any comparison draft, sets `winner = null`, clears `tie_rationale` error state, and moves focus to the `cannot_judge_reason` radio group (prefer this deterministic cue over keyword-blocking regexes on legal words like *“incomplete”*).
- Validation error when `outcome_type === 'comparison' && winner === 'tie' && tie_rationale.trim() === ''`: *“Briefly state why both answers are equal on this valid prompt, or switch to Cannot judge if the question is broken.”*
- Analytics & export rules:
  - Win-rate and tie-rate denominators filter strictly on `outcome_type === 'comparison'`; `cannot_judge` rows export distinctly with `excluded_from_model_metrics: true` and aggregate by `cannot_judge_reason` in `data_quality_queue`.
  - Tag pre-change `winner: 'tie'` rows with `schema_version: 'legacy-unsplit'` so analysts do not mix historical ties containing broken prompts with `eval-v2` ties.
