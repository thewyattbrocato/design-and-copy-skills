# Accounting Journal Entry Grid — Behavioral & ARIA Specification

Behavior rules only; no visual styling or layout directives. Example coordinates use journal row and column headers (for example, *Line 2, Debit*, *Totals row, Credit*, *Balance Difference*).

---

## 1. Navigation Mode vs. Edit Mode

Navigation mode and Edit mode are strictly mutually exclusive. Only one element—either the active `<td role="gridcell">` or the single mounted editor control inside it—holds focus at any time.

- **Inactive cells:** Contain static text only; never mount `<input>`, `<select>`, or `<button>` controls in inactive cells.
- **IME composition:** While `event.isComposing` is `true`, ignore grid commit, cancel, and navigation shortcuts so dead-key and CJK typing are not disrupted.
- **Read-only cells:** Calculated, derived, or locked cells (for example, *Totals row, Debit*, *Balance Difference*, or posted-entry cells) remain focusable in Navigation mode so assistive technology can read them, but ignore every edit trigger.

### State Transition Matrix

| Input | Navigation mode (editable cell) | Navigation mode (read-only cell) | Edit mode (active input) |
| --- | --- | --- | --- |
| `ArrowUp` / `Down` / `Left` / `Right` | Move active focus 1 cell; collapse any range selection (move both anchor and focus). | Same. | Move text caret inside the input; do not exit Edit mode or change cells. |
| `Shift+Arrow` | Keep anchor fixed; move focus 1 cell to extend or contract the contiguous rectangular selection. | Same. | Select text inside the input. |
| `Home` / `End` | Jump to first / last cell in current row (`Ctrl`/`Cmd` + key jumps to first / last cell in grid). | Same. | Jump caret to start / end of input. |
| `Enter` | Enter Edit mode keeping the current value, with the entire value selected. | No-op; announce read-only cue politely. | Validate and commit draft, exit Edit mode, and move focus down 1 row in the same column (stay on the last entry row; do not auto-append rows). |
| `F2` | Enter Edit mode keeping the current value, with caret placed at the end (no selection). | No-op; announce read-only cue politely. | No-op (stay in Edit mode). |
| Printable character (no `Ctrl`/`Cmd`/`Alt`) | Enter Edit mode **replacing** the current value with the typed character, caret after it (type-to-edit). | Ignore edit; keep value intact and announce read-only cue politely. | Insert character normally. |
| Double-click | Enter Edit mode keeping the current value, caret near pointer position. | No-op; announce read-only cue politely. | Select word under pointer. |
| `Tab` / `Shift+Tab` | Exit the grid in a single press to the next / previous external focusable element. | Exit the grid in a single press. | Validate and commit draft, exit Edit mode, and advance right / left (wrapping between last and first columns of adjacent rows). On the grid's final / first cell, commit and exit the grid. |
| `Escape` | Collapse any multi-cell range selection back to the active cell; focus stays on that cell. | Same. | Discard draft, restore pre-edit value, exit Edit mode, and return focus directly to the host `gridcell` (see race guard below). |
| `Delete` / `Backspace` | Clear editable cells in the selection as one atomic undo step; skip read-only cells and announce counts. | No-op; keep value intact. | Delete character inside the input. |

### `Escape` Cancellation & Blur-on-Unmount Race Guard

Removing or hiding an active `<input>` during `Escape` synchronously triggers `blur` in browsers. Unconditionally committing on `blur` saves discarded text and drops focus to `document.body`.

1. Scope a boolean `cancelling` flag to the active editor session (initialized to `false`).
2. On `Escape` `keydown`: call `event.preventDefault()` and `event.stopPropagation()`, set `cancelling = true`, discard the draft buffer, restore the pre-edit cell value, unmount/hide the input, and synchronously set `tabindex="0"` and call `.focus()` on the host `gridcell`.
3. On input `blur`: return immediately without committing if `cancelling` is `true`. Reset `cancelling = false` only after teardown completes.
4. On ordinary click-outside `blur` (`cancelling === false`): validate and commit once, then exit Edit mode.
5. Announce cancellation via the polite live region (for example, `"Edit cancelled on Line 2, Debit; reverted to 1,250.50"`).

---

## 2. Roving `tabindex`, Roles, and ARIA States

### Semantic Table Anchor

Layer grid widget roles over native HTML table elements (do not build grids out of `<div>` elements or stamp `role="grid"` onto read-only report tables):

- `<table role="grid" aria-multiselectable="true">` with a visible `<caption>` stating the journal title, period/date, and currency unit once (never rely solely on `aria-label` when sighted users need that context).
- `<thead>`, `<tbody>`, and `<tfoot>` with `role="rowgroup"`; `<tr>` with `role="row"`.
- Column headers: `<th scope="col" role="columnheader">` (e.g., *Line*, *Account*, *Debit*, *Credit*, *Memo*).
- Row identifier cells (when acting as row headers): `<th scope="row" role="rowheader">`.
- Editable and calculated/locked data cells: `<td role="gridcell">`.
- **Virtualization exception only:** If off-screen rows/columns are omitted from the DOM, supply 1-indexed `aria-rowcount`, `aria-colcount`, `aria-rowindex`, and `aria-colindex` (counting header rows).

### Roving `tabindex` Lifecycle

- Exactly **one** `gridcell` in the entire grid carries `tabindex="0"` (the active coordinate); all other `gridcell`s carry `tabindex="-1"`.
- On initial mount, set `tabindex="0"` on the first editable cell (*Line 1, Account*).
- On cell navigation, set the outgoing cell to `tabindex="-1"`, set the target cell to `tabindex="0"`, and call `.focus()` on the target cell.
- When leaving the grid via `Tab` / `Shift+Tab`, keep `tabindex="0"` on the last active cell so tabbing back restores focus there.
- On entering Edit mode, set the host `gridcell` to `tabindex="-1"` and move focus to the mounted input control so no hidden second tab stop exists.
- On exiting Edit mode via `Escape`, restore `tabindex="0"` and call `.focus()` on the host `gridcell`; on `Enter` or `Tab`, transfer `tabindex="0"` and focus to the destination `gridcell`.

### ARIA State Contract

| Attribute | Target element | Behavioral rule |
| --- | --- | --- |
| `role="grid"` | `<table>` | Enables grid navigation semantics. Pair with `aria-multiselectable="true"` to expose rectangular range selection. |
| `aria-readonly="true"` | Locked, derived, or calculated `gridcell` (e.g., *Totals row, Debit*, *Balance Difference*) | Keeps cell Arrow-focusable while blocking all edits, `Delete`, and paste writes. Pair with a non-color locked indicator (label or icon text exposed to assistive tech). Omit (or set `"false"`) on editable cells. |
| `aria-selected` | Every `gridcell` | Set `aria-selected="true"` on the active cell and every cell inside the contiguous anchor-to-focus bounding rectangle; set `aria-selected="false"` on all other `gridcell`s. Collapsing selection leaves only the active cell `"true"`. |
| `aria-invalid="true"` | Invalid `gridcell` in Navigation mode **and** active `<input>` in Edit mode | Set whenever a committed value fails validation (e.g., non-numeric input, negative Debit/Credit amount, or invalid account code). Remove once a valid value is committed. Pair with a non-color indicator (error icon/text/marker), never color alone. |
| `aria-errormessage="<id>"` | Same element carrying `aria-invalid="true"` | References the `id` of a rendered, concise error message naming the coordinate and rule (e.g., `"Line 2, Debit: enter a non-negative amount with up to 2 decimal places"`). Clear the attribute when `aria-invalid` is cleared. |

### Polite Live Region

Mount one persistent `aria-live="polite" aria-atomic="true"` region outside scrolling rows.

- **Announce:** Edit mode entry (`"Editing Line 2, Debit, current value 1250.50"`), read-only edit attempts (`"Balance Difference is read-only"`), `Escape` cancellation, validation errors, `Delete` skip counts (`"Cleared 3 cells; 1 locked cell skipped"`), copy dimensions, and paste summaries.
- **Do not announce:** Routine `Arrow`-key cell traversal (screen readers announce grid row/column headers and cell content natively).

---

## 3. Formatted Currency Cell Editing

### Value Shown on Edit Mode Entry

- **Display mode:** Shows formatted currency text (grouping separators and fixed currency minor units, e.g., `1,250.50` or `$1,250.50` if unit symbols appear in cells; blank when unset).
- **Entering via `Enter`, `F2`, or double-click:** Strip all display formatting—currency symbols, grouping separators, whitespace, and display suffixes—so the input contains only the raw numeric string using a plain decimal separator (e.g., `$1,250.50` becomes `1250.50`). Keep existing minor-unit precision so accountants see exact cents; open blank cells as `""`.
  - `Enter` selects the full raw string.
  - `F2` places the caret at the end without selecting.
  - Double-click places the caret near the click point.
- **Entering via printable character (type-to-edit):** Replace the entire cell draft with the single typed character, placing the caret after it.
- **Reformatting boundary:** Do not inject grouping commas, currency symbols, or forced trailing `.00` while typing (mid-keystroke reformatting disrupts caret position and mobile input). Format back to display text only when committing back to Navigation mode.

### Decimal Input on Touch and Desktop

- **Element choice:** Always use `<input type="text" inputmode="decimal" autocomplete="off" enterkeyhint="next">`. Never use `<input type="number">`:
  - `type="number"` allows scroll-wheel events on desktop to silently alter amounts.
  - `type="number"` adds spin buttons that interfere with compact cell editing and focus expectations.
  - `type="number"` rejects or mangles intermediate decimal drafts (such as a trailing `.` or pasted currency strings) inconsistently across browsers.
- **Touch keyboards:** `inputmode="decimal"` opens the decimal numeric keypad (digits plus locale decimal separator) instead of a full alphanumeric keyboard or an integer-only pad; `enterkeyhint="next"` aligns the soft return key with `Enter`'s commit-and-advance-down behavior.
- **Desktop wheel safety:** Scrolling over the active input scrolls the viewport/container and never increments or decrements the draft value.
- **Parsing and validation on commit:**
  - Normalize the active locale's decimal separator (`.` or `,`) to a canonical decimal representation and compute derived totals with exact fixed-point / minor-unit arithmetic (never binary floating point).
  - Accept pasted formatted strings inside the single-cell input (e.g., `$1,250.50`) by stripping known currency symbols, grouping separators, and surrounding whitespace before validation.
  - Treat an empty/whitespace-only draft as clearing the cell (contributes `0` to totals; renders blank in display mode).
  - Do not silently discard invalid characters on commit: reject non-numeric strings, excess precision beyond the currency's minor unit (2 decimals for USD), or negative values in Debit/Credit columns (reversing entries belong in the opposite column). Flag the cell with `aria-invalid="true"` and `aria-errormessage` naming the exact coordinate and rule, announce the error politely, and retain the user's draft text so they can correct it without retyping.
- **Clipboard output:** Copying formatted currency cells emits raw unformatted numbers (no currency symbols or thousands separators) in TSV so pasting into Excel or Sheets preserves numeric types.
