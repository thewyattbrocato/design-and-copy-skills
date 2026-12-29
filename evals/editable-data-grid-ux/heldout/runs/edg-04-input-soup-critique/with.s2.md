**Verdict: Hold v1.** Two of these issues cause silent pricing corruption even with a mouse, and the others make the grid effectively unusable by keyboard or screen reader.

### Ranked defects (worst-first)

#### 1. Calculated `Extended Cost` cells look editable and accept typed overrides
- **Severity:** Critical — silent financial data corruption.
- **Why it's #1:** Letting someone overwrite a derived `Extended Cost` cell breaks row and quote totals with no warning, and making it look identical to editable inputs leaves reviewers unable to tell real formula outputs from typed literals.
- **What to change:**
  - Compute `Extended Cost` strictly from its source fields in state and ignore all edit triggers (`Enter`, `F2`, double-click, printable keys, `Delete`/`Backspace`, and bulk paste) on those cells.
  - Add `aria-readonly="true"` to every `Extended Cost` `<td role="gridcell">`, keeping it focusable in Navigation mode so assistive tech can still read the value and formula context.
  - Differentiate it without color alone: muted cool-gray background, a non-color lock marker (small padlock glyph on the **left** edge so right-aligned numbers stay aligned, plus a `"Calc"` or `"Locked"` tag in the column header), and text contrast ≥ 4.5:1.
  - Add a compact formula/detail bar above the headers showing the active cell coordinate and, for `Extended Cost`, a lock note or evaluated expression (e.g., `"Read-only: calculated"`).

#### 2. `Escape` blurs the field and commits half-typed input
- **Severity:** Critical — accidental data corruption and broken cancel path.
- **Why it's #2:** This is the classic `Escape` blur-on-unmount race: blurring or unmounting the `<input>` triggers the save handler, committing partial or invalid text right when the user tries to abort—and typically dropping focus onto `document.body`.
- **What to change:**
  - Keep edit drafts buffered separately from committed row state so nothing persists mid-keystroke.
  - Track a per-edit `cancelling` flag (or ref). On `Escape` in the editor's `keydown`: call `event.preventDefault()` and `event.stopPropagation()`, set `cancelling = true`, discard the draft, restore the pre-edit value, unmount/hide the `<input>`, and **synchronously** restore `tabindex="0"` and `.focus()` on the host `<td>` `gridcell`.
  - In the `<input>` `blur` handler, return immediately when `cancelling === true` before validating or saving; reset the flag after teardown. Only ordinary click-outside blurs commit and exit Edit mode.

#### 3. 200 permanent live `<input type="text">` boxes in the default `Tab` order
- **Severity:** High — keyboard blocker (input soup / Tab wall).
- **Why it's #3:** Rendering a live `<input>` in all 25 × 8 cells forces keyboard users through 200 Tab stops just to cross the table—and **400 Tab stops** combined with the dual-focus cell wrappers in #4—making controls past the grid practically unreachable. It also removes any distinction between reading and editing.
- **What to change:**
  - Render inactive cells as formatted display text inside `<td role="gridcell">` (keep light `1px` horizontal and vertical borders so every cell still reads as an editable target).
  - Use a single **roving `tabindex="0"`** on the one active cell and `tabindex="-1"` on the other 199 cells so the entire grid takes **one** stop in the page `Tab` order; remember the last active cell when tabbing back in.
  - Mount or activate a single `<input>` only while a cell is in Edit mode, stripping display formatting (currency/units) to expose the raw value. For numeric pricing columns, use `<input type="text" inputmode="decimal">` instead of `<input type="number">` to avoid scroll-wheel value changes and spin buttons.

#### 4. `role="grid"` over clickable `<div>` rows + dual-focus cells (`tabindex="0"` on both wrapper and `<input>`)
- **Severity:** High — broken accessibility tree and duplicate focus stops.
- **Why it's #4:** Replacing native table markup with clickable `<div>` rows breaks column/row header associations, native table navigation, and keyboard activation. Making both the outer cell wrapper and inner `<input>` `tabindex="0"` doubles the stop count to 400 and leaves a redundant hidden tab stop behind every active editor.
- **What to change:**
  - Layer grid roles over real HTML table markup: `<table role="grid">` with a visible `<caption>` (title, period/context, and unit scale if uniform), `<thead>`/`<tbody>`/`<tfoot>` with `role="rowgroup"`, `<tr role="row">`, `<th scope="col" role="columnheader">`, `<th scope="row" role="rowheader">` on the leading identifier column, and `<td role="gridcell">` for data cells. (Only use a non-table DOM if virtualization forces it, paired with `aria-rowcount`, `aria-colcount`, `aria-rowindex`, and `aria-colindex`.)
  - Remove row-level click-only `<div>` handlers; drive active-cell selection and edit entry from cells.
  - Make cell and editor focus mutually exclusive: in Navigation mode, only the `<td>` is focusable (no inner input exists); in Edit mode, focus moves to the active `<input>` and the host `<td>` drops to `tabindex="-1"`.

#### 5. Arrow keys only move the text caret instead of navigating the grid
- **Severity:** Medium-High — broken grid interaction model.
- **Why it's #5:** Because every cell is permanently in Edit mode, arrow keys, `Enter`, `Home`/`End`, and `Tab` cannot navigate rows and columns. Fixing #3 and #4 lets you separate Navigation mode from Edit mode cleanly.
- **What to change:**
  - **Navigation mode:** `ArrowUp/Down/Left/Right` move the active cell one step (and collapse any multi-cell selection); `Shift+Arrow` extends a contiguous range selection from an anchor cell (with `aria-multiselectable="true"` and `aria-selected="true"` plus tint and outer border); `Home`/`End` jump to row start/end (`Ctrl`/`Cmd` for grid start/end); `Tab`/`Shift+Tab` **exit the grid** in one press; `Enter`, `F2`, double-click, or a printable key (no `Ctrl`/`Cmd`/`Alt`) enter Edit mode on editable cells only; `Delete`/`Backspace` clears editable cells in selection as one atomic undo while skipping `Extended Cost`.
  - **Edit mode:** Leave arrow keys native for caret movement; `Enter` commits, exits Edit mode, and moves down one row (stay on row 25 unless dynamic row creation is supported); `Tab`/`Shift+Tab` commits, exits Edit mode, and moves horizontally to the next/previous cell; `Escape` uses the race-free cancel path in #2.
  - Guard all keyboard handlers with `if (event.isComposing) return;` so IME input never commits or navigates early.

#### 6. No live region, error semantics, or visible save status
- **Severity:** Medium — silent state changes and hidden validation errors.
- **Why it's #6:** Without announcements or visible status, users cannot confirm whether Edit mode opened, why `Extended Cost` ignored input, which cell failed validation, or whether edits are saved.
- **What to change:**
  - Mount one persistent, visually hidden `aria-live="polite" aria-atomic="true"` element outside the scrolling rows. Announce mode entry (e.g., `"Editing <row>, <column>; current value <val>"`), read-only blocks (`"Extended Cost is read-only"`), `Escape` cancellations (with reverted value), validation errors, copy dimensions, and paste/clear/undo summaries. Do **not** announce routine arrow-key moves—native grid semantics already handle those.
  - Mark invalid cells with `aria-invalid="true"` and `aria-errormessage="<id>"` (or `aria-describedby` fallback) pointing to actionable error copy naming the cell and fix, paired with a non-color cue (heavy/dashed border + warning icon or badge).
  - Add a compact bottom status bar with selection stats, Undo/Redo buttons, and a quiet save state (`"All changes saved"`, `"Saving…"`, or `"N unsaved changes"`).

### What to preserve
- **The grid widget pattern (`role="grid"`):** Appropriate for a 25 × 8 vendor-pricing matrix *if* users repeatedly edit across rows/columns or paste from Excel/Sheets—keep it, anchored on real `<table>` markup. (If they mostly read quotes and occasionally edit one row, switch to a plain read-only `<table>` plus an edit drawer.)
- **Text-based numeric editors (`<input type="text">`):** Keep `type="text"` over `type="number"`, adding `inputmode="decimal"` when mounted in Edit mode.
- **Derived `Extended Cost` calculation:** Keep it formula-driven rather than making it manual; just lock it against overrides.

### Unverified gaps to check before shipping v1
Your summary didn't mention these—confirm them before sign-off:
- **Clipboard copy/paste:** Copy should emit clean raw TSV (no currency/unit strings inside numeric values). Paste should bound to 25 × 8, skip `aria-readonly` `Extended Cost` cells, validate every cell, and show a concise batch summary whose counts (`applied + skipped + clipped + errors`) reconcile to the pasted rectangle, with an inline **Undo paste** button.
- **Atomic undo/redo:** One `Ctrl`/`Cmd+Z` should revert an entire paste or range clear, not one step per cell.
- **Borders, alignment, and sticky panes:** Right-align numeric columns in `tabular-nums`, state currency/units once (in the caption or column header), and if freezing the header row and leading identifier column, use `border-collapse: separate; border-spacing: 0` with opaque backgrounds, exact cumulative `left` offsets, and avoid a higher-specificity base `td`/`th { position: relative; }` rule that silently overrides `position: sticky`.
