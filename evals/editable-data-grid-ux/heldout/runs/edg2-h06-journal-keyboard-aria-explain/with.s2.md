Below is the behavioral and ARIA specification for an inline-editable accounting journal entry grid (columns: **Line** row header, **Account**, **Memo**, **Debit**, **Credit**, and derived **Line Balance**; footer: **Totals** and **Difference**).

---

### 1. Navigation Mode vs. Edit Mode

Navigation mode and Edit mode are strictly mutually exclusive. Read-only cells (**Line Balance**, **Totals**, **Difference**) remain navigable so assistive tech can read them, but ignore every edit trigger.

| Input | Navigation mode (editable cell) | Navigation mode (`aria-readonly="true"` cell) | Edit mode (active editor) |
| --- | --- | --- | --- |
| `ArrowUp/Down/Left/Right` | Move active cell 1 step; collapse range selection to destination. | Move active cell 1 step; collapse range selection. | Move text caret inside the input (grid does not intercept). |
| `Shift+Arrow` | Keep anchor cell fixed; move focus cell to extend/contract contiguous selection. | Same. | Select text inside the input. |
| `Home` / `End` | Jump to first / last cell in current row (`Ctrl/Cmd+Home`/`End` for first/last grid cell). | Same. | Move caret to start / end of input. |
| `Enter` | Enter Edit mode keeping the raw value, **fully selected**. | No edit; announce `"<Cell> is read-only"` politely. | Commit draft, exit Edit mode, focus cell 1 row down (on the last journal line, remain on that cell—do not auto-append a row). |
| `F2` | Enter Edit mode keeping the raw value, **caret at end**. | No edit; announce `"<Cell> is read-only"`. | No-op (stays in Edit mode). |
| Printable character (no `Ctrl`/`Cmd`/`Alt`) | Enter Edit mode **replacing** the draft with the typed character (type-to-edit). | Ignore; keep value unchanged and announce read-only. | Inserts character normally. |
| Double-click | Enter Edit mode with caret placed near click point. | No edit. | Selects word under pointer. |
| `Tab` / `Shift+Tab` | **Exit the grid** to the next / previous focusable control outside the grid. | Exit the grid. | Commit draft, exit Edit mode, move focus right / left (wrapping across rows between the last column of one line and the first editable column of the next; exit the grid after the final cell or before the first cell). |
| `Escape` | Collapse multi-cell selection back to the active cell (no-op if single cell). | Same. | **Cancel without saving**, discard draft, restore pre-edit value, exit Edit mode, and return focus to the host `gridcell`. |
| `Delete` / `Backspace` | Clear editable cells in the active selection as one atomic undo step; skip read-only cells and announce skipped count. | Ignore; announce locked cell preserved. | Deletes character inside the input. |
| `Ctrl/Cmd+Z` / `Ctrl/Cmd+Shift+Z` (`Ctrl+Y`) | Undo / redo the last atomic cell commit or batch clear. | Same. | Native text undo/redo inside the active input. |

**Critical transition guards:**
- **IME composition:** Ignore Navigation/Edit interception whenever `event.isComposing` is `true` so CJK and dead-key input never trigger premature mode changes or commits.
- **`Escape` blur-race prevention:** Unmounting or hiding the active input on `Escape` fires a synchronous `blur` event in browsers. Guard against saving invalid or partial text with a per-edit `cancelling` flag:
  1. On `Escape` `keydown`, call `preventDefault()` and `stopPropagation()`, set `cancelling = true`, discard the draft buffer, restore the pre-edit display value, unmount the editor, synchronously set `tabindex="0"` and call `.focus()` on the host `<td>` `gridcell`, then reset `cancelling = false` after teardown.
  2. On editor `blur`, return immediately without validating or committing if `cancelling` is `true`.
  3. On ordinary click-outside `blur` (`cancelling` is `false`), validate and commit once, then exit Edit mode.
- **Undo atomicity:** Each committed cell edit creates one undo entry (including any dependent recalculation of **Line Balance**, **Totals**, and **Difference**).

---

### 2. Roving `tabindex` & Screen-Reader Roles/States

**Semantic table structure (no `<div>` grid):**
- `<table role="grid" aria-multiselectable="true">` with a visible `<caption>` stating the title, accounting period, and currency/unit scale (e.g., `"Journal Entry Lines — Q4 2026 (USD)"`).
- `<thead>`, `<tbody>`, `<tfoot>` with `role="rowgroup"`; every `<tr>` with `role="row"`.
- Column headers: `<th scope="col" role="columnheader">` (**Account**, **Memo**, **Debit**, **Credit**, **Line Balance**).
- Leading row identifier: `<th scope="row" role="rowheader">` (e.g., **Line 1**, **Line 2**, **Totals**, **Difference**).
- Data and derived cells: `<td role="gridcell">`.
- *Virtualization exception only:* If virtualized without all rows in the DOM, declare 1-indexed `aria-rowcount`, `aria-colcount`, `aria-rowindex`, and `aria-colindex` (including header rows).

**Roving `tabindex` & zero dual focus:**
- Track one active coordinate `(row, col)`. Only that `gridcell` has `tabindex="0"`; every other `gridcell` has `tabindex="-1"`.
- Moving focus sets the previous cell to `tabindex="-1"`, sets the target cell to `tabindex="0"`, and calls `.focus()` on it.
- Inactive cells contain plain display text only—never permanently mounted `<input>`, `<select>`, or `<button>` elements.
- Entering Edit mode sets the host `gridcell` to `tabindex="-1"` and moves focus into the single active editor control so only one element is tabbable/focused at any moment. Leaving Edit mode unmounts the editor and restores `tabindex="0"` + focus to the host (for `Escape`/click-outside) or target (for `Enter`/`Tab`) `gridcell`.
- Tabbing out of the grid and back in restores focus to the last active cell (defaulting to **Line 1, Account** on first entry).

**Required ARIA state contract:**
- **`role="grid"`:** Signals interactive spreadsheet semantics with `aria-multiselectable="true"` for contiguous range selection.
- **`aria-readonly="true"`:** Applied to every derived/locked cell (**Line Balance**, **Totals**, **Difference**). Still reachable via arrow keys; edit/clear triggers are ignored and rejected.
- **`aria-selected="true"`:** Applied to every `gridcell` inside the bounding rectangle defined by the **anchor** and **focus** coordinates during `Shift+Arrow` or pointer drag (`aria-selected="false"` or omitted elsewhere). Plain `Arrow` collapses both anchor and focus to the destination cell.
- **`aria-invalid="true"`:** Applied to a cell whose committed value fails validation (e.g., non-numeric text, negative Debit/Credit amount, more than 2 decimal places, or non-zero values in both **Debit** and **Credit** on the same line), paired with a non-color error indicator and text cue. Removed once a valid value is committed or the edit is cancelled via `Escape`.
- **`aria-errormessage="<id>"`:** Points to the element containing concise, actionable error copy naming the cell coordinate and constraint (e.g., `"Line 2, Debit: enter a non-negative amount with up to 2 decimal places"`). Associate the same `<id>` via `aria-describedby` fallback only where target screen readers lack `aria-errormessage` support.

**Polite live-region announcements:**
- Maintain one persistent `aria-live="polite" aria-atomic="true"` region outside scrolling rows.
- Announce:
  - Edit mode entry (e.g., `"Editing Line 2, Debit, current value 1250.50"`).
  - Blocked edits on locked cells (e.g., `"Totals, Debit is read-only"`).
  - Cancellation (`"Edit cancelled on Line 2, Debit; reverted to 1250.50"`).
  - Validation errors (`"Line 2, Debit error: enter a non-negative amount with up to 2 decimal places"`).
  - Range clears noting skipped locked cells (`"Cleared 3 cells; 1 read-only cell skipped"`).
- Do **not** announce routine arrow-key cell jumps—native grid navigation already reports coordinates, headers, and cell contents.

---

### 3. Editing Formatted Currency Cells

**Display value vs. editor value:**
- **Navigation (display) state:** Show formatted amounts (e.g., `1,250.50` or `$1,250.50`—declaring currency once in the `<caption>` or column header avoids repetitive cell strings). Empty/unset cells display blank rather than `0.00`.
- **On Edit mode entry:** Strip currency symbols, thousands separators, parentheses/accounting-negative wrappers, and surrounding whitespace so the input exposes the raw canonical decimal string:
  - `Enter` on `$1,250.50` → input displays `1250.50` (fully selected).
  - `F2` on `$1,250.50` → input displays `1250.50` (caret at end).
  - Double-click on `$1,250.50` → input displays `1250.50` (caret near click).
  - Typing `5` on `$1,250.50` → input displays `5` (caret after `5`).
  - Entering an empty cell → input displays `""` (empty, never pre-filled with `"0.00"`). Entering an explicitly committed zero (`0.00`) displays `0.00`.

**Input element & decimal handling (desktop and touch):**
- Render **`<input type="text" inputmode="decimal">`** — never `<input type="number">`. This prevents desktop mouse-wheel scrolling from silently mutating amounts, removes spin-button chrome, preserves intermediate typing states (such as `.5`, `12.`, or pasted `1,250.50`), and summons the numeric/decimal soft keyboard on touch devices.
- **During typing:** Do not reformat, insert grouping separators, or strip trailing decimal points mid-keystroke; leave the caret undisturbed. Accept pasted formatted currency strings (e.g., `$1,250.50`) as raw draft text for normalization on commit.
- **Locale & precision on commit:**
  - Strip surrounding whitespace, currency symbols, and thousands-grouping separators matching the active locale before parsing. Parse the decimal separator according to the grid's active locale (canonical `.` for USD).
  - Enforce the currency's exact minor-unit precision (e.g., maximum 2 decimal places for USD). Do **not** silently round or truncate extra decimals—keep the cell marked `aria-invalid="true"` with `aria-errormessage` naming the precision constraint.
  - Validate domain constraints on commit (for **Debit** and **Credit**: reject non-numeric strings, negative numbers, and simultaneous non-zero **Debit** and **Credit** on the same line if enforced by the journal). Rejecting via validation (rather than silently dropping keystrokes like `-` or letters) ensures clear feedback to keyboard and screen-reader users.
  - On valid commit, reformat to fixed minor-unit display (e.g., `1,250.50`), synchronously recompute `aria-readonly="true"` **Line Balance**, **Totals**, and **Difference** cells, and push one atomic undo entry. An empty committed draft clears the cell to unset (`""`) and treats it as `0` in totals.
