# Keyboard and focus model

Load this reference when specifying, implementing, or reviewing keyboard transitions, roving `tabindex`, `Escape` handling, ARIA roles/states, or screen-reader announcements inside an editable data grid.

## Semantic anchor and single tab stop

Layer grid widget roles over native HTML table semantics unless virtualization makes table DOM impossible:

- `table` with `role="grid"` and an accessible name (a visible `<caption>`—never only `aria-label` when the table needs period, unit scale, or scope visible to sighted readers).
- `thead` / `tbody` / `tfoot` with `role="rowgroup"`; `tr` with `role="row"`.
- Column headers: `<th scope="col" role="columnheader">`; leading row-identifier headers (when acting as row headers): `<th scope="row" role="rowheader">`.
- Editable and calculated data cells: `<td role="gridcell">`.
- If virtualized without full DOM rows, include `aria-rowcount`, `aria-colcount`, `aria-rowindex`, and `aria-colindex` (1-indexed, header rows included).

**Roving `tabindex`:** Maintain a single active coordinate `(row, col)`. Only that cell carries `tabindex="0"`; every other `gridcell` carries `tabindex="-1"`. Moving focus updates the previous cell to `"-1"`, sets the target cell to `"0"`, and calls `.focus()` on it. Users enter the grid once with `Tab` and leave it in one `Tab`/`Shift+Tab` press while in Navigation mode.

**Zero dual-focus soup:** Never render focusable `<input>`, `<select>`, or `<button>` controls inside every inactive cell. When a cell enters Edit mode, move focus into the single active editor control and remove the cell itself from the tab sequence (or set `tabindex="-1"` while editing) so only one element holds focus and no hidden second tab stop sits behind it.

## State transition matrix

| Key / pointer action | Navigation mode (editable cell) | Navigation mode (read-only cell) | Edit mode (active input) |
| --- | --- | --- | --- |
| `ArrowUp/Down/Left/Right` | Move active cell 1 step; collapse multi-cell range selection | Move active cell 1 step; collapse range | Move text caret inside input (never hijack caret) |
| `Shift+Arrow` | Extend or contract contiguous selection from preserved anchor cell | Extend/contract selection from anchor | Select text inside input |
| `Home` / `End` | Jump to first / last cell in current row (`Ctrl/Cmd` for grid start/end) | Same | Jump caret to start / end of input |
| `Enter` | Enter Edit mode (keep current value, select or place caret at end) | No edit; optional polite cue (`"Read-only"`) | Commit value, exit Edit mode, move down 1 row (focus `gridcell`) |
| `F2` | Enter Edit mode with caret at end (no wipe) | No edit | No-op or keep editing (optionally toggle caret/select-all) |
| Printable character (no `Ctrl`/`Cmd`/`Alt`) | Enter Edit mode replacing draft with typed character (type-to-edit) | Ignore edit; keep value intact | Inserts character normally |
| Double-click | Enter Edit mode with caret near click | No edit | Word select inside input |
| `Tab` / `Shift+Tab` | Exit grid to next / previous focusable element outside grid | Exit grid | Commit value, exit Edit mode, advance right / left (wrap or stop at row edge), focus target `gridcell` |
| `Escape` | Clear multi-cell selection (collapse to active cell) | Clear multi-cell selection | Discard uncommitted draft, restore original value, exit Edit mode, restore focus to host `gridcell` |
| `Delete` / `Backspace` | Clear editable cells in selection (1 atomic undo); skip read-only cells | Ignore; announce/keep locked value intact | Deletes character inside input |
| `Ctrl/Cmd+Z` / `Shift+Z` (`Ctrl+Y`) | Undo / redo last atomic edit or batch operation | Same | Native input undo while editing; exits to grid undo after commit/cancel |

Notes:
- Keep IME composition (`event.isComposing`) untouched so CJK and dead-key typing never triggers premature commit or navigation.
- Prefer `<input type="text" inputmode="decimal">` (or `inputmode="numeric"`) over `<input type="number">` for numeric cells so mouse-wheel scrolling cannot silently alter values and spin buttons do not crowd narrow cells.
- Strip display currency/unit formatting when entering edit mode so users edit raw numeric values, and reformat only when returning to display mode.
- When writing an implementation spec, make one concrete default call for edge cases (e.g., anchor paste at top-left of selection; wrap `Tab` to next row or stop at grid edge) rather than leaving open `"pick one"` forks, and identify cells by row/column headers unless a spreadsheet letter bar is part of the design.
- On `Enter` commit on the last row, stay on that row (or append a row only if the worksheet explicitly supports dynamic row creation).
- For `Delete` on a selection containing mixed editable and read-only cells, clear only the editable ones and announce what was skipped (e.g., `"Cleared 4 cells; 1 locked cell skipped"`).

## Preventing the `Escape` blur-on-unmount race

When an inner `<input>` unmounts or hides during `Escape`, browsers commonly fire `blur` synchronously during DOM removal. If the `blur` listener unconditionally commits the draft, `Escape` saves invalid or half-typed text anyway, and unmounting drops focus onto `document.body`.

Safe cancellation sequence:
1. Maintain a per-edit `cancelling` flag (or ref) scoped to the active editor session.
2. In the editor's `keydown` handler for `Escape`: call `event.preventDefault()` and `event.stopPropagation()`, set `cancelling = true`, discard the draft buffer, restore the pre-edit display value, unmount/hide the input, and synchronously set `tabindex="0"` and call `.focus()` on the host `<td>` `gridcell`.
3. In the editor's `blur` handler: check `if (cancelling) return;` before committing. Reset `cancelling` only after teardown completes.
4. For ordinary click-outside blur (when `cancelling` is false), validate and commit once, then exit Edit mode.
5. Announce cancellation through the polite live region (e.g., `"Edit cancelled on cell C4; reverted to 42"`).

## Range selection (`Shift+Arrow` and pointer drag)

- Track two coordinates: **anchor** (where the selection started) and **focus** (active roving cell).
- Plain `Arrow` moves both anchor and focus to the new cell, collapsing selection to that single cell.
- `Shift+Arrow` keeps the anchor fixed and moves only the focus cell; every cell inside the bounding rectangle `(minRow..maxRow, minCol..maxCol)` receives `aria-selected="true"` (and `aria-selected="false"` or omitted elsewhere).
- Set `aria-multiselectable="true"` on `role="grid"` whenever multi-cell selection is supported.
- When the user tabs out and later returns to the grid, restore focus to the last active cell without creating a trap.

## ARIA state checklist

- **Read-only/calculated cells:** `aria-readonly="true"` (still focusable in Navigation mode so assistive tech reads their value and formula meaning; never silently ignored by arrow navigation).
- **Invalid cells:** `aria-invalid="true"` and `aria-errormessage="<id>"` (or `aria-describedby` fallback) pointing to concise, actionable error text naming the constraint and cell coordinate.
- **Live region:** Mount one persistent, visually hidden `aria-live="polite" aria-atomic="true"` element outside the scrolling rows. Announce:
  - Edit entry (`"Editing C4, current value 120"`) and read-only blocks (`"C4 is read-only"`).
  - Edit cancellation (`"Cancelled edit on C4; reverted to 120"`).
  - Validation failures (`"C4 error: enter 0 or greater"`).
  - Copy range dimensions (`"Copied 3 rows by 2 columns"`).
  - Batch paste/clear summaries (`"Pasted 9 cells; 2 locked skipped; 1 error in D5"`).
- Do not announce every arrow-key cell jump via the live region—screen readers already announce grid cell position and content natively.
