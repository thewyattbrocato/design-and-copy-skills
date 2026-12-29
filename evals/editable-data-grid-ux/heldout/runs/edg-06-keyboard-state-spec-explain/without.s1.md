# Loomwork Studio — Inline-Editable SKU Pricing Grid: Behavioral Specification

> **Scope & Conventions**
> - **Data model assumptions:** A two-dimensional matrix of data rows (`r ∈ [1..R]`) and columns (`c ∈ [1..C]`), preceded by a single column-header row. Column 1 (`c = 1`) is the read-only SKU identifier (`rowheader`); columns `2..C` contain pricing, margin, status, or metadata cells (some editable, some read-only/computed).
> - **Key notation:** `Ctrl/Cmd` denotes `Ctrl` on Windows/Linux and `Cmd` (`Meta`) on macOS. Coordinates are 1-based `(row, col)` over data cells only.
> - **Validation split (governs Sections 1–3):**
>   - **Format errors** (e.g., `"abc"`, `"12.3.4"`, disallowed negative sign, excessive decimal precision): **hard-gated** at single-cell commit and **skipped per cell** on batch paste.
>   - **Domain, requiredness, cross-field, and server errors** (e.g., blank required `Unit Price`, `Sale Price > List Price`, below margin floor, async save rejection): **permitted** to exist on committed cells in Navigation mode via `aria-invalid="true"`, blocking Publish/Save rather than trapping keyboard users inside one cell when updating interdependent prices.
> - **Explicit non-goals / editor element rule:** Do **not** use `<input type="number">` for price cells (browsers silently mutate values on `ArrowUp`/`ArrowDown` and wheel events, break caret positioning APIs, and mishandle currency/locale input). Use `<input type="text" inputmode="decimal" autocomplete="off" spellcheck="false">` with explicit locale-aware parsing and display formatting.

---

## 1. Semantic DOM & ARIA Structure

Do **not** wrap the grid in `role="application"`. Use native `<table>` structure with explicit ARIA grid roles so browse mode, forms/focus mode, and table reading commands remain reliable across NVDA, JAWS, and VoiceOver.

### Structural Hierarchy (Abstract DOM Blueprint)

```html
<!-- Polite live region: sibling OUTSIDE the grid, mounted once, kept permanently in DOM -->
<div id="grid-status" role="status" aria-live="polite" aria-atomic="true" class="sr-only"></div>

<!-- Concise usage hint: referenced by aria-describedby on the grid -->
<p id="grid-instructions" class="sr-only">
  Use arrow keys to navigate, Enter or F2 to edit, Shift+Arrow to select a range,
  Ctrl+C and Ctrl+V to copy and paste, Escape to cancel.
</p>

<!-- Grid-level toolbar (Export, Bulk Adjust, Undo/Redo, Filters) lives OUTSIDE role="grid" -->

<table
  role="grid"
  aria-label="SKU pricing grid"
  aria-describedby="grid-instructions"
  aria-multiselectable="true"
  aria-rowcount="101"
  aria-colcount="6"
>
  <thead role="rowgroup">
    <tr role="row" aria-rowindex="1">
      <th role="columnheader" scope="col" aria-colindex="1">SKU</th>
      <th role="columnheader" scope="col" aria-colindex="2" id="col-unit-price">Unit Price (USD)</th>
      <th role="columnheader" scope="col" aria-colindex="3" id="col-sale-price">Sale Price (USD)</th>
      <th role="columnheader" scope="col" aria-colindex="4" id="col-margin">Margin (%)</th>
    </tr>
  </thead>
  <tbody role="rowgroup">
    <tr role="row" aria-rowindex="2">
      <!-- Read-only row header (participates in Arrow/range nav & copy) -->
      <th role="rowheader" scope="row" aria-colindex="1" aria-readonly="true" tabindex="-1"
          aria-selected="false" id="row-sku-1042">
        SKU-1042
      </th>

      <!-- Editable active cell (Navigation mode) -->
      <td role="gridcell" aria-colindex="2" tabindex="0" aria-selected="false">
        $24.00
      </td>

      <!-- Editable cell in an invalid committed/domain state -->
      <td role="gridcell" aria-colindex="3" tabindex="-1" aria-selected="false"
          aria-invalid="true" aria-describedby="err-r2-c3">
        $29.00
        <span id="err-r2-c3" class="cell-error-tooltip">Sale price cannot exceed unit price.</span>
      </td>

      <!-- Read-only computed cell -->
      <td role="gridcell" aria-colindex="4" aria-readonly="true" tabindex="-1"
          aria-selected="false" aria-describedby="ro-margin-reason">
        32.5%
      </td>
    </tr>
  </tbody>
</table>

<span id="ro-margin-reason" class="sr-only">Calculated automatically</span>
```

> *When entering **Cell Edit mode** on `(r=2, c=2)`, the wrapper `<td>` flips to `tabindex="-1"` and mounts a single editor control with `tabindex="0"` and real DOM focus:*
> ```html
> <input type="text" inputmode="decimal" autocomplete="off" spellcheck="false"
>        tabindex="0" aria-labelledby="col-unit-price row-sku-1042" value="24.00" />
> ```
> *Naming the editor via both column header and row header is required because screen readers in Forms mode do not reliably re-read enclosing `<th>` headers on `<input>` focus.*

### Element & Attribute Contract

| Concern | Rule |
| --- | --- |
| **Grid container (`role="grid"`)** | Has `aria-label` (or `aria-labelledby`), `aria-describedby` pointing to usage instructions, and `aria-multiselectable="true"`. Set `aria-rowcount` / `aria-colcount` (1-based, **including** the header row) if rows/columns may be virtualized or paginated. Never set `aria-readonly="true"` on the grid container itself because editability is mixed. |
| **Single tab stop (roving `tabindex`)** | **Use roving `tabindex`** (not `aria-activedescendant`) so DOM focus transitions cleanly into/out of the inline `<input>`. **Invariant:** In Navigation mode, *exactly one* navigable data cell (`active`) has `tabindex="0"`; all other cells have `tabindex="-1"`. In Cell Edit mode, the wrapper cell drops to `tabindex="-1"` and only the active `<input>` has `tabindex="0"`. Tabbing out remembers `active`; tabbing back in lands directly on it. (If that SKU was deleted/filtered away, clamp to the nearest surviving `(row, col)`; if 0 rows remain, place `tabindex="0"` on the empty-state notice.) |
| **Column headers (`role="columnheader"`)** | Use `<th role="columnheader" scope="col">`. Include units (e.g., `(USD)`, `(%)`) in the header text. Column headers sit **outside** the data-cell roving stop and are never `aria-selected` or editable. If sortable, place `aria-sort="ascending" \| "descending" \| "none"` on the `<th>` (and expose sorting via header controls reachable separately from the data-cell roving stop, or in the external toolbar). |
| **Row headers (`role="rowheader"`)** | Use `<th role="rowheader" scope="row" aria-readonly="true">` for the SKU code (`c = 1`). Participates in horizontal `Arrow` navigation, `Shift+Arrow` range selection, and `Ctrl/Cmd+C` copy, so users can inspect and copy SKU IDs. |
| **Read-only cells** | Set `aria-readonly="true"` on the cell element. **Omit** `aria-readonly` on editable cells (avoids redundant `"editable"` verbosity across screen readers). Keep read-only cells Arrow-focusable and copyable; **never** apply `disabled` or `aria-disabled="true"`. Distinguish visually with non-color cues (e.g., subtle lock glyph or muted fill + border style), not color alone. Attach `aria-describedby` if there is a specific lock/formula reason. |
| **Selected cells (`aria-selected`)** | **Distinguish single-cell focus from multi-cell selection:** When `cellCount === 1` (plain navigation), set `aria-selected="false"` on all cells and show only the **active focus ring** on `active` — this prevents ATs from announcing `"selected"` on every Arrow press while keeping `Ctrl/Cmd+C` targeting `active`. When `cellCount > 1` (active `Shift+Arrow` range), set `aria-selected="true"` on **every** cell in the rectangle (including `anchor` and `active`, and including `rowheader` cells if spanned) and `"false"` on all others; render both a range fill and the distinct active focus ring. |
| **Invalid cells (`aria-invalid`)** | Apply `aria-invalid="true"` + `aria-describedby="<error-id>"` to the `gridcell` (Navigation mode) for domain/requiredness/cross-field/server errors, and to the `<input>` (Cell Edit mode) during format-validation errors or when reopening an already-invalid cell. Do **not** attach both `aria-errormessage` and `aria-describedby` to the same text (causes duplicate AT announcements). Indicate invalidity visually with border style + icon/marker (not color alone). Clear `aria-invalid` and `aria-describedby` as soon as the error resolves. |
| **Live region** | Single persistent `<div role="status" aria-live="polite" aria-atomic="true">` placed **outside** `role="grid"`. Never insert a live region inside `<thead>`, `<tbody>`, `<tr>`, or `<td>`. Keep all routine grid announcements strictly `polite`. |
| **Editor mounting & external chrome** | Lazily mount the `<input>` only for the single cell currently in Cell Edit mode (no hidden inputs in inactive cells). Keep toolbar actions, filters, bulk-edit controls, and Undo/Redo buttons outside `role="grid"`. |

---

## 2. State Machine: Navigation Mode ↔ Cell Edit Mode

### State Variables
- `mode`: `"navigation"` | `"edit"`
- `entryMode` *(only in `edit`)*: `"modify"` (entered via `Enter`, `F2`, or double-click) | `"replace"` (entered via printable character)
- `active`: `{ row, col }` — cell holding roving focus (`tabindex="0"`)
- `anchor`: `{ row, col }` — fixed corner of selection rectangle
- `previousValue` *(only in `edit`)*: committed value snapshot captured at edit entry (plus prior `aria-invalid` error state, for exact rollback on `Escape`)
- `draftValue` *(only in `edit`)*: current raw string in `<input>`

### Transition Matrix — Starting in **Navigation Mode**

| Input / Event | Target Cell | Next Mode | Behavior & Side Effects |
| --- | --- | --- | --- |
| **`Enter`** *(ignore `repeat`)* | Editable | `edit` (`modify`) | Collapse any range (`anchor = active`). Snapshot `previousValue`. Mount `<input>` populated with **raw unformatted value** (strip currency glyph and thousands separators), **select all text**, focus `<input>`. |
| **`Enter`** | Read-only | `navigation` | No-op. Announce read-only notice (Section 4). |
| **`F2`** *(macOS: `Fn+F2`)* | Editable | `edit` (`modify`) | Collapse any range (`anchor = active`). Snapshot `previousValue`. Mount `<input>` with raw unformatted value, **place caret at end (no selection)**, focus `<input>`. |
| **`F2`** | Read-only | `navigation` | No-op. Announce read-only notice. |
| **Printable character** *(`key.length === 1`, no `Ctrl`/`Meta`/`Alt`; handle IME separately below)* | Editable | `edit` (`replace`) | Collapse any range (`anchor = active`). Snapshot `previousValue`. Call `preventDefault()` to avoid double-insertion; mount `<input>` seeded with `draftValue = key` and caret at index `1`; focus `<input>`. *(Exception: on boolean/toggle cells, `Space` toggles value in place in Navigation mode; on numeric price cells, accept the key into `<input>` rather than silently dropping it so validation feedback is visible.)* |
| **Printable character** | Read-only | `navigation` | Consume key without mutating cell. Announce read-only notice (debounced if repeated). |
| **Double-click** *(primary button)* | Editable | `edit` (`modify`) | Move `active` to clicked cell; collapse range (`anchor = active`). Snapshot `previousValue`. Mount `<input>` with raw unformatted value; place caret at clicked character offset if available, otherwise at end; focus `<input>`. |
| **Double-click** | Read-only | `navigation` | Move `active` to clicked cell, collapse range (same as single-click). Do not enter edit mode. |
| **`ArrowUp` / `ArrowDown` / `ArrowLeft` / `ArrowRight`** *(unmodified)* | Any | `navigation` | Move `active` by 1 cell in direction, **clamped at grid bounds** (no wrap-around; mirror horizontal direction in RTL). Reset `anchor = active` (collapsing any range). Update roving `tabindex="0"`, focus `active`, scroll into view (`nearest`). |
| **`Tab` / `Shift+Tab`** | Any | `navigation` *(unfocused)* | **Exit the grid** to the next / previous focusable element in page tab order (enforces single tab stop). Preserve `active` (`tabindex="0"`) and any active `selectedRange` (Section 3). |
| **`Escape`** | Any | `navigation` | If `cellCount > 1`: collapse range (`anchor = active`), clear `aria-selected="true"`, consume event, announce `"Selection cleared."` If `cellCount === 1`: no-op and **let event propagate** (do not trap parent modals/drawers). |
| **`Delete` / `Backspace`** *(note: macOS `Delete` emits `Backspace`)* | Editable (single or range) | `navigation` | Clear all **editable** cells in selection (or `active` if `cellCount === 1`) to empty/`null`, **skipping read-only cells**. Record **one** atomic Undo entry. **Preserve** any active range. Re-run domain/requiredness/cross-field checks (clearing a required field leaves it empty and sets `aria-invalid="true"`). Announce count cleared (+ skipped/flagged if `> 0`). |
| **`Delete` / `Backspace`** | Single read-only | `navigation` | No-op; keep value. Announce read-only notice. |

> **IME composition guard:** Never intercept keystrokes while `isComposing === true` (or `keyCode === 229`). Allow composition input to open the cell editor in `replace` mode without swallowing or duplicating the first composed character.

### Transition Matrix — Starting in **Cell Edit Mode**

| Input / Event | Condition | Next Mode | Behavior & Side Effects |
| --- | --- | --- | --- |
| **`Enter`** *(ignore if `isComposing`)* | **Valid format** (or allowed blank) | `navigation` | Commit parsed/normalized value (record Undo entry *only* if value changed from `previousValue`). Re-run domain/requiredness/cross-field checks on affected row/cells. Unmount `<input>`, restore wrapper `tabindex`. Move `active` **one row down** (same col, clamped at bottom row), reset `anchor = active`, focus `active`. Announce update (naming committed column + SKU) or `"No change."` *(If an inline combobox/listbox popup is open inside the editor, `Enter` selects the highlighted option first.)* |
| **`Enter`** | **Invalid format** | `edit` | **Block commit.** Keep focus in `<input>` and preserve `draftValue` for correction. Set `aria-invalid="true"` and attach `aria-describedby` error message on `<input>`. Announce error politely. |
| **`Shift+Enter`** | Valid / Invalid | `navigation` / `edit` | Identical to `Enter`, except moves `active` **one row up** (clamped at row 1). |
| **`F2`** | Any | `edit` | **No-op** (call `preventDefault()`). Keep `draftValue` and caret untouched; prevents accidental exit or lost input on double-tap. |
| **Printable character** | Any | `edit` | Normal text entry inside `<input>`. If `<input>` currently displays a format error from a prior failed commit, clear `aria-invalid` / error text as soon as `draftValue` becomes syntactically valid (do not announce on every keystroke). |
| **Double-click** | Inside active `<input>` | `edit` | Native word/token selection inside `<input>`. Stay in Edit mode. |
| **Double-click** *(or single-click)* | On a **different cell** | Per blur rule below | Run the **Blur / Pointer-exit rule** on the active cell first. Then focus the clicked cell (entering Edit mode on double-click only if target is editable). |
| **`ArrowLeft` / `ArrowRight`** *(and `Shift+ArrowLeft/Right`)* | Any | `edit` | **Always** native caret movement / text selection inside `<input>`. Never exit Edit mode *(deliberate pricing-safety rule vs. Excel's dual point/enter mode: prevents accidental commits when fixing a single digit in a price)*. |
| **`ArrowUp` / `ArrowDown`** | Single-line editor *(no popup open)* | `edit` | Native single-line behavior (caret to start / end). **Never** exit Edit mode and **never** step/increment numeric values. *(If a combobox/listbox popup is open, traverse options instead.)* |
| **`Tab` / `Shift+Tab`** | **Valid format** (or allowed blank) | `navigation` | Commit normalized value (same validation, Undo, and cross-field rules as `Enter`). Move `active` to the **next cell right** on `Tab` — **wrapping** to `(row + 1, col = 1)` at end of row, clamping at `(R, C)` — or **previous cell left** on `Shift+Tab` — wrapping to `(row - 1, col = C)` at `col = 1`, clamping at `(1, 1)`. Land in **Navigation mode** (so pressing `Tab` once more exits the grid cleanly, never trapping users in edit loops). Reset `anchor = active`. |
| **`Tab` / `Shift+Tab`** | **Invalid format** | `edit` | **Block commit.** Same as invalid `Enter`: stay in `<input>`, `aria-invalid="true"`, polite error announcement. |
| **`Escape`** | Any | `navigation` | Discard `draftValue`; restore `previousValue` and **prior** `aria-invalid` state (if the cell was already domain-invalid before edit, preserve that flag; if valid, clear error). Do **not** create an Undo entry. Stop propagation so parent modals/drawers do **not** close. Return focus to the **same** `active` wrapper (`tabindex="0"`). Announce cancellation. |
| **`Delete` / `Backspace`** | Any | `edit` | Native character/selection deletion inside `<input>`. Never exit Edit mode and never affect other cells. |
| **Blur / click outside** *(including clicking a Cancel/Close control or another cell)* | **Valid format** | `navigation` | Commit normalized value, unmount `<input>`, exit Edit mode, and allow focus to proceed to the user's click target. |
| **Blur / click outside** | **Invalid format** *(or click on explicit Cancel button)* | `navigation` | **Revert to `previousValue`** (do not corrupt data and do not trap mouse focus), restore prior `aria-invalid` state, exit Edit mode, allow focus to land on click target, and announce discard/reversion politely. |

> **Undo/Redo boundary:** In Cell Edit mode, `Ctrl/Cmd+Z` performs native text undo inside the `<input>`. In Navigation mode, `Ctrl/Cmd+Z` / `Ctrl/Cmd+Shift+Z` (`Ctrl+Y`) undoes/redoes **grid transactions** (one commit, one multi-cell clear, one cut, or one batch paste = one atomic step). Async save failures surface as cell-level `aria-invalid="true"` + `aria-describedby` without stealing focus from the user's current cell.

---

## 3. Contiguous Range Selection (`Shift+Arrow`), Grid Exit & Paste

### Range Geometry Model
Selection is always a single **rectangular, contiguous** region (no discontiguous `Ctrl+Click` multi-ranges):
- `startRow = min(anchor.row, active.row)`, `endRow = max(anchor.row, active.row)`
- `startCol = min(anchor.col, active.col)`, `endCol = max(anchor.col, active.col)`
- `cellCount = (endRow - startRow + 1) × (endCol - startCol + 1)`
- `isRangeActive = (cellCount > 1)`

### `Shift+Arrow` Mechanics *(Navigation mode only)*
- **`anchor` stays fixed**; **`active` moves** by 1 row or column, clamped to `[1..R] × [1..C]` (column headers excluded; `rowheader` at `c = 1` included).
- **Reversing / shrinking:** Moving back toward `anchor` shrinks the rectangle; crossing past `anchor` flips the selection onto the opposite side of `anchor`. Returning `active` onto `anchor` (`cellCount === 1`) sets `isRangeActive = false` and clears all `aria-selected="true"` attributes.
- **Focus & ARIA sync:** Update `aria-selected="true"` on every cell inside the rectangle (and `"false"` outside), move roving `tabindex="0"` and DOM focus to `active`, and scroll `active` into view (`nearest`).
- **Mouse parity:** `Shift+Click` sets `active` to the clicked cell while keeping `anchor` fixed.
- **Range-collapse vs. range-preserve actions:**
  - **Collapse (`anchor = active`):** plain `Arrow`, `Escape`, unmodified single-click, entering Cell Edit mode (`Enter`, `F2`, printable char, double-click).
  - **Preserve:** `Delete`/`Backspace`, `Ctrl/Cmd+C` (Copy), `Ctrl/Cmd+X` (Cut — copies all cell values including read-only, clears only editable cells), and `Shift+Arrow` extension.

### Leaving the Grid
- **From Navigation mode** (`Tab`/`Shift+Tab`, click on toolbar/elsewhere):
  - **Preserve** both `active` (`tabindex="0"`) and the active `selectedRange` (`aria-selected="true"` on selected cells) in state so external toolbar buttons (e.g., `"Bulk Adjust %"` or `"Copy Selection"`) can operate on the selection.
  - **Visual downgrade:** While `:not(:focus-within)`, render the active cell outline and range fill in a muted/inactive style so keyboard focus absence is unmistakable.
  - **Returning via `Tab`/`Shift+Tab`:** Focus returns directly to `active`, active styling restores, and the selection remains intact.
- **Dataset mutation while unfocused (sort, filter, row delete):**
  - **Always collapse** any multi-cell range so selection never silently shifts onto different SKUs.
  - Re-anchor `active` to the same SKU ID if still visible; otherwise clamp to the nearest surviving `(row, col)` (or empty state if 0 rows).
- **From Cell Edit mode:** Follows the **Blur / Pointer-exit rule** in Section 2 first (valid commits; invalid reverts), then exits to unfocused Navigation mode preserving `active`.

### Copy (`Ctrl/Cmd+C`) & Paste (`Ctrl/Cmd+V`)

**Copy** *(Navigation mode only; Edit mode uses native `<input>` copy)*:
- Encodes the active selection (or single `active` cell if `cellCount === 1`, with no trailing newline) as **RFC-4180-style TSV** (`\t` column delimiter, `\r\n` row delimiter; quote fields containing `\t`, `\n`, `\r`, or `"`).
- Includes read-only cell text (e.g., SKU codes) in the output. Exports **canonical unformatted numeric strings** for price columns (no thousands separators) for clean Excel/Sheets round-tripping.
- Preserves the selection after copying.

**Paste** *(Navigation mode only; Edit mode uses native `<input>` paste)*:
1. **Parse:** Read `text/plain` clipboard payload as RFC-4180 TSV (`\r\n`/`\n`/`\r` rows, `\t` columns). Strip **one trailing newline** (Excel/Sheets append one). Do not strip interior blank rows/columns. If empty, do nothing and announce `"Nothing to paste."`
2. **Origin invariant:** Always anchor the target origin at the **top-left corner** `(startRow, startCol)` of the selection — **never** `active`, even if the user selected upward or leftward with `Shift+Arrow`.
3. **Target mapping** *(clipboard matrix `P_rows × P_cols`; current selection `S_rows × S_cols`)*:
   - **Single-value fill (`P = 1×1`, `S > 1×1`):** Broadcast the single value into every editable cell across the entire selected range. Selection remains unchanged.
   - **Single-value overwrite (`P = 1×1`, `S = 1×1`):** Apply to `active`. Selection remains 1×1.
   - **Multi-cell paste (`P > 1×1`, any `S`):** Place `P` **strictly 1:1** starting at `(startRow, startCol)`, iterating each parsed row's actual column count (do not blank unmentioned trailing cells on jagged rows). **Do not tile** exact multiples (intentional safety rule to prevent accidental mispricing across SKUs).
   - **Out-of-bounds clipping:** Clip rows past `R` and columns past `C`; **never** auto-create SKU rows or wrap to the next row. Count every clipped cell as `clippedCount`.
4. **Per-cell application & validation (partial apply, single Undo step):**
   - **Read-only cell:** Skip; preserve existing value; increment `skippedReadOnly`.
   - **Format-invalid value:** Strip currency symbols/whitespace and parse using the grid's configured locale decimal/group separator. If unparseable or violating format constraints, skip; preserve existing value; increment `skippedInvalid` (expose offending coordinates via cell indicator or external validation panel).
   - **Accepted valid value (or allowed blank):** Apply normalized value. Increment `updatedCount` if normalized value changed, else `unchangedCount`.
   - **Batch domain/cross-field check:** After all cells in the matrix are written, evaluate domain, requiredness, and cross-field rules **once** across affected rows (so pasting both `List Price` and `Sale Price` on the same row validates against the new pair, not stale values). Flag violating cells with `aria-invalid="true"` + `aria-describedby` and count them as `flaggedCount`.
   - **Atomic Undo:** Record all mutated cells in a **single** Undo transaction (skip creating an Undo entry if `updatedCount === 0`).
5. **Post-paste selection:**
   - For `P = 1×1` fill: leave `anchor` and `active` unchanged.
   - For `P > 1×1`: set the selection rectangle to the **clipped target footprint** `[startRow..clippedEndRow] × [startCol..clippedEndCol]`, keeping DOM focus (`active`) at top-left `(startRow, startCol)` and `anchor` at `(clippedEndRow, clippedEndCol)` so users remain oriented while immediately seeing the pasted block and can press `Delete` or `Ctrl/Cmd+Z` to adjust.

---

## 4. Screen-Reader Polite Live-Region Announcements

All announcements write to the single persistent `<div role="status" aria-live="polite" aria-atomic="true">` **outside** `role="grid"`.

### Delivery & Formatting Rules
- **Re-announcement of identical strings:** Clear `textContent` to `""`, then write the new message after ~50 ms so repeated commands (e.g., pressing `Ctrl/Cmd+C` twice on the same range) reliably re-announce across NVDA, JAWS, and VoiceOver.
- **No arrow-spam:** Do **not** announce routine single-cell Arrow movement in the live region; native `gridcell` focus + `columnheader`/`rowheader` associations handle reading.
- **Debouncing / coalescing:** Keep only the latest pending announcement during rapid bursts. Debounce `Shift+Arrow` range-dimension announcements by **250–300 ms** after the last keypress.
- **Non-ambiguity on commit+move:** Because `Enter`/`Tab` simultaneously commit cell A and move focus to cell B, always name cell A's **column and SKU** in the save announcement so users never confuse which cell changed.
- **Grammar & brevity:** Use exact singular/plural (`1 cell` vs `4 cells`, `1 row` vs `3 rows`, `1 column` vs `2 columns`). **Omit zero-count clauses** in summaries. Never enumerate more than one error value inside the live region; direct users to cell error indicators for multi-cell details.

### Announcement Table

| Event | Trigger / Condition | Exact Polite Announcement Template |
| --- | --- | --- |
| **Enter Edit (`modify`)** | `Enter`, `F2`, double-click on editable cell | `"Editing {Column Header} for {Row Header}."` |
| **Enter Edit (`replace`)** | Printable character on editable cell | `"Editing {Column Header} for {Row Header}, content replaced."` |
| **Read-only blocked** | `Enter`, `F2`, printable char, `Delete`/`Backspace` on single read-only cell | `"{Column Header} for {Row Header} is read-only."` |
| **Commit — changed** | `Enter`, `Shift+Enter`, `Tab`, `Shift+Tab`, valid blur | `"Updated {Column Header} for {Row Header} to {formatted value}."` *(append `" Flagged invalid: {short reason}."` if a domain/cross-field error is triggered)* |
| **Commit — unchanged** | Same as above, normalized value equals `previousValue` | `"No change."` |
| **Commit blocked (format error)** | Invalid `Enter`, `Shift+Enter`, `Tab`, `Shift+Tab` | `"Invalid value for {Column Header}. {constraint}."` *(e.g., `"Enter a non-negative price."`)* |
| **Cancel Edit (modified)** | `Escape` when `draftValue ≠ previousValue` | `"Edit canceled. Reverted to {previous formatted value}."` *(or `"Reverted to empty."`)* |
| **Cancel Edit (unmodified)** | `Escape` when `draftValue === previousValue` | `"Edit canceled."` |
| **Discard on invalid blur** | Focus/click leaves Edit mode with invalid format | `"Invalid entry discarded. Reverted to {previous formatted value}."` |
| **Cancel range selection** | `Escape` in Navigation mode (`cellCount > 1`) | `"Selection cleared."` |
| **Range selection** *(debounced 250–300 ms)* | `Shift+Arrow` / `Shift+Click` (`cellCount > 1`) | `"Selected {R} {row/rows} by {C} {column/columns}, {N} cells."` |
| **Copy — single cell** | `Ctrl/Cmd+C` (`cellCount === 1`) | `"Copied {value} from {Column Header}, {Row Header}."` *(if empty: `"Copied empty cell from {Column Header}, {Row Header}."`; if value > 40 chars: `"Copied 1 cell from {Column Header}, {Row Header}."`)* |
| **Copy — range** | `Ctrl/Cmd+C` (`cellCount > 1`) | `"Copied {N} cells ({R} {row/rows} by {C} {column/columns})."` |
| **Cut** | `Ctrl/Cmd+X` | `"Cut {cleared} {cell/cells}."` *(append `" {ro} read-only copied only."` if `ro > 0`; `" {flagged} flagged invalid."` if `flagged > 0`)* |
| **Clear (`Delete`/`Backspace`)** | Editable cell(s) cleared in Navigation mode | `"Cleared {cleared} {cell/cells}."` *(append `" {ro} read-only skipped."` if `ro > 0`; `" {flagged} required {cell/cells} flagged invalid."` if `flagged > 0`)* |
| **Paste — empty clipboard** | `Ctrl/Cmd+V` with empty plain-text payload | `"Nothing to paste."` |
| **Paste — single cell (`1×1 → 1×1`)** | Valid / unchanged | `"Pasted {value} into {Column Header}, {Row Header}."` / `"Pasted into {Column Header}, {Row Header}. No change."` |
| **Paste — batch / fill** *(>0 updated)* | Multi-cell paste or `1×1` fill into range | `"Pasted {updated} {cell/cells}"` *(+ `", {unchanged} unchanged"` if `> 0`)* + `"."` + conditional clauses *(only when `> 0`)*: `" {skippedReadOnly} read-only skipped."` `" {skippedInvalid} invalid skipped."` `" {clipped} out of bounds ignored."` `" {flagged} flagged invalid."` |
| **Paste — 0 updated** | All cells unchanged, read-only, invalid, or clipped | `"Paste made no changes."` + same conditional non-zero clauses *(e.g., `"Paste made no changes. 3 read-only skipped, 2 invalid skipped."`)* |
| **Undo / Redo** *(Navigation mode)* | `Ctrl/Cmd+Z` / `Ctrl/Cmd+Shift+Z` | `"Undid {action label}."` / `"Redid {action label}."` *(e.g., `"Undid paste of 10 cells."`)* |

### Worked Batch-Paste Announcement Examples
- Happy path (2×3 pasted cleanly, 1 already matched): `"Pasted 5 cells, 1 unchanged."`
- Mixed partial apply (1×1 fill across 6 cells incl. 2 read-only, plus 1 cross-field breach): `"Pasted 4 cells. 2 read-only skipped. 1 flagged invalid."`
- Overflow + bad data (from last column / bottom row): `"Pasted 2 cells. 1 invalid skipped. 3 out of bounds ignored."`
- Nothing writable: `"Paste made no changes. 4 read-only skipped."`

---

## 5. Implementation Verification Checklist
- [ ] **Tab-stop audit:** Exactly one element inside `role="grid"` has `tabindex="0"` in both modes; `Tab` in Navigation mode exits immediately; `Tab` in Edit mode commits and steps right into Navigation mode (never traps).
- [ ] **Upward/leftward paste origin:** Selecting bottom-right to top-left with `Shift+Arrow` and pasting a `2×2` block anchors at **top-left**, not `active`.
- [ ] **No silent price mutation:** `ArrowUp`, `ArrowDown`, and mouse wheel inside a price editor never increment/decrement the value.
- [ ] **Cross-field unblocking:** Lowering `List Price` below `Sale Price` commits and marks `aria-invalid="true"` without trapping focus so the user can update `Sale Price` next.
- [ ] **Double-key & IME safety:** Printable entry never duplicates the first character; IME composition stays intact; repeating `Ctrl/Cmd+C` re-announces cleanly.
- [ ] **Screen-reader spot check:** Test live-region timing and header naming on NVDA + Firefox/Chrome, JAWS + Chrome, and VoiceOver + Safari (confirming edit entry does not redundantly swallow the cell's value and `Enter` commit names the committed SKU/column clearly).
