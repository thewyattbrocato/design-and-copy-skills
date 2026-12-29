**Verdict: Hold v1.** Do not ship this build as described. Two issues actively corrupt financial/pricing data, and the remaining four stem from one architectural mismatch: rendering 200 permanent `<input>` boxes inside a half-implemented `role="grid"` with no Navigation vs. Edit mode and no feedback layer.

25 rows × 8 columns (200 cells) is a comfortable size for a non-virtualized DOM grid—the core data footprint is fine. The fixes below address interaction, data integrity, and accessibility cleanly.

---

### Ranking at a Glance (Worst-First)

| Rank | Issue | Severity | Primary Risk / Standard | Root Fix |
| :--- | :--- | :--- | :--- | :--- |
| **1** | `Escape` blurs and saves half-typed text immediately | **P0 — Blocker** | Silent data corruption; breaks reversibility (WCAG 3.3.4) | Buffer draft state; `Escape` reverts and discards |
| **2** | `Extended Cost` looks editable and lets users overwrite formula output | **P0 — Blocker** | Breaks row/total invariants; deceptive affordance (WCAG 1.4.1, 4.1.2) | Make cell `aria-readonly`, remove `<input>`, distinct styling, derive server-side |
| **3** | Broken `role="grid"`, clickable `<div>` rows, double `tabindex="0"` (cell + input) | **P0 — Blocker** | **400 Tab stops**; invalid ARIA tree breaks screen readers (WCAG 1.3.1, 2.1.1, 2.4.3, 4.1.2) | Use semantic `<table>` + valid grid roles, remove `<div>` handlers, roving `tabindex` |
| **4** | 200 permanent live `<input type="text">` boxes in default Tab order | **P1 — Critical** | Keyboard fatigue (still 200 stops after fixing #3), visual box-soup, unvalidated text | Render formatted text by default; mount `<input>` only in the active editing cell |
| **5** | No live region or visible status text (edit mode, errors, saves) | **P1 — High** | Blind saves/silent validation failures (WCAG 3.3.1, 3.3.3, 4.1.3) | Visible status bar + inline errors + persistent `role="status"` / `role="alert"` regions |
| **6** | Arrow keys only move the text caret; no grid navigation | **P1 — High** | Violates `role="grid"` contract; slow high-volume editing (WCAG 2.1.1) | Separate Navigation mode from Edit mode and route keys per mode |

---

### Detailed Critique & Exact Changes

#### 1. `Escape` blurs and immediately commits half-typed text (**P0 — Blocker**)
* **Why it's worst:** In a vendor-pricing table, `Escape` is the universal *cancel* contract. Persisting partial input (e.g., `"12."`, `"$0"`, or an accidentally deleted price) turns an aborted edit into corrupted procurement data with no obvious way to notice or recover.
* **What to change:**
  * Separate **draft value** (local editor state) from **committed value** (table/server state). Never mutate the backing record on every keystroke.
  * **`Escape`:** Discard the draft, restore the exact pre-edit committed value, unmount/exit Edit mode, return focus to the gridcell, and announce cancellation (e.g., `"Edit canceled. Restored to $14.50."`).
  * **`Enter` / `Tab` / blur:** Run validation *before* committing. If invalid, **do not save**—keep the user in Edit mode (or explicitly revert to the prior committed value on outside click if your team prefers no sticky focus) and show the inline error.
  * Add a lightweight **Undo** action (`Ctrl/Cmd+Z` or a brief Undo control in the save status bar) for the last committed cell edit.

#### 2. Calculated `Extended Cost` cells look identical to editable cells and allow overwriting (**P0 — Blocker**)
* **Why it's #2:** Letting users type over derived values destroys the core pricing invariant—`Extended Cost` silently drifts from `Qty × Unit Price`, causing subtotals, invoices, or POs to disagree with inputs. Making it look identical invites accidental edits on every row.
* **What to change:**
  * **Semantics & DOM:** Remove the `<input>` entirely. Render formatted plain text inside a `<td>` / `role="gridcell"` with `aria-readonly="true"`. (Prefer `aria-readonly="true"` over `disabled`: users and screen readers still need to arrow onto, read, and copy calculated totals.)
  * **Visual affordance (non-color cues per WCAG 1.4.1):**
    * Subtle muted/tinted cell background (keep text contrast ≥ **4.5:1** per WCAG 1.4.3—do not render faint low-contrast gray numbers).
    * No input border, hover-edit cue, or text cursor (`cursor: default`).
    * Right-align numeric columns and apply `font-variant-numeric: tabular-nums` so decimals line up vertically for fast scanning.
    * Header cue: label or tag the column clearly (e.g., `"Extended Cost (auto)"` or a small formula icon with a visible sub-label like `"Qty × Unit"`).
  * **Data integrity:** Strip/ignore any client-sent `Extended Cost` value in your API payload and recompute it server-side as the source of truth.
  * **If overrides are genuinely a business requirement:** Do not overwrite the formula cell. Model overrides as a separate, explicitly labeled adjustment/override field with an `"Overridden"` indicator and a reset-to-formula control.

#### 3. Broken `role="grid"` semantics, `<div>` rows with click handlers, and double `tabindex="0"` (**P0 — Blocker**)
* **Why it's #3:** `200 cell wrappers × 200 inner <input>s = 400 sequential Tab stops` before a keyboard user can even reach a Save, Export, or Add Row button below the table. Worse, declaring `role="grid"` tells assistive tech (NVDA/JAWS) to switch into composite-widget interaction mode, promising spreadsheet arrow-key navigation that isn't there—which makes it *harder* to use than a plain HTML table. Clickable `<div>` rows have no role, focus, or keyboard activation (WCAG 2.1.1, 4.1.2).
* **What to change:**
  * Build on a native semantic **`<table>`** (`<thead>`, `<tbody>`, `<tr>`, `<th scope="col">`, `<td>`), then layer `role="grid"` on `<table>` *only if* you ship full keyboard grid navigation (see #6 and the fallback option below).
  * Remove `click` handlers from `<div>` rows. Handle cell click/double-click on the `<td>` / `gridcell` (or via a single delegated listener on `<tbody>` resolving `event.target.closest('td[role="gridcell"]')`). If rows have their own actions (select, expand, delete), put a real `<button>` or `<input type="checkbox">` inside a dedicated cell.
  * Use **roving `tabindex`**: exactly **1** cell in the entire 25×8 grid has `tabindex="0"` at any time (initially row 1, col 1; thereafter the last focused cell); all other 199 cells have `tabindex="-1"`. Ensure there is never a nested focusable wrapper *and* focusable input simultaneously in Tab order.
  * When an `<input>` is mounted in Edit mode, move focus straight into it and ensure the cell wrapper itself is no longer a separate Tab stop while editing.
  * If you later paginate, filter, or virtualize rows, add `aria-rowcount`, `aria-colcount`, `aria-rowindex`, and `aria-colindex`.

#### 4. 200 permanent live `<input type="text">` boxes all in default Tab order (**P1 — Critical**)
* **Why it's #4:** Even after removing the duplicate wrapper `tabindex="0"`, leaving 200 live `<input>` elements in the page keeps **200 Tab stops** in the grid, creates noisy "box soup" that hides price anomalies during visual scanning, floods screen readers with repetitive `"edit text…"` announcements, and loses proper formatting/input hints (`type="text"` with no `inputmode` accepts arbitrary garbage and gives mobile/tablet users the wrong keyboard).
* **What to change:**
  * **Default (Navigation mode):** Render clean formatted text in every cell (e.g., `"$14.50"`, `"1,250"`). Show a subtle edit affordance (border/pencil icon) *only* on the hovered or focused editable cell so scannability stays crisp while editability remains discoverable.
  * **On edit (Edit mode):** Mount **one** `<input>` inside the single active editable cell.
    * Give it a contextual accessible name combining row + column (e.g., `aria-label="Unit Price for [item/SKU], row 3"`).
    * For currency/quantity fields, prefer `type="text" inputmode="decimal"` (or `"numeric"` for integer counts) with explicit parsing/validation—avoid `<input type="number">`, which lets accidental scroll-wheel or arrow-key presses silently change prices.
  * **Keep keyboard focus crisp:** Use a clearly distinct focus ring (≥ **3:1** non-text contrast per WCAG 1.4.11, 2.4.7) separating *selected cell* (solid outline) from *active input* (elevated box + cursor).

#### 5. No live region or visible status text for edit mode, validation failures, or saved changes (**P1 — High**)
* **Why it's #5:** In an inline-edit vendor-pricing table, silence is dangerous. Both sighted and screen-reader users need to know whether a change actually persisted, failed validation, or hit a network error before moving on or closing the tab.
* **What to change:** Add **both** a visible feedback layer and screen-reader live regions (WCAG 3.3.1, 3.3.3, 4.1.3):
  * **Visible UI:**
    * **Table-level status text** in the toolbar/header: `"All changes saved"`, `"Saving…"`, `"1 validation error — not saved"`, or `"Save failed — Retry"`.
    * **Inline cell error state** when validation fails: non-color error icon + error border + concise recovery text (e.g., `"Enter a number greater than 0"`), linked to the active `<input>` via `aria-invalid="true"` and `aria-describedby`.
    * **Mode indicator:** Visually distinguish Navigation mode vs. Edit mode (and show a brief hint bar like `"Enter to edit · Esc to cancel"` when helpful).
  * **ARIA live regions** (mount both **empty** on initial page load and update their text content—dynamically inserting new live-region nodes causes missed announcements):
    * Polite (`role="status" aria-live="polite" aria-atomic="true"`): mode entry (`"Editing Unit Price, row 3. Press Enter to save, Escape to cancel."`), saved edits (`"Saved Unit Price $12.40. Extended Cost updated to $310.00."`), canceled edits (`"Canceled. Restored to $14.50."`), and attempted edits on read-only cells (`"Extended Cost is calculated automatically and cannot be edited."`).
    * Assertive (`role="alert" aria-live="assertive"`): reserve strictly for validation errors and failed server saves (never fire on every keystroke). If the same error triggers twice consecutively, ensure text updates cleanly so screen readers re-announce it.

#### 6. Arrow keys only move the text caret instead of navigating the grid (**P1 — High**)
* **Why it's #6:** High-volume pricing work relies on fast 2D movement, and `role="grid"` explicitly promises arrow-key cell navigation. Because inputs are permanently active, arrow keys are trapped inside whichever text box happens to have focus.
* **What to change:** Implement the two-mode keyboard contract below (note that fixing #3 and #4 makes this straightforward).

---

### Target Keyboard & Interaction Matrix

| Key / Action | Navigation Mode (focus on cell) | Edit Mode (focus inside `<input>`) | Read-only Cell (`Extended Cost`) |
| :--- | :--- | :--- | :--- |
| **`Tab` / `Shift+Tab`** | Exits grid to next / previous focusable element outside table | Validates & commits, then moves to next / previous editable cell—exits grid cleanly after last/first cell (**no wrap trap**) | Same as Navigation Mode (`Tab` exits grid) |
| **`ArrowUp` / `ArrowDown` / `ArrowLeft` / `ArrowRight`** | Moves roving focus one cell in that direction (clamped at edges) | `Left`/`Right` move text caret inside input (stop propagation); `Up`/`Down` stay inside input (safest) or validate-commit & move row | Navigates normally so users can read & copy |
| **`Home` / `End`** | First / last cell in current row | Start / end of text inside input | Same as Navigation Mode |
| **`Ctrl+Home` / `Ctrl+End`** | First / last cell in entire grid | Start / end of input (default text behavior) | Same as Navigation Mode |
| **`Enter` / `F2`** | Enters Edit mode on editable cell | Validates & commits draft; returns focus to cell (or moves down 1 row) | Does not open editor; announces calculated/read-only |
| **`Escape`** | No-op (or clears cell range selection if added) | **Discards draft**, restores pre-edit value, exits to cell | No-op |
| **Click / Double-click** | Single-click focuses cell (Navigation mode); double-click enters Edit mode (prevents accidental overwrites while scrolling) | Standard caret placement / text selection inside input; outside click validates & commits or flags invalid | Focuses cell for reading/copying only |

*(Note: Once in Edit mode, decide explicitly whether `Tab` exits Edit mode or advances to the next editable cell; whichever you pick, never trap `Tab` inside the grid endlessly.)*

---

### Fast Ship Decision for v1

* **Option A — Full Editable Grid (recommended if spreadsheet-speed pricing entry is core):** Ship the semantic `<table>` + `role="grid"` model above with roving `tabindex`, a single mounted `<input>`, buffered `Escape` revert, read-only `Extended Cost`, and dual status/live-region feedback.
* **Option B — Leaner v1 Fallback (if shipping immediately without time for full keyboard mode management):** **Remove `role="grid"` completely.** Ship a plain semantic `<table>` with formatted read-only text and an explicit **Edit** button per row (or per cell) opening inline editing with visible **Save** / **Cancel** buttons. A clean semantic `<table>` with explicit buttons is far better than a broken `role="grid"`.

---

### Pre-Ship Verification Checklist

1. **Cancel safety:** Edit a price halfway (e.g., `"12."`), press `Escape` → old value is restored in both UI and network/state, zero `PATCH`/save calls fire.
2. **Formula integrity:** Click, double-click, press `Enter`, and type on `Extended Cost` → cannot edit, stays readable/copyable, announced as read-only; backend ignores tampered `Extended Cost` payloads.
3. **Tab count:** Press `Tab` from right before the table → lands on active cell (stop 1) → press `Tab` again in Navigation mode → leaves the grid (not 400 stops, not 200 stops).
4. **Screen reader pass (VoiceOver or NVDA):** Verify column headers read with each cell, `Extended Cost` announces as read-only, entering Edit mode reads the cell name + instructions, invalid input triggers an error announcement, and save confirmation/failure announces once.
5. **Failure & edge states:** Enter non-numeric text, negative/zero price (per business rule), and simulate a `500`/offline save → draft never silently saves, visible error text + `role="alert"` appear, and prior value stays intact or retryable.

*(Other areas worth a quick check outside the details provided: color contrast on row borders/muted cells, pagination or virtualization thresholds if Bramwell Foods expects tables well past 25 rows, and audit history/conflict handling if multiple buyers edit the same vendor sheet simultaneously.)*
