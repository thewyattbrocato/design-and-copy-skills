**Verdict: Hold v1.** Two bugs (#1 and #2) can silently corrupt vendor pricing data right now, and the grid's ARIA, focus, keyboard, and feedback layers break both accessibility and day-to-day usability. Fortunately, items #3, #5, and #6 all collapse into one architectural fix: a semantic `<table role="grid">` with roving `tabindex` and a single mounted editor cell at a time.

---

### Ranked Summary (Worst-First)

| Rank | Severity | Problem | Core Risk | Standards / Contract |
| --- | --- | --- | --- | --- |
| **1** | **P0 — Critical** | Calculated `Extended Cost` cells look editable and accept typing | Silent financial corruption; source inputs and derived totals contradict each other | Data integrity; WCAG 1.4.1, 4.1.2 |
| **2** | **P0 — Critical** | `Escape` blurs and immediately saves half-typed text | Inverts universal cancel behavior; turns aborting a typo into data corruption | WCAG 3.3.4; APG Grid pattern |
| **3** | **P1 — High** | `role="grid"` on clickable `<div>` rows + double `tabindex="0"` (cell + input) | Broken screen-reader table structure, keyboard-dead row clicks, **400 Tab stops** | WCAG 1.3.1, 2.1.1, 2.4.3, 4.1.2 |
| **4** | **P1 — High** | No visible status text or live region for edit mode, validation, or saves | Silent failures; neither sighted nor screen-reader users know what saved or failed | WCAG 3.3.1, 3.3.3, 4.1.3 |
| **5** | **P1 — High** | 200 permanent live `<input type="text">` boxes in Tab order | 200-stop Tab trap even after #3; heavy visual noise; poor numeric input UX | WCAG 2.4.3; scanning / input ergonomics |
| **6** | **P2 — High (coupled)** | Arrow keys only move the text cursor inside the focused `<input>` | Violates the `role="grid"` contract it advertises; no 2D navigation or fast entry | WCAG 2.1.1; APG Grid pattern |

*(Item #6 is still a ship-blocker while `role="grid"` is present; it ranks #6 only because it slows down and traps navigation rather than silently corrupting pricing data or hiding save failures.)*

---

### Detailed Findings & Required Changes

#### 1. P0 — Calculated `Extended Cost` cells are indistinguishable from inputs and overwritable
- **Why it fails:** In a vendor-pricing table, letting someone type over a derived result breaks the table's internal math with zero warning. Once `Qty × Unit Price` no longer equals `Extended Cost`, buyers can export bad pricing, dispute invoices, or stop trusting every number on the page.
- **What to change:**
  - **Enforce read-only in the data model, not just the UI.** Recompute `Extended Cost` strictly from committed upstream inputs; reject direct writes, paste, and `Delete`/`Backspace` clears.
  - **Render plain formatted text, not an `<input>`.** (If you ever keep an input-like element, use `readonly`, never `disabled`, which kills readability and focusability.)
  - **Set `aria-readonly="true"`** on the `gridcell` and make it clear in the header or label that it is derived (e.g., `Extended Cost (calc)` or a subtle formula hint such as `Qty × Unit Cost` on tooltip/header description).
  - **Separate editable vs. calculated visually without relying on color alone (WCAG 1.4.1):** give calculated cells a subtle tinted/flat background, **no** input border or edit-on-hover cue, `cursor: default`, right alignment, and `font-variant-numeric: tabular-nums`. Keep them arrow-navigable so users can land on, read, and copy the calculated value.

#### 2. P0 — Pressing `Escape` blurs and saves half-typed text immediately
- **Why it fails:** `Escape` means "undo what I just started" everywhere — spreadsheets, forms, browsers, and operating systems. Saving on `Escape` turns user muscle memory into active data corruption (e.g., typing `12` over `125.00`, hitting `Escape` to abort, and silently committing `12`).
- **What to change:**
  - **Separate `draftValue` from `committedValue`.** Never mutate saved data on keystroke or on `Escape`.
  - **Make `Escape` strictly revert and restore focus:** discard `draftValue`, restore the exact pre-edit `committedValue`, exit edit mode, and return focus to the cell wrapper (do **not** call `.blur()` to drop focus onto `<body>`).
  - **Guard against the `onBlur` race condition:** pressing `Escape` while unmounting or refocusing the cell triggers `onBlur`. Set a cancel flag (e.g., `cancelRef.current = true`) before exiting edit mode so `onBlur` skips committing the canceled draft.
  - **Define explicit blur behavior:** when the user clicks outside mid-edit without pressing `Escape`, validate `draftValue` first — commit **only if valid**; never persist partial/invalid strings like `"12."`, `"$"`, or `"abc"`. On validation failure, keep the previous valid `committedValue` intact and show a persistent inline error state (see #4).
  - **Add Undo where practical:** let native browser undo work inside an active input, and consider single-step `Cmd/Ctrl+Z` revert for the last committed cell change (important under WCAG 3.3.4 for financial data).

#### 3. P1 — Broken `role="grid"` semantics, clickable `<div>` rows, and double `tabindex="0"` (400 Tab stops)
- **Why it fails:**
  - `role="grid"` tells assistive tech to switch into interactive grid/forms mode and expect `row` → `columnheader` / `rowheader` / `gridcell` descendants. Clickable `<div>` rows without proper roles break header-to-cell associations in screen readers (WCAG 1.3.1, 4.1.2).
  - Click handlers on `<div>` rows are unreachable by keyboard (WCAG 2.1.1).
  - Putting `tabindex="0"` on **both** the cell wrapper and the live inner `<input>` doubles the Tab sequence: `25 rows × 8 columns × 2 = 400 Tab stops` just to move past the table (WCAG 2.4.3).
- **What to change:**
  - **Replace `<div>` rows with semantic HTML:** use `<table role="grid">` with `<thead>`, `<tbody>`, `<tr>`, `<th scope="col">`, `<th scope="row">` (for the item/SKU identifier column), and `<td>`. Native table elements carry `row`, `columnheader`, `rowheader`, and `gridcell` semantics automatically and preserve DOM geometry.
  - **Use roving `tabindex` so the whole grid is exactly 1 Tab stop:** only the active cell gets `tabindex="0"`; all other 199 cells get `tabindex="-1"`.
  - **Eliminate double-focus during edit mode:** when a cell enters edit mode and mounts its `<input>`, move focus into the `<input>` and drop the wrapping `<td>` to `tabindex="-1"`. When exiting edit mode, unmount the `<input>`, restore `tabindex="0"` on the active (or destination) `<td>`, and focus that `<td>`.
  - **Remove keyboard-inaccessible row click handlers:** move any row-level action (e.g., open detail drawer, select row) to a real `<button>` or `<input type="checkbox">` inside a dedicated cell, and filter event targets so clicking an editable cell never triggers a row action by accident.

#### 4. P1 — No visible status text or live region for edit mode, validation failures, or saves
- **Why it fails:** Without visible feedback or status announcements, neither sighted nor assistive-tech users can confirm whether a price edit is still uncommitted, failed validation, or actually saved (WCAG 3.3.1, 3.3.3, 4.1.3). On a pricing table, silent save failure looks identical to success.
- **What to change:**
  - **Add one persistent visible status line** near the table header/toolbar (e.g., `Idle`, `Saving…`, `All changes saved at 6:24 PM`, `Save failed — Retry`). Keep its height reserved so text updates do not shift layout.
  - **Add one always-mounted polite live region** (`role="status"` / `aria-live="polite" aria-atomic="true"`) outside the cells — never place `aria-live` inside each of the 200 cells. Announce concise outcomes (`"Updated Unit Price for Item X to $14.50, saved"`, `"Edit canceled, restored $12.00"`) and debounce rapid saves slightly so fast entry doesn't spam a queue of `"Saved…"` announcements.
  - **Announce validation errors assertively + inline:** set `aria-invalid="true"` on the offending cell/editor, render visible inline error text explaining what to fix (WCAG 3.3.3, e.g., `"Enter a number ≥ 0. Previous value $14.50 kept."`), link it with `aria-describedby`, and push the message through a single `role="alert"` region.
  - **Handle edit-mode entry cleanly without chatter:** give the mounted `<input>` an explicit accessible name tying it to its row and column (e.g., `aria-labelledby="<row-header-id> <col-header-id>"` or a clear `aria-label`). Use a concise hint (`"Enter saves, Escape cancels"`) via `aria-describedby` or a brief status prompt above the table — avoid repeating verbose instructions on every cell move.
  - **Add subtle cell-level visual confirmation** (e.g., brief surface flash or tiny saved/error indicator) so sighted users editing row 18 don't have to look up at the toolbar to verify a change.

#### 5. P1 — 200 permanent live `<input type="text">` boxes in Tab order
- **Why it fails:** Even after removing the duplicate wrapper `tabindex="0"`, 200 live inputs still create a 200-stop Tab wall blocking any control below the table (Save, Export, Submit). Visually, 200 permanent boxes drown numerical scanning in border clutter, inflate DOM/event cost, and `type="text"` without `inputmode` gives touch users the wrong keyboard and no formatting contract.
- **What to change:**
  - **Render 199 static cells and at most 1 mounted editor** (the cell currently in edit mode). Swap text → `<input>` only when edit mode starts, and swap back on commit/cancel.
  - **Keep editable cells visibly discoverable without box clutter:** use clean light horizontal row rules (not 200 bordered boxes) plus a subtle cue on editable cells — e.g., muted hover/focus border, light background shift on hover, and a short table-level hint (`"Click or press Enter to edit a cell"`). Distinctly contrast them against read-only calculated cells (#1).
  - **Use `<input type="text" inputmode="decimal" autocomplete="off">` for price/quantity columns** rather than `<input type="number">`: avoids accidental scroll-wheel increments, ugly spinners, and rejected `"$1,234.50"` pastes. Parse currency symbols/commas on commit, format consistently with `Intl.NumberFormat`, and reserve plain text / select inputs for non-numeric columns.
  - **Align data for scanning:** right-align numbers and currency with `tabular-nums`, left-align text labels, and match each header's alignment to its column.

#### 6. P2 (coupled) — Arrow keys only move the text caret (no 2D grid navigation or mode split)
- **Why it fails:** With `role="grid"`, keyboard and screen-reader users expect arrow keys to move cell-to-cell across rows and columns. Trapping arrows inside permanent inputs makes vertical column comparisons and rapid 25-row price entry painful and violates the APG grid contract.
- **What to change:** Implement explicit **Navigation mode** vs. **Edit mode** (see contract below). Note: **if v1 timeline cannot support the full APG grid contract**, drop `role="grid"` and fall back to a read-only semantic `<table>` with a per-row `"Edit"` `<button>` (25 Tab stops) that opens an inline row editor or drawer — don't ship a half-implemented `role="grid"`.

---

### Target Blueprint (Fixes #3, #5, and #6 Together)

#### Keyboard & Mode Contract

| Key | Navigation Mode (focus on `<td>`) | Edit Mode (focus on mounted `<input>`) | Read-Only Cell (`Extended Cost`) |
| --- | --- | --- | --- |
| `Tab` / `Shift+Tab` | Exit grid completely (single Tab stop) | Commit valid draft & move to next/prev editable cell (or exit at bounds) | Same as Navigation mode |
| `ArrowUp` / `ArrowDown` | Move focus 1 row up/down (clamp at edges) | Commit valid draft & move up/down (spreadsheet style), *or* keep caret inside; pick one and stay consistent | Move focus 1 row up/down |
| `ArrowLeft` / `ArrowRight` | Move focus 1 col left/right | Move text caret inside `<input>` (do not steal caret movement) | Move focus 1 col left/right |
| `Home` / `End` | First / last cell in current row | Start / end of text inside `<input>` | First / last cell in current row |
| `Ctrl+Home` / `Ctrl+End` | First / last cell in grid | Standard input behavior | First / last cell in grid |
| `Enter` / `F2` | Enter Edit mode (select all or caret at end) | Commit valid draft, exit Edit mode (optionally move down 1 row on `Enter`) | No-op (keep read-only) |
| Printable character | Enter Edit mode & replace draft (if editable) | Insert character | No-op |
| `Escape` | No-op (or clear selection) | **Discard draft, restore committed value, exit Edit mode, focus `<td>`** | No-op |
| Double-click / Click | Single click focuses cell; double-click (or click active cell) enters Edit mode | Normal caret placement | Focus cell only (allow text copy) |

#### Minimal DOM / ARIA Pattern

```html
<div class="pricing-toolbar">
  <span id="grid-hint">Select a cell and press Enter or double-click to edit.</span>
  <!-- Single persistent status line + polite live region -->
  <div id="grid-status" role="status" aria-live="polite" aria-atomic="true">
    All changes saved
  </div>
  <!-- Separate alert region for validation/save errors -->
  <div id="grid-error" role="alert" aria-live="assertive" aria-atomic="true"></div>
</div>

<table role="grid" aria-label="Bramwell Foods vendor pricing" aria-describedby="grid-hint">
  <thead>
    <tr>
      <th scope="col" id="col-item">Item</th>
      <th scope="col" id="col-price">Unit Price (USD)</th>
      <th scope="col" id="col-ext">Extended Cost (calc)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th scope="row" id="row-1" tabindex="-1">Organic Oats</th>

      <!-- Active cell in Edit mode: td drops to -1, input takes focus -->
      <td tabindex="-1" aria-invalid="false">
        <input
          type="text"
          inputmode="decimal"
          autocomplete="off"
          aria-labelledby="row-1 col-price"
          aria-describedby="grid-error"
        />
      </td>

      <!-- Inactive calculated cell: plain text, aria-readonly, no input -->
      <td tabindex="-1" aria-readonly="true" class="cell-calculated">
        $1,240.00
      </td>
    </tr>
  </tbody>
</table>
```

---

### Pre-Ship Fix Sequence & Gaps to Verify

1. **Blockers first (data integrity):** Lock down `Extended Cost` (#1) and rewrite `Escape` / blur / draft-vs-committed state with a `cancelRef` guard (#2).
2. **Grid refactor:** Convert `<div>` rows to `<table role="grid">`, add roving `tabindex`, mount only 1 `<input>` at a time, and wire Navigation vs. Edit keyboard handling (#3, #5, #6).
3. **Feedback layer:** Add the visible toolbar status line, single `role="status"` region, single `role="alert"` region, and inline `aria-invalid` errors (#4).
4. **Manual verification before shipping:**
   - Keyboard-only: `Tab` enters the table once and leaves on the next `Tab`; arrow keys navigate all 200 cells; `Escape` cancels and returns focus to the cell; `Enter` commits; row actions work without a mouse.
   - Screen reader: test **VoiceOver + Safari** and **NVDA + Firefox/Chrome** — verify row/column headers, `aria-readonly` on `Extended Cost`, validation alert, and non-spammy save announcement.
   - **Focus ring visibility (WCAG 2.4.7):** Navigation-mode cell focus ring and Edit-mode input focus ring must be visibly distinct.

**Adjacent details not stated in the prompt (confirm before v1):**
- Exact formula/rounding rules for `Extended Cost` and whether any other columns are calculated.
- What clicking a row is supposed to do (select vs. navigate vs. expand details).
- Multi-cell copy/paste handling — especially pasting over `Extended Cost` cells (skip them and report how many cells were skipped).
- Network failure/retry handling and optimistic-save rollback if writes hit a backend per cell.
- Narrow-viewport / mobile layout (horizontal scroll with sticky header and sticky item column rather than squishing 8 editable columns).
