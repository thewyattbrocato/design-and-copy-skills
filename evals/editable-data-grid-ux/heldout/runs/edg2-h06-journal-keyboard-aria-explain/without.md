Below is a behavioral and ARIA specification for an inline-editable accounting journal entry grid.

---

## 1. Navigation Mode vs. Edit Mode

The grid has two mutually exclusive interaction modes per active cell:

- **Navigation mode:** Focus rests on a `gridcell` (or `rowheader`). Arrow keys move between cells; `Tab`/`Shift+Tab` leaves the grid.
- **Edit mode:** Focus rests inside an active cell editor (`<input>`, combobox, date picker). Keys control the editor until committed or discarded.

### Key & Pointer Transitions

| Input | Navigation Mode | Edit Mode |
| --- | --- | --- |
| **`Arrow` keys** (`↑` `↓` `←` `→`) | Move focus one cell in that direction. Clamp at grid boundaries (no wrap). Read-only cells remain focusable so users can inspect/copy them. | Handled exclusively by the editor (caret movement, listbox option navigation). Never exits Edit mode or moves grid focus. |
| **Printable character** (no `Ctrl`/`Meta`/`Alt`) | On an **editable** cell, enter Edit mode in **replace mode**: clear the existing value and seed the editor with the typed character (caret after it). For searchable comboboxes, seed the filter and open the popup. For currency cells, ignore disallowed characters (see §3). No-op on read-only cells. | Handled natively by the input. |
| **`Enter`** | On an **editable** cell, enter Edit mode **preserving** the current value; select all text (fast overwrite). On an action cell (e.g., Delete button), activate the action. No-op on read-only cells. | **Commit** and validate, exit to Navigation mode, and move focus **one row down** in the same column (`Shift+Enter` moves one row up). At the bottom row, stay on that row. |
| **`F2`** | On an **editable** cell, enter Edit mode **preserving** the current value; place the caret at the **end** (in-place correction). No-op on read-only or action cells. | **Commit** and validate, and exit to Navigation mode on the **same cell**. |
| **`Tab` / `Shift+Tab`** | **Exit the grid widget entirely** to the next/previous focusable control outside the grid (keeps the grid a single Tab stop). | **Commit** and validate, skip read-only cells, and move to the next/previous editable cell (wrapping across rows), staying in Edit mode. At the last editable cell of the last **non-empty** row, `Tab` appends and focuses one blank draft row; on an already-empty trailing row, `Tab` exits the grid. `Shift+Tab` at the first editable cell exits the grid. |
| **`Escape`** | No-op for cell values. Do not trap or prevent propagation to an enclosing modal if no transient grid state is active. | If a nested popup (combobox dropdown/date picker) is open, **first `Escape`** closes the popup only and keeps focus in the editor. Otherwise, **discard** uncommitted changes, restore the pre-edit snapshot (and clear transient edit errors), and return to Navigation mode on the **same cell**. |
| **Pointer** | Single click focuses the cell in Navigation mode. Double-click (or single tap on an already-focused cell on touch) enters Edit mode preserving the value. | Clicking outside the cell commits and exits to Navigation mode. Focus moving into a popup owned by the editor (`aria-controls`) must **not** trigger commit. |

### Commit, Cancellation & Edge Cases
- **IME composition:** While composing (`isComposing === true`), `Enter`, `Escape`, and `Tab` belong to the IME and must **not** commit, cancel, or navigate away.
- **Blur guard:** When `Escape` discards an edit and programmatically refocuses the `gridcell`, the editor's resulting `blur` event must **not** re-commit the discarded value.
- **Non-blocking validation:** On commit, persist the raw entry and flag invalid cells (`aria-invalid="true"`) rather than trapping focus in the cell; users must be free to move between Debit/Credit cells to fix or balance a line. Block **posting/submission** while any cell is invalid or the entry is out of balance.
- **Row selection shortcut:** Assign `Shift+Space` (and `Shift+ArrowUp/Down`) to row selection so `Space` is not overloaded against text input or action buttons.

---

## 2. Roving `tabindex` & ARIA Roles/States

### Structural Semantics
- Root container: `role="grid"` with `aria-label` or `aria-labelledby` (e.g., `"Journal entry lines"`). Do **not** wrap the grid in `role="application"`.
- Sections: `role="rowgroup"` for header, body, and footer (totals/balance) rows; `role="row"` directly containing `role="columnheader"`, `role="rowheader"` (e.g., Line `#`), or `role="gridcell"`.
- Virtualized/paginated grids: expose `aria-rowcount` / `aria-colcount` on the grid and `aria-rowindex` / `aria-colindex` on rows/cells.
- Totals / out-of-balance summary: read-only cells plus a single polite live region (`role="status"` / `aria-live="polite"`) that announces updated totals and balance status **on commit**, never per keystroke.

### Roving `tabindex` Rules
1. **Single Tab stop invariant:** Exactly **one** element inside the grid has `tabindex="0"` at any time; all other cells and embedded inactive controls have `tabindex="-1"`.
2. **Initial & re-entry focus:** Initialize `tabindex="0"` on the first data cell (or the last-active cell when re-entering via `Tab`/`Shift+Tab`). Track the active cell by stable `(rowId, colKey)`, not DOM index.
3. **Navigation mode movement:** Before focusing the target cell, set the previous cell to `tabindex="-1"`, set the target cell to `tabindex="0"`, then call `.focus()` on it (for pure action cells, focus the single inner control directly so there is never a nested double stop).
4. **Entering/exiting Edit mode:**
   - Mount (or expose) the editor control only when entering Edit mode; set it to `tabindex="0"` and the host `gridcell` to `tabindex="-1"`.
   - When exiting Edit mode, restore `tabindex="0"` to the destination `gridcell` and call `.focus()` synchronously **before** unmounting/hiding the editor so focus never drops to `document.body`.
5. **Row deletion:** If the deleted row holds focus, move `tabindex="0"` and focus to the same column of the next row, else the previous row, else the grid root / "Add line" control.

### Required Roles & States

| Attribute | Target Element | Behavioral Rule |
| --- | --- | --- |
| `role="grid"` | Grid root | Enables grid navigation and focus/forms-mode handoff in screen readers. Include `aria-multiselectable="true"` only if multi-row selection is supported. |
| `aria-readonly` | `grid` or `gridcell` | Set `aria-readonly="true"` on the `grid` **only** when the entire entry is locked (e.g., posted/approved/closed period). On an editable grid, omit on editable cells and set `aria-readonly="true"` on non-editable/computed cells (Line `#`, Running Balance, Base Currency). Never use `disabled`/`aria-disabled` for read-only values—users must still focus, read, and copy them. |
| `aria-selected` | `role="row"` (or `gridcell`) | Tracks **selection state** (for bulk actions), distinct from DOM focus. **Omit entirely** if selection is not supported so screen readers do not announce `"not selected"` on every row. Do not couple arrow navigation to row selection unless single-selection-follows-focus is explicitly intended. |
| `aria-invalid` | `gridcell` **and** active `<input>` | Set `aria-invalid="true"` on commit/validation failure (and on server/submit errors). Keep omitted or `"false"` while valid and while typing transient partial tokens (e.g., `"-"` or `"12."`). Mirror on both the `gridcell` (announced when arrowing in Navigation mode) and the inner editor (announced while editing). For mutually exclusive line errors (both Debit and Credit populated), mark **both** cells invalid. Clear immediately on `Escape` rollback or valid re-commit. |
| `aria-errormessage` | `gridcell` **and** active `<input>` | Points to the unique ID of the rendered, accessibility-tree-exposed error message element for that `(rowId, colKey)` (or shared line-error element). **Only set when `aria-invalid="true"`** and the target node is present and exposed. Because some screen-reader/browser pairs inconsistently expose `aria-errormessage` alone, also link the same node via `aria-describedby` (or verify against the target AT matrix). For entry-level out-of-balance errors, announce via the footer `role="status"` region rather than flagging every cell. |

---

## 3. Editing Formatted Currency Cells

### Display Value vs. Edit Value

| State | Input / Cell Value | Details |
| --- | --- | --- |
| **Navigation mode** (display) | Locale-formatted string (e.g., `$1,234.50`, `€1.234,50`, `($450.00)`) | Include currency code/unit in the column header (e.g., `"Debit (USD)"`). For untouched/unset Debit or Credit cells, render empty (`""`), not `$0.00`, to avoid noisy announcements on opposing sides of each line. If accounting parentheses are used for negatives, expose an explicit sign in accessible text (e.g., `"minus $450.00"`). |
| **Edit mode via `Enter`, `F2`, or double-click/tap** | Unformatted numeric string with fixed minor-unit scale (e.g., `1234.50`, `-450.00`) | Strip currency symbols, thousands separators, and accounting parentheses; convert `(450.00)` → `-450.00`. An unset/blank cell opens completely empty (`""`) so users never backspace over `0.00`. `Enter`/double-click selects all; `F2` places caret at the end. |
| **Edit mode via direct typing** | Seeded with the single typed character (e.g., `"5"`, `"."`, or `"-"`) | Accept only digits `0–9`, the decimal separator, and (when signed) leading `-` or `(`. Ignore letters and other characters without leaving Navigation mode. |
| **On commit** | Re-parsed and re-formatted using exact decimal / integer minor-unit math | Never use IEEE-754 floating-point math. Normalize shorthand (`".5"` → `0.50`, `"5."` → `5.00`). If the user enters more decimal places than the currency's minor unit (e.g., `"10.123"` for USD), **flag `aria-invalid="true"`** rather than silently rounding. Re-apply display formatting only after exiting Edit mode. |

### Desktop & Touch Input Rules
- **Use `<input type="text">`, not `<input type="number">`.** Native `number` inputs alter values on scroll wheel and `ArrowUp`/`ArrowDown`, reject accounting formats like `(100)` or pasted `$1,234.50`, handle locale decimal commas inconsistently, and expose `""` as `.value` on malformed input (breaking validation messages).
- **Virtual keyboard (`inputmode`):**
  - Set `inputmode="decimal"` for non-negative currency columns (standard for separate **Debit** and **Credit** columns).
  - **Touch minus-key constraint:** iOS Safari's `inputmode="decimal"` keypad omits the minus (`-`) key. For columns that permit negative values (e.g., signed adjustments/variances), either provide an explicit `+/-` toggle button within the active cell editor or fall back to `inputmode="text"` so negatives remain enterable on touch devices.
- **Input attributes:** Disable text mutation with `autocomplete="off"`, `autocorrect="off"`, `autocapitalize="off"`, `spellcheck="false"`, and set `enterkeyhint="done"` (or `"next"` if matched to mobile progression).
- **No live grouping separators:** Do **not** insert thousands separators while the user is typing in Edit mode—doing so shifts the caret and breaks IME/mobile decimal editing.
- **Locale decimal & paste handling:**
  - Accept the user's locale decimal separator (`.` or `,`) without misinterpreting it as a grouping separator while typing.
  - On paste, strip currency symbols, whitespace, and grouping separators, and convert accounting parentheses `(1,250.5)` → `-1250.50`. Reject ambiguous or non-numeric pastes with `aria-invalid="true"` and an explicit `aria-errormessage`—never silently strip digits or truncate precision.
- **Input filtering:** On desktop, allow editing/navigation keys (`Backspace`, `Delete`, `ArrowLeft`/`ArrowRight`, `Home`, `End`, `Ctrl`/`Cmd+A/C/V/X/Z`), digits, a single decimal separator, and (if signed) a leading `-` or enclosing `()`. On touch/IME/paste, accept input without silent dropping and validate on commit so IMEs and pasted values always produce clear error feedback.
