Keep the four working parts of the Meadowlark Legal Ops console untouched: pre-judgment model-name stripping, per-record A/B randomization, locked equal pane width and typography, and the explicit Undo button for the last submitted verdict. Change only the four items below.

---

### 1. Anchor the `Citation fidelity` axis (replace bare `1–5` digits)

**Recommended change:** Move from bare `1`–`5` digits to **3 behaviorally anchored tiers** (`Weak`, `Mixed`, `Strong`), because reviewers reliably tell fabricated/wrong legal authority apart from imprecise citations and exact grounding without guessing subjective boundaries between `3` and `4`. Keep it scoped to wherever `Citation fidelity` currently attaches (per response or item level).

**UI changes**
- Replace the bare `1 2 3 4 5` radio strip with a stacked `<fieldset>` and `<legend>Citation fidelity</legend>`, showing every definition persistently beside its radio label (no hover-only tooltips, no external wiki links):
  - **`Weak` — Fabricated, wrong authority, or contradicts source:** Invents a non-existent case, statute, or clause; cites inapplicable jurisdiction as binding; or cites a real source that fails to support or contradicts the claim.
  - **`Mixed` — Real sources, imprecise or incomplete:** Relevant sources exist, but omits a needed citation, has an inaccurate pinpoint/section/date, or paraphrases loosely enough to require attorney correction.
  - **`Strong` — Exact and grounded:** Every claim requiring authority cites a real, applicable source with exact identifiers and pinpoint/clause reference; quotes and paraphrases match faithfully.
  - If some prompts do not call for citations, add a separate non-ordinal radio below a hairline divider: **`N/A — no citations expected`** (so reviewers do not park non-citation prompts on `Mixed`).
- Add a keyboard- and mouse-accessible inline toggle directly beside the legend — **`Citation examples`** (collapsed `<details>` or inline drawer with `aria-expanded`) — containing 2–3 short boundary examples (e.g., fabricated case name vs. valid case with wrong pinpoint vs. exact clause quote).
- *Compatibility option only if a locked downstream contract requires `1`–`5`:* keep 5 radios, never leave endpoints-only definitions, and print one observable line per point:
  - `1` — Invents a non-existent source or cites a source that contradicts the claim.
  - `2` — Real sources, but key claims lack citations, cite wrong jurisdiction, or misstate the holding/clause.
  - `3` — Real, relevant sources, but multiple pinpoints, section numbers, dates, or quotes are missing or imprecise.
  - `4` — All cited sources are real and support the claims; at most one minor pinpoint, formatting, or paraphrase slip with no meaning error.
  - `5` — Every claim requiring authority has an exact, applicable source and pinpoint/clause reference matching the text faithfully.

**State-level changes**
- Store an explicit enum instead of an unlabeled integer (keeping legacy unanchored records isolated via version bump):
  - `citation_fidelity: 'weak' | 'mixed' | 'strong' | 'not_applicable' | null` (or `'1'..'5'` with anchored labels if keeping 5 points).
  - `has_fabricated_citation: boolean` derived/flagged separately whenever `'weak'` (or `'1'`) is selected due to hallucinated authority, so fabrication is never averaged away with stylistic polish during reporting.
  - `citation_not_applicable: boolean` (or `'not_applicable'` excluded from ordinal averages) rather than mapping N/A to a midpoint digit.
  - Bump `rubric_version` (e.g., `'v2_anchored_3pt'` or `'v2_anchored_5pt'`) on new submissions so analysts do not pool old bare-digit ratings with newly anchored scores.
- Required when `outcome_type === 'verdict'`; skipped and nulled when `outcome_type === 'cannot_judge'`.

---

### 2. Move `Cannot judge` out of the top-right gear overflow menu

**UI changes**
- Remove `Cannot judge` from the top-right gear overflow menu completely (leave only infrequent workspace settings there) so there is one canonical exit.
- Place **`Cannot judge`** in a calm **secondary row directly below (or beside) the verdict controls** — styled as a quiet neutral/outline button (lower visual weight than the primary Submit button, visually distinct from winner/`Tie` options, never red/destructive), reachable in normal Tab order right after the verdict group.
- Clicking `Cannot judge` sets `aria-pressed="true"` (does **not** auto-submit or auto-advance), disables/dims `Citation fidelity` with the inline note `Not required for Cannot judge`, and expands directly underneath:
  1. Required **Reason** radio group (no pre-selected default):
     - `Truncated source question`
     - `Incoherent or garbled source question`
     - `Missing required context or attachment`
     - `Truncated or corrupted response`
     - `Unsupported language`
     - `Other data issue`
  2. Required **Note** text input: label `What prevents judging? (required — 1 concise sentence)`, placeholder `Describe what is cut off, missing, or unreadable.`, with no minimum character/word floor beyond non-whitespace text. (Ensure any global single-key shortcuts ignore focus inside this input and active IME composition: `isComposing` / `keyCode === 229`.)
- Change the primary submit button label contextually to **`Submit as Cannot judge`**. If clicked before choosing a reason and entering a note, show inline validation: `Choose a reason and add a short note before submitting.`
- Clicking `Cannot judge` again (or selecting `A is better`, `B is better`, or `Tie`) leaves `Cannot judge` mode cleanly without erasing any drafted note in case the reviewer toggles back before submitting.

**State-level changes**
- Promote `Cannot judge` to a mutually exclusive top-level submission mode:
  - `outcome_type: 'verdict' | 'cannot_judge'`
  - `verdict: 'a_better' | 'b_better' | 'tie' | null` (must be `null` when `outcome_type === 'cannot_judge'`).
  - `cannot_judge_reason: 'truncated_prompt' | 'incoherent_prompt' | 'missing_context' | 'corrupted_response' | 'unsupported_language' | 'other_data_issue' | null` (required non-null when `outcome_type === 'cannot_judge'`; must be `null` when `outcome_type === 'verdict'`).
  - `rationale: string` (required trimmed non-empty when `outcome_type === 'cannot_judge'`).
  - `citation_fidelity: null` when `outcome_type === 'cannot_judge'`.
  - `disposition: 'excluded_data_issue'` on saved `cannot_judge` records, routing them out of model win/loss/tie denominators and into data/prompt cleanup.
- Reject impossible payloads on client and server (`outcome_type === 'cannot_judge'` with non-null `verdict`, or `outcome_type === 'verdict'` with non-null `cannot_judge_reason`).
- Keep transient draft fields (`draftVerdict`, `draftCitationFidelity`, `draftCannotJudgeReason`, `draftCannotJudgeNote`) separate so mode toggling never drops work; clear only on successful submit.
- Store saved `cannot_judge` records in the existing `lastSubmittedRecord` slot so the existing `Undo` button restores the item, chosen reason, note, and prior draft state identically to a normal verdict.

---

### 3. Remove the post-submit model-identity reveal from the confirmation bar

**UI changes**
- Replace `Recorded — Left was Model-X, Right was Model-Y` with a **neutral, blind receipt** showing only the record ID, blind outcome label, and the existing `Undo` button:
  - Verdict saved: `Recorded — Item #<id> saved (Response A better).` / `(Response B better)` / `(Tie)`
  - `Cannot judge` saved: `Recorded — Item #<id> saved as Cannot judge (<reason label>).`
  - After Undo: `Undone — Item #<id> reopened for review.`
- Render the bar inside a calm `role="status"` / `aria-live="polite"` region that **persists until the next submission or manual dismissal** (instead of flashing briefly), keeping the existing `Undo` button reliably clickable.
- Ensure no secondary tooltip, badge, history item, or subtitle exposes model names, vendor tags, versions, costs, or latencies while a blind batch is active. Optional single-line note only in batch header/completion state: `Model identities stay hidden until this batch is closed.`

**State-level changes**
- **Enforce at the API boundary, not just the UI:** while `batch_status === 'active_blind'`, omit `left_model`, `right_model`, `model_id`, `vendor`, `side_mapping`, `cost`, `latency`, and any non-opaque candidate slug from both the item-fetch response and the submit response so nothing leaks into client state, DOM attributes, network logs, or `localStorage`.
- Store the randomized `item_id -> { left_candidate_id, right_candidate_id, randomization_seed }` mapping strictly server-side, joining it only on a separate unblinding/export endpoint gated behind `batch_status === 'locked'` (or a dedicated post-batch calibration review).
- Return only neutral confirmation fields from submit:
  ```json
  {
    "record_id": "<id>",
    "saved_at": "<iso-timestamp>",
    "outcome_type": "verdict",
    "blind_label": "a_better",
    "cannot_judge_reason": null,
    "undo_token": "<opaque-token>",
    "batch_status": "active_blind"
  }
  ```
- Client confirmation banner state holds only `{ recordId, outcomeType, blindLabel, cannotJudgeReason, undoToken, status: 'saved' | 'undone' }` — zero model-identity keys anywhere on the client.

---

### 4. Disambiguate `Tie` from truncated or incoherent source questions

**UI changes**
- Add a persistent 1-line definition directly inside/below the **`Tie`** control (not a hover tooltip):
  - `Valid question; both answers are genuinely equal in quality.`
  - Routing cue immediately underneath: `Question cut off or unreadable? Use Cannot judge.`
- Leave rationale **optional** on clear wins (`A is better`, `B is better`) so routine judgments stay fast. When **`Tie`** is selected, expand a compact required input directly below the verdict row:
  - Label: `Why are both answers equal? (required — 1 concise sentence)`
  - Placeholder: `e.g., Both cite the same statute accurately and cover the same elements.`
  - Inline cue with a one-click escape beside it: `If the source question is truncated, incoherent, or missing context,` **`Switch to Cannot judge`** *(moves focus directly to the `Cannot judge` reason group without losing what the reviewer already typed)*.
  - Accept any trimmed non-empty text (no arbitrary word-count floor), and apply the same input/IME shortcut guard as the `Cannot judge` note box.
- *(Note outside these four items: if reviewers later also use `Tie` when both outputs fail a valid prompt, a separate `Both weak` exit avoids mixing weak ties with strong ties — kept out of scope here since only these four defects were requested.)*

**State-level changes**
- Scope `verdict === 'tie'` strictly to valid-prompt equality (`outcome_type === 'verdict'`, `cannot_judge_reason === null`).
- Add `switchTieToCannotJudge()` transition: sets `outcome_type = 'cannot_judge'`, `verdict = null`, copies the current `rationale` text into `draftCannotJudgeNote`, keeps `cannot_judge_reason = null` (never pre-selected), suppresses `citation_fidelity` validation, and shifts focus to the reason radio group.
- Bump `schema_version` on new submissions so post-fix analytics isolate clean records from legacy ones (do **not** retroactively guess or rewrite historical `Tie` records without re-review).
- Separate export/analytics queries strictly by `outcome_type`:
  - Win/loss/tie rates and `citation_fidelity` aggregates filter `outcome_type = 'verdict'`.
  - Prompt-quality / ingestion defect queues filter `outcome_type = 'cannot_judge'`, grouped by `cannot_judge_reason`.

---

### Combined submit-validation contract

| Selection | `outcome_type` | `verdict` | `cannot_judge_reason` | `citation_fidelity` | `rationale` |
| --- | --- | --- | --- | --- | --- |
| `A is better` / `B is better` | `'verdict'` | `'a_better'` \| `'b_better'` | `null` | Required (`weak` \| `mixed` \| `strong` \| `not_applicable`) | Optional |
| `Tie` | `'verdict'` | `'tie'` | `null` | Required (`weak` \| `mixed` \| `strong` \| `not_applicable`) | **Required** (non-whitespace) |
| `Cannot judge` | `'cannot_judge'` | `null` | **Required** (explicit reason enum) | `null` (not required) | **Required** (non-whitespace) |
