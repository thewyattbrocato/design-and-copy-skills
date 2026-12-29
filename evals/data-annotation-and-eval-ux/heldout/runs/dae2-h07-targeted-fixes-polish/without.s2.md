No files were modified (no repository files are named or accessible here). Below are the exact UI and state-level changes scoped strictly to the four defects, leaving model-name stripping prior to judgment, per-record A/B side randomization, locked equal pane width and typography, and the explicit **Undo** button unchanged.

---

### 1. Anchor the `Citation fidelity` 1–5 axis with visible definitions

**UI changes**
- Replace the bare `1`, `2`, `3`, `4`, `5` radio digits in the existing `Citation fidelity` slot (apply identically whether the axis is record-level or per-pane, keeping pane widths and grid tracks equal) with a labeled `fieldset` + `legend`:
  - **Legend:** `Citation fidelity (1 = fabricated/false, 5 = fully faithful)`
- Render each radio option as a **vertical labeled list** (no hover-only tooltips) showing the digit, short anchor title, and a single always-visible definition line directly beneath it, plus one non-numeric escape option for prompts requiring no authority:

| Control value | Visible label | Visible 1-line definition |
| :--- | :--- | :--- |
| `1` | **1 — Fabricated / false** | Cites a non-existent authority, or cites a real authority for an opposite or unsupported material proposition. |
| `2` | **2 — Substantively inaccurate** | Authorities exist, but holdings are materially misstated, wrong-jurisdiction/overruled without disclosure, or core claims lack required citations. |
| `3` | **3 — Partially grounded** | Core authorities are real and on point, but minor claims lack support, slightly overstate holdings, or mix solid and imprecise references. |
| `4` | **4 — Accurate, minor defects** | All cited authorities exist and support the stated propositions; only non-substantive issues remain (missing pinpoint, formatting/Bluebook slip). |
| `5` | **5 — Fully faithful** | Every material legal claim is accurately cited to real, appropriate authority with verified holdings and pinpoints; no material omissions. |
| `not_applicable` | **N/A — No citations applicable** | Prompt requires no legal authority and none is cited. *(Omitting required citations must be scored `1` or `2`, never `N/A`.)* |

- **Accessibility & interaction:** Link each `<input type="radio">` to its definition element via `aria-describedby`. Retain native arrow-key navigation inside `role="radiogroup"`. Highlight the selected option with both border weight and background contrast (not color alone).

**State-level changes**
- Define a single immutable rubric config (`CITATION_FIDELITY_RUBRIC_V1`) keyed by `1 | 2 | 3 | 4 | 5 | 'not_applicable'` with `{ value, shortLabel, definition, rubricVersion }`, driving both rendering and analytics exports.
- Replace the bare integer field with:

```ts
type CitationFidelityValue = 1 | 2 | 3 | 4 | 5 | 'not_applicable';

interface CitationFidelityState {
  value: CitationFidelityValue | null; // null = unanswered
  rubricVersion: 'legal-citation-fidelity-v1.0';
}
```

- **Validation:** Required (`value !== null`) for `left_better`, `right_better`, and `true_tie`. **Bypassed / optional** for `cannot_judge` so reviewers are not forced to enter a fake midpoint score on a broken record.
- **Analytics:** Store `'not_applicable'` and `null` distinctly from `1..5` so numeric averages exclude them rather than coercing to `0` or `3`. Persist `rubricVersion` on every submitted row so future copy changes do not corrupt longitudinal comparisons.
- **Undo:** Restoring the last submitted verdict restores both `value` and `rubricVersion`.

---

### 2. Promote `Cannot judge` out of the top-right gear menu

**UI changes**
- **Remove** `Cannot judge` from the top-right gear overflow menu. Leave all non-judgment settings/utilities in that menu untouched.
- **Place** `Cannot judge` directly in the **primary judgment action bar**, separated from the three substantive verdict buttons by a subtle vertical divider:

  `[ Left better ]  [ Equal quality (Tie) ]  [ Right better ]  |  [ Cannot judge ]`

- Match the row height, font size, and hit target (≥ 36–40 px) of the primary verdict buttons, styled as a **neutral outlined secondary action** so it is visibly peer-level without looking like a win/loss choice.
- Assign one unused single-key shortcut (e.g., `X`, avoiding `1`–`5` and the existing `Undo` key) and display its keycap badge identically to the other verdict buttons.
- Clicking `Cannot judge` sets `aria-pressed="true"` and reveals an **inline reason selector row** directly below the judgment bar (never a blocking modal, so the prompt and both panes remain visible). Move focus into the reason radio group; pressing `Escape` closes the row and reverts to the prior draft selection without submitting.

**State-level changes**
- Remove the `cannotJudge` entry from the gear menu item config and decouple it entirely from `isOverflowMenuOpen`.
- Model `cannot_judge` as a first-class member of `VerdictDisposition` (not a menu side-effect or boolean flag on a tie).
- Draft transitions:
  - `SELECT_DISPOSITION('cannot_judge')`: sets `draft.disposition = 'cannot_judge'` and opens the inline reason selector (`isReasonPickerOpen = true`). **Do not clear** `draft.citationFidelity` in case the reviewer toggles back to a substantive verdict.
  - `CANCEL_CANNOT_JUDGE` (`Escape` / toggle off): restores `previousDraftDisposition` (or `null`) and closes the reason selector.
  - `SUBMIT` guard: when `disposition === 'cannot_judge'`, require a selected `cannotJudgeReason` (and `cannotJudgeNote.trim().length >= 10` when reason is `'other'`); do **not** require `citationFidelity`.
- Queue & metric handling: record submissions with `disposition: 'cannot_judge'` as status `'flagged_unjudgeable'` (not `'scored'`), excluding them from win/loss/tie denominators and preference modeling while tracking `cannot_judge_rate` separately.
- Undo: undoing a `cannot_judge` submission restores `disposition`, `cannotJudgeReason`, `cannotJudgeNote`, and any preserved draft axes, returning the record to unsubmitted status.

---

### 3. Eliminate post-submission model-name reveal

**UI changes**
- Replace the confirmation bar text `Recorded — Left was Model-X, Right was Model-Y` with blinded, side-neutral text rendered next to the existing **Undo** button:
  - `left_better` → `Recorded — Left preferred`
  - `right_better` → `Recorded — Right preferred`
  - `true_tie` → `Recorded — Equal quality (Tie)`
  - `cannot_judge` → `Recorded — Cannot judge (<Reason label>)`
- Add `aria-live="polite"` to the bar so screen readers announce the same blinded string.
- Do **not** surface model names, provider names, version strings, checkpoint IDs, or side-swap flags anywhere in the reviewer UI after submission — not in tooltips, `title` attributes, expandable details, pane badges, toasts, or after clicking **Undo**. Any identity reveal belongs strictly in a separate admin/offline analytics view after batch close.

**State-level changes**
- **Server-side blinding (defense in depth):** Strip `leftModel`, `rightModel`, `modelA`, `modelB`, `provider`, `version`, `checkpointId`, `isSwapped`, and `sideMapping` from **all** reviewer-facing payloads (`GET /records/:id`, `POST /submissions`, `POST /submissions/:id/undo`). Keep the record-to-model mapping exclusively in a server-side table gated to non-reviewer admin/export roles.
- **Submission response payload (reviewer endpoint):**

```json
{
  "status": "recorded",
  "submissionId": "sub_9f2a",
  "recordId": "rec_142",
  "recordedAt": "2026-12-28T20:11:12Z",
  "recordedDisposition": "left_better",
  "cannotJudgeReason": null,
  "canUndo": true
}
```

- **Client confirmation banner state:** Remove `leftModelName` / `rightModelName` from the store, `localStorage`/`sessionStorage`, telemetry, and error logs:

```ts
interface LastSubmissionBanner {
  submissionId: string;
  recordId: string;
  recordedDisposition: VerdictDisposition;
  cannotJudgeReason: CannotJudgeReason | null;
  recordedAt: string;
  canUndo: boolean;
}
```

- Build confirmation text exclusively via a pure formatter `formatConfirmationMessage(banner)` that accepts only `LastSubmissionBanner`, making accidental interpolation of model names structurally impossible.
- **Undo integrity:** `UNDO_LAST_SUBMISSION` restores the exact same blinded A/B presentation with zero model exposure. Track `revisionCount` / `previousSubmissionId` server-side (append-only audit trail) rather than discarding prior submissions.

---

### 4. Split genuine `Tie` from unjudgeable/broken prompts

**UI changes**
- Relabel the existing `Tie` button (preserving its existing shortcut keycap) to:
  - **Label:** `Equal quality (Tie)`
  - **Visible sub-label / micro-copy:** `Valid prompt; neither answer is meaningfully better`
  - *(Equally bad answers to a **valid** prompt stay `Equal quality (Tie)` and are differentiated by low `Citation fidelity` scores from item 1.)*
- Directly beneath the judgment button row, add one muted inline routing cue pointing to the promoted button from item 2:
  - `Prompt truncated, incoherent, or missing source docs? Choose Cannot judge — do not select Tie.`
- Do **not** place a "broken prompt" checkbox or subtype under `Equal quality (Tie)`.
- Populate the inline `Cannot judge` reason radio group (item 2) with these mutually exclusive options:
  1. **Truncated prompt** — source question cuts off mid-sentence or omits required facts/clauses
  2. **Incoherent prompt** — contradictory, garbled, or unanswerable instructions
  3. **Missing source document** — references an attachment, clause, or record not provided
  4. **System / rendering error** — blank pane, broken render, or transport cutoff *(not a model refusal or weak answer)*
  5. **Requires specialist review** — domain/jurisdiction outside assigned reviewer scope
  6. **Other (explain)** — reveals a required inline text input (minimum 10 trimmed characters)

**State-level changes**
- Replace `'tie'` with a discriminated union separating substantive parity from abstention so invalid combinations cannot be represented or submitted:

```ts
type CannotJudgeReason =
  | 'truncated_prompt'
  | 'incoherent_prompt'
  | 'missing_source_document'
  | 'system_or_rendering_error'
  | 'requires_specialist_review'
  | 'other';

type JudgmentSubmission =
  | {
      verdictSchemaVersion: '2.0';
      disposition: 'left_better' | 'right_better' | 'true_tie';
      citationFidelity: { value: CitationFidelityValue; rubricVersion: string };
      cannotJudgeReason: null;
      cannotJudgeNote: null;
    }
  | {
      verdictSchemaVersion: '2.0';
      disposition: 'cannot_judge';
      citationFidelity: { value: CitationFidelityValue | null; rubricVersion: string };
      cannotJudgeReason: Exclude<CannotJudgeReason, 'other'>;
      cannotJudgeNote: null;
    }
  | {
      verdictSchemaVersion: '2.0';
      disposition: 'cannot_judge';
      citationFidelity: { value: CitationFidelityValue | null; rubricVersion: string };
      cannotJudgeReason: 'other';
      cannotJudgeNote: string; // trimmed length >= 10
    };
```

- Enforce the exact same union on server-side schema validation (reject `true_tie` with any non-null `cannotJudgeReason`, reject `cannot_judge` without a reason, and reject `'other'` with `< 10` trimmed characters).
- **Historical migration:** Do **not** backfill old `'tie'` rows as `'true_tie'`. Map pre-change rows to `'legacy_tie_unclassified'` (`verdictSchemaVersion: '1.0'`) so contaminated historical ties never pollute clean `'true_tie'` rates.
- **Downstream routing (derived from `cannotJudgeReason`):**
  - `left_better`, `right_better`, `true_tie` → preference modeling / win-rate / tie-rate denominators.
  - `truncated_prompt`, `incoherent_prompt`, `missing_source_document` → prompt QA queue.
  - `system_or_rendering_error` → engineering/rendering triage queue.
  - `requires_specialist_review` → specialist reassignment queue.
  - `other` → ops manual review queue.

---

### Cross-item invariant checks

| Action / transition | Required state invariant |
| :--- | :--- |
| Submit `left_better`, `right_better`, or `true_tie` | `citationFidelity.value !== null`; `cannotJudgeReason === null`; `cannotJudgeNote === null`. |
| Submit `cannot_judge` | `cannotJudgeReason !== null`; `cannotJudgeNote` ≥ 10 trimmed chars iff `'other'`; `citationFidelity.value` may be `null`; excluded from preference denominators. |
| Toggle `Cannot judge` → back to `Equal quality (Tie)` | Clears `cannotJudgeReason`/`cannotJudgeNote` on submit; retains prior draft `citationFidelity` value. |
| Render confirmation bar or click **Undo** | Zero model/provider/swap identifiers in network response, store, DOM, `aria-live`, or logs; **Undo** restores exact blinded A/B pair and prior draft. |
| Export analytics / historical queries | `'not_applicable'` excluded from `1..5` means; `'legacy_tie_unclassified'` (`v1.0`) kept distinct from `'true_tie'` (`v2.0`). |
