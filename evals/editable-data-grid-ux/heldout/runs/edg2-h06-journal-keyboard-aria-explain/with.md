This specification defines behavior, focus management, and ARIA semantics for an inline-editable accounting journal entry grid (example columns: `Line`, `Account`, `Description`, `Debit`, `Credit`, `Status`). Cell positions are referenced by row and column header names (e.g., `Line 3, Debit`).

---

### 1. Navigation Mode vs. Edit Mode

Navigation mode and Edit mode are strictly mutually exclusive: at most one cell is active in Edit mode at any time, and the active `<td role="gridcell">` never shares focus or tabbability with an inner control.

#### Transition Matrix

| Input | Navigation mode (editable cell) | Navigation mode (`aria-readonly="true"` cell) | Edit mode (active input) |
| --- | --- | --- | --- |
| `ArrowUp` / `Down` / `Left` / `Right` | Move active focus 1 cell (no edge wrapping); collapse range selection to target cell (move both anchor and focus). | Same. | Move text caret inside input (never exit the cell). |
| `Shift+Arrow` | Keep selection anchor fixed; move focus 1 cell and update bounding rectangle selection. | Same. | Select text inside input. |
| `Home` / `End` | Jump to first / last cell in current row (`Ctrl`/`Cmd`+`Home`/`End`: first / last cell in grid). | Same. | Move caret to start / end of input. |
| `Enter` | Enter Edit mode keeping the raw value, with full text selected. | Ignore edit; politely announce read-only state (e.g., `"Line 1, Line is read-only"`). | Validate and commit draft, exit Edit mode, move focus down 1 row in the same column. On the final row, commit and keep focus on that cell (no silent row append). |
| `F2` | Enter Edit mode keeping the raw value, caret at end (no selection). | Ignore edit; politely announce read-only state. | No-op (keep editing; optionally move caret/keep focus). |
| Printable character (no `Ctrl`/`Cmd`/`Alt`) | Enter Edit mode replacing the draft with the typed character (caret immediately after it). | Ignore edit; keep value intact. | Insert character normally. |
| Double-click | Enter Edit mode keeping the raw value, caret near click position. | Ignore edit. | Select word inside input. |
| `Tab` / `Shift+Tab` | Exit the grid in one keystroke to the next / previous focusable element outside the grid. | Same. | Validate and commit draft, exit Edit mode, move right / left across cells (wrapping across row boundaries). At the grid's final cell (`Tab`) or first cell (`Shift+Tab`), commit and move focus outside the grid. |
| `Escape` | Collapse any multi-cell range selection to the active single cell. | Same. | Discard draft, restore pre-edit value, exit Edit mode, return focus to host `gridcell` (see race guard below). |
| `Delete` / `Backspace` | Clear all editable cells in the selection as 1 atomic undo step; skip `aria-readonly="true"` cells and announce cleared/skipped counts. | Ignore; keep value intact. | Delete character inside input. |
| `Ctrl`/`Cmd+Z`, `Ctrl`/`Cmd+Shift+Z` (`Ctrl+Y`) | Undo / redo last atomic edit or batch clear/paste operation. | Same. | Native text undo/redo inside input; grid undo applies after commit/cancel. |

- **IME composition guard:** While `event.isComposing` is `true`, ignore grid-level commit, cancel, and navigation handlers so dead-key and CJK compositions complete inside the input.
- **Blur commit:** Clicking outside the active editor while not cancelling validates and commits the draft once, then exits Edit mode.
- **Commit on invalid input:** Do not trap focus inside Edit mode on validation failure. Store the entered raw value, exit Edit mode, mark the cell invalid (Section 2), announce the error politely, and complete the requested focus transition. Users can re-enter Edit mode to correct it or undo via `Ctrl`/`Cmd+Z`.

#### Preventing the `Escape` Blur-on-Unmount Race

Unmounting or hiding the active `<input>` during `Escape` fires `blur` synchronously in browsers. Without a guard, `blur` commits the discarded draft and focus drops to `document.body`.

1. Maintain a per-edit `cancelling` flag initialized to `false` when Edit mode starts.
2. On `Escape` `keydown` inside the editor: call `event.preventDefault()` and `event.stopPropagation()`, set `cancelling = true`, discard the draft buffer, restore the pre-edit value, unmount/hide the editor, and synchronously set `tabindex="0"` and call `.focus()` on the host `gridcell`.
3. In the editor's `blur` handler: exit immediately if `cancelling === true`; reset `cancelling = false` only after teardown finishes.
4. Announce cancellation through the polite live region (e.g., `"Cancelled edit on Line 3, Debit; reverted to 1250.00"`).

---

### 2. Roving `tabindex` Focus Management and Screen-Reader Roles/States

#### Semantic Markup Anchor

Layer ARIA grid roles onto native table markup:
- `<table>` with `role="grid"`, `aria-multiselectable="true"`, and a visible `<caption>` stating the journal title, accounting period, and currency/unit scale (do not rely on `aria-label` alone).
- `<thead>`, `<tbody>`, and `<tfoot>` (totals row) with `role="rowgroup"`; every `<tr>` with `role="row"`.
- Column headers: `<th scope="col" role="columnheader">`.
- Leading row-identifier cell (e.g., `Line 1`): `<th scope="row" role="rowheader">`.
- Editable and calculated data cells: `<td role="gridcell">`.
- Only if virtualization omits off-screen rows/columns from the DOM, add 1-indexed `aria-rowcount`, `aria-colcount`, `aria-rowindex`, and `aria-colindex` (counting header rows).

#### Roving `tabindex` and Single-Stop Focus

- Maintain one active coordinate `(row, col)`. Initially `(first data row, first editable column)`.
- Only the active cell carries `tabindex="0"`; every other `gridcell` (and `rowheader` if navigable) carries `tabindex="-1"`.
- Inactive cells contain text only—never permanently mounted `<input>`, `<select>`, or `<button>` controls in the `Tab` order.
- On navigation move: set the previous cell to `tabindex="-1"`, set the target cell to `tabindex="0"`, and call `.focus()` on the target cell.
- When entering Edit mode: mount/activate the single editor inside the active cell, set the host `gridcell` to `tabindex="-1"`, and move focus directly into the editor. On exit, unmount/hide the editor and restore `tabindex="0"` plus `.focus()` on the destination `gridcell`.
- When leaving the grid via `Tab`/`Shift+Tab`, keep `tabindex="0"` on the last active cell so returning via `Tab` resumes at that coordinate without creating a focus trap.

#### ARIA States

| Attribute | Target | Behavioral rule |
| --- | --- | --- |
| `role="grid"` | `<table>` | Declares spreadsheet-style keyboard navigation; paired with `aria-multiselectable="true"` for contiguous range selection. Never apply to read-only tables. |
| `aria-readonly="true"` | Calculated, system, or posted/locked cells (e.g., `Line`, `Status`, `Total Debits`, `Total Credits`, `Difference`, or locked entries) | Cells remain focusable in Navigation mode so assistive tech reads their value and state, but ignore all edit/clear triggers. Expose a non-color lock indicator alongside the attribute. Omit or set `"false"` on editable cells. |
| `aria-selected="true"` / `"false"` | All data cells (`gridcell`) | Track `anchor` and `focus` coordinates. Set `aria-selected="true"` on every cell inside the contiguous bounding rectangle `(minRow..maxRow, minCol..maxCol)` (including the single active cell in Navigation mode) and `aria-selected="false"` on all other cells. Preserve selection state when focus temporarily leaves the grid; clear range back to the active cell on plain `Arrow` or `Escape`. |
| `aria-invalid="true"` | Invalid data cells, unbalanced calculated totals (`Difference`), and active editor `<input>` while editing an invalid cell | Add when validation fails (e.g., non-numeric input, negative Debit/Credit, excess decimal precision, both Debit and Credit populated on one line, or unbalanced journal entry). Remove when valid. Mirror onto the inner `<input>` during Edit mode so screen readers announce the invalid state immediately. Keep `aria-readonly="true"` intact on invalid calculated cells. Pair with a non-color error indicator. |
| `aria-errormessage="<id>"` | Same targets as `aria-invalid="true"` | Point to a persistent, readable error message element naming the cell coordinate and constraint (e.g., `"Line 3, Debit: enter a non-negative amount with up to 2 decimal places"`). Keep the referenced node mounted in the DOM even when Edit mode exits; remove the attribute once valid. |

#### Live-Region Announcements

Mount one persistent, screen-reader-only element with `aria-live="polite" aria-atomic="true"` outside the scrolling row container.
- **Announce:** Edit mode entry (cell name + current raw value), blocked edit attempts on read-only cells, `Escape` cancellation (cell name + reverted value), validation errors on commit (cell name + error text), and batch `Delete`/clear summaries (cleared count + skipped locked count).
- **Do not announce:** Routine `Arrow`-key cell traversal (screen readers announce grid row/column headers and cell content natively).

---

### 3. Editing Formatted Currency Cells

#### Editor Control

Render `<input type="text" inputmode="decimal" autocomplete="off" spellcheck="false">` only while a currency cell is in Edit mode. Do **not** use `<input type="number">`: scroll-wheel events silently mutate focused amounts, native spin controls interfere with compact cells, locale decimal formats and partial drafts get cleared to `""`, and selection APIs (`setSelectionRange`) are unsupported.

#### Value Loaded on Edit Entry

Display mode shows formatted numbers using locale grouping separators and fixed minor-unit decimals (e.g., `1,250.00`), with the currency code/symbol stated once in the `<caption>` or column header rather than inside each cell.

| Trigger | Display value | Value placed in `<input>` | Selection / caret |
| --- | --- | --- | --- |
| `Enter` | `1,250.50` (or `$1,250.50`) | `1250.50` | All text selected |
| `F2` | `1,250.50` | `1250.50` | Caret at end |
| Double-click | `1,250.50` | `1250.50` | Caret near click |
| `Enter` / `F2` (parenthesized negative, if allowed) | `(450.25)` | `-450.25` | Full select (`Enter`) / end (`F2`) |
| `Enter` / `F2` (empty/unset cell) | *(empty)* | `""` (never `"0.00"`) | Caret at start |
| Printable character (e.g., `4`) | `1,250.50` | `4` | Caret after `4` |

- Strip currency symbols, whitespace, thousands/grouping separators, and accounting parentheses; preserve the stored numeric fraction digits up to the currency's minor unit (e.g., `1,250.00` opens as `1250.00`).
- Re-apply display formatting only when exiting Edit mode with a valid value.

#### Decimal Input on Desktop and Touch

- **Desktop:** Accept digits and the decimal separator (`.`, or the active locale's decimal separator when unambiguous). Strip valid locale grouping separators only during commit parsing of pasted text, not keystroke-by-keystroke, so cursor position does not jump mid-edit. Do not silently swallow invalid typed characters; let the user see them and flag errors on commit.
- **Touch:** `inputmode="decimal"` opens the numeric soft keyboard with a decimal separator key. Because the iOS decimal keypad omits a minus (`-`) key, keep `Debit` and `Credit` columns strictly non-negative (requiring no minus key). If a separate column allows signed adjustments, expose an explicit sign-toggle control paired with the active editor rather than relying on the soft keyboard to produce `-`.

#### Validation, Precision, and Storage on Commit

1. Trim surrounding whitespace; an empty string `""` commits as unset/empty (not `0.00`).
2. Parse using exact decimal arithmetic (integer minor units or decimal type—never binary floating point) so `Total Debits`, `Total Credits`, and `Difference` never drift.
3. Reject multiple decimal separators, non-numeric characters, negative values in `Debit`/`Credit`, and fractional digits exceeding the currency's minor unit (e.g., `12.345` for USD). **Never silently round** excess precision; flag `aria-invalid="true"` with `aria-errormessage` and retain the raw entered text in the cell for correction.
4. On valid commit, update the cell as 1 atomic undo entry, recalculate dependent read-only totals (`Total Debits`, `Total Credits`, `Difference`), re-evaluate entry-level balance validity (`Debit` = `Credit`), and render the formatted display string.
