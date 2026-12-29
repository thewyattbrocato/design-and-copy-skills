### Ranked Audit Summary

Ranked by **blast radius** (irreversible live spend → silent financial corruption → multi-row data loss → unrecoverable validation → severe keyboard friction & DOM bloat):

| Rank | Original # | Severity | Failure Mode | Primary Fix | Effort |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1** | #2 | **P0 — Critical** | `Enter` publishes live campaign | Decouple Publish from `<form>` submit; handle `Enter` as commit-and-advance | Small |
| **2** | #5 | **P0 — Critical** | Mousewheel silently mutates budgets | Replace `<input type="number">` with `type="text" inputMode="decimal"` + minor-unit storage | Small |
| **3** | #3 | **P0 — Critical** | `Escape` discards edits across 12+ rows | Layered `Escape` handling (cell → popup → drawer) + dirty-state confirmation | Small–Medium |
| **4** | #4 | **P1 — High** | Pink-border-only validation errors | High-contrast border + icon + inline message + sheet-level error summary + ARIA | Medium |
| **5** | #1 | **P1 — High** | 280 always-mounted inputs (280 Tab stops) | `<table role="grid">` with roving `tabindex` + lazy single-cell editor mount | Medium–Large |

> **Ranking note (#4 vs. #1):** Both are P1. #4 ranks ahead of #1 because color-only errors leave *all* users (mouse, keyboard, color-blind, screen-reader) unable to tell why saving failed and fail WCAG Level A (`1.4.1`, `3.3.1`). For keyboard-only power users, #1 is practically a blocker too—treat both as required before GA.

---

### 1. [P0] `Enter` submits `<form>` and triggers campaign publish (Issue #2)
- **Why #1:** Highest blast radius. In media buying, an accidental `Enter` on a daily budget cell pushes half-edited state live and risks real ad spend or brand-safety mistakes.
- **Root cause:** HTML implicit form submission fires the first `<button type="submit">` when `Enter` is pressed inside a single-line `<input>`.
- **Fixes:**
  1. **Remove implicit submit from the sheet:** Either don't wrap the grid in a `<form>` or assign `type="button"` to Publish and require an explicit click on a separate **Save Draft** vs. **Publish** flow. Publish should open a confirmation summary showing changed rows and net daily budget delta (`$X → $Y`).
  2. **Implement spreadsheet `Enter` semantics:** Inside a cell editor, `Enter` commits and validates the cell, moves focus down one row (`Shift+Enter` moves up), and calls `e.preventDefault()` / `e.stopPropagation()`.
  3. **Edge cases to guard:**
     - **IME composition:** Ignore `Enter` when `e.nativeEvent.isComposing || e.keyCode === 229` so CJK/dead-key confirmation doesn't prematurely commit.
     - **Open `<select>` / combobox popups:** Let the popup consume `Enter` to select an option before treating `Enter` as cell commit.
- **Acceptance check:** Pressing `Enter` in a daily budget cell commits the cell, focuses the row below, and triggers zero publish/form-submit requests.

---

### 2. [P0] Mousewheel on `<input type="number">` silently changes budgets (Issue #5)
- **Why #2:** More insidious than a crash or drawer close—scrolling a 35-row sheet silently alters spend figures *with no user intent and no obvious signal*, so bad budgets get saved and published. `<input type="number">` also handles currency poorly (rejects `$`/commas, allows `1e5`/`+`/`-`, and causes floating-point/step validation quirks).
- **Fixes:**
  1. **Permanent fix — switch to `<input type="text" inputMode="decimal">`:**
     - Eliminates wheel-stepping, accidental `ArrowUp`/`ArrowDown` stepping, scientific notation, and browser-inconsistent `step` errors.
     - Display formatted currency in read mode (`$1,250.00`, right-aligned with `font-variant-numeric: tabular-nums`) and strip currency symbols/commas on parse/paste.
     - Store values in **integer minor units** (cents, or micros for ad platforms) rather than IEEE-754 floats so column totals stay exact.
     - Enforce bounds (`min`/`max`, non-negative, spend spike rules) in explicit JS validation.
  2. **Same-day interim hotfix (only if stuck on `type="number"` temporarily):** Call `e.currentTarget.blur()` in `onWheel`. Do **not** call `e.preventDefault()` on `wheel` unless you want to break container scrolling over the cell. Caveat: blurring mid-edit exits focus, so `onBlur` must safely commit or validate.
  3. **Defense in depth:** Mark dirty cells visually (e.g., left accent strip) and flag large budget jumps (e.g., >50% or >2×) in the Publish confirmation diff.
- **Acceptance check:** Focus a budget cell, scroll vertically over it in Chromium/Firefox/Safari—value is unchanged and sheet scrolls normally; pasting `$2,500.50` parses cleanly; typing `1e5` fails validation clearly.

---

### 3. [P0] `Escape` closes the drawer and discards 12+ rows of edits (Issue #3)
- **Why #3:** `Escape` is universal spreadsheet muscle memory for "revert this cell." Conflating cell cancel with drawer dismissal guarantees destructive data loss.
- **Fixes:**
  1. **Enforce strict layered `Escape` precedence (innermost layer wins):**
     1. Open cell popup (dropdown/combobox/date picker) → closes popup only; cell stays in edit mode.
     2. Active cell editor → reverts **that cell's uncommitted edit buffer** to its pre-edit snapshot, exits edit mode, keeps focus on that cell, ignores `isComposing`, and consumes the event.
     3. Grid navigation mode (no cell editing) → requests drawer close (still subject to the dirty guard below).
  2. **Watch the React vs. native listener trap:** If the drawer listens on `document`/`window` (especially in capture phase, common in custom modals/drawers), React's synthetic `e.stopPropagation()` **will not stop it**. Check `!e.defaultPrevented && !isEditingCell && !e.isComposing` inside the drawer handler (or call `e.nativeEvent.stopImmediatePropagation()` where appropriate).
  3. **Guard *every* drawer exit path when `isDirty`:** Intercept `Escape`, the `×` button, backdrop clicks (prefer disabling click-outside dismissal while dirty), SPA route changes, and `beforeunload`. Show a confirmation dialog naming the blast radius (*"Discard unsaved changes to 12 rows?"*) with **Keep Editing** focused by default, **Discard Changes** (destructive), and optionally **Save Draft & Close**.
  4. **Resilience bonus:** Add `Cmd/Ctrl+Z` cell undo and/or debounced draft recovery in `sessionStorage` keyed by user + campaign ID.
- **Acceptance check:** Modify 12 rows, edit row 13, press `Escape` → only row 13 reverts, drawer stays open, 12 dirty rows stay intact. Press `Escape` again → confirmation dialog appears naming "12 rows."

---

### 4. [P1] Validation errors shown only via light pink border (Issue #4)
- **Why #4:** Violates **WCAG 1.4.1** (Use of Color — Level A), **1.4.11** (Non-text Contrast — 3:1 minimum for UI state indicators, Level AA), **3.3.1** (Error Identification — Level A), **3.3.3** (Error Suggestion — Level AA), and **4.1.2 / 4.1.3** (programmatic state/status). On a 35-row sheet, off-screen errors are effectively invisible to everyone.
- **Fixes:**
  1. **Multi-channel cell error indicator:** High-contrast border/ring (**≥ 3:1** contrast against both cell and adjacent surface, e.g., dark red `#B91C1C` on white instead of pastel pink) plus an **error icon** in a reserved slot so layout doesn't shift or clip digits.
  2. **Actionable inline error text (not hover-only):** Hover-only tooltips fail touch, keyboard, and WCAG `1.4.13`. Anchor an inline message/popover to the focused invalid cell stating both the rule and the fix (e.g., *"Daily budget must be at least $10.00 — entered $5.00"*).
  3. **Sheet-level error summary banner:** Display above the grid (or in a sticky footer/header): *"3 errors across 2 rows — fix before saving."* Each entry (plus a "Next error" jump action) scrolls to and focuses the offending cell—critical when row 34 is off-screen.
  4. **Programmatic semantics:**
     - `aria-invalid="true"` on the invalid cell/control.
     - `aria-describedby={errorId}` pointing to the error message text.
     - `aria-live="polite"` (or `role="alert"` on failed Save) announcing error count changes, and move focus to the error summary or first invalid cell when Save/Publish is blocked.
- **Acceptance check:** Error border passes ≥ 3:1 contrast and text passes ≥ 4.5:1; grayscale view still clearly distinguishes errors via icon + message; screen reader announces invalid state and reason on focus; clicking Save with an off-screen error jumps to it.

---

### 5. [P1] Always-mounted inputs/selects causing 280 Tab stops (Issue #1)
- **Why #5:** Violates the WAI-ARIA Authoring Practices Guide (APG) Editable Grid model (excessive focus stops under `2.4.3` Focus Order ergonomics) and mounts 280 live inputs/option subtrees simultaneously, hurting render speed and making future scaling/virtualization painful.
- **Fixes:**
  1. **Semantic `<table role="grid">` with roving `tabindex`:**
     - Collapse the grid to **1 Tab stop** (`tabindex="0"` on the active cell, `tabindex="-1"` on the other 279).
     - `Tab` from toolbar → active grid cell. `Tab` again → **Save button** (2 presses instead of 280).
     - Maintain two clear modes:
       - **Navigation mode (default):** Arrow keys move across cells, `Home`/`End` jump row edges, `Ctrl/Cmd+Home`/`End` jump grid corners, `Tab` exits the grid to Save.
       - **Edit mode** (`Enter`, `F2`, printable keystroke, or click for mouse users): mounts the cell editor. Choose one explicit `Tab` contract—either `Tab`/`Shift+Tab` commits and moves across cells within edit mode (while `Esc` drops back to nav mode so `Tab` exits to Save), or exits edit mode—and surface a short persistent hint (`Arrows: navigate · Enter: edit · Esc: cancel · Tab: exit`).
  2. **Lazy-mount editors (0 idle / 1 active):**
     - Render inactive cells as lightweight formatted text inside `<td role="gridcell">` (with subtle hover/focus edit affordance so mouse users still recognize cells as editable—don't hide interactivity).
     - Mount `<input>` / combobox / `<select>` **only** in the single editing cell. Avoid `contentEditable` for structured or numeric cells.
     - Keep `aria-rowcount` / `aria-colcount` accurate, include proper `<th>` headers (`scope="col"` / `scope="row"`), and handle **deleted/filtered active rows** gracefully by resetting `tabindex="0"` onto an adjacent surviving cell so keyboard focus never disappears.
- **Acceptance check:** `Tab` from toolbar enters the grid once; next `Tab` lands on Save. DOM inspection shows `0` `<input>`/`<select>` elements inside `<tbody>` while idle and `1` while editing. Screen reader announces column header, row label, value, and editable state.

---

### Recommended Rollout
- **Ship immediately (low risk, closes all P0s):** Fix **#2** (decouple `<form>` submit / `Enter` commit), **#5** (`type="text" inputMode="decimal"`), and **#3** (layered `Escape` + dirty-state drawer guard).
- **Next sprint (P1 UX & WCAG compliance):** Ship **#4** (high-contrast errors, inline messages, error summary, ARIA) and **#1** (roving `tabindex` `<table role="grid">` with lazy single-cell editor mounting).
- **High-leverage companion improvement:** Put **Save Draft**, **Publish**, dirty-row count, and validation error count in a **sticky footer** so users always have status and actions in view without scrolling all 35 rows.
