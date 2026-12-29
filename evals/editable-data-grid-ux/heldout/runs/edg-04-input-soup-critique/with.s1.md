For a 25 × 8 (200-cell) vendor-pricing grid, an inline-editable grid is the right pattern—don’t ship v1 with the current implementation, because two bugs actively corrupt pricing data and the DOM/focus model traps keyboard and screen-reader users across up to **400 Tab stops** (200 cell wrappers + 200 inner inputs).

Here are the six issues ranked worst-first (data integrity and accessibility blockers down to feedback gaps), with exact changes for each.

---

### 1. Critical — Data integrity: `Extended Cost` cells are editable and look identical to inputs
**Why it’s #1:** Users can silently overwrite formula results with typed literals (and any future paste will overwrite them too), corrupting vendor totals without any cue that the cell is derived.

**What to change:**
- Add `aria-readonly="true"` to every `Extended Cost` `<td role="gridcell">`.
- Keep those cells **focusable in Navigation mode** so screen readers can announce their value, while ignoring all edit triggers (`Enter`, `F2`, printable keys, double-click, `Delete`/`Backspace`, and clipboard paste targets).
- Differentiate `Extended Cost` visually **without color alone**: muted neutral-gray cell background (keeping text contrast ≥ 4.5:1), a subtle padlock icon or `"Calc"` / `"Locked"` badge in the column header, and a formula/detail bar above the grid showing the derivation (e.g., `"Read-only: calculated from [Qty] × [Unit Cost]"`).
- Right-align numeric values with `font-variant-numeric: tabular-nums` and show currency/unit once in the column header—not inside editable cells.

---

### 2. Critical — Data integrity & focus: `Escape` blurs the field and saves half-typed text
**Why it’s #2:** This breaks the universal cancel contract. Unmounting or blurring during `Escape` triggers a blur-to-save race, immediately committing incomplete or malformed pricing text and risking focus falling to `document.body`.

**What to change:**
- Track a per-edit `cancelling` flag scoped to the active editor session.
- In the editor’s `keydown` handler for `Escape`:
  1. Call `event.preventDefault()` and `event.stopPropagation()`.
  2. Set `cancelling = true`.
  3. Discard the draft buffer and restore the pre-edit display value.
  4. Unmount/hide the `<input>`.
  5. Synchronously set `tabindex="0"` and call `.focus()` on the host `<td>` `gridcell`.
- In the editor’s `blur` handler: return immediately when `cancelling` is `true` (reset it only after teardown). Validate and commit once on click-outside blur only when `cancelling` is `false`.

---

### 3. High — Accessibility & structure: `<div>` rows with `role="grid"` plus dual-focus `tabindex="0"`
**Why it’s #3:** `<div>` rows with click handlers strip native HTML row/column header associations for assistive tech. Putting `tabindex="0"` on both the cell wrapper and inner `<input>` doubles the stop count to **400 Tab stops** and leaves focus ambiguous between cell and editor.

**What to change:**
- Layer grid roles over semantic table markup (25 rows needs no virtualization):
  - `<table role="grid">` with a visible `<caption>` naming the Bramwell Foods vendor-pricing table (plus period/unit scale if applicable)
  - `<thead role="rowgroup">` and `<tbody role="rowgroup">`
  - `<tr role="row">`
  - `<th scope="col" role="columnheader">` for column headers
  - `<th scope="row" role="rowheader">` for the leading row-identifier column (e.g., item/SKU or vendor line)
  - `<td role="gridcell">` for editable and calculated data cells
- Make outer cell focus and inner editor focus **mutually exclusive**: only one element holds focus at a time. When entering Edit mode, set the host `<td>` to `tabindex="-1"` and move focus to the `<input>`; on commit or `Escape`, remove the `<input>`, set `tabindex="0"` on the target `<td>`, and focus it.
- Replace `<div>` row click handlers with cell-level/delegated handlers (single click focuses the cell in Navigation mode; double-click enters Edit mode on editable cells).

---

### 4. High — Keyboard usability: 200 permanent `<input type="text">` boxes in `Tab` order
**Why it’s #4:** Rendering 200 live inputs in default `Tab` order traps keyboard users inside the table and makes exiting to surrounding controls tedious.

**What to change:**
- Render plain display text inside inactive `<td>` cells, framed by light `1px` horizontal and vertical cell borders so every editable cell still looks like an interactive target.
- Implement a **single roving `tabindex="0"`**: only the single active cell `(row, col)` gets `tabindex="0"`; the other 199 cells get `tabindex="-1"`. Users enter the grid in one `Tab` and leave it in one `Tab`/`Shift+Tab` while in Navigation mode.
- Mount the single `<input>` only when a cell enters Edit mode. For numeric columns, keep `type="text"` and add `inputmode="decimal"` (avoid `type="number"`). Strip display formatting inside the editor so users edit raw numbers, then reformat on exit.

---

### 5. High — Core interaction: Arrow keys only move the text caret
**Why it’s #5:** Without distinct Navigation and Edit modes, users cannot traverse the 25 × 8 pricing matrix with the keyboard.

**What to change:**
Split behavior into two strict modes:

| Key / action | Navigation mode (`<td>` focused) | Edit mode (`<input>` focused) |
| --- | --- | --- |
| `ArrowUp/Down/Left/Right` | Move active cell 1 step (collapse any range selection) | Move text caret inside input |
| `Home` / `End` | First / last cell in row (`Ctrl/Cmd` for grid start/end) | Start / end of input text |
| `Enter` | Enter Edit mode (keep current value); no-op on `Extended Cost` | Commit, exit Edit mode, move down 1 row (stay on row 25) |
| `F2` | Enter Edit mode with caret at end; no-op on `Extended Cost` | Keep editing |
| Printable key (no `Ctrl`/`Cmd`/`Alt`) | Enter Edit mode replacing draft with typed character; ignore on `Extended Cost` | Insert character normally |
| Double-click | Enter Edit mode near click; ignore on `Extended Cost` | Word-select inside input |
| `Tab` / `Shift+Tab` | Exit grid cleanly | Commit, exit Edit mode, move right / left (wrap rows) |
| `Escape` | Collapse any range selection | Discard draft (no blur-save), return focus to host `<td>` |
| `Delete` / `Backspace` | Clear editable cell(s), skip `Extended Cost` (1 undo step) | Delete character inside input |

Also pass `event.isComposing` through untouched so IME/dead-key composition never triggers premature commit or navigation.

---

### 6. Medium — Feedback & error visibility: No live region or visible status text
**Why it’s #6:** Users cannot tell whether edits were entered, cancelled, rejected, or saved—especially screen-reader users—and silent failures risk unpersisted or invalid vendor prices going unnoticed.

**What to change:**
- Add one persistent, visually hidden `aria-live="polite" aria-atomic="true"` region outside the scrolling rows. Announce:
  - Edit entry (`"Editing [Row], [Column], current value [value]"`) and read-only blocks (`"Extended Cost is read-only"`).
  - Edit cancellation (`"Cancelled edit on [Row], [Column]; reverted to [value]"`).
  - Validation failures (`"[Row], [Column] error: [constraint]"`).
  - Copy dimensions and batch-paste/clear summaries (if supported).
  - Do **not** announce routine arrow-key cell jumps—screen readers announce grid position and cell content natively.
- On invalid cells, set `aria-invalid="true"` and `aria-errormessage="<id>"` (or `aria-describedby` fallback) pointing to concise error text naming the cell and fix, paired with a non-color marker (heavy/dashed error border plus warning icon/tag—never red tint alone).
- Add a compact bottom status bar (~28–34px) showing Undo/Redo state and quiet save status (`"All changes saved"`, `"Saving…"`, or `"Unsaved changes"`).

---

### What to preserve
- **Grid pattern choice:** Keeping inline spreadsheet editing for a 25 × 8 pricing matrix is appropriate—users scan and adjust across rows/columns rather than opening a form drawer per line.
- **No virtualization:** At 200 cells, native `<table>` DOM performs well and avoids manual `aria-rowindex`/`aria-colindex` bookkeeping.
- **`<input type="text">` over `<input type="number">`:** Keep `type="text"` once mounted on demand (with `inputmode="decimal"` for numeric columns) so mouse-wheel scrolling cannot silently alter prices and spin buttons don’t crowd cells.
- **Dedicated `Extended Cost` column and `Escape` shortcut:** Both are the right design; only the locking/visual cues and cancel focus/blur race need fixing.

### Unverified gaps to check before shipping v1
Your summary doesn’t mention clipboard, undo, or scroll behavior—verify these before release:
- **Paste & formula safety:** Ensure multi-cell paste skips `Extended Cost` cells, validates every pasted cell individually, avoids silently clipping overflow, reports exact counts (applied / skipped locked / clipped / error coordinates) with an Undo button, and reverts the whole paste in **one** `Ctrl/Cmd+Z`.
- **Copy output:** Emit `text/plain` TSV with raw unformatted numeric values (no currency symbols or unit suffixes) so pastes land as numbers in Excel/Sheets.
- **Sticky headers & column pinning:** Use `border-collapse: separate; border-spacing: 0;` with opaque backgrounds and exact cumulative `left` offsets (avoid a broad `td { position: relative; }` rule overriding `position: sticky`), plus a `Shift+Arrow`/drag range selection model (`aria-multiselectable="true"`, `aria-selected="true"`) if users copy blocks.
