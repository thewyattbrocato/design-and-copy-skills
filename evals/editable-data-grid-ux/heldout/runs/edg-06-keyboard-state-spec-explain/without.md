# Loomwork Studio — Inline-Editable SKU Pricing Grid Behavioral Specification

> Scope: Pure behavioral, DOM/ARIA, state-machine, selection, clipboard, and screen-reader contract. No framework code or visual styling tokens are prescribed.

---

## Baseline Conventions

| Concept | Contract |
| :--- | :--- |
| **Coordinate space** | Logical body cells are 0-based: `row ∈ [0, R−1]`, `col ∈ [0, C−1]`. Header row sits above body row `0`. In ARIA, header row is `aria-rowindex="1"`, body row `r` is `aria-rowindex="r + 2"`, and column `c` is `aria-colindex="c + 1"`. |
| **Focus model** | **Roving `tabindex`** (not `aria-activedescendant`), because inline editing mounts a real focusable control inside the active cell. |
| **Editor input types** | Single-line numeric/currency fields use `<input type="text" inputmode="decimal">` — **never** `<input type="number">`, which lets `ArrowUp`/`ArrowDown` silently mutate prices. |
| **Validation policy** | **In-grid transitions** (`Enter`, `Tab`, `Shift+Tab`, `ArrowUp`/`ArrowDown` commit, clicking another cell) enforce a **strict commit gate**: an invalid draft cannot overwrite the committed value; the cell stays in Edit mode with its error surfaced until fixed or cancelled (`Escape`). **External blur** (focus leaving the grid container entirely) commits if valid and auto-reverts if invalid, preventing focus traps. **Pre-existing / server-flagged / required-empty cells** may rest in Navigation mode with `aria-invalid="true"`. |
| **Undo granularity** | Each committed single-cell edit, multi-cell `Delete`/`Backspace` clear, and batch paste pushes **one atomic undo entry**. |
| **IME guard** | Ignore all grid navigation, commit, and cancel key transitions while `isComposing === true` (or `keyCode === 229`). |
| **Non-goals (v1)** | Non-contiguous multi-range selection (`Ctrl/Cmd+Click`), formula evaluation / Excel "Point" mode, range tiling on paste, and auto-appending rows/columns on paste overflow. |

---

## 1. Semantic DOM & ARIA Structure

Whether implemented with native `<table>` elements (`<thead>`, `<tbody>`, `<tr>`, `<th>`, `<td>`) or CSS-grid `<div>` elements, the rendered accessibility tree must expose the exact role and attribute contract below.

### Structural Schematic (Attributes Only)

```html
<p id="pricing-grid-hint" class="sr-only">
  Arrow keys navigate. Enter, F2, or typing edits. Shift+Arrow selects a range.
  Escape cancels. Tab leaves the grid.
</p>

<!-- Live region MUST be a sibling outside role="grid" -->
<div id="pricing-grid-status"
     role="status"
     aria-live="polite"
     aria-atomic="true"
     class="sr-only"></div>

<div role="grid"
     aria-labelledby="pricing-grid-title"
     aria-describedby="pricing-grid-hint"
     aria-multiselectable="true"
     aria-rowcount="101"    <!-- Header row (1) + total body rows (100) -->
     aria-colcount="6">

  <div role="rowgroup">
    <div role="row" aria-rowindex="1">
      <div role="columnheader" aria-colindex="1" tabindex="-1" aria-sort="ascending">SKU</div>
      <div role="columnheader" aria-colindex="2" tabindex="-1" aria-sort="none">Unit Price</div>
      <div role="columnheader" aria-colindex="3" tabindex="-1">Margin %</div>
    </div>
  </div>

  <div role="rowgroup">
    <div role="row" aria-rowindex="2">
      <!-- Row header: read-only, selectable, copyable -->
      <div role="rowheader"
           aria-colindex="1"
           aria-readonly="true"
           aria-selected="false"
           tabindex="-1">SKU-1042</div>

      <!-- Active, editable, selected, valid cell (single tab stop) -->
      <div role="gridcell"
           aria-colindex="2"
           aria-readonly="false"
           aria-selected="true"
           tabindex="0"
           data-active="true">$24.50</div>

      <!-- Read-only calculated cell -->
      <div role="gridcell"
           aria-colindex="3"
           aria-readonly="true"
           aria-selected="false"
           tabindex="-1">42.0%</div>
    </div>

    <div role="row" aria-rowindex="3">
      <div role="rowheader" aria-colindex="1" aria-readonly="true" aria-selected="false" tabindex="-1">SKU-1043</div>

      <!-- Invalid resting cell (e.g., server-rejected or required-empty after clear) -->
      <div role="gridcell"
           aria-colindex="2"
           aria-readonly="false"
           aria-selected="false"
           aria-invalid="true"
           aria-errormessage="err-r1-c1"
           tabindex="-1">
        <span>—</span>
        <span id="err-r1-c1" class="cell-error-text">Unit price must be at least $0.01.</span>
      </div>
      ...
    </div>
  </div>
</div>
```

*(If using native `<table>`, retain semantic `<th>` with `scope="col"` / `scope="row"` and `<td>`, mirroring the ARIA attributes above.)*

### Element-by-Element Contract

1. **Grid Container (`role="grid"`)**
   - Required accessible name via `aria-labelledby` or `aria-label`.
   - `aria-describedby` points to a concise, visually hidden static usage hint (keeps keyboard instructions out of live-region announcements).
   - `aria-multiselectable="true"` is **required** so assistive tech permits multiple `aria-selected="true"` cells.
   - `aria-rowcount` includes the header row (`totalBodyRows + 1`). Both `aria-rowcount` and `aria-colcount` are mandatory if rows or columns are virtualized.
   - Omit `aria-readonly` (or set `"false"`) on the grid root because editable cells exist.

2. **Single Tab Stop (Roving `tabindex`)**
   - In **Navigation mode**, **exactly one** cell inside the grid holds `tabindex="0"` (the `activeCell`). Every other `columnheader`, `rowheader`, and `gridcell` holds `tabindex="-1"`.
   - Any interactive child inside a non-editing cell (sort button, tooltip trigger, row action menu) must hold `tabindex="-1"` in Navigation mode so `Tab` never walks through nested controls.
   - On first visit to the grid, `tabindex="0"` defaults to body cell `(0, 0)` (or the first editable column if desired — keep consistent and never land on the header row). On subsequent entries, focus returns to the last `activeCell` (`anchor`).
   - **Virtualization invariant:** keep the `activeCell` mounted or immediately remount and restore focus when scrolling back; track focus and selection by logical coordinates / stable row IDs, never DOM node references.

3. **Headers**
   - **Column headers (`role="columnheader"`):** `aria-colindex` set (1-based); `scope="col"` on `<th>`. Omit `aria-selected` (column selection is out of scope). If sortable, set `aria-sort="ascending" | "descending" | "none"` on the header cell; if interactive, headers are reached by pressing `ArrowUp` from body row `0` (not extra `Tab` stops).
   - **Row headers (`role="rowheader"`):** Assign to the SKU identifier column (`col = 0`) so screen readers announce row identity while moving horizontally across pricing columns. Set `aria-colindex="1"`, `scope="row"` on `<th>`, and `aria-readonly="true"` (unless SKU names are editable). Row headers remain focusable, selectable, and copyable.

4. **Read-Only Cells**
   - Explicitly set `aria-readonly="true"` on every non-editable cell (`rowheader`, calculated margins, locked SKUs, timestamps). Set `aria-readonly="false"` on editable `gridcell`s.
   - **Never** use `aria-disabled="true"` for read-only cells — users must still be able to focus, read, select, and copy them.
   - Dynamic lock changes (e.g., row approval status changes) flip `aria-readonly` synchronously and pair visual lock iconography (`aria-hidden="true"`) with the semantic attribute.

5. **Selected Cells**
   - Data cells (`rowheader` and `gridcell`) set `aria-selected="true"` when inside the active selection rectangle and `aria-selected="false"` when outside it.
   - Keep **active focus** (`tabindex="0"`, `data-active="true"`) visually distinct from **selection fill** (e.g., perimeter outline + subtle fill for the range; high-contrast focus ring strictly on the active cell).
   - Use real CSS `outline` / `border` (not translucent background fills alone) so active cell and selection boundaries remain distinguishable under `forced-colors: active`.

6. **Invalid Cells**
   - **In Navigation mode:** set `aria-invalid="true"` and `aria-errormessage="<error-id>"` directly on the `role="gridcell"`.
   - **In Cell Edit mode:** set `aria-invalid="true"` and `aria-errormessage="<error-id>"` directly on the focused `<input>` (do not duplicate the same error on both wrapper and input simultaneously, or AT may double-read).
   - The referenced error element (`<error-id>`) **must** exist in the DOM and **must not** have `display: none`, `visibility: hidden`, or `aria-hidden="true"` (it may be rendered visibly below/beside the cell, in a focused error popover, or as visually hidden text until focused).
   - **AT compatibility caveat:** `aria-errormessage` support varies across older VoiceOver/JAWS/browser pairings. Test against the target AT matrix; if an older pairing ignores `aria-errormessage`, fall back to appending `<error-id>` to `aria-describedby` **instead of** (not alongside) `aria-errormessage` to avoid double announcement.
   - Pair `aria-invalid="true"` with a non-color visual cue (e.g., icon/glyph) and actionable wording (state what is wrong and the valid bound, e.g., `"Unit price must be at least $0.01."`). Clear `aria-invalid` and detach `aria-errormessage` immediately once the cell becomes valid.

---

## 2. Mode State Machine: Navigation ↔ Cell Edit

### State Variables

| Variable | Type / Shape | Notes |
| :--- | :--- | :--- |
| `mode` | `"navigation" \| "edit"` | Exactly one mode active at any time. |
| `activeCell` | `{ row, col }` | Always equals `selection.anchor` and holds `tabindex="0"` in Navigation mode. |
| `selection` | `{ anchor, extent }` | Single contiguous rectangle. In resting single-cell state, `anchor === extent`. |
| `editSession` | `null \| { cell, entryMethod, initialValue, initialInvalidState, draftValue, caretPolicy }` | Non-null iff `mode === "edit"`. `entryMethod ∈ { "full", "replace" }`. `initialValue` stores raw unformatted editable text (e.g., `"24.50"`, stripped of `$` / `,`). |
| `copyHighlight` | `null \| Rect` | Optional visual indicator from last `Copy`, cleared on `Escape` or mutation. |

### Exact Transition Matrix

| Input / Event | When in **Navigation Mode** | When in **Cell Edit Mode** |
| :--- | :--- | :--- |
| **`Enter`** | • **Editable cell:** Collapse selection to `activeCell`. Transition **`navigation → edit`**, `entryMethod = "full"`, `caretPolicy = "select-all"`. Mount & focus `<input>` with raw `initialValue`.<br>• **Read-only cell:** Stay in `navigation`; leave selection intact; announce read-only.<br>• **Interactive column header:** Trigger sort/action; stay in `navigation`; announce updated sort state. | • **Validate `draftValue`.**<br>• If **unchanged & valid:** transition **`edit → navigation`**, no save/dirty mark; move down 1 row (clamped at `R−1`).<br>• If **changed & valid:** commit, clear `aria-invalid`, push 1 undo entry, transition **`edit → navigation`**, move `activeCell` down 1 row (clamped at `R−1`), collapse selection to new cell.<br>• If **invalid:** reject commit, **stay in `edit`**, keep focus in `<input>`, set `aria-invalid="true"` + `aria-errormessage`, announce error.<br>• *(`Shift+Enter` behaves identically but moves **up** 1 row, clamped at `0`.)* |
| **`F2`** | • **Editable cell:** Collapse selection to `activeCell`. Transition **`navigation → edit`**, `entryMethod = "full"`, `caretPolicy = "end"` (caret at end, no selection highlight — for surgical edits).<br>• **Read-only cell:** Stay in `navigation`; announce read-only. | • **No-op.** Remain in `edit`; preserve `draftValue`, caret, and selection. *(No hidden Excel Point-mode toggle.)* |
| **Printable character** *(see gating rules below)* | • **Editable cell (accepted char):** Collapse selection to `activeCell`. Transition **`navigation → edit`**, `entryMethod = "replace"`, `draftValue = typedChar`, `caretPolicy = "after-inserted-char"`. Keep `initialValue` for `Escape` rollback. **Triggering character must not be swallowed during focus handoff.**<br>• **Editable cell (rejected char for numeric field):** Stay in `navigation`; do not erase cell value.<br>• **Read-only cell:** Stay in `navigation`; announce read-only (throttled on rapid repeat). | • Native text entry at current caret (or replacing highlighted substring). Stay in `edit`. |
| **Double-click** | • **Target is editable cell:** Move `activeCell` to target, collapse selection to target, transition **`navigation → edit`**, `entryMethod = "full"`. `caretPolicy = "select-all"` for numeric/currency cells (avoids partial word-split like `.50`), `"end"` (or click offset) for free-text cells.<br>• **Target is read-only cell:** Move `activeCell` to target, collapse selection, stay in `navigation`; announce read-only. | • **Same cell (inside editor):** Native browser word/text selection. Stay in `edit`; do **not** reset `initialValue`.<br>• **Different cell:** Run commit gate on current `editSession`. If **invalid**, block switch and stay in `edit` with error. If **valid**, commit, then apply Navigation-mode double-click rules to target cell. |
| **`Arrow` keys** *(no `Shift`)* | • Move `activeCell` by 1 cell from **`anchor`** in arrow direction; **no wrapping** (clamp at edges).<br>• If `ArrowUp` from row `0` and column headers are interactive, enter header row; otherwise clamp at row `0`.<br>• Collapse any multi-cell range (`anchor = extent = newActiveCell`).<br>• Scroll `newActiveCell` into view (accounting for sticky headers). Stay in `navigation`. | • **`ArrowLeft` / `ArrowRight`:** Native caret movement inside editor (even at index `0` or end). **Never** exit `edit`.<br>• **`ArrowUp` / `ArrowDown` (single-line inputs):** Run commit gate. If **valid**, commit, transition **`edit → navigation`**, move 1 row up/down (clamped), collapse selection. If **invalid**, stay in `edit` with error.<br>• **`ArrowUp` / `ArrowDown` (multi-line `<textarea>` or `<select>`):** Native line/option navigation. Stay in `edit`. |
| **`Tab` / `Shift+Tab`** | • **Single tab stop contract:** Exit the grid immediately to the next (`Tab`) or previous (`Shift+Tab`) focusable element in page tab order. Remember `activeCell` (`tabindex="0"`) and preserve logical selection (see Section 3). | • Intercept default browser tabbing. Run commit gate.<br>• If **invalid:** stay in `edit`, surface error, keep focus in `<input>`.<br>• If **valid:** commit, transition **`edit → navigation`**, advance 1 cell right (`Tab`, wrapping `(r, C−1) → (r+1, 0)`) or left (`Shift+Tab`, wrapping `(r, 0) → (r−1, C−1)`). Collapse selection to new cell.<br>• At grid corners (`(R−1, C−1)` for `Tab` or `(0, 0)` for `Shift+Tab`): commit, return to **`navigation`**, remain on that boundary cell (a second `Tab`/`Shift+Tab` exits the grid). |
| **`Escape`** | • If **multi-cell range** (`anchor ≠ extent`): collapse selection to 1×1 `activeCell`, **stop propagation**, announce clearance.<br>• Else if **`copyHighlight` active:** clear `copyHighlight`, **stop propagation**, announce clearance.<br>• Else (1×1 clean cell): **no-op and let event bubble** so enclosing modals/drawers can close. | • Discard `draftValue`. Restore original cell display value **and** `initialInvalidState` (clears `aria-invalid` if the edit introduced the error; preserves it if pre-existing).<br>• Zero save/dirty mutation. Transition **`edit → navigation`**. Return focus synchronously to cell wrapper (`tabindex="0"`).<br>• **`preventDefault` + `stopPropagation`** (must not close parent modal). Announce cancellation. |
| **`Delete` / `Backspace`** | • Operate on **all cells in `selection`**. Clear every **editable** cell to empty; **skip read-only cells** silently (do not abort batch).<br>• If all selected cells are read-only: no mutation; announce read-only.<br>• If clearing a required field leaves it invalid, mark `aria-invalid="true"` + `aria-errormessage`.<br>• Push **1 atomic undo entry**. Stay in `navigation`; keep `selection` intact.<br>• Announce batch clear summary. *(Both keys behave identically because macOS laptops emit `"Backspace"` for the physical `delete` key.)* | • Native forward/backward character or highlighted-substring deletion inside the editor. Stay in `edit`. |

### Additional Behavioral Notes

- **Printable-character gating (Navigation mode):** Accept only `event.key.length === 1` with `key !== " "` and no `Ctrl`, `Meta`, or `Alt` modifiers (allow `AltGraph` for international keyboards).
  - *Free-text cells* (e.g., Notes, Promo Tag): accept all matching printable characters.
  - *Numeric/currency cells* (e.g., Unit Price, Wholesale, Discount %): accept digits `0–9`, locale decimal/grouping separators (`.`, `,`), and leading `-`, preventing accidental wipes from stray letter keys (like `j`/`k` or `c` without `Ctrl`).
- **Single-click on another cell while in Edit mode:** Same commit gate as double-clicking another cell (valid → commit and move to clicked cell in `navigation`; invalid → stay in `edit` with error).
- **Focus transition & rapid keystrokes:** Keep the mounted `<input>` focused synchronously inside the triggering user-gesture handler where possible so keystrokes typed immediately after `Enter`, `F2`, or a printable starter character are never dropped or reordered.
- **Unchanged commit hygiene:** Exiting Edit mode when `draftValue` normalizes equal to `initialValue` must **not** trigger a dirty flag, network request, or `"Saved"` announcement.
- **External blur while in Edit mode:** Clicking outside the grid container (e.g., toolbar button, page header) or switching browser tabs commits `draftValue` if valid, or discards and restores `initialValue` + `initialInvalidState` if invalid (with polite announcement), leaving the grid in `navigation` mode.
- **Optional rapid row-entry note:** The default contract returns to `navigation` on `Tab` in Edit mode so users never jump unexpectedly into editing across read-only columns. If product teams later add an explicit "Rapid Entry" preference, `Tab` may auto-enter `edit` on the next *editable* cell using the same validation and boundary rules.

---

## 3. Contiguous Range Selection (`Shift+Arrow`), Leaving the Grid, & Pasting

### Selection Geometry & Expansion Rules

- **Anchor vs. Extent:**
  - `anchor` is **fixed** where range selection began and **keeps DOM focus (`tabindex="0"`)** for the entire `Shift+Arrow` sequence. Moving focus onto `extent` would corrupt opposite-direction shrinking and is forbidden.
  - `extent` is the moving corner updated by `Shift+Arrow`; **scroll `extent` into view** on each step while keeping `anchor` focused.
- **Normalized rectangle:**
  - `minRow = min(anchor.row, extent.row)`, `maxRow = max(anchor.row, extent.row)`
  - `minCol = min(anchor.col, extent.col)`, `maxCol = max(anchor.col, extent.col)`
  - Dimensions: `rows = maxRow − minRow + 1`, `cols = maxCol − minCol + 1`.
- **Shrinking & flipping:**
  - Pressing `Shift+Arrow` opposite the expansion direction **shrinks** `extent` back toward `anchor`, and continuing past `anchor` **flips** the rectangle across `anchor` onto the opposite side. Returning `extent` onto `anchor` produces a 1×1 selection.
- **Clamping:** Clamp `extent` strictly to body data cells (`row ∈ [0, R−1]`, `col ∈ [0, C−1]`). `Shift+ArrowUp` from body row `0` **never** selects column headers.
- **Read-only cells inside ranges:** Read-only cells (including SKU `rowheader` cells) **are included** in the rectangle to preserve contiguous geometry. Copy includes them; `Delete`/`Backspace` and Paste skip them.
- **In Cell Edit mode:** `Shift+ArrowLeft`/`Shift+ArrowRight` perform **native text selection inside the `<input>`** and never start or mutate grid range selection. (`Shift+ArrowUp`/`Shift+ArrowDown` defer to native input behavior.)
- **Pointer parity (`Shift+Click`):** Plain click resets `anchor = extent = clickedCell`. `Shift+Click` preserves `anchor` and sets `extent = clickedCell` (clamped to body cells).
- **Logical storage:** Reflect `aria-selected="true"` from the normalized rectangle as virtualized rows/columns mount. Do not maintain sets of DOM element references.

### Copy (`Ctrl/Cmd+C`)

- **In Cell Edit mode:** Native copy of highlighted text inside `<input>`. No grid announcement.
- **In Navigation mode:** Serialize normalized `[minRow..maxRow, minCol..maxCol]` as `text/plain` **TSV** (`\t` column delimiter, `\n` row delimiter). Quote any cell containing `\t`, `\r`, `\n`, or `"` (doubling inner `"`). Include **read-only cells** (e.g., SKU identifiers) so pasted blocks preserve column alignment. Set `copyHighlight` to the copied rectangle (visual cue only) and emit the polite Copy announcement (Section 4). Emit a failure announcement if clipboard write fails.

### Leaving & Returning to the Grid

| Scenario | Selection & Focus Behavior | Visual & ARIA State |
| :--- | :--- | :--- |
| **`Tab` / `Shift+Tab` from Navigation mode, or clicking an external toolbar control (e.g., Bulk Adjust, Export), or window blur** | **Preserve** `selection` (`anchor`, `extent`) and `activeCell`. Do **not** clear selection on blur — users need to select a SKU range and then activate external actions targeting that selection. | Keep `tabindex="0"` on `anchor` and logical `aria-selected="true"` on the range. Switch range styling to a **muted inactive state** (e.g., `data-grid-focused="false"`). |
| **Returning via `Tab`, `Shift+Tab`, or restoring focus programmatically** | Focus lands directly on `anchor`. Preserved range stays active until the user presses plain `Arrow`, clicks a cell, presses `Escape`, or starts editing. | Restore full active focus ring and active range highlight (`data-grid-focused="true"`). |
| **Clicking a cell directly from outside the grid** | Move `anchor = extent = clickedCell`, replacing prior range (unless `Shift+Click`, which keeps `anchor`). | Active focus + 1×1 selection (or expanded range for `Shift+Click`). |
| **Leaving while in Cell Edit mode** | Commit if valid; discard/revert if invalid (see Section 2). Leave `anchor = extent = activeCell` in Navigation mode. | Restore Navigation-mode cell attributes; announce discard if invalid draft was reverted. |
| **Sort / filter / row deletion invalidating selection** | Resolve `anchor`/`extent` using **stable row IDs**, not numeric indices. If any anchor row is filtered out or deleted, collapse selection to a 1×1 cell on the nearest surviving row (or `(0, 0)` if non-empty; clear selection if empty). | Update `aria-rowcount` / `aria-rowindex` and `aria-selected` synchronously. |

### Pasting (`Ctrl/Cmd+V`)

- **In Cell Edit mode:** Native browser paste into the focused editor (strip line breaks on single-line inputs). Grid batch-paste logic does **not** run.
- **In Navigation mode:**
  1. **Parse `text/plain` clipboard:** Normalize `\r\n` and `\r` to `\n`. Strip **exactly one** trailing `\n` if present (Excel/Sheets append a trailing newline). Parse quoted TSV fields into a `clipRows × clipCols` matrix. If empty/whitespace-only, perform no mutation and emit empty-clipboard announcement.
  2. **Target rectangle resolution:**

     | Clipboard Size | Selection Size | Behavior |
     | :--- | :--- | :--- |
     | `1 × 1` | `1 × 1` | Paste into `(minRow, minCol)`. |
     | `1 × 1` | `M × N` (multi-cell) | **Broadcast fill** the single value into every editable cell inside `[minRow..maxRow, minCol..maxCol]`. Preserve the `M × N` selection. |
     | `clipRows × clipCols` | Any (`1 × 1` or `M × N`) | Anchor top-left at **`(minRow, minCol)`** (top-left of normalized selection — **not** `anchor` if selection was expanded up/left). Apply exact `clipRows × clipCols` footprint. **No tiling in v1.** |
     | Footprint exceeds `R` or `C` | Any | **Clip to `[minRow..R−1, minCol..C−1]`.** Do **not** auto-append rows or columns. Count clipped cells as `skippedOutOfBounds`. |

  3. **Partial-apply per-cell rules:**
     - **Read-only cell:** Skip; preserve existing value. Increment `skippedReadOnly`.
     - **Out-of-bounds cell:** Clip/ignore. Increment `skippedOutOfBounds`.
     - **Editable cell, passes parse & validation:** Write canonical formatted value; clear any prior `aria-invalid` / `aria-errormessage`. Increment `updated`.
     - **Editable cell, fails parse or validation:** **Reject and preserve the existing cell value** (protects live pricing data from accidental overwrites like `"N/A"`). Increment `rejectedInvalid` and record cell reference + reason in a non-blocking, inspectable error notice if `rejectedInvalid > 0`. *(Design trade-off note: if the team instead prefers staging invalid pasted values as unpersisted client-side drafts marked `aria-invalid="true"`, keep the same summary counts and block saving those cells until resolved.)*
  4. **Post-paste state & undo:**
     - Move `selection` to the in-bounds applied rectangle (or keep `M × N` for broadcast fill), placing `anchor` / DOM focus (`tabindex="0"`) at `(minRow, minCol)` so the user immediately sees the affected area.
     - Push **one atomic undo entry** covering all `updated` cells (single `Ctrl/Cmd+Z` reverts the entire batch).
     - Clear `copyHighlight` if it overlapped or as desired (optional; clearing on mutation keeps UI clean).
     - Emit **exactly one** polite batch-paste summary announcement (Section 4). **Never** announce per cell.

---

## 4. Screen-Reader Polite Live-Region Announcements

### Delivery Contract

- **Element:** One visually hidden sibling outside `role="grid"`: `role="status" aria-live="polite" aria-atomic="true"`. Never nest live regions inside `role="row"` or `role="gridcell"`, and never use `aria-live="assertive"` for routine transitions, cancellations, copies, or paste summaries.
- **Duplicate suppression workaround:** When emitting the exact same string twice consecutively (e.g., copying the same cell or hitting `Enter` twice on a read-only cell), clear the live-region text node first and populate the message on the next frame/tick so screen readers re-announce it.
- **Avoid double-reading with focus:** Do not repeat the destination cell's full contents when DOM focus moves to another cell on commit (`Enter`, `Tab`, `ArrowUp`/`ArrowDown`) — keep the live message focused on the **outcome** (`"Saved ..."`) and let focus announce the newly focused cell. On `Edit` entry, test against your target AT matrix: if the `<input>` label + value already announces automatically, shorten the entry message to avoid reading the value twice.
- **Natural phrasing:** Use correct singular/plural (`"1 cell"` vs `"12 cells"`, `"1 row"` vs `"4 rows"`), formatted display values (`"$24.50"`, `"empty"` instead of blank), and **omit zero-count clauses** in batch summaries.
- **No instruction spam:** Do not repeat keyboard hints inside live-region messages (hints live once in `aria-describedby` on the grid root).
- **Rapid-repeat throttling:** Coalesce or throttle repeated read-only announcements if a user holds a key down in Navigation mode.

### Announcement Catalog

#### A. Mode Transitions

| Event | Template | Concrete Example |
| :--- | :--- | :--- |
| Enter Edit (`Enter`, `F2`, double-click) | `Editing <Column>, <Row>. Value: <formattedValue>.` *(use `empty` if blank)* | `"Editing Unit Price, SKU-1042. Value: $24.50."` |
| Enter Edit (printable char replace) | `Editing <Column>, <Row>. Replaced with <typedChar>.` | `"Editing Unit Price, SKU-1042. Replaced with 9."` |
| Exit Edit — valid & changed | `Saved <Column>, <Row>: <newValue>.` | `"Saved Unit Price, SKU-1042: $26.00."` |
| Exit Edit — valid & unchanged | `No changes. Navigation mode.` | `"No changes. Navigation mode."` |
| Edit blocked — read-only cell | `<Column> is read-only. Navigation mode.` | `"Margin % is read-only. Navigation mode."` |
| Commit blocked — invalid draft | `Cannot save <Column>, <Row>. <errorMessage>` | `"Cannot save Unit Price, SKU-1042. Unit price must be at least $0.01."` |

#### B. Cancellations

| Event | Template | Concrete Example |
| :--- | :--- | :--- |
| `Escape` in Edit mode (draft modified) | `Edit cancelled. Restored <Column>, <Row> to <initialValue>.` | `"Edit cancelled. Restored Unit Price, SKU-1042 to $24.50."` |
| `Escape` in Edit mode (draft unchanged) | `Edit cancelled. Navigation mode.` | `"Edit cancelled. Navigation mode."` |
| External blur discarded invalid draft | `Invalid edit discarded. Restored <Column>, <Row> to <initialValue>.` | `"Invalid edit discarded. Restored Unit Price, SKU-1042 to $24.50."` |
| `Escape` in Navigation mode (range selected) | `Selection cleared. Active cell: <Column>, <Row>.` | `"Selection cleared. Active cell: Unit Price, SKU-1042."` |
| `Escape` in Navigation mode (copy highlight only) | `Copy highlight cleared.` | `"Copy highlight cleared."` |

#### C. Copy

| Event | Template | Concrete Example |
| :--- | :--- | :--- |
| Copy single cell (`1 × 1`) | `Copied <Column>, <Row>: <formattedValue>.` | `"Copied Unit Price, SKU-1042: $24.50."` |
| Copy multi-cell range (`R × C`) | `Copied <count> cell(s) (<R> row(s) by <C> column(s)).` | `"Copied 12 cells (4 rows by 3 columns)."` |
| Copy failed (clipboard error/denied) | `Copy failed. Clipboard access unavailable.` | `"Copy failed. Clipboard access unavailable."` |

#### D. Batch-Paste Summaries *(plus related `Delete`/`Backspace` clear)*

Assemble partial-apply summaries dynamically from **non-zero** clauses only:

- Base: `Pasted <updated> cell(s).` (or `No cells updated.` when `updated === 0`)
- Append if `skippedReadOnly > 0`: `<skippedReadOnly> read-only skipped.`
- Append if `rejectedInvalid > 0`: `<rejectedInvalid> invalid value(s) rejected.`
- Append if `skippedOutOfBounds > 0`: `<skippedOutOfBounds> outside grid ignored.`

| Event | Concrete Example |
| :--- | :--- |
| Paste single cell (`1 × 1 → 1 × 1`) | `"Pasted into Unit Price, SKU-1042: $29.00."` |
| Paste batch — all updated | `"Pasted 12 cells."` |
| Paste batch — mixed exceptions | `"Pasted 8 cells. 2 read-only skipped. 2 invalid values rejected."` |
| Paste batch — clipped at grid edge | `"Pasted 6 cells. 3 outside grid ignored."` |
| Paste batch — all read-only | `"No cells updated. 4 read-only skipped."` |
| Paste — empty/whitespace clipboard | `"Nothing pasted. Clipboard is empty."` |
| `Delete`/`Backspace` clear (Navigation) | `"Cleared 6 cells. 2 read-only skipped."` *(or `"All selected cells are read-only."`)* |

> **Rejected-cell details:** Do **not** stream individual rejected SKU errors through the live region on large pastes. Pair `rejectedInvalid > 0` with a compact, keyboard-reachable error summary banner/popover so users can inspect every failed cell coordinate and reason on demand.

---

## Acceptance Verification Checklist

1. **Tab-stop audit:** Pressing `Tab` from before the grid lands on exactly one cell; pressing `Tab` again in Navigation mode exits immediately to the element after the grid.
2. **IME & Mac `delete` check:** CJK composition `Enter`/`Escape` does not commit/cancel prematurely; macOS `Backspace` clears editable selection and stays in Navigation mode.
3. **Modal isolation:** Pressing `Escape` inside an active Edit session or multi-cell selection does **not** close an enclosing dialog; a subsequent `Escape` on a clean 1×1 cell **does**.
4. **Numeric Arrow safety:** Holding `ArrowUp`/`ArrowDown` never increments/decrements a price value inside the input; `ArrowLeft`/`ArrowRight` in Edit mode never escapes the cell.
5. **Anchor stability:** Expanding `Shift+ArrowRight` ×2, shrinking `Shift+ArrowLeft` ×1, and flipping `Shift+ArrowLeft` ×2 keeps DOM focus on `anchor` while scrolling `extent` into view.
6. **Paste integrity:** Pasting a `3×2` Excel block with a trailing newline onto a mixed read-only/editable range with one invalid value and one overflow row updates valid editable cells, preserves prior values on invalid/read-only cells, emits **one** polite summary announcement, and reverts completely on a single Undo.
7. **Screen-reader matrix:** Verify in NVDA+Chrome/Firefox, JAWS+Chrome, and VoiceOver+Safari for double-read avoidance on Edit entry, `aria-errormessage` fallback behavior, and duplicate-string re-announcements.
8. **Forced colors:** Active cell focus ring and selection range border remain visually distinguishable under `forced-colors: active`.
