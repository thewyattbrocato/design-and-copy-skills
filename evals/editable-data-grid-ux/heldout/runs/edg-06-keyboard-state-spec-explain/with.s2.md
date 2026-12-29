# Behavioral Specification: Inline-Editable SKU Pricing Grid

This specification defines the keyboard, focus, ARIA, selection, clipboard, and live-region contract for Loomwork Studio’s inline-editable SKU pricing grid. It commits to one concrete default per edge case so engineers can implement and test directly against it.

- **Cell naming convention:** Identify cells by `<SKU> <Column Name>` (e.g., `SKU-1042 Unit Price`, `SKU-1042 Gross Margin`). Concrete SKU codes, column names, and numeric values below are **illustrative placeholder examples** for message templates, not Loomwork business figures.
- **Coordinate scope:** Roving keyboard focus covers all data cells (`<td role="gridcell">`), indexed `(row, col)` from `(0, 0)` to `(rowCount - 1, colCount - 1)`. Leading SKU row headers (`<th scope="row">`) supply accessible row identity without adding a separate read-only focus stop per row.

---

## 1. Semantic DOM & ARIA Structure

Layer grid widget roles over native HTML table semantics—never fake `<div>` rows or cells, and never reuse `role="grid"` on read-only reporting tables elsewhere in the product.

### Structural skeleton

```html
<!-- Persistent live region outside the table and any scrolling container -->
<div role="status" aria-live="polite" aria-atomic="true" id="sku-grid-announcer"></div>

<table role="grid" aria-multiselectable="true">
  <caption>SKU pricing grid — &lt;Catalog Scope&gt; (&lt;Currency&gt; per unit)</caption>

  <thead role="rowgroup">
    <tr role="row">
      <th scope="col" role="columnheader">SKU</th>
      <th scope="col" role="columnheader">Unit Price</th>
      <th scope="col" role="columnheader">Gross Margin (%)</th>
      <!-- ...additional columns... -->
    </tr>
  </thead>

  <tbody role="rowgroup">
    <tr role="row">
      <th scope="row" role="rowheader">SKU-1042</th>

      <!-- Active editable cell (Navigation mode) -->
      <td role="gridcell" tabindex="0" aria-selected="true">18.50</td>

      <!-- Read-only / calculated cell (still focusable in Navigation mode) -->
      <td role="gridcell" tabindex="-1" aria-selected="false" aria-readonly="true"
          aria-describedby="lock-note-1042-margin">
        34.2%
        <span id="lock-note-1042-margin" class="sr-only">Calculated, read-only</span>
      </td>
    </tr>

    <tr role="row">
      <th scope="row" role="rowheader">SKU-1045</th>

      <!-- Invalid cell -->
      <td role="gridcell" tabindex="-1" aria-selected="false"
          aria-invalid="true" aria-errormessage="err-1045-price">
        -4
      </td>
      <!-- ... -->
    </tr>
  </tbody>
</table>

<!-- Error copy referenced by aria-errormessage -->
<div id="err-1045-price">SKU-1045 Unit Price: enter 0 or greater</div>
```

*(Place the currency/unit scale once—in `<caption>` or in each column header—never duplicated across both or repeated inside every cell value. If row or column virtualization omits offscreen DOM nodes, add 1-indexed `aria-rowcount`, `aria-colcount`, `aria-rowindex`, and `aria-colindex` including header rows.)*

### Element & attribute contract

| Concern | Required DOM / ARIA contract |
| --- | --- |
| **Grid root** | `<table role="grid" aria-multiselectable="true">` with a visible `<caption>` stating title, scope, and unit/currency (do not rely on `aria-label` alone). |
| **Single tab stop** | Exactly **one** `<td role="gridcell">` carries `tabindex="0"` (the active `(focusRow, focusCol)` cell); every other `gridcell` carries `tabindex="-1"`. Users enter and leave the grid in one `Tab` / `Shift+Tab` press from Navigation mode. |
| **Zero dual focus** | Never mount focusable `<input>`, `<select>`, or `<button>` controls inside inactive cells. Mount the single active editor control only while that cell is in Edit mode; while editing, set the host `<td>` to `tabindex="-1"` so only the editor is tabbable/focused. |
| **Headers** | `<thead>` / `<tbody>` (and `<tfoot>` if a totals row is rendered) use `role="rowgroup"`; every `<tr>` uses `role="row"`; column headers use `<th scope="col" role="columnheader">`; leading row-identifier headers use `<th scope="row" role="rowheader">`. |
| **Read-only / calculated cells** | `<td role="gridcell" aria-readonly="true">`. Remain focusable in Navigation mode so arrow navigation and screen readers expose their value and formula/lock meaning. Pair with a non-color lock indicator and accessible note (e.g., padlock glyph plus `"Calculated, read-only"` or `"Locked"` text via `aria-describedby`). |
| **Selected cells** | `aria-selected="true"` on every cell inside the active selection; `aria-selected="false"` on all unselected cells (including all cells while focus is outside the grid). Pair with a non-color cue (e.g., distinct bounding indicator), never tint alone. |
| **Invalid cells** | `aria-invalid="true"` and `aria-errormessage="<id>"` pointing to concise, actionable error text naming `<SKU> <Column Name>` and the violated rule. (Keep `aria-describedby` pointing to the same `<id>` if supporting older screen-reader/browser combinations without `aria-errormessage`.) Pair with a non-color error marker (glyph/badge/text), never red tint alone. Remove both attributes as soon as the cell becomes valid or reverts to a valid state. |
| **Active editor (Edit mode only)** | Give the control an accessible name matching the cell (`aria-label="<SKU> <Column Name>"`). Mirror `aria-invalid` / `aria-errormessage` if editing an already-invalid cell. For numeric columns, use `<input type="text" inputmode="decimal">` (or `inputmode="numeric"` for integers) rather than `<input type="number">` to prevent scroll-wheel value changes and spinner clutter. |
| **Live region** | One persistent `<div role="status" aria-live="polite" aria-atomic="true">` mounted outside the `<table>` and outside any scrollable viewport. |

---

## 2. Mode State Transitions: Navigation Mode ↔ Cell Edit Mode

Navigation mode and Cell Edit mode are strictly mutually exclusive. **One** cell can be in Edit mode at a time.

### Global guards
- **IME composition:** While `event.isComposing` is `true` (CJK or dead-key composition), ignore all grid navigation, edit-entry, commit, and cancel handlers.
- **Formatting strip on edit:** Entering Edit mode on a formatted numeric cell loads the **raw unformatted value** (no currency symbols, thousands separators, or unit suffixes). Reapply display formatting when returning to Navigation mode.
- **Unified invalid-cell commit rule:** When committing a single-cell edit (`Enter`, `Tab`/`Shift+Tab`, or ordinary click-outside blur), validate against the column’s parser and rules:
  - **Valid:** store new value, remove `aria-invalid`/`aria-errormessage`, recalculate dependent derived cells, record 1 atomic undo entry if changed.
  - **Invalid:** store raw text as an invalid draft, set `aria-invalid="true"` and `aria-errormessage`, mark dependent calculated cells stale (excluded from recalculation until resolved), record 1 atomic undo entry (storing old value + old error state and new draft + new error state), complete the navigation step, and emit the polite error announcement.

### Exact transition matrix

| Trigger | Navigation mode — editable cell | Navigation mode — read-only cell (`aria-readonly="true"`) | Cell Edit mode (active editor focused) |
| --- | --- | --- | --- |
| **`Enter`** | Enter Edit mode. Load raw unformatted value, **select all text**, set host `<td>` `tabindex="-1"`, focus editor. Announce edit entry. | Stay in Navigation mode; no edit. Announce read-only block. | Commit draft (valid or invalid draft per rule above), unmount editor, exit to Navigation mode. Move `anchor` and `focus` down 1 row (stay on last row if already at bottom), set `tabindex="0"`, focus target `<td>`. Announce commit/error. |
| **`F2`** | Enter Edit mode. Load raw unformatted value, place **caret at end (no selection)**, set host `<td>` `tabindex="-1"`, focus editor. Announce edit entry. | Stay in Navigation mode; no edit. Announce read-only block. | No-op; remain in Edit mode with focus and caret unchanged. |
| **Printable character** (no `Ctrl`/`Cmd`/`Alt`) | Enter Edit mode (type-to-edit). Replace draft buffer with the typed character, place caret after it, set host `<td>` `tabindex="-1"`, focus editor. Announce edit entry. | Ignore keystroke; keep locked value intact. Announce read-only block. | Native character insertion at caret inside editor. |
| **Double-click** | Enter Edit mode. Load raw unformatted value, place caret at the click offset inside the text, set host `<td>` `tabindex="-1"`, focus editor. Announce edit entry. | Stay in Navigation mode; no edit. Announce read-only block. | Native word selection inside editor. |
| **`ArrowUp / Down / Left / Right`** | Move `anchor` and `focus` 1 step (clamped to grid bounds), collapse any multi-cell range, transfer `tabindex="0"`, focus target `<td>`. Do **not** emit a live-region announcement. | Same as editable cell (read-only cells are never skipped). | Native text caret movement inside editor; grid does not intercept. |
| **`Tab` / `Shift+Tab`** | Exit the grid in 1 press to next / previous focusable element outside the grid (see Section 3 for selection state). | Same — exit grid in 1 press. | Commit draft (valid or invalid draft), unmount editor, exit to Navigation mode. Advance right (`Tab`) or left (`Shift+Tab`) across cells, wrapping to first cell of next row / last cell of previous row at row edges (landing on read-only cells normally in Navigation mode). At bottom-right (`Tab`) or top-left (`Shift+Tab`), commit and remain on that cell in Navigation mode so the next `Tab` / `Shift+Tab` exits cleanly. |
| **`Escape`** | If a multi-cell range is selected, collapse selection to `focus` (`anchor = focus`). If already single-cell, no-op. | Same as editable cell. | **Cancel safely** (sequence below): discard draft, restore pre-edit value and pre-edit error state, unmount editor, return `tabindex="0"` and DOM focus synchronously to host `<td>`. Push no undo entry. Announce cancellation. |
| **`Delete` / `Backspace`** | Clear all editable cells in the active selection, skip read-only cells, validate cleared cells (flag required columns `aria-invalid="true"`), record **1 atomic undo entry**, announce cleared/skipped counts. | Make no change; push no undo entry. Announce read-only block (nothing cleared). | Native backward (`Backspace`) or forward (`Delete`) character deletion inside editor; stay in Edit mode. |
| **`Home` / `End`** *(and `Ctrl/Cmd+Home`/`End`)* | Jump `anchor` and `focus` to first / last cell in current row (or first / last cell of grid with `Ctrl`/`Cmd`); collapse range. | Same. | Native caret jump to start / end of input text. |
| **Single click on another `gridcell`** | Move `anchor` and `focus` to clicked cell; collapse range; focus clicked `<td>`. | Same. | Commit current draft via ordinary blur handler (`cancelling === false`), unmount editor, exit to Navigation mode, focus clicked `<td>` with `tabindex="0"`. |
| **Click outside grid widget** | Keep `tabindex="0"` on `focus`; clear selection (Section 3). | Same. | Commit current draft via ordinary blur handler (`cancelling === false`), unmount editor, exit to Navigation mode, keep `tabindex="0"` on that cell, clear selection (Section 3). |
| **`Ctrl/Cmd+Z` / `Ctrl/Cmd+Shift+Z` (`Ctrl+Y`)** | Undo / redo 1 atomic grid history entry (single edit, clear, or batch paste). Restore focus to transaction anchor. | Same. | Native input undo / redo within the current uncommitted draft buffer. |

### `Escape` blur-on-unmount race guard (mandatory sequence)

Unmounting or hiding an active `<input>` during `Escape` commonly triggers a synchronous `blur` event. Without a guard, `blur` commits the discarded draft or drops focus onto `document.body`. Implement this exact sequence:

1. Allocate a per-edit `cancelling` flag scoped to the editor session, initialized to `false` on Edit mode entry.
2. In the editor’s `keydown` handler for `Escape`:
   1. Call `preventDefault()` and `stopPropagation()`.
   2. Set `cancelling = true`.
   3. Discard the uncommitted draft buffer.
   4. Restore the host cell’s pre-edit raw value, display value, and pre-edit `aria-invalid` / `aria-errormessage` state (leaving dependent calculations unchanged).
   5. Unmount or hide the editor control.
   6. Synchronously set `tabindex="0"` on the host `<td>` and call `.focus()` on it.
   7. Emit the polite live-region cancellation announcement.
3. In the editor’s `blur` handler: check `if (cancelling) return;` as the very first statement before any validation, commit, or teardown logic. Reset `cancelling` to `false` only after teardown completes.
4. For ordinary blur (`cancelling === false`): validate once, commit once, push 1 atomic undo entry if changed, and exit Edit mode without overwriting a newly clicked `gridcell`’s `tabindex="0"`.

---

## 3. Contiguous Range Selection, Focus Exit, and Clipboard Behavior

### Two-coordinate selection model (`Shift+Arrow` and pointer drag)

- Maintain exactly two coordinates:
  - **`anchor = (anchorRow, anchorCol)`** — origin where the selection began.
  - **`focus = (focusRow, focusCol)`** — active roving cell carrying `tabindex="0"` and DOM focus.
- On initial mount, set `anchor = focus = (0, 0)`, `tabindex="0"` on `(0, 0)`, and `aria-selected="false"` on all other cells (`aria-selected="true"` on `(0, 0)` once the grid receives focus).
- **Selected set invariant:** Every cell inside the inclusive bounding rectangle `(min(anchorRow, focusRow)..max(anchorRow, focusRow), min(anchorCol, focusCol)..max(anchorCol, focusCol))` has `aria-selected="true"`; every cell outside has `aria-selected="false"`.
- **`Shift+ArrowUp / Down / Left / Right` (Navigation mode):**
  - Keep `anchor` fixed.
  - Move `focus` 1 step in the pressed direction, clamped to grid bounds `[0..rowCount-1, 0..colCount-1]`.
  - Transfer `tabindex="0"` and DOM focus to the new `focus` cell.
  - Recompute the inclusive bounding rectangle, updating `aria-selected` accordingly. Crossing back over `anchor` smoothly contracts and reverses the rectangle.
  - Read-only cells falling inside the rectangle remain selected (`aria-selected="true"`) so rectangular copies remain complete; mutating actions (`Delete`, `Paste`) skip them.
- **Pointer drag parity:** `pointerdown` on a `gridcell` (without `Shift`) sets `anchor = focus = targetCell`; `Shift+click` keeps `anchor` fixed and moves `focus = targetCell`; dragging updates only `focus` to the hovered `gridcell`.
- **Plain `Arrow` / `Home` / `End`:** Move both `anchor` and `focus` to the destination cell, collapsing any multi-cell range.
- **`Escape` in Navigation mode:** Collapse selection to `focus` (`anchor = focus`); do not change `tabindex="0"`.

### Leaving the grid

| Exit action | Roving `tabindex="0"` | Selection state | On return to grid |
| --- | --- | --- | --- |
| **`Tab` / `Shift+Tab` from Navigation mode** | Retained on last `(focusRow, focusCol)`. | Reset `anchor = focus`; set `aria-selected="false"` on **all** cells (including `(focusRow, focusCol)`) while focus is outside the grid. | Focus lands directly on `(focusRow, focusCol)` and sets `aria-selected="true"` on that single cell. |
| **Click outside the grid widget** | Retained on last `(focusRow, focusCol)`. *(If in Edit mode, ordinary blur commits first.)* | Same — reset `anchor = focus`; set `aria-selected="false"` on all cells. | Same — focus returns to `(focusRow, focusCol)` with `aria-selected="true"`. |
| **Click on a grid-owned toolbar control** (Copy, Undo, Redo) | Retained on `(focusRow, focusCol)`. | **Preserved** so the command acts on the selected range. After Copy, return focus to `(focusRow, focusCol)` with selection intact. | Selection remains unchanged. |

### Copy serialization (`Ctrl/Cmd+C` or toolbar Copy)

- Write **two MIME flavors** for the active selection rectangle:
  - `text/plain`: clean TSV (`\t` between columns, `\n` between rows) containing **raw unformatted values** for numeric columns (e.g., `18.5`, not `"$18.50"` or `"18.50 USD"`). Quote fields containing tabs, newlines, or double quotes using standard doubled-quote escaping.
  - `text/html`: minimal semantic `<table><tr><td>...</td></tr></table>` carrying display values without heavy layout wrappers.
- Include `aria-readonly="true"` cells in copy output without mutating them.
- Emit the copy-dimension announcement via the polite live region (Section 4).

### Paste behavior (bounded, non-destructive, exact accounting)

1. **Parse incoming payload:** Prefer `text/html` table cells (`<tr>` / `<td>` / `<th>`) when present; otherwise parse `text/plain` TSV (supporting `\r\n` and `\n`, quoted fields, and stripping a single trailing empty newline emitted by Excel/Sheets). Let the parsed matrix have dimensions `R × C`.
2. **Anchor without tiling:** Set `origin = (min(anchorRow, focusRow), min(anchorCol, focusCol))` (top-left of the active selection, or `focus` for a single cell). Map each parsed cell `(dr, dc)` to target `(originRow + dr, originCol + dc)` rightward and downward. **Do not tile** a `1 × 1` clipboard across a multi-cell selection.
3. **Evaluate all `R × C` incoming cells into exactly one mutually exclusive bucket:**
   - **`clipped`:** target coordinate falls past `rowCount - 1` or `colCount - 1`. Leave unapplied; never drop silently.
   - **`skipped locked`:** target cell is in bounds and carries `aria-readonly="true"`. Leave formula/derived value untouched.
   - **`flagged invalid`:** target cell is writable, fails column parsing or validation (strip unambiguous currency symbols, whitespace, and thousands separators on numeric columns; reject prose like `"N/A"` or `"TBD"` and out-of-range values). Store raw text as an invalid draft, set `aria-invalid="true"` and `aria-errormessage`, record `<SKU> <Column Name>`, and mark dependent calculated cells stale (excluded from recalculation until corrected).
   - **`applied` (valid):** target cell is writable and passes validation. Write the parsed value, remove any prior `aria-invalid` / `aria-errormessage`, and recalculate dependent derived cells.
   - **Exact reconciliation invariant:** `applied + flagged invalid + skipped locked + clipped === R × C`.
4. **Post-paste selection & affected-range marker:**
   - Collapse active selection to `origin`: set `anchor = focus = origin`, `tabindex="0"` and DOM focus on `origin`, `aria-selected="true"` on `origin` only, and `aria-selected="false"` on all other cells. (Reading order and `Shift+Arrow` resume predictably from the top-left of the paste.)
   - Separately maintain a transient **post-paste affected-range marker** covering the in-bounds footprint `(originRow..endRow, originCol..endCol)` so users can immediately inspect applied cells, untouched locked cells, and flagged errors. Clear this marker on the next navigation move, selection change, edit entry, undo, or summary dismiss.
5. **Atomic undo / redo:**
   - Wrap the entire paste in **one** history transaction storing `(coord, oldValue, oldErrorState, newValue, newErrorState)` for every modified writable cell (`applied + flagged invalid`). Never include skipped locked or clipped cells in the transaction.
   - One `Ctrl/Cmd+Z` (or Undo control) reverts the entire batch, restores previous values and error states, recalculates dependent cells, clears the transient affected-range marker, moves `anchor = focus` to `origin` with `tabindex="0"` and focus on `origin`, and emits the undo announcement.
   - Redo (`Ctrl/Cmd+Shift+Z` / `Ctrl+Y`) restores symmetrically; recording any new edit transaction clears the redo stack.
6. **Visible batch-paste summary banner:** Display a dismissible summary matching the live-region wording (omitting zero-count clauses on a clean paste), listing invalid cell coordinates (with a jump-to-first-error control), and exposing an inline **Undo paste** control. Keep Undo/Redo controls visibly enabled or disabled to reflect stack state, alongside a quiet pending/saved status cue.

---

## 4. Polite Live-Region Announcements

Mount **one** persistent, visually hidden `<div role="status" aria-live="polite" aria-atomic="true">` outside the `<table>` and outside any scrollable region. Use `polite` for every grid announcement (never `assertive` interruptions).

### Delivery rules
- **Zero routine navigation spam:** Do **not** write to the live region on `Arrow`, `Home`/`End`, or `Shift+Arrow` traversal—screen readers already announce cell coordinates, row/column headers, value, `aria-readonly`, `aria-invalid`, and `aria-selected` natively on focus change.
- **One message per keystroke:** When a single keystroke both commits and navigates (e.g., `Enter` committing an invalid draft and moving down 1 row), emit **one** message for the commit outcome so a later write never overwrites an error announcement in the same frame.
- **Repeat-message deduplication:** If the next announcement text is identical to the previous one (e.g., copying the same `3 × 2` range twice or hitting `Enter` twice on a read-only cell), clear the region briefly before writing the new string (or toggle an invisible trailing space/counter) so assistive technology re-announces the event.
- **Coordinate truncation cap:** When listing invalid cell coordinates in a batch-paste summary, name up to **3** `<SKU> <Column Name>` coordinates explicitly and summarize the remainder (e.g., `"...and 2 more"`). Never read dozens of coordinates aloud.
- **Clean-clause omission:** Omit any zero-count clause (`locked skipped`, `invalid`, `out of bounds ignored`) from clear, paste, and undo announcements. Use `"Updated"` rather than `"Saved"` unless server persistence has actually completed.

### Announcement catalog

| Event | Template | Example (illustrative placeholders) |
| --- | --- | --- |
| **Enter Edit mode (`Enter`, `F2`, double-click)** | `Editing <SKU> <Column>, current value <raw>[; Invalid: <rule>]` | `Editing SKU-1042 Unit Price, current value 18.5` |
| **Enter Edit mode (type-to-edit)** | `Editing <SKU> <Column>, replaced with <char>` | `Editing SKU-1042 Unit Price, replaced with 9` |
| **Blocked edit on read-only cell** | `<SKU> <Column> is read-only` | `SKU-1042 Gross Margin is read-only` |
| **Commit Edit mode (valid)** | `Updated <SKU> <Column> to <raw>` | `Updated SKU-1042 Unit Price to 21` |
| **Commit Edit mode (invalid)** | `<SKU> <Column> error: <constraint>` | `SKU-1042 Unit Price error: enter 0 or greater` |
| **Cancel Edit mode (`Escape`)** | `Edit cancelled on <SKU> <Column>; reverted to <raw>[; still invalid: <rule>]` | `Edit cancelled on SKU-1042 Unit Price; reverted to 18.5` |
| **`Delete` / `Backspace` — editable only** | `Cleared <N> cell(s)` | `Cleared 4 cells` |
| **`Delete` / `Backspace` — mixed w/ locked** | `Cleared <N> cell(s); <K> locked cell(s) skipped` | `Cleared 4 cells; 1 locked cell skipped` |
| **`Delete` / `Backspace` — locked only** | `<SKU> <Column> is read-only; no cells cleared` | `SKU-1042 Gross Margin is read-only; no cells cleared` |
| **Copy single cell** | `Copied 1 cell` | `Copied 1 cell` |
| **Copy range** | `Copied <R> row(s) by <C> column(s)` | `Copied 3 rows by 2 columns` |
| **Batch paste — clean** | `Pasted <A> cell(s)` | `Pasted 6 cells` |
| **Batch paste — mixed outcomes** | `Pasted <A> valid cell(s)[; <I> invalid in <coord list>][; <K> locked skipped][; <O> out of bounds ignored]` | `Pasted 7 valid cells; 2 invalid in SKU-1042 Unit Price, SKU-1045 Unit Price; 2 locked skipped; 1 out of bounds ignored` |
| **Batch paste — >3 invalid coordinates** | Name first 3 coordinates, then `and <I - 3> more` | `Pasted 4 valid cells; 5 invalid in SKU-1042 Unit Price, SKU-1045 Unit Price, SKU-1048 Unit Price, and 2 more` |
| **Undo / Redo single edit** | `Undid / Redid edit on <SKU> <Column>; reverted to / restored <raw>` | `Undid edit on SKU-1042 Unit Price; reverted to 18.5` |
| **Undo / Redo batch paste** | `Undid / Redid paste of <A + I> modified cell(s)` | `Undid paste of 9 modified cells` |

---

## Implementation Acceptance Checks

- [ ] `Tab` enters the grid onto exactly one `tabindex="0"` cell and exits cleanly in one press from Navigation mode; zero inactive cells contain focusable controls.
- [ ] `Enter`, `F2`, printable char, and double-click open the single editor with raw unformatted numeric values inside `<input type="text" inputmode="decimal">` and ignore all edit triggers on `aria-readonly="true"` cells.
- [ ] `Escape` in Edit mode never triggers a blur-commit, never drops focus to `document.body`, restores pre-edit value and error state, returns focus to the host `<td>`, and announces cancellation once.
- [ ] `Shift+Arrow` extends and contracts cleanly around a fixed `anchor`, keeping `aria-selected="true"` strictly on the inclusive bounding rectangle and leaving Edit mode text selection untouched.
- [ ] Leaving the grid via `Tab`/`Shift+Tab` or outside click clears `aria-selected` while retaining `tabindex="0"` at `(focusRow, focusCol)`; clicking grid-owned Copy/Undo/Redo toolbar controls preserves selection.
- [ ] Copy writes raw unformatted TSV plus minimal HTML; paste anchors at top-left without tiling, skips `aria-readonly` cells, flags invalid drafts with `aria-invalid="true"` + `aria-errormessage`, reconciles `applied + flagged invalid + skipped locked + clipped === R × C`, and reverts completely in one undo step.
- [ ] Polite live region announces edit entry, read-only blocks, cancellations, validation errors, copy dimensions, batch-paste summaries (capped at 3 error coordinates), and undo/redo without spamming routine arrow navigation.
