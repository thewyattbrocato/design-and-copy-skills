**Verdict: hold v1.** Right now this build combines silent pricing-data corruption with a severe keyboard trap. Assuming users repeatedly edit values across rows and columns (or paste batches from spreadsheets), keep the grid pattern; if they mostly browse and occasionally update one vendor record, switch to a plain read-only `<table>` with an edit drawer or form instead.

### Ranked Issues (worst-first)

#### 1. Critical — Data integrity: `Extended Cost` is editable and looks identical to inputs
Typing over a calculated `Extended Cost` cell replaces a derived formula with a literal and silently corrupts pricing totals. Because it shares the same live `<input>` styling, users cannot tell which cells are calculated outputs.

**What to change:**
- Stop rendering an `<input>` inside `Extended Cost` cells and block all edit triggers (`Enter`, `F2`, double-click, printable keys, `Delete`/`Backspace`, and batch paste).
- Add `aria-readonly="true"` and keep `Extended Cost` cells focusable in Navigation mode so keyboard and screen-reader users can inspect the value and its derivation.
- Differentiate calculated cells without relying on color alone: give them a muted cool-gray background (keeping text contrast at or above 4.5:1) plus a non-color lock marker (a small padlock icon on the left side so right-aligned numbers stay aligned, and/or a `"Calc"` / `"Locked"` header label).
- Show the formula expression and lock reason in a compact formula/detail bar above the headers when an `Extended Cost` cell is active.

#### 2. Critical — Data integrity & focus race: `Escape` blurs and commits half-typed text
Pressing `Escape` explicitly signals cancel, yet blurring immediately saves partial or invalid edits into pricing data—and tearing down the field without restoring cell focus risks dropping focus onto `document.body`.

**What to change:**
- Track a per-edit `cancelling` flag scoped to the active editor session to stop the synchronous blur-on-unmount race.
- In the editor's `Escape` `keydown` handler: call `event.preventDefault()` and `event.stopPropagation()`, set `cancelling = true`, discard the draft, restore the pre-edit value, unmount/hide the `<input>`, then synchronously set `tabindex="0"` and call `.focus()` on the host `<td>` `gridcell`.
- In the `blur` handler: return immediately when `cancelling` is `true`; reset the flag only after teardown completes. Only an ordinary click-outside blur should validate and commit once.
- Announce the cancellation and reverted value through the polite live region.

#### 3. Critical — Accessibility & keyboard trap: 200 permanent `<input>` boxes with dual `tabindex="0"`
Rendering both a focusable cell wrapper and a permanent inner `<input type="text">` across 25 rows × 8 columns creates **400 Tab stops** in the default page Tab order before a keyboard user can leave the grid. Visually, 200 permanent text boxes also read as "input soup" rather than a scannable pricing sheet.

**What to change:**
- Switch to a **single-stop roving `tabindex`**: only the single active `gridcell` has `tabindex="0"`; the other 199 cells have `tabindex="-1"`. Entering the grid takes one `Tab`, and leaving from Navigation mode takes one `Tab` or `Shift+Tab`.
- Mount or activate a single inline editor **only** while a cell is in Edit mode. While editing, set the host `gridcell` to `tabindex="-1"` and move focus into the editor so the cell and input are mutually exclusive (zero dual focus). On commit or cancel, unmount the editor and move `tabindex="0"` and `.focus()` back to the host `gridcell`.
- Keep numeric editing raw and unformatted (strip display currency/unit symbols while editing, reformatting on exit) and add `inputmode="decimal"` on `<input type="text">`.

#### 4. High — Accessibility & semantics: `<div>` rows with click handlers under `role="grid"`
Attaching `role="grid"` to `<div>` containers and row click handlers throws away native table associations (`scope`, row/column header relationships, native row semantics) and leaves click handlers inaccessible to keyboard users.

**What to change:**
- At 25 × 8 (200 cells), native table markup needs no virtualization. Replace the `<div>` shell with semantic HTML table elements carrying grid roles:
  - `<table role="grid">` with a visible `<caption>` stating the Bramwell Foods table title, scope/period, and unit/currency scale (not hidden behind `aria-label` only).
  - `<thead>` and `<tbody>` with `role="rowgroup"`; `<tr>` with `role="row"`.
  - `<th scope="col" role="columnheader">` for column headers, and `<th scope="row" role="rowheader">` for the leading row-identifier column.
  - `<td role="gridcell">` for editable and `Extended Cost` cells.
- Remove click handlers from row `<div>`s; handle cell focus/activation on the grid cells directly. (Add 1-indexed `aria-rowcount`, `aria-colcount`, `aria-rowindex`, and `aria-colindex` only if future virtualization drops DOM rows.)

#### 5. High — Interaction & accessibility: No Navigation mode (arrow keys stuck in text caret)
Stamping `role="grid"` tells screen readers and keyboard users to expect 2D cell navigation, yet arrows only move the caret inside the currently focused `<input>`.

**What to change:** Enforce two strictly separate modes:
- **Navigation mode** (focus on host `<td>` `gridcell`):
  - `ArrowUp/Down/Left/Right`: move the active roving cell one step (including onto `Extended Cost` so it remains readable).
  - `Home` / `End`: jump to the first / last cell in the row (`Ctrl/Cmd+Home` / `End` for grid start/end).
  - `Tab` / `Shift+Tab`: exit the grid cleanly.
  - `Enter`, `F2`, double-click, or a printable key (without `Ctrl`/`Cmd`/`Alt`): enter Edit mode on editable cells (ignore on `Extended Cost`). `Enter`/`F2`/double-click preserve the current value; printable keys replace it (type-to-edit).
  - `Delete` / `Backspace`: clear editable cells while skipping `Extended Cost`.
  - Ignore key handling during IME composition (`event.isComposing`).
- **Edit mode** (focus on the single active `<input>`):
  - `Arrow` keys and `Home`/`End`: move the text caret inside the input (do not hijack them).
  - `Enter`: commit, exit Edit mode, and move focus down one row (staying on row 25 at the bottom).
  - `Tab` / `Shift+Tab`: commit, exit Edit mode, and move right / left to the adjacent `gridcell` (pick one consistent boundary rule—wrapping to the next/previous row or stopping at the row edge).
  - `Escape`: cancel using the blur-race guard above and return focus to the host `gridcell`.

#### 6. Medium-High — Accessibility & feedback: No live region or visible state text
Assistive-tech users receive no signal for mode entry, cancellation, blocked edits on `Extended Cost`, validation failures, or saves—and sighted users cannot tell whether edits succeeded or failed validation.

**What to change:**
- Mount one persistent, visually hidden `aria-live="polite" aria-atomic="true"` region outside the scrolling table.
- Announce meaningful events only (do **not** announce routine arrow-key movement—screen readers announce cell position and content natively):
  - Edit mode entry (naming the row, column, and current value) and read-only blocks on `Extended Cost`
  - `Escape` cancellation and reverted value
  - Validation failures (naming the cell coordinate and constraint)
  - Copy dimensions, batch-paste summaries, and save errors/confirmations when applicable
- Mark invalid cells with `aria-invalid="true"` linked via `aria-errormessage="<id>"` (or `aria-describedby` fallback) to concise, actionable error text, styled with a non-color cue (heavy/dashed border plus warning icon/tag, never red tint alone).
- Add a restrained bottom status bar for quiet save/dirty state (e.g., `"All changes saved"`, `"Saving…"`, `"Unsaved changes"`), Undo/Redo state, and selection stats once range selection is added.

---

### What to Preserve
- **Native full DOM size (25 × 8):** 200 cells is small enough to render directly in a semantic `<table>` with no virtualization overhead.
- **`role="grid"`** (once anchored on `<table>`): appropriate *if* users actively edit across cells in batches.
- **`<input type="text">` for numeric editing:** the right base control over `<input type="number">` (avoids scroll-wheel value changes and spin buttons) once mounted on demand with `inputmode="decimal"`.
- **Arrow keys moving the text caret *inside Edit mode*:** keep that behavior once Navigation mode handles cell-to-cell movement.
- **Calculated `Extended Cost` column inside the grid:** keep it calculated inline—just lock it and separate it visually.

### Pre-Ship Checks Not Covered in Your Summary
Verify these before shipping v1:
- **Clipboard & undo:** If users copy/paste from Excel or Sheets, emit clean raw TSV (`text/plain`, no currency/unit suffixes) plus optional minimal `text/html`; on paste, skip `Extended Cost`, bound to the 25 × 8 grid without silently dropping overflow, validate every cell, show a dismissible summary banner with exact reconciled counts (`applied + skipped + clipped + errors`) and error coordinates, and make each paste or range clear **one** atomic Undo/Redo step (`Ctrl/Cmd+Z`, `Ctrl/Cmd+Shift+Z` / `Ctrl+Y`).
- **Grid chrome & frozen panes:** Use `border-collapse: separate; border-spacing: 0;` with light horizontal and vertical `1px` cell borders, sticky header row and leading row-identifier column (opaque backgrounds, exact cumulative `left` offsets, and avoiding any `td { position: relative; }` rule that overrides `position: sticky`), right-aligned `tabular-nums` for numeric columns, and currency/unit stated once in the caption or headers rather than inside every cell.
