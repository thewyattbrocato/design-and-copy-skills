Your current screen already handles pre-submission model stripping, per-load A/B randomization, equal pane width/typography, and 1-click Undo well—keep all four untouched. Below are the exact UI and state-level changes for only the four remaining issues.

---

### 1. Anchor the `Tone & empathy` scale

**Decision:** Commit to a **3-point behaviorally anchored scale** (recommended for speed and consistent scoring across reviewers) rather than bare `1`–`5` numbers. Only keep 5 points if analysts consistently distinguish all 5 levels *and* downstream reporting requires a `1`–`5` column—if so, anchor every point below (never just the endpoints).

**UI changes**
- Wrap the control in `<fieldset><legend>Tone &amp; empathy</legend>...</fieldset>` with nothing pre-selected on load.
- Replace the bare `1 2 3 4 5` radio strip with labeled radio rows showing the short name plus one observable criterion directly underneath (linked via `aria-describedby`, never hidden in a hover tooltip or external wiki link):
  - **`1 · Dismissive or robotic`** — Ignores the customer's stated problem or frustration; blames, sounds defensive, or copies stiff boilerplate with no tailored acknowledgment.
  - **`2 · Polite but flat`** — Courteous and avoids blame, yet uses only a generic opener (e.g., *"I understand your concern"*) without acknowledging the specific issue or urgency.
  - **`3 · Attuned and warm`** — Names the customer's specific situation or inconvenience in plain language; stays calm and helpful without scripted filler or over-apologizing.
- *(If reporting requires preserving `1`–`5`)* Use all-point observable anchors instead:
  - **`1 · Hostile or blaming`** — Dismisses, lectures, or blames the customer.
  - **`2 · Cold or mechanical`** — Template-only reply; ignores frustration or urgency.
  - **`3 · Polite and neutral`** — Respectful wording, generic acknowledgment only.
  - **`4 · Reassuring and clear`** — Names the specific issue naturally and guides the next step calmly.
  - **`5 · Exceptionally attuned`** — Matches emotional stakes (urgency, repeat friction, relief) naturally with zero canned filler or over-apology.
- Add a keyboard- and mouse-reachable collapsed inline toggle beside the legend (`Boundary examples`, `<button aria-expanded>`) holding 2–3 short worked Northwind Support pairs (e.g., *blaming customer vs. owning friction*, *over-apologizing vs. specific acknowledgment*).
- Keep this axis attached to its existing scoring target (chosen response or item). Disable or hide it as not applicable when the analyst enters `Cannot judge / Skip` mode (see Fixes 2 & 4).

**State changes**
- `tone_empathy_score: 1 | 2 | 3 | null` (or `1 | 2 | 3 | 4 | 5 | null` only under the 5-point anchored option). Default `null` on every item load.
- `rubric_version: "tone_3pt_anchored_v1"` (bump the version string on rollout so legacy unanchored `1`–`5` rows are never pooled with newly anchored scores).
- Validation: `Submit` remains blocked (with an inline cue naming `Tone & empathy` as missing) while `exit_mode === "verdict"` and `tone_empathy_score === null`. When `exit_mode === "cannot_judge"`, skip this requirement and persist `tone_empathy_score: null`.

---

### 2. Promote `Skip` out of the `...` overflow menu

**UI changes**
- Remove `Skip` from the `...` overflow menu next to `Submit` (and delete the `...` menu entirely if `Skip` was its only entry).
- Place a calm, visible secondary button directly in the action bar, labeled **`Cannot judge / Skip`**, so Fixes 2 and 4 share one unambiguous operational exit rather than two competing buttons:
  ```text
  [ A is better ]  [ Tie ]  [ B is better ]   |   [ Cannot judge / Skip ]        [ Submit ]
                   Valid prompt · equal quality    (outlined, quiet style)        (primary)
  ```
- Separate **`Cannot judge / Skip`** from the verdict radio group with a vertical divider/gap, style it quieter than the primary action (neutral outline/ghost button), and place it in natural Tab order right after the verdict group and before `Submit`.
- Clicking **`Cannot judge / Skip`** toggles inline exit mode (expanding the reason picker from Fix 4 beneath the action bar) and relabels the primary action from **`Submit`** to **`Skip item`**. Never silently drop the record on a single stray click.
- If the screen already binds single-key shortcuts, guard any listener attached to the promoted action so it ignores events inside `<input>`, `<textarea>`, `<select>`, `[contenteditable]`, open dialogs, active IME composition (`event.isComposing === true` or `event.keyCode === 229`), and `event.repeat` on submission.

**State changes**
- Replace `overflowMenuOpen` / menu-item dispatch with `exit_mode: "verdict" | "cannot_judge"` (default `"verdict"` on load).
- Entering `"cannot_judge"` stores the analyst's in-progress selection inside `draft_verdict_backup: { verdict, tone_empathy_score }` without clearing `rationale` (in case they already typed e.g. *"missing order ID"*). Toggling back to a verdict button restores that draft immediately; committing as `"cannot_judge"` discards the backup and saves `verdict: null` and `tone_empathy_score: null`.
- Keep the existing 1-click Undo contract identical for skipped items (Undo restores the skipped item to the screen with its prior `exit_mode` and `skip_reason`).

---

### 3. Remove model reveals from the post-submit toast

**Why:** Item-by-item reveals (`A was Mistral-7B, B was Custom-v3`) teach reviewers surface tells (formatting habits, list density, phrasing quirks) and break blinding on every remaining record in the batch.

**UI changes**
- Replace the toast text immediately:
  - After a verdict: **`Item #142 saved`** + **`[Undo]`**
  - After a skip: **`Item #142 skipped — Missing context`** + **`[Undo]`**
- Render the toast in a non-blocking `aria-live="polite"` region that stays visible long enough to catch a mis-click (for example, until the next submission or manual dismiss, rather than flashing away briefly).
- Do not display model names, version tags, vendor names, or win/loss badges anywhere on the toast, item rail, or live DOM during an active batch.
- Move model-identity reveals (`A -> model`, `B -> model`) strictly to a **post-batch review** view unlocked only after the blind batch closes, or to a separate calibration session outside live queues.

**State & API changes**
- **Server / submit response:** Strip `side_a_model`, `side_b_model`, and `model_mapping` from `POST /evaluations` (and all active-queue reads) while `batch.status !== "closed"`. Keep the hidden `A/B -> model` mapping server-side only, gated behind `batch.reveals_enabled: boolean` derived from `batch.status === "closed"`.
- **Toast state:** Replace `{ savedItemId, revealA, revealB }` with:
  ```json
  {
    "submission_id": "sub_901",
    "item_id": "nw_142",
    "record_status": "evaluated",
    "skip_reason": null,
    "can_undo": true
  }
  ```
- **Undo state:** Store `last_submission_id` and preserve the item's original `side_assignment_seed` when Undo reopens the record, so Response A and Response B never swap sides during a reversal.

---

### 4. Separate valid `Tie` from malformed / missing-context exits

**UI changes**
- Keep **`Tie`** inside the verdict radio group solely for valid prompts, with persistent helper text right beneath/inside the button (not a tooltip): **`Valid prompt · both equally good`**.
- Route malformed or missing-context prompts exclusively through the promoted **`Cannot judge / Skip`** exit (Fix 2). When active, reveal a compact single-select reason picker directly beneath the action bar (no generic `Other` catch-all):
  - `Malformed prompt` — Garbled, blank, or broken customer message
  - `Missing context` — Missing attachment, order ID, prior turn, or required state
  - `Truncated or corrupted output` — Cut-off or unreadable response
  - `Unsupported language` — Outside the task's evaluation language scope
- **Rationale gating (diagnostic signal without busywork):**
  - `A is better` / `B is better`: rationale **optional**.
  - `Tie`: rationale **required** — short prompt: *"In one sentence, note why both responses are equally good on this valid prompt."* (No high word minimum.)
  - `Cannot judge / Skip`: `skip_reason` **required** + short rationale **required** — *"In one sentence, note what is malformed or missing."*

**State & schema changes**
- Separate evaluation outcome (`verdict`) from operational validity (`record_status`) so downstream win/loss/tie analytics exclude damaged items automatically by filtering `record_status = "evaluated"`.

```json
// Valid Tie (counted in win/loss/tie rates)
{
  "submission_id": "sub_901",
  "item_id": "nw_142",
  "batch_id": "batch_2026_12",
  "record_status": "evaluated",
  "verdict": "tie",
  "skip_reason": null,
  "tone_empathy_score": 2,
  "rubric_version": "tone_3pt_anchored_v1",
  "rationale": "Both confirm refund eligibility under policy with equally neutral phrasing."
}

// Operational exit (excluded from tie rates; routed to data-hygiene queue)
{
  "submission_id": "sub_902",
  "item_id": "nw_143",
  "batch_id": "batch_2026_12",
  "record_status": "skipped_cannot_judge",
  "verdict": null,
  "skip_reason": "missing_context",
  "tone_empathy_score": null,
  "rubric_version": "tone_3pt_anchored_v1",
  "rationale": "Customer references an attached screenshot and order ID absent from the prompt."
}
```

- **State invariants (enforce client- and server-side):**
  - `record_status === "evaluated"` → `verdict ∈ {"a_better", "b_better", "tie"}`, `skip_reason === null`, `tone_empathy_score !== null`; if `verdict === "tie"`, `rationale.trim().length > 0`.
  - `record_status === "skipped_cannot_judge"` → `verdict === null`, `skip_reason ∈ {"malformed_prompt", "missing_context", "truncated_or_corrupted", "unsupported_language"}`, `tone_empathy_score === null`, `rationale.trim().length > 0`.
  - **Routing:** `skipped_cannot_judge` rows route to a data-hygiene/source-fix queue, never into model tie counts.
  - **Undo transition:** Reopening a saved `tie` restores `exit_mode: "verdict"`, `verdict: "tie"`, `tone_empathy_score`, and `rationale` with the original A/B order, letting the analyst switch straight to `Cannot judge / Skip` without retyping if they already described the missing context.

*Assumption: `Tone & empathy` stays a single axis scoring whichever target it scores today; this polish does not change pane layout, randomization, or the underlying Undo mechanism.*
