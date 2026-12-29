### Domain fit & what to preserve

A 35 × 8 campaign sheet where users update multiple rows before publishing fits an inline-editable spreadsheet grid (`role="grid"` layered over semantic `<table>` markup)—do **not** replace it with 35 separate edit forms. Preserve the `<table>` structure, the batch save model (editing multiple rows before publishing), and the slide-over workspace drawer itself—just decouple cell-level keyboard handling from both `<form>` submission and drawer dismissal.

---

### Ranked audit & prescribed fixes

Ranked from **highest data-integrity / data-loss and accessibility risk** to lowest. Each fix targets the specific markup or cell type described.

#### 1. Pressing `Enter` in a daily budget cell submits `<form>` and publishes the campaign *(Critical — unintended live publish)*
* **Risk:** Pressing the universal spreadsheet commit key inside a single daily budget cell fires live campaign publication across all 35 rows, bypassing deliberate review.
* **Fix:**
  * Decouple grid editing from implicit `<form>` submission: make the Publish / Save trigger an explicit `type="button"` action (and set `type="button"` on non-submit toolbar buttons) or block implicit submit inside the `<form>` handler while focus is inside the grid.
  * In **Edit mode** on daily budget cells (and all editable cells), handle `Enter` by calling `event.preventDefault()` and `event.stopPropagation()`, validating and committing only that cell's draft, exiting Edit mode, and moving focus to the same column one row down (staying on row 35 at the bottom edge). Leave `event.isComposing` untouched so IME composition never triggers premature commit.
  * In **Navigation mode**, bind `Enter` to enter Edit mode on the active cell without changing its value.
* **Done when:** Pressing `Enter` while editing any daily budget cell commits only that cell, moves focus down one row, and fires zero `<form>` `submit` events or publish requests.

#### 2. Pressing `Escape` while typing closes the slide-over drawer and discards 12 other rows *(Critical — multi-row data loss)*
* **Risk:** Letting `Escape` bubble out of an active cell wipes unsaved work across the entire sheet instead of reverting one cell. Simply unmounting the `<input>` on `Escape` also introduces the classic `blur`-on-unmount race (saving invalid or half-typed text anyway) and drops focus onto `document.body`.
* **Fix:**
  * Scope `Escape` to the innermost layer (Edit mode → multi-cell selection → drawer):
    1. In the cell editor's `keydown` handler for `Escape`, call `event.preventDefault()` and `event.stopPropagation()`, set a per-edit `cancelling = true` guard flag, discard the draft buffer, restore the pre-edit value, unmount/hide the editor, and synchronously set `tabindex="0"` and `.focus()` on the host `<td>` `gridcell`.
    2. In the editor's `blur` handler, exit early (`if (cancelling) return;`) before committing so unmount-triggered `blur` never saves a cancelled draft; reset `cancelling` only after teardown completes.
    3. For native `<select>` cells, let the first `Escape` close an open option menu without closing the drawer; stop propagation so the drawer stays closed-proof.
    4. In **Navigation mode**, if a multi-cell selection exists, `Escape` collapses it to the active cell and stops propagation.
    5. In the **slide-over drawer**'s `Escape` listener, bail out if a cell editor is open or `event.defaultPrevented` is true; when unsaved edits exist across rows, require explicit keep/discard confirmation instead of silently dropping changes.
  * Announce cancellation through one persistent polite live region (e.g., `"Edit cancelled on <Row>, <Column>; reverted to <value>"`).
* **Done when:** Pressing `Escape` mid-edit reverts only that cell, returns focus directly to its `gridcell`, keeps the drawer open, preserves all 12 other modified rows, and triggers no blur-commit.

#### 3. `<input type="number">` silently changes budgets on mousewheel scroll *(High — silent numeric corruption)*
* **Risk:** Scrolling through a 35-row sheet over a focused numeric budget cell mutates spend silently with no explicit edit gesture or notice—especially dangerous while defect #2 can accidentally publish those altered values.
* **Fix:**
  * Replace `<input type="number">` in numeric budget cells with `<input type="text" inputmode="decimal">` (or `inputmode="numeric"` if integer-only budgets are enforced). This removes wheel-scroll stepping and hides spin-button clutter in compact cells.
  * Combined with defect #4 below, keep inactive budget cells as plain formatted text (not mounted inputs), so scrolling past them cannot mutate values at all.
  * When entering Edit mode on a formatted budget cell, expose the raw unformatted number inside the input (no currency symbol or thousands separators); reformat only when returning to display mode, keeping numeric columns right-aligned with `tabular-nums` and placing the currency/unit once in the column header.
  * Validate finite numeric bounds on commit rather than relying on `<input type="number">` quirks (such as accepting `e`/`E`/`+`), and record each committed cell change as one undoable step.
* **Done when:** Scrolling the mousewheel over a focused budget cell (in either Navigation or Edit mode) scrolls the sheet without changing the cell's value.

#### 4. 280 always-mounted `<input>`/`<select>` elements force 280 Tab stops *(High — severe keyboard/AT barrier & structural root cause)*
* **Risk:** Rendering live controls in all 35 × 8 = 280 cells creates input soup: keyboard and screen-reader users must Tab 280 times between the toolbar and Save, cannot separate cell traversal from text editing, and end up with mode conflation behind defects #1–#3.
* **Fix:**
  * Layer `role="grid"`, `role="rowgroup"`, `role="row"`, `role="columnheader"`, `role="rowheader"` (on the leading campaign identifier column), and `role="gridcell"` over native `<table>`, `<thead>`, `<tbody>`, `<tr>`, `<th>`, and `<td>` markup, with a visible `<caption>` naming the sheet, period, and unit scale.
  * Unmount permanent `<input>` and `<select>` nodes from inactive cells; render plain display text inside each `<td>` and mount/activate one inline editor only for the single cell in Edit mode.
  * Implement **single-stop roving `tabindex`**: only the active `(row, col)` `gridcell` carries `tabindex="0"`; the other 279 editable cells (and any locked/calculated cells) carry `tabindex="-1"`. Returning via `Tab` restores focus to the last active cell.
  * Keep focus **mutually exclusive** (zero dual focus): entering Edit mode (`Enter`, `F2`, double-click, or printable type-to-edit) sets the host `gridcell` to `tabindex="-1"` and focuses the mounted editor; committing or pressing `Escape` unmounts the editor and restores `tabindex="0"` + `.focus()` on the host `gridcell`.
  * Separate key behavior by mode:
    * **Navigation mode:** `Arrow` keys move between cells (including read-only cells marked `aria-readonly="true"` so screen readers can inspect them); `Home`/`End` jump within the row; `Tab` exits the grid in **1 press** straight to Save (2 `Tab` presses total from toolbar → active grid cell → Save, instead of 280+ stops), and `Shift+Tab` returns to the toolbar.
    * **Edit mode:** `Arrow` keys move the text caret inside `<input>` (never hijack caret); `Tab`/`Shift+Tab` commits and advances right/left (wrapping to the next/previous row and stopping at the grid's outer ends).
  * If any columns outside the 8 editable ones are calculated or locked, keep them `aria-readonly="true"` with a muted background plus a non-color lock marker (padlock icon or `"Locked"`/`"Calc"` badge) and ignore all edit triggers.
* **Done when:** Exactly one element in the 35 × 8 grid holds `tabindex="0"` at any time, and pressing `Tab` exits the grid directly to Save.

#### 5. Validation errors show only a light-pink border with no icon or message *(Medium-High — WCAG & error-recovery defect)*
* **Risk:** A faint pink border alone fails WCAG non-color cue and error-identification requirements, is indistinguishable in grayscale or for users with color-vision deficiency, gives screen readers zero indication that a cell is invalid, and leaves users guessing why a cell failed across 35 rows.
* **Fix:**
  * Pair color with non-color visual cues: a higher-contrast heavy or dashed error border plus a visible warning/exclamation icon or corner marker (positioned so right-aligned numeric budget figures stay aligned).
  * Wire semantic ARIA on every invalid `gridcell` (and on the active `<input>`/`<select>` while editing): `aria-invalid="true"` and `aria-errormessage="<id>"` (with `aria-describedby` fallback) pointing to concise, actionable error text naming the row/column coordinate, constraint violated, and required fix.
  * Surface readable error copy in the compact formula/detail bar above the column headers (or a non-clipped inline popover anchored to the active cell) and announce validation failures via the same single `aria-live="polite" aria-atomic="true"` region used for Edit entry and `Escape` cancellation (without spamming routine arrow movement).
  * When multiple errors block Save/Publish, display a concise summary listing the error count and jumpable row/column coordinates so users don't scan 35 rows visually.
* **Done when:** Every invalid cell is recognizable in grayscale, programmatically linked to actionable error copy, and politely announced on commit failure.

---

### Recommended rollout order & adjacent checks
* **If hotfixing acutely before refactoring:** Ship fixes **#1 (`Enter` submit block)**, **#2 (`Escape` drawer block + blur guard)**, and **#3 (replace `<input type="number">`)** immediately—they stop live spend accidents and multi-row data loss. Then land **#4 (single-stop roving `tabindex` + mounted-on-edit)** together with **#5 (non-color errors + ARIA + polite live region)** so the entire grid shares one mode state machine and live region.
* **Adjacent sanity checks worth confirming during the fix:** Verify whether any column should be `aria-readonly="true"` (derived totals/metrics), confirm undo/redo rolls back single-cell edits (and any batch paste, if supported) cleanly, and ensure any paste handler applies the exact same per-cell validation and `aria-invalid` cues from #5.
