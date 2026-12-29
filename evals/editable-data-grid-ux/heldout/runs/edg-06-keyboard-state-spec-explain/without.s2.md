# Loomwork Studio — Keyboard-First Inline-Editable SKU Pricing Grid Specification

## Core State Model

Define these orthogonal state primitives before implementing DOM or handlers:

| State Field | Type / Value | Meaning |
| --- | --- | --- |
| `mode` | `'navigation' \| 'edit'` | `'navigation'`: grid owns arrows, editing triggers, range keys, copy/paste. `'edit'`: active cell's inline editor owns typing, caret movement, and text selection. |
| `activeCell` | `{ row, col }` (0-based data coords) | Single cell owning roving `tabindex="0"` and DOM focus (always equals `focusCell`). |
| `anchorCell` | `{ row, col }` | Fixed origin corner of the contiguous selection rectangle. |
| `focusCell` | `{ row, col }` | Moving corner of the selection rectangle (always equals `activeCell`). |
| `selectedRange` | `{ top, bottom, left, right }` | Inclusive rectangle derived from `min`/`max` of `anchorCell` and `focusCell`. `isRangeSelection` is `true` iff `anchorCell !== focusCell`. |
| `preEditValue` | canonical raw value | Snapshot taken when entering `'edit'` mode; restored on cancel or invalid blur. |
| `draftValue` | string | Live un-committed text inside the inline editor. |
| `undoStack` | transaction list | Single entry per committed edit, clear/cut, or batch paste (restores values **and** prior validation states). |

---

## 1. Semantic DOM & ARIA Structure

### Hierarchy & Roles
- Render a native `<table>` structure (preferred) or `<div>` hierarchy with explicit ARIA roles; never mix missing intermediate roles (`rowgroup` → `row` → cell) or hide structural wrappers with `aria-hidden` / breaking CSS `display` rules.
- **Do not** wrap the widget in `role="application"`. `role="grid"` already triggers interactive focus/forms mode in screen readers while preserving table-navigation semantics.
- Root container (`role="grid"`):
  - `aria-label="SKU pricing"` (or `aria-labelledby` pointing to the visible heading).
  - `aria-describedby` pointing to concise, static keyboard instructions (e.g., `"Arrow keys move, Enter or F2 edits, Escape cancels, Shift+Arrow selects a range."`).
  - `aria-multiselectable="true"` (required so multiple cells can carry `aria-selected="true"` validly).
  - **Counts (mandatory for virtualization, recommended always):** `aria-rowcount` = total rows **including header row(s)**; `aria-colcount` = total columns. Use `-1` only if total row count is truly unknown.
- `role="row"` inside `role="rowgroup"` (separate header and body groups): `aria-rowindex` (1-based, counting header row(s) first).
- **Live region sibling (outside `role="grid"`):** A single visually hidden (`sr-only`, never `display: none` or `hidden`) element placed immediately adjacent to the grid with `role="status"`, `aria-live="polite"`, `aria-atomic="true"`. Placing it outside the grid prevents virtualized re-renders from dropping announcements.

### Single Tab-Stop & Roving `tabindex` Invariant
- Use **roving `tabindex`** (normative over `aria-activedescendant`, because real DOM focus integrates reliably with inline `<input>` elements, native scroll-into-view, zoom, and assistive tech).
- At all times in **Navigation mode**, **exactly one** element inside `role="grid"` has `tabindex="0"` (`activeCell`); every other cell has `tabindex="-1"`.
- Inactive cells must **not** contain tabbable child controls (`tabindex="0"` buttons, mounted inputs, tooltip triggers). Render inline editors only inside the active cell while `mode === 'edit'`.
- **Headers:** Choose one consistent tab-stop boundary for the column header row:
  - *Normative rule:* Non-interactive column headers are excluded from body focus. If column headers are sortable/interactive, include them as row 0 of the grid's roving-tabindex navigation matrix (reachable via `ArrowUp` from data row 0) so the **entire grid** remains a single tab stop.
- **Initial entry:** First focusable data cell (`dataRow: 0, col: 0` or first data column if row headers aren't sortable).
- **Re-entry memory:** Re-entering via `Tab` / `Shift+Tab` focuses the last `activeCell`. If that row or column was deleted or filtered out, clamp to the nearest surviving row/column.
- **Empty grid state (0 matching SKUs):** Render a single non-editable empty-state message row spanning all columns and keep one focusable element (e.g., the grid container or first header cell) with `tabindex="0"` so users can still orient and confirm the filtered empty state; announce count politely.

### Cell-State Attribute Matrix

| Cell / State | Role & Required Attributes | Tabindex & Focus | Naming & Content Rules |
| --- | --- | --- | --- |
| **Column header** | `role="columnheader"`, `aria-colindex` (1-based). Add `aria-sort="none" \| "ascending" \| "descending"` **only** if sortable. | `-1` (`0` if active) | Plain column label (e.g., `"Unit Price"`). Never use `aria-selected` for sort state. |
| **Row header** (e.g., SKU ID) | `role="rowheader"`, `aria-colindex="1"`, `aria-readonly="true"` (if immutable), `aria-selected="true\|false"`. | `-1` (`0` if active) | Immutable identifier (e.g., `"SKU-1042"`). Kept focusable so users can inspect and copy SKUs. |
| **Editable cell** (Navigation) | `role="gridcell"`, `aria-colindex`, `aria-selected="true\|false"`. **Omit** `aria-readonly` (do not set it to `"true"`). | `-1` (`0` if active) | Expose formatted value as single readable DOM text (e.g., `"$24.50"`). Do not hide values behind empty nodes or CSS pseudo-elements. |
| **Read-only cell** (Navigation — computed margin, cost snapshot, locked MSRP) | `role="gridcell"`, `aria-colindex`, `aria-readonly="true"`, `aria-selected="true\|false"`. | `-1` (`0` if active) | **Must remain focusable** and navigable via Arrows so keyboard/SR users can inspect and copy. Never use HTML `disabled`. Provide a non-color visual cue (e.g., lock icon / subtle surface change). |
| **Selected cell** (collapsed or range) | `aria-selected="true"` on every cell inside `selectedRange` (including `activeCell` and any included read-only/rowheader cells); `aria-selected="false"` on all other selectable body cells. | `0` on `focusCell`; `-1` on others | Separate visual encoding: **focus ring** = `focusCell` (`activeCell`); **fill tint + outer perimeter border** = `selectedRange`. |
| **Active cell in Edit mode** | Container keeps `role="gridcell"`, `aria-colindex`, `aria-selected="true"` (range collapses on entry), `data-mode="edit"`. Child `<input type="text">` mounts inside. | Container `-1`; `<input>` receives DOM focus | Name `<input>` via `aria-labelledby="{colHeaderId} {rowHeaderId}"` (e.g., `"Unit Price SKU-1042"`). For price/numeric columns, use `inputmode="decimal"` — **never** `<input type="number">` (it hijacks Up/Down arrows for spinners, breaks partial decimals like `12.`, and varies across locales/browsers). Move DOM focus back to `role="gridcell"` **before** unmounting `<input>`. |
| **Invalid cell** (Navigation **and** Edit) | `aria-invalid="true"` on `role="gridcell"` (Navigation) **and** on `<input>` (Edit). Omit `aria-invalid` when valid. Reference inline error text ID via `aria-describedby` (**mandatory** for universal AT support); optionally also add `aria-errormessage` pointing to the same ID. | Same as host mode | Keep error text node present in DOM (not `display: none`) whenever referenced. Never indicate invalid state by red border alone — include a persistent icon/glyph plus actionable text (e.g., `"Price must be a valid non-negative number (e.g., 19.99)."`). |
| **Async save pending** *(if applicable)* | `aria-busy="true"` on saving `role="gridcell"` until request settles. | Unchanged | Do not lock focus or block navigation during optimistic saves. |

---

## 2. State Transitions: Navigation Mode ↔ Cell Edit Mode

### Shared Rules & Edge-Case Guards
1. **Two-tier validation model** (prevents focus traps and garbage data while supporting flagged cells):
   - **Syntax/type errors** (e.g., `"abc"` in Unit Price): never written to the data model. Explicit cell commits (`Enter`, `ArrowUp`, `ArrowDown`) keep the user in Edit mode to fix the draft. Leaving the cell (`Tab`, `Shift+Tab`, external pointer click) reverts `draftValue` to `preEditValue` with a polite announcement.
   - **Business-rule errors** (e.g., price below wholesale cost floor, required cell cleared via `Delete`/`Backspace`): value **is** stored in the grid model, marked `aria-invalid="true"` with `aria-describedby`, blocks downstream Publish/Save until resolved, and exits Edit mode normally.
2. **IME composition guard:** Ignore `Enter`, `Escape`, and printable-char entry triggers while `e.isComposing === true` or `e.keyCode === 229` so IME candidate confirmation/cancellation is never hijacked. When starting Edit mode via an IME composition event (`e.key === 'Process'`), mount an empty `<input>` and focus it **without** calling `preventDefault()` so the IME buffer flows straight into the input.
3. **Focus-loss safety:** Returning to Navigation mode must restore DOM focus to the `role="gridcell"` *before* removing the `<input>` from the DOM so focus never drops to `<body>`.
4. **Canonical edit seed:** Seed `draftValue` with the raw editable string (e.g., `"24.50"`), not decorative display chrome (e.g., `"$24.50"`), unless the column intentionally edits formatted strings.
5. **Single-click vs. double-click:** A single pointer click focuses and selects the clicked cell in Navigation mode (collapsing any range); `Shift+Click` extends range from `anchorCell`.

### Complete Normative Transition Table

| Trigger | In **Navigation Mode** (Editable Cell) | In **Navigation Mode** (Read-Only Cell) | In **Edit Mode** |
| --- | --- | --- | --- |
| **`Enter`** (unmodified) | `preventDefault()`. Collapse range to `activeCell`. Snapshot `preEditValue`. Enter **Edit** mode. Focus `<input>` with **all text selected**. | No-op (stay in **Navigation**). Announce read-only politely. | `preventDefault()`. Validate `draftValue`:<br>• *Syntax error:* stay in **Edit**, retain draft, set `aria-invalid="true"`, announce error.<br>• *Valid, unchanged, or business-rule error:* commit (flagging `aria-invalid="true"` if rule fails), push 1 Undo entry if changed, return to **Navigation**, and move `activeCell` **down 1 row** (clamped on last row, staying in place). |
| **`Shift+Enter`** *(companion)* | Same as `Enter` (enter **Edit**, select all). | No-op; announce read-only. | Same commit/validation rules as `Enter`, except moves `activeCell` **up 1 row** (clamped on first data row). |
| **`F2`** | `preventDefault()`. Collapse range to `activeCell`. Snapshot `preEditValue`. Enter **Edit** mode. Focus `<input>` with **caret at end** (nothing selected). | No-op (stay in **Navigation**). Announce read-only politely. | No-op (`preventDefault()`). Keep caret position and stay in **Edit** mode (avoids accidental commit/cancel toggles). |
| **Printable character** (`e.key.length === 1`, no `Ctrl`/`Alt`/`Meta`, excluding `Space`) | `preventDefault()` (except IME `Process`). Collapse range to `activeCell`. Snapshot `preEditValue`. Enter **Edit** mode, **replace** `draftValue` with `e.key`, caret at index `1` (end of character). Reversible via `Escape`. | No-op (stay in **Navigation**). Announce read-only (throttled on repeat). | Native `<input>` text entry. Do not intercept. |
| **`Space`** *(explicit rule)* | Does **not** open text/price editors (reserved if the grid adds checkbox/toggle columns; otherwise no-op in Navigation mode). | No-op. | Native `<input>` space entry (for text columns). |
| **Double-click** (primary button, cell body) | Collapse range to clicked cell. Snapshot `preEditValue`. Enter **Edit** mode. Place caret at clicked character offset (fallback: **end of text**). Ignore resize handles/sort/action buttons. | Select/focus cell in **Navigation** mode; do not open editor. Announce read-only politely. | • *Same cell `<input>`:* native word/token selection.<br>• *Different cell:* resolve current cell (same as blur below), then enter **Edit** on newly clicked cell (if editable). |
| **`ArrowLeft` / `ArrowRight`** (unmodified) | `preventDefault()`. Move `activeCell` ±1 column (**clamped** at edges; no wrap). Collapse range (`anchorCell = focusCell = activeCell`). Update roving `tabindex` and scroll into view. | Same as editable (moves focus off read-only cell). | **Owned by `<input>`** for caret movement. Never intercept, and **never exit Edit mode** when the caret reaches start or end of text. |
| **`ArrowUp` / `ArrowDown`** (unmodified) | `preventDefault()`. Move `activeCell` ±1 data row (**clamped**; no wrap). Collapse range. (`ArrowUp` from data row 0 enters column header row *only* if headers are interactive.) | Same as editable. | • *Single-line `<input>`:* `preventDefault()`, run `Enter` commit/validation logic, exit to **Navigation**, move ±1 data row (clamped). Stay in **Edit** if syntax-invalid.<br>• *Combobox/listbox/multiline editor:* owned by widget; never exit Edit mode. |
| **`Tab` / `Shift+Tab`** | **Do not intercept.** Browser leaves `role="grid"` to next/previous external focusable element. Preserve `activeCell` (`tabindex="0"`) and dimmed range (see §3). | Same as editable (exits grid). | `preventDefault()`. **Never trap focus.**<br>• *Syntax error:* revert `draftValue` to `preEditValue`, announce revert.<br>• *Valid/unchanged/rule error:* commit.<br>Exit to **Navigation** mode and move `activeCell` to next (`Tab`) or previous (`Shift+Tab`) cell (wrapping rows: end of row → start of next row; start of row → end of previous row). At bottom-right (`Tab`) or top-left (`Shift+Tab`), exit to **Navigation** on that boundary cell. |
| **`Escape`** | • *If `isRangeSelection`:* `preventDefault()`, `stopPropagation()`, collapse range to `activeCell`, announce cleared selection.<br>• *If single cell:* do **not** call `preventDefault()` / `stopPropagation()` so enclosing modals/drawers can close. | Same as editable. | If IME is active, let IME cancel first. If an inner editor popover (dropdown/datepicker) is open, **first `Escape`** closes the popover and stays in **Edit** mode. Otherwise: `preventDefault()`, `stopPropagation()`, discard `draftValue`, restore `preEditValue` (and its prior validation state), return to **Navigation** on the same `activeCell`, restore focus to `role="gridcell"`, announce cancellation. |
| **`Delete` / `Backspace`** | `preventDefault()` (blocks browser history back on `Backspace`). Clear **all editable cells** in `selectedRange` (set to empty/`null`) in **one** Undo entry; **skip read-only cells**. Stay in **Navigation** mode (unlike desktop Excel, single-cell `Backspace` does **not** enter Edit mode, keeping clearing uniform and predictable). If a required column is cleared, flag `aria-invalid="true"`. Announce summary. | No-op (stay in **Navigation**). If entire selection is read-only, announce read-only skip. | **Owned by `<input>`** (native backward/forward character or selection deletion). Never intercept. |
| **Pointer click outside editor / `focusout` to external control** | N/A | N/A | Same resolution as `Tab` commit/revert: valid or rule-error commits; syntax-invalid reverts to `preEditValue` with polite announcement. Returns cell to **Navigation** mode. |
| **Window/tab blur** (`window.blur`, `visibilitychange`) | Preserve state. | Preserve state. | **Do not commit, revert, or exit Edit mode.** Keep draft intact so users can switch apps to reference invoices/sheets and resume editing seamlessly. |

> [!IMPORTANT]
> **`Tab` asymmetry (intentional APG contract):** In **Navigation mode**, `Tab` leaves the grid immediately. In **Edit mode**, `Tab` commits and lands in **Navigation mode** on the next cell (including read-only cells so no data is hidden from keyboard users). Pressing `Tab` a second time leaves the grid; use `ArrowRight` to continue skipping across cells.

---

## 3. Contiguous Range Selection (`Shift+Arrow`), Leaving the Grid, & Paste

### Range Mechanics (`Shift+Arrow`)
- **Single contiguous rectangle only:** Non-contiguous (`Ctrl/Cmd+Click`) multi-range selection is **out of scope** for this spec.
- **Anchor locking:** On the first `Shift+Arrow` from a collapsed cell, lock `anchorCell = activeCell`. Subsequent `Shift+Arrow` presses move only `focusCell` (`activeCell`) by 1 cell (clamped at data grid bounds, no wrap) and recompute `selectedRange = { top, bottom, left, right }`.
- **Expansion, shrinking, and crossing over:** Reversing direction shrinks the rectangle toward `anchorCell` and crosses past `anchorCell` cleanly to expand on the opposite side. Returning `focusCell === anchorCell` collapses `isRangeSelection` back to `false`.
- **ARIA & focus updates:** Every cell inside `selectedRange` carries `aria-selected="true"`; cells outside carry `aria-selected="false"`. Roving `tabindex="0"` and DOM focus always track `focusCell` (scrolled into view, accounting for sticky headers/frozen columns).
- **Headers & read-only cells:**
  - *Column headers (`role="columnheader"`):* Excluded from `Shift+Arrow` range selection (`Shift+ArrowUp` stops at data row `0`).
  - *Row headers (`role="rowheader"`, e.g., SKU ID) & read-only data cells:* **Included** inside the contiguous rectangle so rectangular geometry never breaks and users can copy SKU + Price + Cost slices intact. Mutations (`Delete`, `Backspace`, `Cut`, `Paste`) skip them.
- **In Edit mode:** `Shift+ArrowLeft` / `Shift+ArrowRight` (and `Shift+ArrowUp`/`Down` where native) belong **exclusively to the `<input>`** for text selection — never extend grid ranges.
- **Auto-collapse triggers:** Unmodified `Arrow`, `Enter`, `F2`, printable char, `Escape`, single non-Shift click, and **structural mutations** (filtering, sorting, or row/column deletion affecting selected coordinates) collapse the range to the surviving/clamped `activeCell` so stale indices never corrupt actions.
- **Live-region throttling on `Shift+Arrow`:** Debounce range-size updates (~150 ms trailing) so held keys announce only the resting bounds (e.g., `"Selected 3 rows by 2 columns, SKU-1042 to SKU-1044."`).

### Copy (`Ctrl/Cmd+C`) & Cut (`Ctrl/Cmd+X`)
- Active in **Navigation mode** only (in Edit mode, native `<input>` copy/cut applies).
- Serialize `selectedRange` as **TSV** (`\t` between columns, `\n` between rows; RFC 4180 double-quote escaping only if a cell value contains `\t`, `\n`, or `"`).
- Export raw canonical values for numeric/price columns (e.g., `24.50`, not `"$24.50"`) for clean spreadsheet round-tripping; export visible text for string/SKU columns. Include read-only cells in copied TSV.
- **Copy** preserves `selectedRange` intact. **Cut** copies the TSV, clears all **editable** cells in `selectedRange` (skipping read-only) as **one** Undo entry, and keeps `selectedRange` intact.

### Leaving the Grid
| Exit Trigger | `activeCell` | `selectedRange` & `aria-selected` | Visual State | Re-entry Behavior |
| --- | --- | --- | --- | --- |
| **`Tab` / `Shift+Tab`** (Navigation mode) or **click outside grid** (e.g., toolbar `"Bulk Markup"` / `"Export Selected"` button) | Preserved (`tabindex="0"` stays on `activeCell`). | **Preserved** (`aria-selected="true"` retained) so external toolbar bulk actions can act on the user's selection. | Set `data-focus-within="false"` on grid root to render a **dimmed/inactive** selection tint (clearly distinguishable from active focused selection). | `Tab`/`Shift+Tab` focuses `activeCell` and restores active highlight (`data-focus-within="true"`). Pressing `Ctrl/Cmd+C` copies the preserved range; pressing an Arrow key collapses it. |
| **Exit while in Edit mode** (click outside or focus moves away) | Preserved on edited cell (or new clicked cell). | Collapsed (already collapsed during Edit mode). | Edit draft resolves first (commit valid/rule-error; revert syntax-invalid with announcement). | Enters in Navigation mode on `activeCell`. |
| **Browser window/tab blur** | Unchanged. | Unchanged. | Keep active Edit draft open and untouched. | Resumes seamlessly where user left off. |

### Batch Paste (`Ctrl/Cmd+V`)
- **Mode guard:** In **Edit mode**, use native `<input>` paste directly into the draft. Grid batch paste runs **only** in **Navigation mode**.
- **Parsing:** Split rows on `\r\n` / `\n` / `\r`, stripping exactly **one** trailing newline (Excel/Sheets append one). Split columns on `\t`, respecting RFC-style quoted fields. Empty/whitespace-only clipboard is a no-op with announcement.
- **Top-left anchor:** `topLeft = { row: selectedRange.top, col: selectedRange.left }`.
- **Deterministic shape-mapping matrix:**

| Clipboard Shape (`R × C`) | Active Selection (`M × N`) | Behavior |
| --- | --- | --- |
| `1 × 1` | `1 × 1` | Write single value to `activeCell` (if editable). |
| `1 × 1` | `M × N` (range) | **Fill:** broadcast that single value into every editable cell inside `M × N` (skipping read-only). |
| `R × C` (multi-cell) | `1 × 1` | Anchor at `activeCell`, write `R × C` down and right, **clipped** at grid bottom/right bounds (never auto-create SKU rows). |
| `R × C` (multi-cell) | `M × N` (exact match or mismatch) | Anchor at `topLeft`, apply the full `R × C` source footprint clipped only at grid bounds (never silently tile partial mismatches). Update `selectedRange` to the actually targeted footprint so the user sees every touched cell immediately. |

- **Post-paste selection & focus:** Keep `focusCell` / `activeCell` (`tabindex="0"` + DOM focus) at **`topLeft`** (keeps viewport anchored where the user pasted) and set `anchorCell` at **`bottomRight`** of the pasted footprint. Note: pressing an unmodified Arrow or `Escape` collapses back to `topLeft`.
- **Mutually exclusive per-cell outcome buckets:**
  1. **Updated:** Editable, parsed, passed rules, value changed.
  2. **Unchanged:** Editable, parsed, value identical to prior value (omit from noise unless `updated === 0`).
  3. **Flagged invalid (business-rule error):** Editable, parsed, failed business rule (e.g., below cost floor) → **written and flagged** with `aria-invalid="true"` + `aria-describedby`.
  4. **Skipped — read-only:** Target has `aria-readonly="true"` → prior value preserved.
  5. **Skipped — invalid format:** Source failed column parser (e.g., `"TBD"` in Unit Price) → prior value preserved (never overwrite a valid price with unparseable text).
  6. **Clipped — out of bounds:** Source extended past final row/column → ignored.
- **Atomicity:** Commit the entire batch paste as **one** Undo transaction (`Ctrl/Cmd+Z` / `Cmd+Z` reverts all updated and newly flagged cells together).
- **Announcement:** Emit **one** summary announcement after the batch completes — never one announcement per cell.

---

## 4. Screen-Reader Polite Live-Region Announcements

### Live-Region Contract
- Single `sr-only` sibling element outside `role="grid"`:
  - `role="status"` `aria-live="polite"` `aria-atomic="true"`.
  - **No `aria-live="assertive"`** for navigation, mode switches, copy, or paste. Reserve `assertive` solely for critical blocking failures (e.g., expired session, unrecoverable save failure).
- **Repeated identical-message rule:** Screen readers drop updates when `textContent` matches the prior string (e.g., two consecutive unchanged cancellations or repeated copies). Clear `textContent = ""` first and write the new message after a ~50 ms delay (or next frame after clear).
- **Coalescing & timing:**
  - Debounce rapid `Shift+Arrow` updates (~150 ms trailing) and throttle repeated read-only key rejects (~500 ms).
  - Flush discrete action events immediately (mode entry, cancel, copy, clear, batch-paste summary) — write **after** DOM focus moves to `<input>` or `role="gridcell"` so simultaneous focus speech does not overwrite the announcement.
- **Anti-duplication rule:** Because DOM focus moving to `<input aria-labelledby="{colHeaderId} {rowHeaderId}">` already speaks column, row, role, and value, keep Edit-mode entry announcements concise (do **not** echo the full row/column/value twice).
- **Formatting rules:** Use human-readable formatted values (`"$24.50"`, `"empty"` for blank strings), truncate long free-text previews at 40 characters with `"…"`, use proper singular/plural (`"1 cell"` vs `"4 cells"`), and **omit zero-count clauses** in summaries.

### Normative Announcement Templates

#### Mode Transitions
| Event | Polite Announcement Template |
| --- | --- |
| Enter Edit via `Enter` / `Shift+Enter` (select all) | `"Editing mode, text selected."` |
| Enter Edit via `F2` (caret at end) | `"Editing mode, cursor at end."` |
| Enter Edit via printable char | `"Editing mode, replaced with {char}."` |
| Enter Edit via double-click | `"Editing mode."` |
| Commit, value changed, **same cell** (e.g., last row `Enter`) | `"Saved {newValue}. Navigation mode."` |
| Commit, value changed, **moves focus** (`Enter`, `Tab`, `ArrowUp/Down`) | `"Saved {newValue}."` *(focus move announces destination cell)* |
| Commit, value **unchanged** | `"Navigation mode."` *(do not say "Saved" when unchanged)* |
| Commit with business-rule error | `"Saved {newValue} with warning: {errorMessage}."` |
| Commit blocked by syntax error (`Enter`, `ArrowUp/Down`) | `"Cannot save: {errorMessage}. Still editing."` |
| Syntax-invalid draft reverted on `Tab` / `Shift+Tab` / blur | `"Invalid value discarded. Restored {preEditValue}."` |
| Edit attempted on read-only cell | `"{colHeader} is read-only."` |

#### Cancellations
| Event | Polite Announcement Template |
| --- | --- |
| `Escape` in Edit mode (draft modified) | `"Edit cancelled. Restored {preEditValue}."` *(say `"empty"` if blank)* |
| `Escape` in Edit mode (draft unchanged) | `"Edit cancelled. Unchanged."` |
| `Escape` closes inner editor popover (still editing) | `"Options closed. Still editing {colHeader}."` |
| `Escape` in Navigation mode (collapses multi-cell range) | `"Selection cleared."` |

#### Copy, Cut, Clear, & Undo *(companion)*
| Event | Polite Announcement Template |
| --- | --- |
| Copy single cell (`Ctrl/Cmd+C`) | `"Copied {colHeader} for {rowLabel}: {valueOrEmpty}."` |
| Copy multi-cell range (`Ctrl/Cmd+C`) | `"Copied {rowCount} {rows} by {colCount} {columns}, {cellCount} {cells}."` |
| Copy failure (permission blocked) | `"Copy failed. Clipboard access was blocked."` |
| Cut (`Ctrl/Cmd+X`) | `"Cut {cutCount} {cells}."` + optional `", {readOnlyCount} read-only skipped."` |
| Clear via `Delete` / `Backspace` (single cell) | `"Cleared {colHeader} for {rowLabel}."` |
| Clear via `Delete` / `Backspace` (multi-cell) | `"Cleared {clearedCount} {cells}."` + optional `", {readOnlyCount} read-only skipped."` |
| Clear when selection is 100% read-only | `"Nothing cleared. Selection is read-only."` |
| Undo (`Ctrl/Cmd+Z` / `Cmd+Z`) | `"Undo complete: restored {count} {cells}."` |

#### Batch-Paste Summaries
Build dynamically from non-zero buckets in this exact order:
`"{updated} updated"`, `"{flagged} flagged invalid"`, `"{readOnly} read-only skipped"`, `"{parseError} invalid format skipped"`, `"{clipped} outside grid ignored"`. Append `" First invalid cell: {colHeader}, {rowLabel}."` whenever `flagged > 0`.

| Scenario | Exact Rendered Example |
| --- | --- |
| Empty clipboard | `"Clipboard is empty. Nothing pasted."` |
| Single cell (`1×1 → 1×1`), updated | `"Pasted $19.99 into Unit Price for SKU-1042."` |
| Single cell, flagged invalid (business rule) | `"Pasted $1.00 with error: below wholesale cost of $4.00."` |
| Single cell, skipped (read-only) | `"Paste skipped. Margin is read-only."` |
| Single cell, skipped (invalid format) | `"Paste skipped. TBD is not a valid price."` |
| Fill (`1×1 → M×N`), all clean | `"Filled 5 cells with $19.99."` |
| Multi-cell, all updated cleanly | `"Pasted 6 cells."` |
| Multi-cell, no exceptions but unchanged | `"Nothing changed. 4 cells already matched clipboard."` |
| Multi-cell, mixed outcomes | `"Paste complete: 9 updated, 2 flagged invalid, 1 read-only skipped, 2 outside grid ignored. First invalid cell: Unit Price, SKU-1048."` |
| Multi-cell, nothing applied | `"Nothing pasted: 3 read-only skipped, 1 invalid format skipped."` |

---

## 5. Acceptance Verification Checklist

- [ ] **Single tab stop:** From the element before the grid, one `Tab` enters `activeCell`; a second `Tab` in Navigation mode exits directly past the entire grid (zero focus stops inside inactive cells).
- [ ] **No focus traps / no focus drop to `<body>`:** `Tab`/`Shift+Tab` always escapes Edit mode (even on syntax errors); exiting Edit mode restores focus to `role="gridcell"` before unmounting `<input>`.
- [ ] **Read-only discoverability:** Arrow keys and Edit-mode `Tab` land on `aria-readonly="true"` cells; Copy includes them; `Delete`, `Backspace`, `Cut`, and `Paste` never mutate them.
- [ ] **IME safety:** Composing CJK/accented text does not trigger spurious Edit transitions, and `Enter`/`Escape` during composition only control the IME menu.
- [ ] **Range + external toolbar flow:** `Shift+Arrow` expands, shrinks, and crosses over `anchorCell`; `Tab` to a toolbar button dims selection without losing `selectedRange`; returning restores focus and active tint; `window.blur` preserves an active Edit draft.
- [ ] **Batch paste + Undo:** Multi-cell paste clips cleanly at grid edges, keeps `TBD`-style unparseable values from overwriting valid prices, flags rule violations with `aria-invalid="true"` + `aria-describedby`, emits exactly one summary announcement, and rolls back completely in a single Undo step.
- [ ] **Consecutive identical announcements:** Pressing `Escape` twice on unchanged cells (or copying the same cell twice) re-announces reliably via clear-and-delay.
- [ ] **Assistive-tech smoke pass:** Verify with **NVDA + Chrome**, **VoiceOver + Safari**, and **JAWS + Chrome/Edge** — confirming no double-speaking on Edit entry, clean row/column announcement during Arrows, and complete batch-paste summary delivery.
