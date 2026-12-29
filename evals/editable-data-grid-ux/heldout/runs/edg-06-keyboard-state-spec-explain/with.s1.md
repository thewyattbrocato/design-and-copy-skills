Below is a framework-agnostic behavioral specification for Loomwork Studio’s inline-editable SKU pricing grid. It commits to one concrete default for every edge case so engineers can implement and test against it directly.

### Illustrative grid shape used in examples

All examples use domain row and column headers (no spreadsheet letter bar):

- Row header (`<th scope="row">`): `SKU` (e.g., `SKU-101`, `SKU-102`, `SKU-103`)
- Data columns (`<td role="gridcell">`): `Unit Cost` (editable numeric), `List Price` (editable numeric), `Net Price` (calculated, read-only), `Discount %` (editable numeric)

---

## 1. Semantic DOM & ARIA Structure

Layer grid widget roles over native HTML table elements. Do not replace `<table>` markup with `<div>` rows/cells, and do not mount focusable `<input>`, `<select>`, or `<button>` controls inside inactive cells.

### Structural skeleton

```html
<table role="grid" aria-multiselectable="true">
  <caption>Loomwork Studio SKU Pricing (USD, unit prices)</caption>
  <thead role="rowgroup">
    <tr role="row">
      <th scope="col" role="columnheader">SKU</th>
      <th scope="col" role="columnheader">Unit Cost</th>
      <th scope="col" role="columnheader">List Price</th>
      <th scope="col" role="columnheader">Net Price</th>
      <th scope="col" role="columnheader">Discount %</th>
    </tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row">
      <th scope="row" role="rowheader">SKU-101</th>
      <td role="gridcell" tabindex="0" aria-selected="true">…</td>
      <td role="gridcell" tabindex="-1" aria-selected="false">…</td>
      <td role="gridcell" tabindex="-1" aria-selected="false" aria-readonly="true">…</td>
      <td role="gridcell" tabindex="-1" aria-selected="false">…</td>
    </tr>
  </tbody>
</table>

<!-- Mounted outside <table> and outside any scrolling/virtualized container -->
<div role="status" aria-live="polite" aria-atomic="true"></div>
```

### Element and attribute contract

| Element / state | Required markup & ARIA | Behavioral rule |
| --- | --- | --- |
| **Grid root** | `<table role="grid" aria-multiselectable="true">` + visible `<caption>` | `<caption>` carries the grid title and unit/currency scope (never rely on `aria-label` alone for scope sighted users need). Include `aria-rowcount`, `aria-colcount`, `aria-rowindex`, and `aria-colindex` (1-indexed, header rows included) **only** if rows or columns are virtualized/windowed; omit them when the full DOM table is rendered. |
| **Column headers** | `<th scope="col" role="columnheader">` inside `<thead role="rowgroup">` | State currency or unit scale once per header (or in `<caption>`), not repeated inside every cell value. Keep non-interactive headers out of the `gridcell` roving `tabindex` sequence. |
| **Row headers** | `<th scope="row" role="rowheader">` inside `<tbody role="rowgroup">` | Identifies each row so assistive tech announces row context automatically as focus moves between data cells. Non-focusable by arrow keys; ArrowLeft stops at the first `<td>` data cell. |
| **Single tab stop (Navigation mode)** | Roving `tabindex` across `<td>` `role="gridcell"` | Exactly **one** `gridcell` (the active `focus` coordinate) carries `tabindex="0"`; every other `gridcell` carries `tabindex="-1"`. The entire grid occupies one stop in the page `Tab` order. |
| **Active editor (Edit mode)** | Single mounted `<input>` inside the active `<td>` | While editing, set the host `<td>` to `tabindex="-1"` and place focus on the `<input>` (`tabindex="0"` or default focusable) so cell and input are never simultaneously tabbable. For numeric pricing columns, use `<input type="text" inputmode="decimal">` (never `<input type="number">`, which allows accidental scroll-wheel mutation). Strip display symbols (`$`, `,`, `%`) on entry so the user edits raw unformatted numbers. |
| **Read-only / calculated cells** | `<td role="gridcell" aria-readonly="true">` | Still reachable in Navigation mode (and via `Tab` while stepping out of Edit mode) so screen readers can read their value and users can copy them, while blocking all edit and delete triggers. Pair `aria-readonly="true"` with a non-color semantic/visible marker (e.g., lock icon with accessible label or `"Calculated"`/`"Locked"` cue—never color alone). |
| **Selected cells** | `aria-selected="true"` on selected cells; `aria-selected="false"` on all other `gridcell`s | Every cell inside the active bounding rectangle `(minRow..maxRow, minCol..maxCol)` carries `aria-selected="true"`, including the single active cell when no multi-cell range is extended. Pair with a non-color boundary indicator (not tint alone). |
| **Invalid cells** | `aria-invalid="true"` + `aria-errormessage="<id>"` | Point `<id>` to readable error text naming the row/column coordinate and constraint (e.g., `"SKU-102, Discount %: enter a number from 0 to 100"`). Mirror with `aria-describedby` if targeting assistive tech with partial `aria-errormessage` support. Place these attributes on the `<td>` in Navigation mode and move them onto the active `<input>` in Edit mode (never duplicate ambiguously on both). Pair with a non-color cue (marker/badge/text, not color alone). Clear both attributes as soon as a valid value is committed or reverted. |

---

## 2. Navigation Mode vs. Cell Edit Mode State Machine

### Minimal runtime state

- `mode`: `"navigation"` | `"edit"`
- `anchor`: `{ row, col }` — data-cell coordinate where selection started
- `focus`: `{ row, col }` — active roving cell coordinate (carries `tabindex="0"` in Navigation mode)
- `editSession`: `null` | `{ coord, originalValue, originalErrorState, draftValue, cancelling: boolean }`

### Global guards (apply before all transitions)

1. **IME composition:** While `event.isComposing === true` (or `keyCode === 229`), pass all key events straight through untouched so CJK and dead-key typing never triggers edit entry, commit, or navigation.
2. **Coordinate bounds:** `row` and `col` index only `<td>` `role="gridcell"` data cells (header rows and `<th scope="row">` are excluded).
3. **Unified commit & validation rule:** On any commit (`Enter`, `Tab`/`Shift+Tab`, non-cancel click-outside `blur`), parse and validate the draft against the column’s rules:
   - If valid, store the normalized raw value, format for display, clear `aria-invalid`/`aria-errormessage`, and recalculate dependent read-only cells.
   - If invalid, **accept as a flagged draft** (do not trap focus inside the cell), preserve the user’s entered text, apply `aria-invalid="true"` + `aria-errormessage`, block save/export of invalid drafts, and mark dependent calculated cells stale/uncomputed until fixed or reverted.
   - Push **one atomic undo entry** only if the value or error state changed from `editSession.originalValue` / `originalErrorState` (no-op commits push nothing).

### State transition matrix

| Trigger | Navigation mode (editable cell) | Navigation mode (read-only cell) | Edit mode (active `<input>`) |
| --- | --- | --- | --- |
| **`Enter`** | Collapse selection to `(focus, focus)`. Enter Edit mode with raw unformatted value **fully selected**. Set `<td>` `tabindex="-1"`, focus `<input>`. | Stay in Navigation mode. Do not open editor. Announce read-only cue. | Commit draft (see unified rule). Exit Edit mode, unmount `<input>`. Move `anchor` and `focus` down 1 row (clamped at last row; do not append rows). Set target `<td>` `tabindex="0"` and call `.focus()`. |
| **`F2`** | Collapse selection to `(focus, focus)`. Enter Edit mode with raw unformatted value and **caret placed at end** (no wipe, no selection). Set `<td>` `tabindex="-1"`, focus `<input>`. | Stay in Navigation mode. Announce read-only cue. | No-op; remain in Edit mode with current draft and caret intact. |
| **Printable character** (no `Ctrl`/`Cmd`/`Alt`, excluding `Space`) | `preventDefault()`. Collapse selection to `(focus, focus)`. Enter Edit mode **replacing** the draft with the typed character (caret after it; pre-edit value preserved in `editSession.originalValue`). Set `<td>` `tabindex="-1"`, focus `<input>`. | Ignore edit; keep locked value unchanged. Announce read-only cue. | Native text insertion inside `<input>`. |
| **Double-click** (primary button) | Move `anchor` and `focus` to clicked cell. Enter Edit mode with raw unformatted value and caret placed at click offset (fall back to end if offset cannot be mapped from formatted display). | Move `anchor` and `focus` to clicked cell; stay in Navigation mode. Announce read-only cue. | Inside active `<input>`: native word select. On a different cell: run non-cancel commit on current cell, then apply Navigation double-click behavior to the clicked cell. |
| **`ArrowUp` / `ArrowDown` / `ArrowLeft` / `ArrowRight`** (no `Shift`) | Move both `anchor` and `focus` 1 step (clamped at grid edges; no wrap, no exit), collapsing any multi-cell range. Move `tabindex="0"` and `.focus()` to target `<td>`. No live-region announcement. | Same as editable cell. | Native text caret movement inside `<input>`. Never exit Edit mode or navigate cells. |
| **`Tab` / `Shift+Tab`** | Exit the grid in one press to the next (`Tab`) or previous (`Shift+Tab`) focusable element outside the grid. Preserve `anchor`, `focus`, and `tabindex="0"` on the last `focus` cell. | Same as editable cell. | Commit draft. Exit Edit mode, unmount `<input>`. Move `anchor` and `focus` horizontally 1 cell (`Tab` right, `Shift+Tab` left), wrapping across row edges (`Tab` from last column moves to first data cell of next row; `Shift+Tab` from first data column moves to last column of previous row). At `(lastRow, lastCol)` on `Tab` or `(firstRow, firstCol)` on `Shift+Tab`, stay on that cell in Navigation mode so a commit never unexpectedly ejects focus. Focus lands in **Navigation mode** even when moving onto a read-only cell. |
| **`Escape`** | If a multi-cell range is selected, collapse selection to `(focus, focus)` (focus remains on `focus` cell) and announce collapse. If single-cell, no-op. | Same as editable cell. | Discard draft, restore `originalValue` and `originalErrorState`, exit Edit mode, and return focus directly to host `<td>` using the blur-race guard below. Announce cancellation. |
| **`Delete` / `Backspace`** | Clear every **editable** cell in the active selection to empty (`""`); skip all `aria-readonly="true"` cells untouched. Validate each cleared cell (never coerce empty to `0`; flag empty required cells `aria-invalid="true"` + `aria-errormessage` and mark dependent calculated cells stale). Record **1 atomic undo entry** for all cleared cells (if at least one cell changed). Stay in Navigation mode with selection intact. Announce summary. | No change; keep locked value intact. Announce read-only cue. | Native character deletion inside `<input>`. |
| **`Home` / `End`** (`Ctrl/Cmd` for grid start/end) | Move both `anchor` and `focus` to first/last data cell in current row (`Ctrl/Cmd`: first/last data cell in grid), collapsing selection. | Same as editable cell. | Native caret jump to start/end of input. |
| **Click outside editor (`blur`, `cancelling === false`)** | N/A | N/A | Validate and commit draft once, exit Edit mode, unmount `<input>`, restore `tabindex="0"` on host `<td>` **without** stealing focus back from the clicked external target. |
| **`Ctrl/Cmd+Z` / `Ctrl/Cmd+Shift+Z` (`Ctrl+Y`)** | Undo / redo last atomic grid transaction (single edit, batch paste, or range clear). Restore values, error states, and focus to the transaction anchor; announce action. | Same as editable cell. | Native `<input>` text undo/redo for the uncommitted draft only. |

### Safe `Escape` cancellation sequence (preventing the blur-on-unmount race)

Unmounting or hiding the active `<input>` during `Escape` fires `blur` synchronously in most browsers. Without a guard, `blur` commits the cancelled draft or leaves focus on `document.body`. Enforce this exact order:

1. In the editor’s `keydown` handler for `Escape`, call `event.preventDefault()` and `event.stopPropagation()`.
2. Set `editSession.cancelling = true`.
3. Discard `draftValue`, restore `originalValue` and `originalErrorState` on the host `<td>` (clearing any transient draft error state), and unmount/hide the `<input>`.
4. Synchronously set host `<td>` `tabindex="0"` and call `.focus()` on it.
5. In the editor’s `blur` handler, return immediately if `editSession?.cancelling === true`.
6. Clear `editSession` (and reset `cancelling`) only after teardown completes.

---

## 3. Contiguous Range Selection (`Shift+Arrow`, Grid Exit, and Paste)

### Extending and collapsing with `Shift+Arrow`

- **Bounding rectangle rule:** The selected range is always the contiguous rectangle defined by `minRow = min(anchor.row, focus.row)` through `maxRow = max(anchor.row, focus.row)` and `minCol = min(anchor.col, focus.col)` through `maxCol = max(anchor.col, focus.col)`.
- **Navigation mode `Shift+Arrow`:** Keep `anchor` fixed; move only `focus` 1 data cell in the pressed direction (clamped at grid edges—never wraps or exits the grid). Recompute the bounding rectangle, update `aria-selected="true"` on every cell inside it (`"false"` outside), move `tabindex="0"` and `.focus()` to the new `focus` cell. Extending away from `anchor` grows the range; stepping back toward `anchor` contracts it symmetrically.
- **Edit mode `Shift+Arrow`:** Native text selection inside `<input>` (never alters grid selection).
- **Read-only cells inside ranges:** Read-only cells participate in contiguous range selection (`aria-selected="true"`) so users can select across calculated columns when copying. Range `Delete` skips them; range `Copy` includes them.
- **Collapsing:** Any plain `Arrow`, `Home`/`End`, `Enter`, `F2`, printable char, or click on a cell collapses the range to a single cell. `Escape` in Navigation mode collapses the range onto the current `focus` cell.

### Leaving and returning to the grid

- **`Tab` / `Shift+Tab` in Navigation mode (or clicking outside the grid):**
  - Keep `tabindex="0"` on the last `focus` cell and **preserve** both `anchor` and `focus` coordinates (so external actions such as a Copy or Clear toolbar button—or returning after copying from Excel/Sheets—retain the selection).
  - Visually mark the selection as unfocused/inactive while DOM focus is outside the grid, without moving focus back inside.
  - When the user tabs back into the grid, focus lands directly on `focus` (not `anchor`, not row 1 col 1) with the preserved range intact.
  - If rows or columns are removed while unfocused (e.g., filtering or deletion), clamp `anchor` and `focus` to the nearest surviving in-bounds data cell.

### Copy serialization from a selection

- Write **two MIME flavors** when copying a single cell or range (`Ctrl/Cmd+C` or Copy action):
  - `text/plain`: **TSV** (`\t` column separator, `\n` row separator) containing **raw unformatted numeric values** (e.g., `18.5`, not `"$18.50"` or `"18.5%"`), RFC-quoted if a value contains tabs, newlines, or quotes.
  - `text/html`: minimal semantic `<table><tr><td>…</td></tr></table>` carrying display values and grid shape (no layout styling wrappers).
- Include `aria-readonly="true"` calculated cells in copy output so snapshots export intact.

### Pasting with an active selection

1. **Anchor coordinate:** Parse `text/html` table cells or `text/plain` TSV (normalizing `\r\n`, `\n`, and trailing spreadsheet newline). Always anchor the top-left source cell at `(minRow, minCol)` of the active selection (equal to `focus` when a single cell is selected).
2. **Footprint rule:** Map source clipboard dimensions `R × C` rightward and downward from `(minRow, minCol)`. Do **not** tile a `1 × 1` clipboard value across a multi-cell selection and do **not** crop clipboard rows/columns to the prior selection size.
3. **Four integrity rules (evaluated before applying):**
   - **Protect locked cells:** Skip every target cell with `aria-readonly="true"`. Never overwrite formulas or calculated totals with pasted literals.
   - **Bound to grid edges:** Map only inside valid grid bounds. Never silently drop overflow cells—record the exact clipped count.
   - **Validate per cell:** Run each writable column’s parser and validator (stripping unambiguous currency symbols, spaces, and thousands separators on numeric columns; rejecting prose or out-of-range numbers). Accept invalid values as flagged drafts (`aria-invalid="true"` + `aria-errormessage`) and mark dependent calculated cells stale—never silently coerce invalid text into valid numbers or overwrite silently without flagging.
   - **Exact mutually exclusive accounting:** Track four disjoint buckets whose sum must equal total parsed source cells `R × C`:
     `applied valid + flagged invalid drafts + skipped locked + clipped out-of-bounds = R × C`
4. **Post-paste selection and focus:**
   - Set `anchor = (minRow, minCol)` and `focus = (minRow, minCol)` (so `tabindex="0"` and DOM focus sit at the paste origin).
   - Highlight the **in-bounds pasted target footprint** `(minRow..lastInBoundsRow, minCol..lastInBoundsCol)` with `aria-selected="true"` so users can visually inspect applied, flagged, and skipped cells inside the affected block (clipped cells lie outside the grid and are not highlighted).
5. **Atomic undo:** Wrap the entire paste into **one undo transaction** capturing `(coord, oldValue, oldErrorState, newValue, newErrorState)` for modified editable cells only (excluding skipped locked cells). One `Ctrl/Cmd+Z` / `Undo paste` reverts the entire batch and returns focus to `(minRow, minCol)`.

---

## 4. Polite Live-Region Announcements

### Container and delivery rules

- Mount **one** persistent, visually hidden container outside `<table>` and outside scrolling/virtualized containers with `role="status" aria-live="polite" aria-atomic="true"`.
- Replace text wholesale per event (no appending). When an identical message fires consecutively (e.g., pressing Copy twice on the same range), clear and re-inject on the next tick so screen readers announce the repeat.
- Coalesce rapid updates so only the latest state message speaks.
- Never use `aria-live="assertive"` for routine grid transitions, edits, copies, or paste summaries.

### Required announcement templates

| Event | Template | Illustrative example |
| --- | --- | --- |
| **Enter Edit mode** | `"Editing {rowLabel}, {columnLabel}, current value {rawValue}"` (append `". Invalid: {errorText}"` if already flagged) | `"Editing SKU-101, List Price, current value 42.5"` |
| **Type-to-edit entry** | `"Editing {rowLabel}, {columnLabel}"` | `"Editing SKU-101, List Price"` (do not repeat the typed char if the input already echoes it) |
| **Read-only edit / clear blocked** | `"{rowLabel}, {columnLabel} is read-only"` | `"SKU-101, Net Price is read-only"` |
| **Cancel edit (`Escape` in Edit mode)** | `"Edit cancelled on {rowLabel}, {columnLabel}; reverted to {originalDisplayOrEmpty}"` | `"Edit cancelled on SKU-101, List Price; reverted to 42.50"` |
| **Collapse range (`Escape` in Nav mode)** | `"Selection collapsed to {rowLabel}, {columnLabel}"` | `"Selection collapsed to SKU-101, Unit Cost"` |
| **Commit produces validation error** | `"{rowLabel}, {columnLabel} error: {errorText}"` (name the departed cell explicitly when `Enter`/`Tab` moved focus onward) | `"SKU-102, Discount % error: enter a number from 0 to 100"` |
| **Range clear (`Delete` / `Backspace`)** | `"Cleared {n} cell(s)"` + non-zero clauses only: `"; {k} locked skipped"`, `"; {e} error(s): {coords}"` | `"Cleared 4 cells; 2 locked skipped; 1 error: SKU-102, List Price"` |
| **Copy (`Ctrl/Cmd+C` / Copy button)** | `"Copied {rows} row(s) by {cols} column(s)"` (singular/plural properly matched) | `"Copied 3 rows by 2 columns"` |
| **Batch paste summary** (mirror visible dismissible banner) | `"Pasted {valid} cell(s)"` + non-zero clauses only: `"; {invalid} invalid draft(s) in {coords}"`, `"; {locked} locked skipped"`, `"; {clipped} outside grid bounds skipped"` | Clean: `"Pasted 4 cells"` · Partial (`3 × 4` = 12 pasted at `SKU-101, List Price`): `"Pasted 5 cells; 1 invalid draft in SKU-102, Discount %; 3 locked skipped; 3 outside grid bounds skipped"` |
| **Undo / redo** | `"Undid {actionSummary}"` / `"Redid {actionSummary}"` | `"Undid paste of 6 cells"` · `"Redid edit on SKU-101, List Price"` |

### Events that must NOT announce via the live region

- Routine `Arrow` moves, `Home`/`End` jumps, and `Shift+Arrow` range steps (native grid focus + `aria-selected` + row/column header semantics already announce these without live-region spam).
- Individual keystrokes inside Edit mode.
- Valid single-cell `Enter`/`Tab` commits (the newly focused target cell’s native announcement provides immediate confirmation). Only validation errors warrant an extra live-region message.
