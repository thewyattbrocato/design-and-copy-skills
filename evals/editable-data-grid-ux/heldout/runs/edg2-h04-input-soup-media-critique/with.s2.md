Ranked from highest data-integrity and loss risk to lowest, keeping the inline-editable 35 × 8 campaign sheet inside its slide-over drawer.

### Summary ranking

| Rank | Issue | Risk class | Primary impact |
| :--- | :--- | :--- | :--- |
| **1** | **#2** `Enter` submits `<form>` and publishes | Critical — Data integrity | Routine cell-commit key triggers an unreviewed full-campaign publish |
| **2** | **#3** `Escape` closes drawer and discards 12 rows | Critical — Data loss | Single-cell cancel destroys unsaved work across 12 other rows |
| **3** | **#5** `<input type="number">` mutates on wheel scroll | High — Silent corruption | Scrolling the sheet silently alters focused budget values |
| **4** | **#1** 280 always-mounted `<input>`/`<select>` controls | High — Accessibility / architecture | 280-stop `Tab` trap between toolbar and Save; enables #2 and #5 |
| **5** | **#4** Light pink border only on validation errors | High — Accessibility / recovery | Fails non-color cues and error identification (`WCAG 1.4.1`, `3.3.1`) |

*(Note: Fix **#1** structurally alongside **#2**, **#3**, and **#5**—mounting only one editor at a time removes 279 permanently exposed controls that amplify accidental submit and scroll bugs.)*

---

### Ranked fixes

#### 1. Issue #2 — Decouple `Enter` from `<form>` submission and publish *(Critical)*
* **Why it fails:** Pressing `Enter` inside an `<input>` nested in a `<form>` triggers implicit form submission, conflating the spreadsheet cell-commit gesture with a full campaign publish.
* **Fix:**
  * Change the Save/Publish button to `type="button"` (and wire publish strictly to explicit button clicks, not `<form>` implicit submit). If a `<form>` wrapper must remain, intercept `submit` with `event.preventDefault()` unless triggered by the explicit button action.
  * In the active cell editor's `keydown` handler, call `event.preventDefault()` and `event.stopPropagation()` on `Enter` so it never bubbles to the surrounding `<form>`.
  * Standardize `Enter` behavior (ignoring events where `event.isComposing` is `true` for IME typing):
    * **Navigation mode (editable cell):** enter Edit mode, preserving the current value.
    * **Edit mode:** validate and commit the active cell, exit Edit mode, and move focus down 1 row in the same column to the target `gridcell` (stay on row 35 at the bottom edge).
  * Block publish when any cell carries `aria-invalid="true"`, and jump focus to the first invalid cell with a concise error summary.

#### 2. Issue #3 — Scope `Escape` to cell cancel with a blur-race guard and dirty-drawer protection *(Critical)*
* **Why it fails:** `Escape` bubbles from the active cell editor to the slide-over drawer's dismiss handler, wiping unsaved edits across 12 other rows. Additionally, unmounting an editor on `Escape` commonly fires a synchronous `blur` event—without a guard, `blur` commits the cancelled draft and drops focus onto `document.body`.
* **Fix:**
  * Implement this exact `Escape` teardown sequence inside the cell editor:
    1. Hold a per-edit `cancelling` flag scoped to the active editor session.
    2. On `Escape` in `keydown`: call `event.preventDefault()` and `event.stopPropagation()`, set `cancelling = true`, discard the draft buffer, restore the pre-edit value, unmount/hide the editor, and synchronously set `tabindex="0"` and call `.focus()` on the host `<td>` `gridcell`.
    3. In the editor's `blur` handler: return immediately when `cancelling` is `true` (resetting the flag only after teardown completes). When `cancelling` is `false`, ordinary click-outside blur validates and commits once, then exits Edit mode.
    4. Announce cancellation through one persistent, visually hidden `aria-live="polite" aria-atomic="true"` region outside the scrolling rows (e.g., `"Cancelled edit on <Row>, Daily Budget; reverted to <previous value>"`).
  * Layer `Escape` scope strictly from innermost to outermost:
    * **Cell Edit mode:** cancels only that cell and returns focus to its `gridcell`.
    * **Navigation mode with a multi-cell selection:** collapses the selection to the active cell.
    * **Drawer level (Navigation mode, no active range):** if any rows have unsaved edits (e.g., those 12 dirty rows), open an explicit discard confirmation instead of closing immediately.

#### 3. Issue #5 — Replace `<input type="number">` with `<input type="text" inputmode="decimal">` *(High)*
* **Why it fails:** Native `<input type="number">` alters focused values on mousewheel scrolling while the user simply scrolls the 35-row sheet, adds spin-button clutter in compact cells, and fights raw unformatted editing.
* **Fix:**
  * Switch daily budget and all other numeric budget cells to `<input type="text" inputmode="decimal">` (use `inputmode="numeric"` for strictly integer fields). This eliminates wheel mutation and spin buttons while preserving numeric mobile keyboards.
  * When entering Edit mode on a formatted budget cell, strip currency symbols and thousands separators so the editor exposes the raw unformatted number; reformat only on exit back to display mode.
  * Run explicit numeric parsing and range validation on commit (rejecting mixed text, stray symbols, and invalid negatives) instead of relying on browser `type="number"` rules.
  * Keep numeric columns right-aligned with `font-variant-numeric: tabular-nums`, stating currency/unit once in the column header rather than inside every cell.
  * Inside Edit mode, `ArrowUp`/`ArrowDown` move/stay with the text caret rather than incrementing or decrementing values.

#### 4. Issue #1 — Replace 280 always-mounted inputs with semantic `role="grid"`, roving `tabindex`, and on-demand Edit mode *(High)*
* **Why it fails:** Rendering all 35 × 8 cells as live `<input>`/`<select>` elements creates a 280-stop `Tab` trap between the toolbar and Save, breaks the Navigation vs. Edit mode boundary, risks dual-focus soup if cells also become focusable, and increases DOM overhead.
* **Fix:**
  * Anchor the sheet on native `<table>` semantics with grid widget roles:
    * `<table role="grid">` with a visible `<caption>` (stating scope and unit scale if shared across columns).
    * `<thead>`/`<tbody>` with `role="rowgroup"`, `<tr>` with `role="row"`.
    * `<th scope="col" role="columnheader">` for column headers and `<th scope="row" role="rowheader">` for the leading row-identifier column.
    * `<td role="gridcell">` for all data cells (and `aria-multiselectable="true"` if multi-cell range selection is supported).
  * Enforce **single-stop roving `tabindex`**: only the single active `(row, col)` `gridcell` carries `tabindex="0"`; all other 279 editable cells (and any read-only cells) carry `tabindex="-1"`. Entering the grid from the toolbar takes **1 `Tab`**; exiting to Save in Navigation mode takes **1 `Tab`**.
  * **Separate Navigation mode and Edit mode with mutually exclusive focus:**
    * In **Navigation mode**, render plain formatted display text with light `1px` horizontal and vertical cell borders so every cell reads as an editable target.
    * Mount the `<input>` or `<select>` **only** when entering Edit mode—via `Enter`, `F2` (caret at end, keeping value), double-click, or a printable keystroke (type-to-edit). Move focus into the active control and set its host `gridcell` to `tabindex="-1"` while editing so only one element holds focus.
    * **Navigation mode keys:** `Arrow` keys move cell-to-cell; `Home`/`End` jump to row start/end (`Ctrl/Cmd+Home/End` for grid start/end); `Tab`/`Shift+Tab` exit the grid cleanly.
    * **Edit mode keys:** `Arrow` keys move the caret; `Enter` commits and moves down 1 row; `Tab`/`Shift+Tab` commits and wraps right/left across editable cells (stopping at the first/last editable cell); `Escape` cancels per Issue #3.
  * Announce Edit-mode entry via the polite live region (e.g., `"Editing <Row>, Daily Budget, current value <value>"`), without announcing routine arrow-key moves.

#### 5. Issue #4 — Replace pink-only error borders with non-color cues, `aria-errormessage`, and readable copy *(High)*
* **Why it fails:** A light pink border alone is unreadable in grayscale and for color-vision deficiency (`WCAG 1.4.1`), offers no contrast against neutral gridlines, and gives neither sighted nor screen-reader users the violated rule or fix (`WCAG 3.3.1`).
* **Fix:**
  * Set `aria-invalid="true"` on the invalid `gridcell` (and on its active `<input>`/`<select>` while editing) and link it via `aria-errormessage="<id>"` (with `aria-describedby` fallback) to concise text naming the row/column, constraint, and fix (e.g., `"<Row> Daily Budget: enter a number of 0 or greater"`).
  * Give invalid cells a **grayscale-legible visual cue**: a heavy or dashed high-contrast error border **plus** a non-color marker (warning triangle / exclamation icon or compact corner flag) placed on the **left** edge of numeric cells so right-aligned tabular figures stay aligned.
  * Surface the full error explanation in a compact **formula/detail bar** docked directly above the column headers whenever the invalid cell is active (or in an anchored popover on focus/hover). When multiple rows fail validation on Save/Publish, show a dismissible summary banner listing exact failing cell coordinates with a jump-to-first-error control.
  * Announce validation failures through the persistent `aria-live="polite" aria-atomic="true"` region.

---

### What to preserve
* **The inline-editable grid pattern itself:** Batch editing across 35 rows × 8 columns fits a spreadsheet grid—do not replace it with a read-only table plus per-row edit forms.
* **The slide-over workspace drawer shell:** Keep the drawer container; only layer `Escape` handling and add a dirty-close guard.
* **The toolbar and explicit Save/Publish action:** Keep publishing deliberate and separate from per-cell commits.
* **Native `<input>` / `<select>` semantics and existing validation rules:** Keep them—just mount controls only in Edit mode and expose failures accessibly.
* **Dirty-state tracking across rows:** Surface the live count quietly in a compact bottom status bar (e.g., `"12 unsaved changes"`) alongside Undo/Redo controls.

### Adjacent checks while implementing
* **Frozen header and identifier column:** Use `border-collapse: separate; border-spacing: 0`, opaque backgrounds, and exact cumulative `left` offsets on sticky columns; avoid a blanket `td { position: relative }` rule that overrides `position: sticky`.
* **Derived/locked cells:** If any additional columns in the sheet are calculated or read-only, keep them arrow-focusable with `aria-readonly="true"`, muted tint, and a non-color lock marker (`"Calc"` label or padlock icon), ignoring edit triggers and paste overwrites.
* **Atomic Undo/Redo:** Record each committed single-cell edit (and any multi-cell paste or `Delete` range clear) as one atomic `Ctrl/Cmd+Z` / `Ctrl/Cmd+Shift+Z` (`Ctrl+Y`) transaction.
