### 1. Navigation Mode vs. Edit Mode

The grid has two mutually exclusive modes for the active cell: **Navigation mode** (focus on `role="gridcell"`) and **Edit mode** (focus on the cell's embedded control). At most one cell may be in Edit mode at a time.

* **Read-only / derived cells** (e.g., line number, running balance, locked/posted journal lines) never enter Edit mode on any trigger.
* **IME composition guard:** Ignore grid navigation and exit keys (`Enter`, `Escape`, `Arrow*`, `Tab`) while `event.isComposing === true` (or `keyCode === 229`).
* **Event scoping:** While in Edit mode, stop propagation of keys handled by the embedded control (`Arrow*`, `Home`, `End`, printable characters, `Space`) so grid navigation shortcuts do not fire.

#### Mode Entry, Movement, and Exit Matrix

| Trigger | In **Navigation mode** | In **Edit mode** |
| :--- | :--- | :--- |
| `ArrowUp` / `ArrowDown` / `ArrowLeft` / `ArrowRight` | Moves focus one cell in direction; clamps at grid edges (no wrapping, does not leave grid). | `ArrowLeft` / `ArrowRight` move caret inside text/currency input. `ArrowUp` / `ArrowDown` navigate listbox options in combobox cells (e.g., account picker); in currency inputs they do **not** change rows or increment/decrement the amount. |
| `Home` / `End` | Moves to first / last cell in the current row. (`Ctrl+Home` / `Ctrl+End` → first / last cell of grid.) | Moves caret to start / end of the input value. |
| `Enter` | If editable: enters **Edit mode**, preserves value, selects entire input text. | Commits pending value, exits Edit mode, moves focus down one row in the same column (`Shift+Enter` moves up one row). If on last row, stays on cell unless auto-append is enabled. |
| `F2` | If editable: enters **Edit mode**, preserves value, places caret at **end** of text (no selection). | No-op (or toggles inner picker/popover if applicable). |
| Direct printable character | If editable: enters **Edit mode**, **replaces** cell value with the typed character, caret after it. For currency cells, only valid numeric starters are accepted (see §3). `Space` does not insert a leading space in text/currency cells; it activates checkbox/button/combobox cells (and `Shift+Space` toggles row selection if enabled). | Inserts character natively at caret (filtered per cell type). |
| `Backspace` / `Delete` | If editable: clears committed value in place (undoable), remains in Navigation mode. | Deletes character(s) natively at caret. |
| `Tab` / `Shift+Tab` | **Exits the grid immediately** to the next / previous focusable control outside the grid (single tab stop). | Commits pending value, exits Edit mode, and focuses the next / previous **editable** cell in row-major order (re-entering Edit mode for rapid entry, or Navigation mode if read-only—stay consistent grid-wide). Past the last editable cell (`Tab`) or before the first (`Shift+Tab`), **exits the grid** to the adjacent document tab stop to prevent a keyboard trap. |
| `Escape` | Clears multi-row/cell selection if present (keeping focus on active cell); otherwise no-op. | If an owned popup (e.g., account dropdown, date picker) is open: closes popup only. Otherwise: **discards** pending edits, restores pre-edit snapshot (including untouched sibling Debit/Credit cell), exits Edit mode, and returns focus to host `role="gridcell"`. |
| Pointer `click` / `dblclick` | Single-click focuses cell in Navigation mode; `dblclick` enters Edit mode (if editable). On touch, a direct tap into an editable cell may enter Edit mode immediately if the control is already prepared (see §3). | Clicking outside the cell (not inside an owned portaled popup) commits pending value and exits Edit mode. |

* **Non-trapping commit on blur / `Tab`:** If validation fails on commit (`Enter`, `Tab`, or blur), do **not** trap focus inside the cell or force-revert the user's input. Save the pending text in an invalid state, mark the cell `aria-invalid="true"`, expose its error message, and allow focus to move where the user directed.
* **Journal Debit/Credit coupling:** If Debit and Credit are mutually exclusive, clear the opposite cell **on commit** only—never mid-keystroke—so `Escape` leaves the sibling cell intact.

---

### 2. Roving `tabindex` Focus Management & ARIA Semantics

#### Roving `tabindex` Contract
1. **Single tab stop:** Exactly one element inside the grid has `tabindex="0"` at any moment; all other cells and inactive embedded controls have `tabindex="-1"`.
2. **Initial target:** On mount, the first data cell (top-left, or first editable cell) gets `tabindex="0"`. Non-interactive column headers omit `tabindex` (include sortable headers in roving order only if interactive).
3. **Navigation move:** Set previous cell's `tabindex="-1"`, set target cell's `tabindex="0"`, and call `.focus()` on the target `role="gridcell"`.
4. **Edit mode handoff:** Set host `role="gridcell"` to `tabindex="-1"`, set inner control to `tabindex="0"`, and call `.focus()` on the inner control. On exit, reverse the swap and return DOM focus to the host `role="gridcell"`.
5. **Preserved exit/re-entry:** Leaving the grid via `Tab`/`Shift+Tab` leaves `tabindex="0"` on the last active cell so returning to the grid restores that exact position.
6. **Dynamic rows / virtualization:** If the active row is deleted, move `tabindex="0"` and focus to the same column in the next row (or previous row if last, or the "Add line" / empty-state control if none remain). When virtualized, maintain logical active coordinates in state, restore `tabindex="0"` when the cell mounts, and supply `aria-rowcount`, `aria-colcount`, and 1-based `aria-rowindex` / `aria-colindex`.
7. **Owned popups (e.g., account combobox):** Keep DOM focus on `<input role="combobox">` inside the cell; track the active option with `aria-activedescendant` and reference the listbox with `aria-controls`. Do not wrap the grid in `role="application"`.

#### Roles & States

| Element / Attribute | Behavioral Rule |
| :--- | :--- |
| `role="grid"` | Root container. Provide `aria-label` or `aria-labelledby` (e.g., `"Journal entry lines"`) and optional `aria-describedby` pointing to concise keyboard instructions (arrow keys, `Enter`/`F2` to edit, `Escape` to cancel). Set `aria-multiselectable="true"` only if multi-row or range selection exists. |
| `role="row"`, `role="columnheader"`, `role="gridcell"` | Apply explicit grid roles (even over `<table>` elements, to prevent inconsistent AT heuristics). Use `aria-sort` on sortable column headers. Keep display text separate from the edit input (unmount or set `aria-hidden="true"` on the formatted display node while the input is active) so screen readers do not announce both values. |
| `aria-readonly` | When the entire journal is posted/locked, set `aria-readonly="true"` on `role="grid"` and block Edit mode everywhere. On editable grids, set `aria-readonly="true"` on individual non-editable `role="gridcell"` elements (computed totals, line numbers, locked lines) and **omit** it on editable cells. Do **not** use `disabled` / `aria-disabled="true"` for read-only cells—they must remain focusable and readable. |
| `aria-selected` | Keep DOM focus distinct from selection. For row-selection grids (e.g., bulk delete checkboxes), place `aria-selected="true"` / `"false"` on every selectable `role="row"` (never mix with cell-level selection unless explicitly supporting range selection, in which case place it on every selectable `role="gridcell"`). Omit `aria-selected` entirely on grids/elements without selection. |
| `aria-invalid` | Omit (or set `"false"`) until a cell fails validation on commit (do not flag untouched blank rows or intermediate typing like `12.` or `-`). While invalid, set `aria-invalid="true"` on the host `role="gridcell"` in Navigation mode and mirror it onto the focused `<input>` while in Edit mode. Clear as soon as the cell validates cleanly (on commit or live re-check once corrected). |
| `aria-errormessage` | Point to the ID of the cell's **rendered, visible** error message element **only while `aria-invalid="true"`**; remove the attribute when valid. In Navigation mode, place `aria-errormessage` on `role="gridcell"`; in Edit mode, move it to the focused `<input>` (do not attach to both simultaneously to avoid double announcements). Because AT support for `aria-errormessage` varies, also announce commit-time failures via an off-screen `aria-live="polite"` status region (e.g., `"Row 3, Debit: Enter at most 2 decimal places"`) or use `aria-describedby` fallback per your target AT matrix. |
| Grid status live region | Provide one atomic `aria-live="polite"` region for non-focused journal state changes (e.g., debits/credits out of balance, line added/deleted, validation rejection summary). Never announce per keystroke. |

---

### 3. Editing Formatted Currency Cells

#### Value Shown on Edit Mode Entry
* **Navigation mode (display):** Locale-formatted string (e.g., `$1,250.00`, `1.250,00 €`, or `(250.00)` for negatives). Render an empty string `""` for null/unset amounts—distinguish blank from an explicit committed `0.00`.
* **`Enter` or `F2` (preserve value):** Strip currency symbols, thousands separators (commas, spaces, NBSPs), and accounting parentheses. Convert `(250.00)` to `-250` (if the column allows negatives). Trim insignificant trailing fractional zeros (e.g., `$1,250.00` → `"1250"`, `$1,250.50` → `"1250.5"`, `$1,250.25` → `"1250.25"`; blank → `""`, explicit zero → `"0"`). Trimming avoids `F2` appending digits after `.00` (`1250.005`), while `Enter` still selects the full string for instant replacement.
* **Direct character typing (replace value):** Allow only ASCII digits (`0–9`), the active locale's decimal separator (also accept `.` from `NumpadDecimal` mapped to the locale separator), and `-` (only if negative values are allowed in the column). Ignore all other characters without entering Edit mode or overwriting the cell. A typed decimal separator initializes the input to `"."` (or `","` per locale) / `"0."` with caret at end.

#### Input Element, Desktop, and Touch Behavior
* **Use `<input type="text" inputmode="decimal" autocomplete="off" spellcheck="false" enterkeyhint="next">` — never `<input type="number">`.**
  * `type="number"` mutates values on scroll-wheel and `ArrowUp`/`ArrowDown`, breaks locale decimal commas (e.g., `de-DE`), drops grouped pastes, rejects intermediate partial states, and disables `selectionStart`/`selectionEnd` (required for `Enter` select-all vs. `F2` caret-at-end).
  * For **zero-decimal currencies** (e.g., JPY), switch to `inputmode="numeric"` and reject decimal separators on commit.
* **Touch keyboard constraints:**
  * Ensure `inputmode="decimal"` is present on the `<input>` **before** invoking `.focus()` synchronously inside the user gesture handler so mobile browsers open the numeric keypad reliably.
  * Set `enterkeyhint="next"` on intermediate editable cells and `"done"` on the final editable cell to match `Tab`/`Enter` progression.
  * **Minus sign gap on iOS:** `inputmode="decimal"` omits `-` on iOS Safari. Prefer separate **unsigned** Debit and Credit columns in journal grids. If a signed Amount column is required, provide an explicit accessible sign-toggle control (`+/−`) in the edit bar/accessory rather than relying on the virtual keyboard.
* **During typing (no live reformatting):** Permit valid intermediate strings (`""`, `"-"`, `"."` / `","`, `"0."`, `"12."`) and at most one decimal separator. Never inject thousands separators or round mid-keystroke (prevents caret jumps and silent digit shifts).
* **Paste normalization:** Strip whitespace, NBSPs, currency symbols, and locale-appropriate thousands separators, and convert accounting parentheses `(250.00)` to `-250.00` before populating the input. If pasted text cannot be parsed unambiguously for the active locale, preserve the raw string and flag `aria-invalid="true"` on commit—never silently coerce invalid input to `0`.
* **Commit & precision rules:**
  * Parse using exact decimal or integer minor-unit arithmetic (never IEEE-754 floating-point or locale-blind `parseFloat`).
  * Empty/whitespace commits as null (blank); `".5"` normalizes to `0.50`; `"12."` normalizes to `12.00`; lone `"."`, `","`, or `"-"` fails validation (`aria-invalid="true"`).
  * **Do not silently round excess fractional digits** (e.g., `"12.345"` in a 2-decimal USD column). Fail validation with a clear error message stating the permitted decimal scale so trial balance totals remain exact.
  * Store the canonical unformatted decimal/minor-unit value and re-render the locale-formatted string upon returning to Navigation mode.
