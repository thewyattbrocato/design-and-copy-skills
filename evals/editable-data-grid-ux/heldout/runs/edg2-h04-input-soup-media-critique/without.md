Below is a severity-ranked audit of the 35 × 8 (280-cell) inline-editable campaign sheet, followed by concrete fixes, a unified keyboard contract, and a phased rollout plan.

> **Ranking principle:** Issues are ranked by **irreversibility and blast radius in media buying** (unintended live spend → silent budget corruption / multi-row data loss → unfixable validation errors → keyboard/DOM friction), separately from the **implementation order** noted at the end.

---

### Severity & Priority Matrix

| Rank | Severity | Issue | Primary Failure Mode | Standards / Heuristics | Rollout |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **1** | **P0 — Critical** | **#2** `Enter` submits `<form>` & publishes | Accidental live campaign publish / real spend commitment | WCAG 2.2 SC 3.3.4 (Error Prevention: Financial); HTML implicit submission | **Wave 1** (Hotfix) |
| **2** | **P0 — Critical** | **#3** `Escape` closes drawer & discards 12 rows | Deterministic loss of multi-row unsaved work | WAI-ARIA APG *Dialog* & *Grid* layering; Nielsen #3, #5; SC 3.3.4 | **Wave 1** (Hotfix) |
| **3** | **P0/P1 — High** | **#5** `<input type="number">` wheel mutates budget | Silent financial data corruption while scrolling | Nielsen #5; SC 3.3.4; GOV.UK/USWDS numeric-input guidance | **Wave 1/2** |
| **4** | **P1 — High** | **#4** Light-pink border-only validation errors | Invisible, color-only, unactionable errors | WCAG 2.2 SC 1.4.1 (A), 1.4.11 (AA), 3.3.1 (A), 3.3.3 (AA), 4.1.3 (AA), 1.4.13 (AA) | **Wave 2** |
| **5** | **P1 — High** *(Foundation)* | **#1** 280 always-mounted `<input>`/`<select>` | 280-Tab blowout, SR/autofill noise, DOM overhead | WAI-ARIA APG *Data Grid* (roving `tabindex`); SC 2.4.1, 2.4.3 | **Wave 2** *(unifies #2, #3, #5)* |

---

### Detailed Audit & Prescribed Fixes

#### Rank 1 (P0) — Issue #2: Pressing `Enter` in a budget cell publishes the campaign
* **Root cause:** Under the HTML Living Standard, pressing `Enter` in a single-line `<input>` inside a `<form>` fires implicit submission on the first `<button>` without an explicit `type` (since buttons default to `type="submit"`).
* **Blast radius:** Spreadsheet users *reflexively* hit `Enter` to commit a cell. In a media-buying tool, that turns a routine keystroke into an immediate, externally visible ad-network mutation and live spend change.
* **Prescribed fixes:**
  1. **Kill implicit submission immediately:** Set `type="button"` on all toolbar/row/drawer buttons (including Save Draft, Cancel, Filters, etc.) and decouple the grid from the publishing `<form>` (or guard `<form onSubmit={(e) => e.preventDefault()}>`). Publishing should only happen via an explicit **Publish** action click.
  2. **Separate Draft Save from Live Publish:** Make **Save draft** persist safely to your backend/state without pushing live; gate **Publish** behind a **pre-publish review dialog** showing modified row count, budget delta (e.g., `+$4,200/day across 6 campaigns`), and warning/error totals.
  3. **Scope `Enter` to cell commit (with IME safety):** On cell `keydown`, ignore active IME composition (`e.nativeEvent.isComposing || e.keyCode === 229`), then `e.preventDefault()`, commit the cell to draft state, run validation, and move down one row (`row + 1, col`; `Shift+Enter` moves up; stay on cell if on the last row). Do **not** prevent users from leaving an invalid cell—flag it (see Rank 4) and block Publish instead.
  4. **Check non-text controls:** Ensure pressing `Enter` inside a `<select>` or custom combobox selects/commits the option instead of bubbling into form submission.
  5. **Add `noValidate` on any enclosing `<form>`** once custom cell validation is in place so native browser validation tooltips don't conflict with your error UI.
* **Edge cases:**
  * Check for global hotkey listeners (`Cmd/Ctrl+Enter`) that might still trigger Publish while a cell is focused.
  * Ensure clicking a row-level action button doesn't fire the cell's `onBlur` after navigation.
* **Acceptance test:** Focus a daily budget cell, type `2500`, press `Enter`. Zero network publish requests fire; the draft updates to `$2,500.00`, focus moves to the next row's budget cell, and the Publish button remains un-triggered.

---

#### Rank 2 (P0) — Issue #3: Pressing `Escape` in a cell closes the drawer and discards 12 rows
* **Root cause:** Two compounding bugs: (1) `Escape` is not intercepted and consumed by the innermost active control (cell editor, open dropdown, datepicker), so it bubbles to the drawer's dismiss handler; (2) the drawer has no **dirty-state guard** before unmounting unsaved multi-row state.
* **Blast radius:** Pressing `Escape` to cancel a single typo deterministically destroys work across every modified row in the session.
* **Prescribed fixes:**
  1. **Enforce strict Escape layering (innermost layer wins):**
     * Layer 1 (IME composing): Browser cancels composition; grid and drawer ignore it.
     * Layer 2 (open `<select>`/popover/datepicker inside cell): Closes only the popup; cell remains in edit mode.
     * Layer 3 (active cell editor): Reverts cell draft to its pre-edit snapshot, exits edit mode, keeps focus on that **same `gridcell`**, and stops propagation.
     * Layer 4 (grid navigation mode — no active editor): `Escape` bubbles to the drawer.
     * **Critical implementation pitfall:** Many drawer libraries (Radix, Headless UI, custom `window` listeners, native `<dialog>`) listen in the **capture phase** or directly on `document`/`window`, so React's synthetic `e.stopPropagation()` alone can fail to block them. Either check shared state in the drawer (`if (isEditingCell || hasOpenPopover || e.defaultPrevented) return;`) or call `e.nativeEvent.stopImmediatePropagation()` when closing an inner layer (shared state + explicit `onEscapeKeyDown={(e) => { if (isEditingCell) e.preventDefault(); }}` is more reliable).
  2. **Add a dirty-state confirmation guard on *all* drawer exit paths** (`Escape` in navigation mode, `×` close button, backdrop click, route change, and `window.beforeunload`):
     * When `dirtyRowCount > 0`, show a confirmation prompt naming the exact blast radius: *"Discard unsaved edits in 12 rows?"*
     * Actions: **Keep editing** *(default focus — safe option)*, **Save draft & close** *(if supported)*, and **Discard 12 edits** *(destructive styling)*.
     * Disable accidental backdrop click-to-close while dirty (or route it through the same prompt).
  3. **Preserve focus restoration:** After canceling an edit with `Escape`, restore focus to the cell (never drop it to `<body>`). After confirming drawer close, restore focus to the button that opened the drawer.
  4. **Defense-in-depth:** Keep a lightweight per-session undo history (`Cmd/Ctrl+Z` reverts last committed cell edit) or local draft recovery so accidental discards are recoverable.
* **Acceptance test:** Edit 12 rows. Edit row 13's budget cell, change value, press `Escape` → row 13 reverts to its prior value, focus remains on row 13's cell, drawer stays open, and all 12 dirty rows remain intact. Press `Escape` a second time (now in navigation mode) → confirmation modal appears with focus on **Keep editing**.

---

#### Rank 3 (P0/P1) — Issue #5: `<input type="number">` wheel scrolling silently mutates budgets
* **Root cause:** Browsers natively increment/decrement a focused `<input type="number">` on vertical mousewheel/trackpad events (and on `ArrowUp`/`ArrowDown`), plus strip/mangle currency formatting, allow `e`/`E`/`+`/`-` characters, and introduce locale-dependent decimal bugs.
* **Blast radius:** In a vertically scrollable 35-row drawer, scrolling past a focused budget cell silently shifts spend (potentially multiplied by `step`) with zero alert—making it arguably *more* dangerous than a loud crash when saved/published unnoticed.
* **Prescribed fixes:**
  1. **Replace `<input type="number">` with `<input type="text" inputMode="decimal">`:**
     * Add `autoComplete="off"`, `spellCheck={false}`, and `inputMode="decimal"` (gives touch devices a numeric keypad without number-input wheel/stepper hazards).
     * **View mode:** Format cleanly (`$1,250.00`) with `font-variant-numeric: tabular-nums` and right alignment so decimals align vertically across all 35 rows and cells don't shift width on edit.
     * **Edit mode:** Populate raw editable numeric text (e.g., `1250.00` or accept pasted `$1,250.00` / `1,250`). Strip currency symbols, whitespace, and thousands separators on parse; validate explicitly against finite number, currency precision (≤ 2 decimals), non-negative, and channel min/max bounds (e.g., reject `1e4`, `NaN`, `-50`, `12.345`).
     * Eliminate accidental `ArrowUp`/`ArrowDown` stepping too—in a grid, vertical arrows should navigate rows (when not editing), not quietly bump a budget.
  2. **Why stopgaps fall short (if a temporary hotfix is needed first):**
     * Hiding spinners with CSS (`appearance: textfield` / `::-webkit-inner-spin-button`) is purely visual and does **not** disable wheel or Arrow-key stepping.
     * Calling `e.preventDefault()` in a non-passive `wheel` listener prevents value change **but breaks scrolling the table/drawer**.
     * `onWheel={(e) => e.currentTarget.blur()}` stops subsequent ticks, but momentum scrolls on macOS trackpads can still tick once before blur, and `blur()` unexpectedly commits/validates mid-scroll. Treat it strictly as a stopgap until `type="text" inputMode="decimal"` ships.
* **Reference cell parser/input setup:**
  ```tsx
  <input
    type="text"
    inputMode="decimal"
    autoComplete="off"
    spellCheck={false}
    className="tabular-nums text-right"
    value={draftText}
    onChange={(e) => setDraftText(e.target.value)}
  />
  ```
* **Acceptance test:** Focus a `$1,000.00` budget cell and perform rapid vertical trackpad/mousewheel scrolling across all 35 rows. The sheet scrolls smoothly and the budget remains exactly `$1,000.00` (no dirty indicator, no mutation). Pasting `$2,450.50` parses cleanly; typing `1e5` or `-10` triggers a clear validation error.

---

#### Rank 4 (P1) — Issue #4: Validation errors show only a light-pink border (no icon or message)
* **Root cause:** Single-channel, low-contrast visual encoding with no programmatic invalid state, no error copy, and no sheet-level summary.
* **WCAG & UX failures:**
  * **SC 1.4.1 (Use of Color — A):** Border tint alone fails for color-blind (~8% of males) and low-vision/grayscale users.
  * **SC 1.4.11 (Non-text Contrast — AA):** Light pink on white typically sits around `1.3:1–1.8:1`—well below the required `3:1` for UI boundaries/state indicators.
  * **SC 3.3.1 (Error Identification — A) & 3.3.3 (Error Suggestion — AA):** Users aren't told *what* failed or *how* to fix it.
  * **SC 4.1.3 (Status Messages — AA):** Screen readers receive no invalid state or summary announcement.
* **Prescribed fixes:**
  1. **Multi-channel, high-contrast cell styling (zero layout shift):**
     * Border/outline: `2px` high-contrast error red (≥ `3:1` against background, e.g., `#B91C1C` on `#FFFFFF` ≈ `6.4:1`) rendered via `outline` or `box-shadow: inset` so row heights and column widths never jump.
     * Icon: Persistent inline alert icon (`aria-hidden="true"`) inside a reserved right-side padding slot (or left gutter inside text cells) so toggling errors doesn't reflow text.
     * Distinct visual states: differentiate **Error** (blocks Publish; red + alert icon), **Warning** (e.g., `>50%` budget spike; amber + warning icon; publishable with confirm), and **Dirty/Unsaved** (neutral/blue dot or left bar).
  2. **Actionable, rule-specific copy in a dense grid (no row expansion jitter):**
     * Write messages as **[Value/Field] + [Rule violated] + [Concrete fix]** — e.g., *"Daily budget ($5.00) is below the $10.00 channel minimum. Enter $10.00 or higher."* (never *"Invalid"*).
     * Show an **anchored error popover/tooltip** on cell focus, edit, hover, or icon click — ensure it stays open while hovered/focused and is dismissible via `Escape` (SC 1.4.13) without covering the cell input itself.
     * For **cross-cell errors** (e.g., `End Date < Start Date`, `Daily × Days > Lifetime Cap`), mark *both* cells with the shared message referencing the paired column.
  3. **Programmatic accessibility:**
     * Set `aria-invalid="true"` and `aria-describedby` pointing to the cell's error text on **both** the `role="gridcell"` (in view mode, referencing a visually hidden span or active-error region so screen readers announce it immediately upon arrowing into the cell) and the mounted `<input>`/`<select>` (in edit mode).
     * Provide a **sheet-level summary bar** above the grid (e.g., *"3 errors prevent publishing · Filter to errors · Next error"*), updated politely via `role="status"` / `aria-live="polite"` on commit/save/publish attempt (avoid `role="alert"` per keystroke). Each summary item should be a button that focuses and selects the offending cell.
  4. **Validation timing:** Validate on commit/blur/save attempt; **clear** the error eagerly as soon as the input becomes valid while typing ("punish late, reward early").
* **Acceptance test:** Grayscale mode and keyboard-only pass: entering `$5.00` into a cell with a `$10.00` minimum and pressing `Enter` displays a ≥ `3:1` border + icon, announces the full error message via screen reader on cell focus, increments the summary bar count with a working jump link, and clears immediately upon correcting to `$10.00`.

---

#### Rank 5 (P1 — Structural Foundation) — Issue #1: 280 always-mounted inputs/selects (280 Tab stops)
* **Root cause:** The sheet treats every cell as a permanently interactive form control rather than an ARIA Data Grid with decoupled navigation and editing modes.
* **Blast radius:** Reaching Save from the toolbar requires **280 Tab presses** (more if rows contain links, checkboxes, or row-action buttons). Screen readers enumerate 280 consecutive unnamed/noisy form controls, browser autofill/password extensions spam cells, and mounting 280 controlled inputs/selects creates avoidable re-render/paint cost.
* **Prescribed fixes:**
  1. **Adopt the W3C WAI-ARIA APG *Data Grid* pattern with roving `tabindex`:**
     * Use `role="grid"` → `role="row"` → `role="columnheader"` / `role="gridcell"` (with `aria-rowcount={36}` / `aria-colcount={8}` or total including read-only columns, and explicit `aria-label` or `aria-labelledby` linking row campaign name + column header for edit controls).
     * **Single Tab stop:** Only **one** cell in the entire grid holds `tabindex="0"` (the active cell, defaulting to the first editable cell and remembered when leaving/re-entering the grid). All other 279 cells hold `tabindex="-1"`. Tabbing from toolbar → grid → Save drops from **280 Tab presses to 2** (a 99.3% reduction).
  2. **Render lightweight read/view mode by default; mount the editor only on the active cell:**
     * Inactive cells render plain semantic text (`<span>`, formatted currency, status badge) — zero `<input>`/`<select>` nodes in the DOM for the 279 non-editing cells.
     * Keep **editable affordance** visually clear without mounting inputs (e.g., subtle cell hover border, crisp active focus ring, pencil/caret cue on hover for text/select columns, right-aligned tabular numbers for budgets).
     * Mount the single `<input>` or `<select>` only when entering **edit mode** (`Enter`, `F2`, double-click, single-click if product prefers rapid editing, or typing a printable character — seeding the input with that character when appropriate). On commit/cancel, unmount it and restore focus to the `gridcell`.
  3. **If the business requires all inputs mounted short-term:** At minimum, immediately apply roving `tabindex` (`tabindex="-1"` on inactive inputs, `0` on the active one) and provide a **Skip to Save / Jump to toolbar** link or shortcut, while scheduling the view/edit unmount refactor.
* **Bonus payoff:** Unmounting inactive controls eliminates 279 potential wheel-scroll targets (reinforcing Rank 3), cuts DOM/re-render weight, prevents browser autofill popups, and gives Rank 2 (`Escape`) and Rank 1 (`Enter`) a single explicit `isEditingCell` state flag.
* **Acceptance test:** Starting from the toolbar, pressing `Tab` once focuses the grid's active cell; pressing `Tab` a second time focuses the **Save** button. Inspecting the DOM in view mode shows **0** `<input>`/`<select>` elements inside the grid rows (and **1** while editing a cell).

---

### Unified Keyboard & Interaction Contract

Implementing all five fixes against one explicit two-mode state machine prevents conflicts between handlers:

| Input | Navigation Mode (cell focused, not editing) | Edit Mode (single cell editor mounted) |
| :--- | :--- | :--- |
| **`Tab` / `Shift+Tab`** | Exit grid immediately to **Save** / **Toolbar** (1 Tab stop) | Commit cell edit & move to next/prev editable cell (exit grid past final/first cell) |
| **`Arrow` keys** | Move active cell (updates roving `tabindex="0"`) | Native caret motion (text input) or option selection (select) |
| **`Home` / `End`** | First / last editable cell in current row | Start / end of text in active input |
| **`Ctrl/Cmd + Home/End`** | First cell in row 1 / last cell in row 35 | — (allow normal input behavior or ignore) |
| **`Enter`** | Enter Edit Mode on active cell *(never submits form)* | Commit edit (if not IME composing), validate, move to `(row + 1, col)` *(never submits form)* |
| **`Shift+Enter`** | — | Commit edit, validate, move to `(row - 1, col)` |
| **`F2`** | Enter Edit Mode (caret at end, no overwrite) | Optional: toggle caret/selection or commit |
| **Printable char / click** | Enter Edit Mode (typing seeds input; replace value) | Insert character |
| **`Escape`** | If no popup open, bubble to drawer → **dirty-state confirm** if `dirtyRowCount > 0` | If IME/popup open: close only that layer. Else: **revert cell**, exit Edit Mode, keep focus on cell |
| **`Mousewheel`** | Scrolls sheet/drawer smoothly | Scrolls sheet/drawer smoothly — **never mutates numeric value** |

*(Tip: Double-check `event.defaultPrevented` and `event.nativeEvent.isComposing` on every `Enter`/`Escape` branch.)*

---

### Recommended Implementation Sequence

1. **Wave 1 — Immediate Safety Hotfixes (ship first, lowest risk):**
   * Switch all non-publish buttons to `type="button"` and block implicit `<form>` submit on `Enter` (**#2**).
   * Add a dirty-state confirmation guard on every drawer exit path + stop `Escape` from closing the drawer while a cell or popup is active (**#3**).
   * If the full input swap isn't ready yet, immediately guard wheel events on number inputs as a temporary stopgap (**#5**).
2. **Wave 2 — Architectural Unification (one cohesive PR/sprint):**
   * Refactor grid to **view-mode cells + single mounted editor + `role="grid"` roving `tabindex`** (**#1**) governed by the keyboard contract above.
   * Replace `<input type="number">` with `<input type="text" inputMode="decimal">` + currency parser/formatter + tabular numerals (**#5**).
3. **Wave 3 — Accessible Error UX & Regression Tests:**
   * Ship ≥ `3:1` border + reserved alert icon + actionable anchored popover + `aria-invalid`/`aria-describedby` + sheet-level polite error summary bar with jump links (**#4**).
   * Add a **pre-publish confirmation diff** (changed rows + daily budget delta) (**#2** hardening) and automated Playwright/Cypress E2E tests verifying:
     * `Tab` count toolbar → Save = `2` (zero hidden traps).
     * `Enter` in budget cell triggers `0` publish requests.
     * `Escape` in cell keeps drawer open and preserves all 12 dirty rows; second `Escape` prompts before discard.
     * Scrolling over a focused budget cell causes `0` value change.
     * Invalid cell meets `3:1` contrast, exposes `aria-invalid="true"` + linked message text via accessibility tree, and appears in the summary bar.

If you'd like to share the component code (or framework—React/TanStack Table, AG Grid, etc.), I can turn these prescriptions into exact drop-in code changes.
