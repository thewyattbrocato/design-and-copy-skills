# Inline-Editable Accounting Journal Entry Grid — Behavioral & ARIA Specification

> Scope: interaction behavior, focus management, assistive-technology semantics, and currency input rules only (no visual/CSS styling).

---

## 1. Navigation Mode vs. Edit Mode

The grid has two mutually exclusive interaction modes:

- **Navigation mode** (default on focus entry): DOM focus sits on the active `role="gridcell"`. Movement keys navigate the grid.
- **Edit mode** (active inline editor mounted inside the cell): DOM focus sits on the editor control (`<input>`, combobox, etc.). Character and horizontal caret keys belong to the editor.

### Key Transition Matrix

| Key | Navigation Mode | Edit Mode |
| --- | --- | --- |
| **`ArrowLeft` / `ArrowRight`** | Move focus one cell left/right; clamp at row boundaries (no wrapping). | Move text caret inside the editor. Do not exit Edit mode. |
| **`ArrowUp` / `ArrowDown`** | Move focus one cell up/down in the same column; clamp at first/last data row. | In plain text/currency inputs: **commit** and move to the adjacent row in the same column (Navigation mode). In combobox/autocomplete editors (e.g., Account): navigate popup options while staying in Edit mode. |
| **Printable character** (no `Ctrl`/`Cmd`/`Alt`) | On an editable cell: enter **Edit mode** in **replace-on-type** state—replace the existing value with the typed character (caret at end). On a read-only cell: no-op. | Insert character at caret/selection normally. |
| **`Enter`** | On an editable cell: enter **Edit mode** with the existing value **preserved and fully selected**. On a read-only cell: no-op (or activate an embedded action if present). | **Commit** value and run validation. Exit Edit mode and move focus down to the same column in the next row (Navigation mode); clamp on the last row. *(For open combobox popups: first `Enter` selects the highlighted option and commits.)* |
| **`F2`** | On an editable cell: enter **Edit mode** with the existing value **preserved and caret placed at the end** (append/correct in place). On a read-only cell: no-op. | No-op (prevents accidental exit; use `Enter` to commit or `Escape` to cancel). |
| **`Tab` / `Shift+Tab`** | Move focus **out of the grid** to the next/previous tabbable element outside the grid (single Tab stop; never trap focus). | **Commit** current cell and move to the next (`Tab`) or previous (`Shift+Tab`) **editable** cell, skipping read-only cells and wrapping across rows. Enter Edit mode on the destination cell. At the last editable cell (`Tab`) or first editable cell (`Shift+Tab`) of the grid, commit and exit the grid to avoid a keyboard trap. |
| **`Escape`** | No-op inside the grid (may bubble to an enclosing dialog/drawer cancel handler if applicable). | If a nested popup/listbox is open: close the popup and remain in Edit mode. Otherwise: **discard** uncommitted edits (restore pre-edit committed value), exit Edit mode, and return focus to the host `role="gridcell"` in Navigation mode. |
| **`Home` / `End`** | Move to first/last cell in the current row (`Ctrl`/`Cmd` + `Home`/`End` moves to first/last cell of the grid). | Move caret to start/end of input text. |
| **`Delete` / `Backspace`** | On an editable cell: clear the value immediately without entering Edit mode (triggers validation/recalculation). On a read-only cell: no-op. | Standard character deletion inside the editor. |
| **Pointer click / blur** | Single click moves Navigation focus to the clicked cell. Double-click on an editable cell enters Edit mode (value preserved, text selected). | Blur (clicking/tabbing outside) **commits** the value and exits Edit mode without stealing focus back to the grid. |

### Commit & Error Handling Rules

- **Syntactic/parse failure** (e.g., `"12.3.4"`, excess decimal places): commit marks the cell invalid (`aria-invalid="true"`) and **retains focus** inside the editor on `Enter`—or allows exit with the invalid draft flagged visibly and programmatically (choose one policy consistently; **prefer allowing exit on `Tab`/blur with `aria-invalid="true"`** so keyboard users are never trapped while correcting cross-field entries, and only block posting/submission).
- **Business-rule failure** (e.g., missing required Account, unbalanced Debit/Credit totals): never trap focus inside a cell. Allow commit, flag the offending cell or summary, and let the user move freely to fix related lines.
- **Mutually exclusive Debit/Credit** (if enforced): entering a non-zero value in Debit clears Credit on the same row (and vice versa) and announces the side effect politely (e.g., `"Credit cleared on line 2"`).

---

## 2. Roving `tabindex` & Screen-Reader Roles/States

### Grid Hierarchy & Roles

- **Root**: `role="grid"` with an accessible name (`aria-label` or `aria-labelledby`, e.g., `"Journal entry lines"`) and optional `aria-describedby` pointing to a concise hint (e.g., `"Arrow keys navigate, Enter or F2 edits, Escape cancels."`).
- **Virtualization**: Include `aria-rowcount` / `aria-colcount` on the grid and `aria-rowindex` / `aria-colindex` on rows/cells whenever rows or columns are virtualized or omitted from the DOM.
- **Structure**: `role="rowgroup"` (header/body/footer), `role="row"`, `role="columnheader"` (`aria-sort` only if sortable), `role="rowheader"` for line identifier cells (e.g., `"Line 1"`), and `role="gridcell"` for data cells.
- **Totals / Balance summary** (Total Debit, Total Credit, Difference): Render as read-only footer cells (`aria-readonly="true"`) or a sibling summary region. Publish balance status changes on commit (never per keystroke) via an `aria-live="polite"` / `role="status"` region (e.g., `"Out of balance by $250.00"` or `"Balanced"`).

### Roving `tabindex` Invariants

1. **Single Tab stop in Navigation mode**: Exactly one `role="gridcell"` in the entire grid has `tabindex="0"`; every other cell and every inactive child widget has `tabindex="-1"` (or unmounted editor).
2. **Initial target**: First editable cell of row 1. On re-entry via `Tab`/`Shift+Tab`, restore `tabindex="0"` to the **last active cell** coordinates.
3. **Moving focus**: Update previous cell to `tabindex="-1"`, target cell to `tabindex="0"`, then call `.focus()` on the target cell (or its mounted editor when `Tab`-stepping directly into Edit mode).
4. **Entering/exiting Edit mode**:
   - On enter: host cell becomes `tabindex="-1"`; mounted editor receives `tabindex="0"` and `.focus()`.
   - On exit via keyboard (`Enter`/`Escape`): deactivate/unmount editor, restore `tabindex="0"` on the host cell, and call `.focus()` on it.
   - On exit via blur/outside click: restore `tabindex="0"` on the last active host cell **without** calling `.focus()`.
5. **Action cells** (e.g., Delete-line button inside a cell): Keep the single inner button at `tabindex="-1"` until its cell is active, then give the button `tabindex="0"` (and the host cell `tabindex="-1"`) so the single-Tab-stop invariant still holds. Activate via `Enter` or `Space`.
6. **Row removal**: If the active row is deleted, immediately transfer `tabindex="0"` and focus to the same column in the next row (or previous row if it was the last row), or to the adjacent "Add line" control when the grid becomes empty.

### State Attributes

| Attribute | Target & Rule |
| --- | --- |
| **`aria-readonly`** | Set `aria-readonly="true"` on read-only `role="gridcell"` elements (line #, system reference, calculated running balance, locked rows). Set on `role="grid"` **only** when the entire entry is locked/posted. Keep read-only cells arrow-focusable (never `disabled` or unreachable) so screen-reader users can inspect values and hear "read-only." Omit (or `"false"`) on editable cells. |
| **`aria-selected`** | Set `aria-selected="true"` / `"false"` only when the grid supports row or cell selection (pair with `aria-multiselectable="true"` for multi-select). Do **not** mirror roving focus (`tabindex="0"`) as `aria-selected="true"` when selection is independent (e.g., line checkboxes). Omit completely if selection is not supported. |
| **`aria-invalid`** | Set `aria-invalid="true"` on the **focused element** representing the invalid field: the `role="gridcell"` in Navigation mode, and the inline editor control in Edit mode (keep host cell consistent without double-reading errors on entry). Remove (or set `"false"`) once valid. Never trigger mid-keystroke on partial drafts like `"12."` or `"-"`; evaluate on commit/validation. |
| **`aria-errormessage`** | Pair with `aria-invalid="true"` on the same element (cell in Navigation mode; editor control in Edit mode), referencing the ID of a **visible** error text element. Remove the attribute whenever the field is valid or the referenced node is not rendered. *(For broader AT compatibility, also expose the same error text via `aria-describedby` or announce it via a polite live region on failed commit.)* For cross-row errors (e.g., entry out of balance), attach the error to the summary/totals region rather than marking valid line cells invalid. |

---

## 3. Formatted Currency Cell Editing

### Display Value vs. Edit Input Value

- **Navigation / Display mode**: Show the locale-formatted string (e.g., `$1,234.50`, `1.234,50 €`, or `($45.00)` when negative values are enabled). If empty Debit/Credit cells display a dash placeholder (e.g., `—`), provide an accessible label distinguishing empty from zero.
- **Edit mode via `Enter` / `F2` / double-click**: Strip all display decoration—currency symbol (`$`, `€`, `£`), thousands/grouping separators, whitespace, and accounting parentheses (converted to leading `-` if signed amounts are allowed). Populate the editor with the **raw, ungrouped decimal string**:
  - `$1,234.50` → `1234.50` (preserve minor-unit trailing zeros such as `.50` or `.00` so accountants can verify precision directly; never silently round higher-precision stored values).
  - `($45.00)` → `-45.00` (if signed values are permitted).
  - Empty / blank → `""`.
  - Use the active locale's decimal separator (`.` in `en-US`, `,` in `de-DE`).
- **Edit mode via typing directly**: Replace the prior value with the typed character (`5` on `$1,234.50` opens the editor with `5`; typing the decimal separator seeds `0.`). Ignore non-numeric starter characters other than the decimal separator (and `-` only if signed values are permitted).
- **Clipboard paste**: Strip currency symbols, whitespace, and grouping separators; translate accounting parentheses `(123.45)` to `-123.45` (if signed values are allowed; otherwise flag invalid on commit).

### Input Control & Decimal Entry Rules

Use **`<input type="text" inputmode="decimal" autocomplete="off" spellcheck="false">`**—**do not use `type="number"`**. (`type="number"` breaks locale decimal commas, mutates values on scroll wheel, rejects `setSelectionRange` needed for `Enter` select-all vs. `F2` caret-at-end, allows `e`/`E`, and strips trailing zeros inconsistently.)

- **Desktop behavior**:
  - Accept digits `0`–`9`, a single locale decimal separator (normalize numpad decimal key to the active locale separator), and a leading `-` **only** when negative amounts are allowed for that column (standard Debit/Credit columns are non-negative unless reversal entries are explicitly supported).
  - Allow intermediate in-progress states (`""`, `"0."`, `"12."`, `"12.3"`, `"-"`) without reformatting, snapping decimals, or jumping the caret mid-keystroke.
  - On **commit** (`Enter`/`Tab`/blur):
    - Parse using exact integer minor units / decimal arithmetic (never binary floating-point math for rounding or balance totals).
    - Enforce the currency's minor-unit scale (e.g., 2 decimals for USD/EUR, 0 for JPY, 3 for KWD); flag excess decimals with `aria-invalid="true"` instead of silently truncating or rounding.
    - Reformat valid values for display (`"12"` → `"$12.00"`, `".5"` → `"$0.50"`, `"12."` → `"$12.00"`, `""` → blank) and recalculate row/grid totals.
  - On **cancel** (`Escape`): restore the previous committed value and formatted display string without changing underlying ledger data.
- **Touch / mobile behavior**:
  - `inputmode="decimal"` opens the native numeric + decimal keypad and respects the OS locale's decimal separator key (`.` or `,`).
  - **Negative-sign caveat**: iOS Safari's `inputmode="decimal"` keypad omits a `-` key. If a column must accept negative amounts on touch devices, provide an explicit sign toggle control or handle sign via Debit/Credit column choice instead of relying on `-` key entry.
  - Keep the active cell scrolled into view above the software keyboard when entering Edit mode; do not inject grouping commas or currency symbols inside the input while editing.
  - Tap behavior: keep activation deterministic (first tap focuses cell, second tap enters Edit mode—or single tap directly into Edit mode on touch-only viewports when keyboard arrow navigation is absent) and avoid scroll-gesture value changes.
