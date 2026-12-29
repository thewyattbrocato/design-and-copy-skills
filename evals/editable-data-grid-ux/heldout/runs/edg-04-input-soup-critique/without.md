**Do not ship v1 in this state.** This build has two silent data-corruption bugs in a financial pricing workflow, plus a broken `role="grid"` contract that actively harms keyboard and screen-reader users compared with a plain HTML table.

### Ranked Summary (Worst-First)

| Rank | Issue | Severity | Primary Failure |
| :--- | :--- | :--- | :--- |
| **1** | Calculated `Extended Cost` cells are editable and look identical to inputs | **Critical (Blocker)** | Corrupts derived pricing totals silently |
| **2** | `Escape` blurs and saves half-typed edits immediately | **Critical (Blocker)** | Turns canceled edits into bad persisted data |
| **3** | `role="grid"` over clickable `<div>` rows with double `tabindex="0"` stops | **High (Blocker)** | Up to **400 Tab stops**; broken screen-reader/row semantics |
| **4** | Arrow keys only move the text caret inside `<input>` | **High (Blocker under `role="grid"`)** | Breaks the ARIA grid promise and 2D price comparison |
| **5** | 200 permanent live `<input type="text">` boxes in default Tab order | **Medium-High** | Severe focus fatigue, box-soup scanning, wrong input semantics |
| **6** | No live region or visible status for edit mode, errors, or saves | **Medium-High** *(error/save failures: **High**)* | Silent validation/save failures; zero screen-reader feedback |

---

### Detailed Critique & Specific Fixes

#### 1. Calculated `Extended Cost` cells are editable and look identical to inputs — *Critical (Blocker)*
- **Why it's #1:** Even if every keyboard shortcut worked, allowing users to type directly over a formula breaks the core invariant of a vendor-pricing sheet (`Extended Cost = Qty × Unit Price`). Because the cells look identical to editable ones, accidental edits go unnoticed and totals stop agreeing with their inputs.
- **What to change:**
  - **Make them non-editable:** Render plain text inside the cell (no `<input>`), add `aria-readonly="true"`, and compute the value purely from the row's source columns. Do not store manual text into the formula field.
  - **Distinguish visually without relying on color alone (WCAG 1.4.1):** Drop the input border/hover edit ring, use a distinct flat or subtly shaded surface with `cursor: default`, right-align with `font-variant-numeric: tabular-nums`, and bump weight slightly for key totals. Add a column header cue such as `"Calculated"` or `"Auto (Qty × Price)"` (or an icon with accessible text).
  - **Handle attempted edits gracefully:** If a user clicks or presses `Enter` on an `Extended Cost` cell, show a brief non-blocking hint (e.g., `"Calculated from Quantity × Unit Price"`). If Bramwell Foods genuinely needs manual invoice-rounding overrides, add a *separate* explicit override column/action with a visual override indicator rather than overwriting the formula cell.

#### 2. Pressing `Escape` blurs and saves half-typed text immediately — *Critical (Blocker)*
- **Why it's #2:** Every spreadsheet, browser, and form teaches users that `Escape` cancels and restores the previous value. Saving on blur after `Escape` guarantees data corruption the moment someone bumps a cell, types `"12."`, and hits `Escape` to back out.
- **What to change:**
  - **Separate `draftValue` from `committedValue`:** Keep the live cell input bound to temporary edit state, never straight to persisted row data.
  - **Guard against the `blur`-saves-after-`Escape` trap:** On `Escape`, call `event.preventDefault()` and `event.stopPropagation()` (so a parent modal/drawer doesn't close too), set a cancel ref/flag *before* exiting edit mode, discard `draftValue`, restore `committedValue`, do not trigger validation/save requests, and return focus to the cell wrapper.
  - **Validate before committing:** On `Enter` or intentional commit-on-blur (when the cancel flag is not set), validate first. Only commit and persist valid values; if invalid, leave the error visibly attached to the cell instead of overwriting `committedValue` with garbage.
  - **Optional safety net:** Because edits save inline, add a single-step Undo (`Ctrl/Cmd+Z`) or row-level revert if v1 writes straight to the backend.

#### 3. Broken `role="grid"` wrapper, clickable `<div>` rows, and double `tabindex="0"` focus stops — *High (Blocker)*
- **Why it's #3:** Putting `tabindex="0"` on both the cell wrapper and inner `<input>` doubles every cell into two Tab stops — **25 × 8 × 2 = 400 Tab stops** just to cross one small table. Meanwhile, clickable `<div>` rows aren't keyboard-focusable or semantically announced as rows with actions, and advertising `role="grid"` without grid semantics breaks screen-reader browse/forms modes instead of enhancing them.
- **What to change:**
  - **Use real table semantics:** Replace the `<div>` grid structure with `<table role="grid">` (or plain `<table>` if you take Option B below), `<thead>`, `<tbody>`, `<tr>`, `<th scope="col">`, `<th scope="row">` (for the item/SKU identifier column), and `<td>`. Never rely on `onClick` handlers attached to `<div>` rows for primary actions.
  - **One interactive focus target per cell:** Eliminate double `tabindex="0"`. Only the cell wrapper *or* its active editor should be focusable at a time — never both.
  - **Give row actions real controls:** If clicking a row opens details, selects it, or triggers an action, move that to a real `<button>` (or checkbox in column 1) inside a cell so keyboard and touch users can reach and activate it.
  - **Ensure accessible cell context:** Every editable `<input>` needs an explicit label tying it to both row and column (e.g., `"Organic Oats — Unit Price"` via `aria-label` or `aria-labelledby` pointing to row + column headers), not bare column text.

#### 4. Arrow keys are trapped inside `<input>` instead of navigating the grid — *High (Blocker under `role="grid"`)*
- **Why it's #4:** Declaring `role="grid"` sets a strict contract under the W3C WAI-ARIA APG Grid Pattern: arrow keys move between cells in 2D. In a vendor-pricing table, users constantly move *down* a single column to scan prices or across a row to inspect Quantity → Unit Price → Extended Cost. Trapping arrow keys as caret movement destroys that core workflow.
- **What to change:**
  - **Split interaction into Navigation mode vs. Edit mode:**
    - In **Navigation mode** (focus on the `<td>` / `gridcell`): `ArrowUp`/`Down`/`Left`/`Right` move focus cell-to-cell; `Home`/`End` jump to row start/end; `Ctrl+Home`/`Ctrl+End` jump to first/last cell in the grid.
    - Entering **Edit mode** (`Enter`, `F2`, double-click, or typing a printable character on an editable cell): focus moves into the `<input>`, where `ArrowLeft`/`ArrowRight`/`Home`/`End` revert to normal text-caret navigation.
    - Pressing `Enter` commits and exits edit mode (optionally advancing one row down, matching spreadsheet muscle memory); pressing `Escape` cancels and returns focus to the cell wrapper.
  - **Keep `role="grid"` clean:** Do not wrap the grid in `role="application"`. If rows are ever virtualized or paginated later, add `aria-rowcount`, `aria-colcount`, `aria-rowindex`, and `aria-colindex`.

#### 5. 200 permanent live `<input type="text">` boxes in the default Tab order — *Medium-High*
- **Why it's #5:** Even after removing double focus stops, 200 always-on inputs in the default Tab order trap keyboard users inside the table before they can reach page controls below (like Save, Export, Pagination, or Submit). Visually, 200 bordered text boxes create heavy box-soup chrome that hides the actual pricing numbers. Using `type="text"` indiscriminately also gives poor numeric/currency ergonomics.
- **What to change:**
  - **Use roving `tabindex` (1 Tab stop for the entire grid):** Only the single active cell holds `tabindex="0"`; every other cell holds `tabindex="-1"`. `Tab` enters the grid once at the active/last-focused cell, and the next `Tab` exits the grid cleanly. (Update `tabindex` dynamically as arrow keys move focus.)
  - **Mount the editor on demand:** Render resting cells as crisp, lightweight text (with a subtle hover/focus affordance so editability is still obvious — e.g., focus ring + subtle dashed underline or pencil cue on hover, not 200 permanent heavy rectangles). Mount `<input>` only for the single cell currently being edited, selecting its text on `Enter`/`F2` entry or seeding the typed character when users start typing directly.
  - **Match input semantics to the data:** On numeric cells (Qty, Unit Price, Discounts), right-align resting numbers with `tabular-nums`, use `inputmode="decimal"` (or `"numeric"` for integer quantities) instead of bare `type="text"` with no hints, and keep formatting separate from raw edit state (e.g., display `$1,240.50` when resting, edit `1240.50` when active). Keep `type="text"` + `inputmode="decimal"` rather than `type="number"` if you need custom currency/comma parsing without browser spinner quirks or scroll-wheel accidental value changes.

#### 6. No live region or visible status text for edit mode, validation failures, or saves — *Medium-High (validation/save failures: High)*
- **Why it's #6:** It ranks last only because #1–#2 actively corrupt data and #3–#5 break structure and movement — however, **silent save and validation failures are themselves unacceptable in a pricing tool**. Without visible status text and ARIA live regions, sighted users don't know if an edit persisted, and screen-reader users get zero confirmation of mode switches, errors, or recalculated totals.
- **What to change:**
  - **Add a persistent visible status indicator** near the table header/toolbar (e.g., `"All changes saved"`, `"Saving…"`, `"1 validation error — Row 4, Unit Price"`, `"Save failed — Retry"`). Don't rely on fleeting toasts alone.
  - **Wire two distinct live regions:**
    - **Polite (`role="status" aria-live="polite" aria-atomic="true"`):** Short, debounced updates for state transitions — e.g., `"Editing Row 4, Unit Price"`, `"Saved. Extended Cost updated to $412.50"`, `"Edit canceled. Restored $15.00"`. (Do *not* announce every arrow-key move here; let the cell's own accessible name speak.)
    - **Assertive (`role="alert"`):** Validation failures and failed saves — e.g., `"Unit Price must be a positive number. Change not saved."`
  - **Bind errors directly to the cell:** Set `aria-invalid="true"` on the offending cell/editor and link `aria-describedby` to the visible error message (inline or row-level summary), paired with a clear non-color cue (error icon + border + text).
  - **Recalculation feedback:** Briefly highlight an updated `Extended Cost` cell when a source value saves (respecting `prefers-reduced-motion`).

---

### Target Interaction Model (Reference Spec)

| State / Cell Type | Focus & `tabindex` | Arrow Keys | `Enter` / `F2` / Typing | `Escape` | `Tab` / `Shift+Tab` |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Navigation mode** (editable cell) | Active `<td>` has `tabindex="0"`; others `-1` | Move 1 cell in 2D | Enter Edit mode (select text / seed char) | No-op (stay in grid) | Exit grid to next/prev page control |
| **Edit mode** (single active `<input>`) | `<input>` holds focus | Move text caret inside input | `Enter`: validate → commit → exit to cell (or move down) | Cancel, discard draft, restore value, return focus to cell | Validate → commit → advance to next/prev editable cell (or exit at boundary; pick one and stay consistent) |
| **Calculated cell** (`Extended Cost`) | `<td>` has `aria-readonly="true"`, navigable via roving `tabindex` | Move 1 cell in 2D | Show `"Calculated from Qty × Price"` note; never open editor | Dismiss note if open | Same as Navigation mode |

---

### Recommended Fix Order (and One Decision for v1)

1. **Fix data integrity first (#1 and #2):** Lock down `Extended Cost` as non-editable computed output, and decouple `draftValue` from `committedValue` so `Escape` cleanly cancels without triggering blur-save.
2. **Choose one grid architecture before shipping (#3, #4, and #5) — do not ship a hybrid:**
   - **Option A (Recommended): True ARIA `grid` with roving `tabindex` and on-demand editing.** Best fit for a 25×8 vendor-pricing sheet: 1 Tab stop, fast column scanning, no visual box-soup, real keyboard UX.
   - **Option B (Fallback if v1 deadline can't fit full keyboard grid work): Honest semantic `<table>`.** Remove `role="grid"`, remove `tabindex="0"` from cell wrappers, use real `<table>`/`<th scope>`/`<tr>`/`<td>` and `<button>` row actions, and explicitly label every input (or provide a per-row Edit toggle). A clean, honest HTML table is far better than a broken `role="grid"`.
3. **Add status, validation, and live regions (#6):** Ship the visible table-level save/error indicator, cell-level `aria-invalid` + `aria-describedby`, polite `role="status"`, and assertive `role="alert"` together with step 1's validation gate.
4. **Minimum pre-ship verification:**
   - Complete a keyboard-only pass: enter grid in 1 Tab, exit in 1 Tab, navigate 2D with arrows, verify `Extended Cost` rejects typing, type invalid/partial text and hit `Escape` (verify value reverts and no API call fires), enter an invalid price and hit `Enter` (verify error appears and committed value holds).
   - Smoke-test with VoiceOver or NVDA: confirm row + column names announce on cell move, edit mode announces, `Extended Cost` announces as read-only, errors announce immediately, and saved updates announce politely.

### Not Assessed (Outside This Description)
This critique covers only the six behaviors you described. Before final v1 sign-off, also confirm currency/decimal formatting and paste behavior (especially pasting from Excel), network-failure retry/rollback when a save fails server-side, mobile/narrow-viewport horizontal scrolling (pinned identifier column), and column sorting/filtering rules while a cell has unsaved edits.
