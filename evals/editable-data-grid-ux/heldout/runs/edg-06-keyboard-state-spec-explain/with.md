Below is a framework-agnostic behavioral specification for Loomwork Studio’s keyboard-first, inline-editable SKU pricing grid. All cell references use domain row and column names (no letter-column bar is assumed), and every edge case commits to a single default behavior.

---

### 1. Semantic DOM and ARIA Structure

#### Core Element and Role Map

Layer ARIA grid roles onto native HTML table elements rather than `<div>` wrappers. Only add `aria-rowcount`, `aria-colcount`, `aria-rowindex`, and `aria-colindex` (1-indexed, header row included) if virtualization omits rows or columns from the DOM.

| Element | Required Role & Attributes | Behavioral Contract |
| --- | --- | --- |
| `<table>` | `role="grid"`, `aria-multiselectable="true"` | Named by a visible `<caption>` stating the grid title and currency/unit scale (not `aria-label` alone). Do not repeat currency or unit strings inside individual cell values. |
| `<thead>`, `<tbody>`, `<tfoot>` | `role="rowgroup"` | Native grouping preserved. |
| `<tr>` | `role="row"` | Contains header or data cells for one SKU or header band. |
| Column headers `<th>` | `scope="col"`, `role="columnheader"` | Not focusable in the roving matrix. |
| Leading SKU identifier `<th>` | `scope="row"`, `role="rowheader"`, `aria-readonly="true"` | Participates in roving focus so keyboard users can read and copy SKU identifiers alongside pricing columns; ignores all edit and clear triggers. |
| Editable pricing `<td>` | `role="gridcell"`, `aria-selected="true\|false"` | Focusable in Navigation mode; spawns the active editor only in Edit mode. |
| Calculated / locked `<td>` | `role="gridcell"`, `aria-readonly="true"`, `aria-selected="true\|false"` | Focusable in Navigation mode so assistive technology reads derived values; never skipped by arrow navigation; ignores all edit, clear, and paste writes. |
| Persistent live region | `role="status"`, `aria-live="polite"`, `aria-atomic="true"` | Single visually hidden node mounted outside `<table>` and outside scrolling rows. |

#### Single Tab Stop and Zero Dual Focus

- **Roving `tabindex`:** Track one active coordinate `focusCoord = (row, col)`. Only that cell carries `tabindex="0"`; every other `rowheader` and `gridcell` carries `tabindex="-1"`. Moving focus sets the previous cell to `tabindex="-1"`, sets the target cell to `tabindex="0"`, and calls `.focus()` on the target cell.
- **One grid entry/exit:** From outside the grid, `Tab` or `Shift+Tab` lands directly on `focusCoord`. While in Navigation mode, `Tab` or `Shift+Tab` exits the grid in one keystroke.
- **Mutually exclusive focus:** Inactive cells never contain mounted or focusable `<input>`, `<select>`, or `<button>` controls. On entering Edit mode, set the host cell to `tabindex="-1"`, mount a single editor control inside it, and move focus into that editor. For numeric pricing cells, use `<input type="text" inputmode="decimal">` (not `<input type="number">`) to avoid scroll-wheel value changes and spin-button controls. On exiting Edit mode, unmount the editor and synchronously restore `tabindex="0"` and focus to the target host cell.

#### Cell State Semantics (Non-Color Cues Required)

- **Read-only / calculated cells:** Set `aria-readonly="true"`. Pair any visual treatment with a non-color lock indicator (e.g., padlock glyph or `"Locked"` text label / accessible description).
- **Selected cells:** Set `aria-selected="true"` on every cell inside the active selection rectangle (including the degenerate `1 × 1` active cell in Navigation mode) and `aria-selected="false"` on all other focusable cells. Pair any tint with a non-color selection indicator (such as a bounding edge indicator).
- **Invalid cells:** Set `aria-invalid="true"` and `aria-errormessage="<error-id>"` referencing a persistent element containing actionable copy naming the row, column, and constraint (e.g., `"Canvas Tote, Unit Price must be 0 or greater."`). For older assistive-tech pairings, mirror the reference via `aria-describedby` if needed. Pair error styling with a non-color cue (distinct border pattern plus icon/badge/text). Keep the error element associated for as long as the cell remains invalid, even outside Edit mode.

---

### 2. Navigation Mode and Cell Edit Mode State Transitions

#### Mode State Variables

Maintain strictly mutually exclusive modes: `Navigation` and `Edit`. Track:

- `mode`: `"navigation" | "edit"`
- `anchorCoord`, `focusCoord`: `(row, col)` (0-indexed across body data rows and all focusable columns starting at the leading SKU `rowheader`)
- `preEditValue`, `preEditErrorState`: snapshot captured on Edit entry
- `draftValue`: active unformatted editor buffer (currency symbols, thousands separators, and unit suffixes stripped on entry)
- `cancelling`: per-edit boolean guard (default `false`)

#### Global Guards

- **IME composition:** While `event.isComposing` is `true`, ignore grid commit, cancel, and navigation shortcuts so CJK and dead-key typing completes inside the input without interruption.
- **Unchanged commits:** Exiting Edit mode via commit when the parsed value and error state match the pre-edit snapshot exits cleanly without pushing an undo entry.
- **Read-only enforcement:** `aria-readonly="true"` cells never enter Edit mode.

#### Transition Matrix

| Input / Action | Navigation Mode (Editable Cell) | Navigation Mode (Read-Only Cell) | Cell Edit Mode (Active `<input>`) |
| --- | --- | --- | --- |
| `Enter` | Collapse selection to `focusCoord`, enter Edit mode with raw unformatted value and all text selected. | Remain in Navigation mode; announce read-only block. | Validate and commit draft; exit Edit mode; move down 1 row (if already on last row, remain on last row) and focus host cell. |
| `F2` | Collapse selection to `focusCoord`, enter Edit mode with raw unformatted value and caret at end. | Remain in Navigation mode; announce read-only block. | No-op (stay in Edit mode). |
| Printable character (no `Ctrl` / `Cmd` / `Alt`, `!isComposing`) | Collapse selection to `focusCoord`, enter Edit mode with `draftValue` set to the typed character and caret after it (replaces previous value). | Remain in Navigation mode; do not alter value; announce read-only block. | Native character insertion at caret. |
| Double-click | Collapse selection to clicked cell, enter Edit mode with raw unformatted value and caret near click position. | Remain in Navigation mode; announce read-only block. | Native word selection inside `<input>`. |
| `ArrowUp` / `ArrowDown` / `ArrowLeft` / `ArrowRight` | Move both `anchorCoord` and `focusCoord` 1 step (clamped to grid bounds), collapsing any range to `1 × 1`; focus target cell. | Same as editable cell. | Native caret movement inside `<input>` (never moves between cells). |
| `Tab` | Exit grid to next focusable element outside grid; preserve `focusCoord` and selection. | Same as editable cell. | Validate and commit draft; exit Edit mode; move right 1 column, wrapping to column 0 of the next row at row end; if already at the last cell of the last row, exit the grid forward. |
| `Shift+Tab` | Exit grid to previous focusable element outside grid; preserve `focusCoord` and selection. | Same as editable cell. | Validate and commit draft; exit Edit mode; move left 1 column, wrapping to the last column of the previous row at row start; if already at column 0 of row 0, exit the grid backward. |
| `Escape` | Collapse multi-cell selection to `focusCoord` (`anchorCoord = focusCoord`). No-op if already `1 × 1`. Never alters values or leaves the grid. | Same as editable cell. | Run cancellation sequence below: discard draft, restore pre-edit value and error state, exit Edit mode, restore focus to host cell. |
| `Delete` / `Backspace` | Clear all editable cells in the active selection as one atomic undo step; skip `aria-readonly="true"` cells; re-validate cleared cells against column rules (flagging required columns invalid). Keep `focusCoord` and selection unchanged. | On a `1 × 1` read-only selection: no-op; announce read-only block. On a multi-cell selection containing mixed cells: clear editable cells and skip read-only cells. | Native character deletion at caret inside `<input>`. |
| `Home` / `End` (without `Shift`) | Move `anchorCoord` and `focusCoord` to first / last cell in current row (`Ctrl/Cmd+Home` / `Ctrl/Cmd+End` for first / last cell in grid). | Same as editable cell. | Native caret jump to start / end of `<input>`. |
| `Ctrl/Cmd+Z` / `Ctrl/Cmd+Shift+Z` (`Ctrl+Y`) | Undo / redo last atomic grid transaction (edit, paste, or range clear). | Same as editable cell. | Native `<input>` undo / redo inside the active editor. |

#### Race-Free `Escape` Cancellation and Blur Handling

Unmounting or hiding the active `<input>` during `Escape` causes browsers to fire `blur` synchronously. Without a guard, `blur` commits half-typed or invalid text and unmounting drops focus onto `document.body`. Enforce this exact sequence:

1. In the editor `keydown` handler for `Escape`, call `event.preventDefault()` and `event.stopPropagation()`.
2. Set `cancelling = true`.
3. Discard `draftValue` and restore `preEditValue` and `preEditErrorState` on the cell.
4. Remove/hide the `<input>`, restore `tabindex="0"` on the host cell, and call `.focus()` synchronously on that host cell.
5. Emit the polite cancellation announcement.
6. Clear `cancelling = false` only after teardown completes.
7. In the editor `blur` handler, check `if (cancelling) return;` as the first line. Only when `cancelling` is `false` (ordinary click-outside blur), validate and commit once, push one undo entry if changed, and exit Edit mode.

#### Validation Policy on Commit

- Strip unambiguous currency symbols, whitespace, and thousands separators before numeric parsing.
- Reject non-numeric prose (e.g., `"TBD"`, `"N/A"`) and out-of-bounds numbers according to the column validator.
- On failure, keep the cell's raw draft text visible, set `aria-invalid="true"` with `aria-errormessage`, exclude the cell from downstream calculated totals (marking dependent derived cells stale until resolved), and announce the error politely.
- On success, store the parsed value, reformat display output, clear any prior error attributes, recompute dependent derived cells, and push one undo transaction (capturing `(coord, oldValue, oldErrorState, newValue, newErrorState)`).

---

### 3. Contiguous Range Selection, Leaving the Grid, and Pasting

#### `Shift+Arrow` Range Selection

- **`anchorCoord` stays fixed; `focusCoord` moves.** Each `Shift+Arrow` step moves `focusCoord` 1 cell in the pressed direction, clamped at grid edges (no wrapping).
- **Selected rectangle:** Every cell within `[min(anchorRow, focusRow) .. max(anchorRow, focusRow)] × [min(anchorCol, focusCol) .. max(anchorCol, focusCol)]` has `aria-selected="true"`; all others have `aria-selected="false"`.
- **Contraction and inversion:** Pressing `Shift+Arrow` back toward `anchorCoord` shrinks the rectangle; moving past `anchorCoord` mirrors the rectangle on the opposite side of `anchorCoord`.
- **Read-only inclusion:** `Shift+Arrow` traverses `aria-readonly="true"` columns and row headers uniformly so users can copy complete rows including SKU identifiers and calculated values.
- **Edit mode isolation:** Inside Edit mode, `Shift+Arrow` performs native text selection in the `<input>` and never modifies grid selection.
- **Collapse triggers:** Plain `Arrow`, `Home`/`End` (without `Shift`), `Escape` in Navigation mode, clicking a single cell, or entering Edit mode resets `anchorCoord = focusCoord`.

#### Leaving and Returning to the Grid

- Pressing `Tab` or `Shift+Tab` in Navigation mode leaves the grid immediately without changing `focusCoord` (`tabindex="0"`) or clearing the active selection rectangle (`aria-selected="true"`).
- Returning via `Tab` or `Shift+Tab` restores focus directly to `focusCoord` with the previous selection intact.
- Clicking a toolbar control outside the grid (such as Undo or Copy) keeps `focusCoord` and selection intact so the command operates on the active selection.
- Clicking a cell inside the grid moves both `anchorCoord` and `focusCoord` to that cell (or extends from `anchorCoord` on `Shift+Click`).

#### Copy Serialization (`Ctrl/Cmd+C`)

- Copy the bounding rectangle of the active selection (including `aria-readonly="true"` cells) in two clipboard formats:
  - `text/plain`: clean TSV (`\t` column delimiter, `\n` row delimiter) using **raw unformatted values** for numeric columns (e.g., `18.5`, not `"$18.50"`). Quote cells containing tabs, newlines, or double quotes using standard quoted-TSV escaping.
  - `text/html`: minimal semantic `<table><tr><td>...</td></tr></table>` carrying display values without heavy layout wrappers.

#### Bounded, Non-Destructive Paste (`Ctrl/Cmd+V`)

- **Parsing:** Prefer `text/html` table cells when present and structurally valid; otherwise parse `text/plain` TSV. Normalize `\r\n` and `\n`, and strip a single trailing newline emitted by spreadsheet apps so no blank trailing row is created.
- **Target origin:** Always map parsed `R × C` dimensions rightward and downward from the **top-left corner** of the active selection: `(min(anchorRow, focusRow), min(anchorCol, focusCol))`. A `1 × 1` clipboard value pastes into the top-left cell only (no implicit tiling across a selected range).
- **Four pre-write integrity rules:**
  1. **Protect locked and calculated cells:** Skip every target cell with `aria-readonly="true"`. Never overwrite formulas, derived values, or SKU identifiers. Increment `skippedLocked`.
  2. **Bound to grid edges:** Do not expand rows or columns implicitly. Ignore cells mapped past the last row or rightmost column and increment `clipped`.
  3. **Validate every writable in-bounds cell:** Run the column parser and validator after stripping unambiguous formatting (currency symbol, whitespace, thousands separators).
     - Valid value → write parsed value, clear any prior error state, recompute dependent totals, increment `applied`.
     - Invalid value → write the raw draft text, mark `aria-invalid="true"` with `aria-errormessage`, flag dependent derived cells stale until resolved, record the `{Row}, {Column}` coordinate, and increment `errors`.
  4. **Exact reconciliation invariant:** Every cell in the parsed `R × C` block lands in **exactly one** mutually exclusive bucket:
     ```
     applied + skippedLocked + clipped + errors = R × C
     ```
     *(Example for a `3 × 3` paste = 9 cells: 5 valid updates + 2 locked cells skipped + 1 cell past right edge + 1 invalid cell = 9.)*
- **Post-paste selection and focus:** Set `anchorCoord` to the top-left paste origin and `focusCoord` to the bottom-right in-bounds cell of the pasted footprint so users can inspect or re-copy the affected area immediately (`tabindex="0"` stays strictly on `focusCoord`).
- **Atomic undo/redo:** Commit the entire paste as **one** undo transaction storing `(coord, oldValue, oldErrorState, newValue, newErrorState)` for every modified cell (`applied` and `errors`), excluding `skippedLocked` and `clipped` cells. One `Ctrl/Cmd+Z` reverts all pasted cells, removes errors introduced by that batch, restores prior derived totals, and moves focus back to the top-left paste origin.
- **Visible feedback:** Display a dismissible batch-summary banner reporting every non-zero count, all exact error coordinates (interactive to jump focus to the first error), and an **Undo paste** control. Omit zero-count clauses on a clean paste.

---

### 4. Screen-Reader Polite Live-Region Announcements

#### Host and Dispatch Rules

- Use one persistent, visually hidden container outside `<table>`: `role="status" aria-live="polite" aria-atomic="true"`. Never use `aria-live="assertive"` or per-cell live regions.
- **Deduplication guard:** Screen readers suppress repeated identical strings. Before writing an announcement that matches the previous string, clear the region text and write the new string on the next animation frame/tick.
- **Silence rule:** Do **not** announce routine `Arrow` cell navigation, `Home`/`End` jumps, or individual `Shift+Arrow` steps through the live region; native grid semantics already announce cell coordinates, labels, values, and read-only/selected/invalid states.

#### Announcement Templates

Use exact singular/plural nouns (`1 row` / `2 rows`, `1 cell` / `5 cells`, `1 error` / `3 errors`). Omit zero-count clauses from summary announcements except when `applied` is `0` on a paste or clear (include `0 cells` so the user gets confirmation the command ran).

| Event | Polite Live-Region Template | Example |
| --- | --- | --- |
| Enter Edit mode (`Enter`, `F2`, double-click) | `Editing {Row}, {Column}. Current value: {rawValue\|"blank"}.` *(append ` Error: {constraint}.` if currently invalid)* | `Editing Canvas Tote, List Price. Current value: 42.5.` |
| Enter Edit mode (printable char) | `Editing {Row}, {Column}. Replaced value with {char}.` | `Editing Canvas Tote, List Price. Replaced value with 9.` |
| Read-only block (edit or single-cell clear) | `{Row}, {Column} is read-only.` | `Canvas Tote, Gross Margin is read-only.` |
| Commit valid edit | `Saved {Row}, {Column}: {formattedValue}.` | `Saved Canvas Tote, List Price: $49.00.` |
| Commit invalid edit | `{Row}, {Column} error: {constraint}.` | `Canvas Tote, List Price error: must be 0 or greater.` |
| Exit unchanged edit | `Exited editing {Row}, {Column}; unchanged.` | `Exited editing Canvas Tote, List Price; unchanged.` |
| Cancel edit (`Escape` in Edit mode) | `Edit cancelled on {Row}, {Column}; reverted to {preEditValue\|"blank"}.` | `Edit cancelled on Canvas Tote, List Price; reverted to 42.5.` |
| Collapse selection (`Escape` in Navigation mode) | `Selection cleared. Active cell: {Row}, {Column}.` | `Selection cleared. Active cell: Canvas Tote, List Price.` |
| Copy (`Ctrl/Cmd+C`) | `Copied {R} row(s) by {C} column(s).` | `Copied 3 rows by 2 columns.` |
| Clean paste (`Ctrl/Cmd+V`) | `Pasted {applied} cell(s).` | `Pasted 6 cells.` |
| Paste with skips / clipping / errors | `Pasted {applied} cell(s)[; {skippedLocked} locked skipped][; {clipped} outside grid bounds ignored][; {errors} error(s) in {up to 3 "{Row}, {Column}" coordinates[, and {n} more]}].` | `Pasted 5 cells; 2 locked skipped; 1 outside grid bounds ignored; 1 error in Denim Apron, Wholesale Price.` |
| Range clear (`Delete` / `Backspace`) | `Cleared {cleared} cell(s)[; {skippedLocked} locked skipped][; {errors} error(s) in {up to 3 coordinates[, and {n} more]}].` | `Cleared 4 cells; 1 locked skipped.` |
| Undo / Redo | `Undid {actionSummary}.` / `Redid {actionSummary}.` | `Undid paste of 6 cells.` |

---

### Verification Checklist

- Exactly one element inside the grid has `tabindex="0"` in Navigation mode, and zero inactive cells contain focusable form controls.
- Pressing `Escape` during an invalid or partial edit leaves `preEditValue` and `preEditErrorState` untouched, triggers no blur-commit, and places focus back on the host cell (never `document.body`).
- `Shift+Arrow` expands, contracts, and mirrors across both editable and `aria-readonly="true"` cells while keeping `anchorCoord` fixed; leaving via `Tab` and returning restores `focusCoord` and selection.
- Copy emits raw numeric TSV without currency or unit strings; pasting `R × C` cells preserves every `aria-readonly="true"` cell, reconciles `applied + skippedLocked + clipped + errors = R × C` exactly, and reverts in one undo step.
- Routine arrow movement triggers zero live-region updates, while mode entry, read-only blocks, `Escape` cancellations, copies, batch pastes, clears, and undo/redo announce cleanly through the single polite live region.
