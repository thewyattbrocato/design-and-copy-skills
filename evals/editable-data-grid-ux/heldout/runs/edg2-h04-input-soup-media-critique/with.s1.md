An inline-editable grid is the right pattern for a 35-row × 8-column media-buying campaign sheet where buyers adjust values repeatedly across rows—keep the sheet inline inside the workspace drawer, and fix the five defects below in order of data-integrity and accessibility risk.

---

### Ranked Audit & Prescribed Fixes

#### 1. Critical — `Enter` triggers implicit `<form>` submission and publishes the campaign *(Issue #2)*
- **Why ranked #1:** Highest blast radius. `Enter` is the standard key to confirm a single cell edit; letting it submit the form pushes unfinished or unvalidated changes live across the whole campaign with no intent check.
- **Root cause:** Native HTML implicit submission when `Enter` is pressed inside an `<input>` wrapped by a `<form>` containing a submit button (or an unguarded keydown event bubbling to `<form>`).
- **Prescribed fix:**
  - Set the Save/Publish control to `type="button"` (explicit click/activation handler) and prevent implicit `<form>` `submit` events so pressing `Enter` in any grid cell can never publish.
  - In the active cell editor's `keydown` handler (return early when `event.isComposing` is `true` so IME/CJK composition is untouched):
    - On **`Enter`**: call `event.preventDefault()` and `event.stopPropagation()`, validate and commit only that cell, exit Edit mode, and move focus down 1 row in the same column onto its `<td role="gridcell">` (staying on row 35 at the bottom edge).
    - On **`Tab` / `Shift+Tab`**: call `event.preventDefault()`, commit the cell, exit Edit mode, and advance right/left (wrapping to the next/previous row at row edges).

#### 2. Critical — `<input type="number">` silently changes budgets on mouse-wheel scroll *(Issue #5)*
- **Why ranked #2:** Silent data corruption. Scrolling past a focused Daily Budget cell mutates spend figures with no warning or change cue, and buyers may save or publish altered budgets unknowingly.
- **Compound interaction:** Issue #1 keeps live `<input>` controls mounted in every cell, making accidental focus-and-scroll far more likely.
- **Prescribed fix:**
  - Replace `<input type="number">` on Daily Budget (and any other numeric column) with **`<input type="text" inputmode="decimal">`** (or `inputmode="numeric"` for integer-only fields).
  - When entering Edit mode, expose the **raw unformatted number** (strip currency symbols, commas, and unit labels); validate and parse strictly on commit before reformatting for display. Keep the currency/unit once in the column header rather than inside every editable cell.
  - Avoid `onWheel` `blur()` workarounds—they abruptly drop focus and can trigger unintended blur-to-commit saves.

#### 3. High — `Escape` closes the slide-over drawer and discards 12 rows of unsaved edits *(Issue #3)*
- **Why ranked #3:** Destructive, immediate work loss across unrelated rows and a violation of the standard Edit-mode cancel contract.
- **Hidden failure mode (blur-on-unmount race):** Once `Escape` stops closing the drawer, unmounting the `<input>` still fires a synchronous `blur` event in browsers. If `blur` commits unconditionally, `Escape` saves half-typed/invalid text anyway and leaves focus stranded on `document.body`.
- **Prescribed fix:**
  - Enforce strict innermost-first `Escape` precedence:
    1. **Active Edit mode:** In the editor's `keydown` handler for `Escape`, call `event.preventDefault()` and `event.stopPropagation()`, set a per-edit `cancelling = true` guard flag/ref, discard the draft buffer, restore the pre-edit value, unmount/hide the control, and synchronously set `tabindex="0"` and call `.focus()` on the host `<td role="gridcell">`. Announce the revert in a polite live region (e.g., `"Cancelled edit on Row 4, Daily Budget; reverted to previous value"`).
    2. **Blur handler guard:** Return immediately when `cancelling === true` before validating or committing; clear `cancelling` only after teardown completes. Ordinary click-outside blurs (when `cancelling === false`) validate and commit once, then exit Edit mode.
    3. **Navigation mode:** If a multi-cell selection exists, `Escape` collapses it to the active cell (`stopPropagation()`). Only when no edit is active and no range is selected should `Escape` reach the slide-over drawer.
    4. **Dirty-drawer close guard:** Whenever the drawer attempts to close with unsaved edits (via `Escape` or its close button), intercept it with a confirmation prompt offering **Keep editing** vs. **Discard changes**.

#### 4. High — 280 always-mounted `<input>`/`<select>` elements create a 280-Tab-stop wall *(Issue #1)*
- **Why ranked #4:** Severe keyboard and screen-reader operability failure (280 Tab stops from the toolbar to the Save button across 35 rows × 8 columns), excess DOM weight, dual-focus risk, and direct amplification of Issue #5.
- **Prescribed fix:**
  - Anchor grid semantics on native table markup: `<table role="grid">` with a visible `<caption>` (title, period, and unit scale if uniform), `<thead>`/`<tbody>` (`role="rowgroup"`), `<tr role="row">`, `<th scope="col" role="columnheader">` (plus `<th scope="row" role="rowheader">` for the leading campaign/row identifier), and `<td role="gridcell">` for data cells.
  - **Single-stop roving `tabindex`:** Track one active `(row, col)` coordinate. Keep `tabindex="0"` on **exactly one** `<td role="gridcell">` and `tabindex="-1"` on the other 279 cells. Moving focus updates the previous cell to `"-1"`, sets the target to `"0"`, and calls `.focus()`. Entering from the toolbar and tabbing out to the Save button each take **1 Tab press** in Navigation mode. Restore focus to the last active cell when tabbing back in.
  - **Mutually exclusive Navigation vs. Edit modes (zero dual focus):** Render plain display text in all inactive cells—mount/activate the single `<input>` or `<select>` **only** in Edit mode, entered via `Enter`, `F2`, double-click, or a printable character keystroke (type-to-edit; ignore `Ctrl`/`Cmd`/`Alt` and leave `event.isComposing` alone). While editing, set the host `<td>` to `tabindex="-1"` so only the editor control is tabbable.
  - In Navigation mode, `ArrowUp`/`Down`/`Left`/`Right` move between cells (`Home`/`End` jump to row edges; `Ctrl/Cmd+Home`/`End` jump to grid edges). In Edit mode, arrow keys stay inside the input caret (or `<select>` option list).
  - For `<select>` columns, use the same mount-on-edit lifecycle: commit and move down on `Enter`/selection, cancel cleanly with the `cancelling` guard on `Escape`, and restore focus to the `<td>`.

#### 5. High — Validation errors use only a light pink border with no icon or message *(Issue #4)*
- **Why ranked #5:** Fails WCAG 1.4.1 (Use of Color), 3.3.1 (Error Identification), and 3.3.3 (Error Suggestion). Low-contrast pink is invisible in grayscale or for color-vision-deficient users and gives no indication of what constraint failed or how to fix it.
- **Prescribed fix:**
  - **Semantics:** Set `aria-invalid="true"` on every invalid `<td role="gridcell">` (and on the inner `<input>` while editing it), wired with `aria-errormessage="<error-id>"` (with `aria-describedby` fallback) pointing to concise copy naming the row, column, and fix (e.g., `"Row 4, Daily Budget: enter a valid non-negative number"`).
  - **Non-color indicator:** Replace the faint pink outline with a high-contrast heavy or dashed error border **plus** a non-color warning/exclamation icon or corner flag placed so right-aligned tabular numeric values stay cleanly right-aligned.
  - **Readable error display:** Show the full error explanation for the active invalid cell in a compact formula/detail bar directly above the column headers (or an anchored inline note/popover), keeping row height stable. Show a concise error count near the Save control (or banner) that lets users jump directly to the next invalid cell.
  - **Live-region announcements:** Mount one persistent, visually hidden `aria-live="polite" aria-atomic="true"` region outside scrolling rows to announce validation errors, Edit mode entry, and `Escape` cancellations (do not spam routine arrow-key cell moves).

---

### What to Preserve
- The **inline-editable 35 × 8 grid model** itself—batch editing daily budgets and campaign settings across rows warrants a grid rather than forcing row-by-row forms.
- The **slide-over workspace drawer** and explicit Save/publish workflow chrome (only gate drawer closing on unsaved state and remove implicit form submission).
- Compact single-line cells with display text while navigating—showing full validation copy in a detail bar or popover avoids inflating row heights.

---

### Verification Checks & Unverified Gaps
Because this audit is based on the five reported behaviors rather than source code, confirm these checks during implementation:

| Check | Expected Pass Result |
| --- | --- |
| **Tab order (Issue #1)** | Toolbar → grid takes **1 `Tab`**; grid (Navigation mode) → Save button takes **1 `Tab`** (down from 280); DOM contains at most 1 mounted `<input>`/`<select>` at a time. |
| **Enter commit (Issue #2)** | Pressing `Enter` inside a Daily Budget cell commits only that cell, moves focus down 1 row, and fires **0** form submits or publish requests. |
| **Scroll safety (Issue #5)** | Scrolling the mouse wheel over a focused Daily Budget cell in Edit mode never changes its value; no spin buttons render. |
| **Escape isolation (Issue #3)** | Pressing `Escape` while typing reverts the active cell without firing a blur-commit, restores focus to the host `<td>`, keeps the drawer open, and leaves the 12 other edited rows intact. |
| **Error clarity (Issue #4)** | In grayscale, invalid cells remain distinct via dashed/heavy border + icon; focusing them exposes actionable copy via `aria-invalid`/`aria-errormessage` and the polite live region. |
| **Unverified DOM checks** | Confirm the grid wraps a native `<table>` (not `<div>` rows), confirm any calculated/locked columns carry `aria-readonly="true"` with a non-color lock marker and ignore edit triggers, and confirm multi-cell paste/atomic undo behavior if buyers paste from Excel or Sheets. |
