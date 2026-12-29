In a media-buying sheet, defects carry **direct ad-spend and data-loss risk** alongside WCAG failures. Below is a ranked audit (ordered by **blast radius and urgency first**, then accessibility and structural effort), concrete fixes, and a unified keyboard/event contract to implement them without conflicting handlers.

*(Assumes no source files were provided; examples use standard HTML/WAI-ARIA and React-style event conventions.)*

---

### Ranked Summary

| Rank | Issue | Priority | Primary Risk | Fix Effort |
| :--- | :--- | :--- | :--- | :--- |
| **1** | **#2** `Enter` submits `<form>` and publishes campaign | **P0 — Critical** | Irreversible external action / unintended live ad spend | Low |
| **2** | **#3** `Escape` closes drawer and drops 12 edited rows | **P0 — Critical** | Silent, unrecoverable bulk data loss | Low–Med |
| **3** | **#5** `<input type="number">` wheel-scroll mutates budgets | **P1 — High** | Silent financial data corruption during normal scrolling | Low |
| **4** | **#4** Light-pink-only border for validation errors | **P1 — High** | Unactionable errors; fails WCAG 1.4.1, 1.4.11, 3.3.1, 3.3.3 | Medium |
| **5** | **#1** 280 always-mounted inputs / 280 `Tab` presses | **P1 — High** | Severe keyboard trap/friction; DOM bloat (worse past 35 rows) | High (Architectural) |

---

### Ranked Audit & Prescriptions

#### 1. [P0] Defect #2 — `Enter` submits `<form>` and triggers campaign publish
- **Root cause:** Per HTML implicit submission rules, pressing `Enter` in a focused input inside a `<form>` submits the form via its default submit button. Muscle-memory spreadsheet behavior (`Enter` = commit cell) triggers a live campaign publish.
- **Prescribed fix:**
  1. **Break implicit form submission:** Do not wrap the editable sheet in a `<form>` whose default submit triggers Publish. Set toolbar **Save Draft** and **Publish** buttons to `type="button"` with explicit handlers, and put **Publish** behind a dedicated confirmation dialog showing a **diff summary** (e.g., *“3 daily budgets changed: total daily cap $4,200 → $6,850”*).
  2. **Explicit `Enter` commit contract:** In cell edit mode, intercept `Enter` (ignoring IME composition), commit the cell value, exit edit mode, and move focus down one row (`Shift+Enter` moves up; stay on last row if at bottom).
  ```ts
  function onEditorKeyDown(e: React.KeyboardEvent) {
    if (e.nativeEvent.isComposing || e.keyCode === 229) return;
    if (e.key === 'Enter') {
      e.preventDefault();
      e.stopPropagation();
      commitCellAndMove(e.shiftKey ? -1 : 1, 0);
    }
  }
  ```
- **Edge case:** Check non-cell inputs in the drawer header/toolbar too—`Enter` in a filter box shouldn't publish either.

#### 2. [P0] Defect #3 — `Escape` closes the drawer and discards 12 unsaved rows
- **Root cause:** The drawer listens globally for `Escape` without respecting nested interaction layers or checking dirty state.
- **Prescribed fix:**
  1. **Innermost-layer-wins `Escape` handling (LIFO):**
     - Open cell dropdown/combobox/datepicker → close **only** the popover; stay in edit mode.
     - Active cell edit → `e.preventDefault()`, restore **only that cell's** pre-edit draft, exit edit mode, and return focus to that cell.
     - Navigation mode (no editor/popover open) → only then allow `Escape` to request closing the drawer.
  2. **Avoid native-listener bypass:** `e.stopPropagation()` on a React synthetic event often fails to block a drawer library listening on `document`/`window` in native capture or bubble phase. Handle it inside the drawer's own hook (e.g., `onEscapeKeyDown={(e) => { if (isEditing || isPopoverOpen) e.preventDefault(); }}`) or inspect an active-layer ref before closing. Also test native `<select>` vs. custom listbox across macOS/Windows browsers—`Escape` propagation differs by browser.
  3. **Dirty-state guard on all close paths:** Track `dirtyRowIds` across the sheet. For `Escape`, backdrop click, and the `×` button alike, if `dirtyRowIds.size > 0`, block immediate close and prompt: *“Discard unsaved edits across N rows?”* (**Keep editing** / **Discard changes**). Consider persisting draft edits locally (`sessionStorage`/IndexedDB keyed by campaign/sheet ID) as a reload safety net.

#### 3. [P1] Defect #5 — `<input type="number">` silently changes budgets on mousewheel
- **Root cause:** Browsers natively increment/decrement focused `<input type="number">` controls on wheel events and `ArrowUp`/`ArrowDown`. Scrolling a 35-row sheet or drawer silently alters live spend with zero visual warning. `type="number"` also permits `e`/`+`/`-` (scientific notation like `1e4`), rejects pasted currency strings (`$1,250.00`), and drops trailing decimals (`50.00` → `50`).
- **Prescribed fix:**
  - **Replace with text + decimal keypad:**
    ```html
    <input
      type="text"
      inputmode="decimal"
      autocomplete="off"
      spellcheck="false"
    />
    ```
  - **Controlled currency parsing & math:** Strip `$`, commas, and whitespace on paste/commit; reject non-numeric characters with clear validation (never silently clear the field); store budgets internally as **integer minor units (cents)** (or a decimal library) to avoid IEEE-754 float drift. Display formatted currency in read mode (`$1,250.00`) and raw editable text in edit mode (`1250.00`).
  - **Prevent accidental stepping:** Do not bind `ArrowUp`/`ArrowDown` to ±1 budget stepping inside edit mode unless explicitly requested by buyers.
  - **Emergency hotfix only** (if migration is deferred): blur on wheel (`onWheel={(e) => e.currentTarget.blur()}`) and hide CSS spin buttons (`appearance: textfield`). Prefer `type="text" inputmode="decimal"` immediately—it avoids losing focus on scroll and fixes paste/formatting bugs simultaneously.

#### 4. [P1] Defect #4 — Validation errors use only a light-pink border
- **Root cause:** Color-only feedback fails **WCAG 1.4.1** (Use of Color), low-contrast light pink fails **WCAG 1.4.11** (3:1 non-text contrast), and missing text/programmatic error linkage fails **WCAG 3.3.1** (Error Identification) and **WCAG 3.3.3** (Error Suggestion). Colorblind users, screen-reader users, and buyers debugging rule constraints cannot tell what broke or how to fix it.
- **Prescribed fix:**
  1. **Non-color + high-contrast visual indicator:** Use a ≥3:1 error border (e.g., `#b91c1c` on white) plus a warning/error icon (`aria-hidden="true"`) inside a reserved trailing slot (use `outline`/`box-shadow` and reserved icon width so rows never shift layout).
  2. **Programmatic association & actionable text:** Set `aria-invalid="true"` and `aria-describedby={errorId}` on the cell/editor. Phrase errors with **rule + current value** (e.g., *“Daily budget must be at least $10.00 (entered $4.00)”* or *“Cannot exceed lifetime budget of $5,000.00”*). Never wipe the invalid input—keep it visible so the user can correct it.
  3. **Accessible error surface:** Show the message in a hover/focus popover that meets **WCAG 1.4.13** (hoverable, dismissible via `Escape` without closing the drawer, persistent), *and* display the active cell's error in a fixed inline status bar below the toolbar or drawer footer so touch/keyboard users always see it.
  4. **Sheet-level error summary:** Because 35 rows overflow the viewport, show a summary next to **Save/Publish** (e.g., *“3 errors in 2 rows — Jump to next error”*) that scrolls to and focuses the offending cell. Announce count updates via a single `aria-live="polite"` region on commit/blur—not on every keystroke.

#### 5. [P1] Defect #1 — 280 always-mounted inputs cause 280 `Tab` presses
- **Root cause:** Rendering 280 live `<input>`/`<select>` elements puts every cell in the natural document tab order (violating expected focus ergonomics / **WCAG 2.4.3** spirit) and keeps unnecessary form controls/listeners mounted in the DOM.
- **Prescribed fix:**
  1. **Quick interim mitigation (ship while refactoring):** Move **Save** / **Publish** into a sticky toolbar *before* the grid (or add a visually subtle skip link *“Skip grid to Save”*) and bind `Cmd/Ctrl+S` for Save Draft.
  2. **Display-first WAI-ARIA Data Grid (`role="grid"`) with roving `tabindex`:**
     - Keep semantic `<table>` structure (`<table role="grid">`, `<th scope="col">`, row campaign name as `<th scope="row">`, `<td role="gridcell">`) so screen readers announce row + column context (e.g., *“Spring Launch, Daily Budget, $450.00, editable”*).
     - **Exactly 1 `Tab` stop for the entire sheet:** Only the active (or last-visited) cell has `tabindex="0"`; the other 279 have `tabindex="-1"`. Tabbing goes **Toolbar → Grid → Save (2 `Tab` presses total)**.
     - **Mount only 1 active editor on demand:** Render plain formatted text in the 279 inactive cells; mount the `<input>`/`<select>` only for the single cell currently in edit mode. When committing or cancelling, unmount the editor and restore focus directly to that `gridcell` (`ref.focus()`) so focus never drops to `<body>`.
     - **Preserve editability signifiers:** Display-first grids often lose affordance. Keep subtle hover/focus cell outlines, a faint edit hint or chevron on dropdown columns, and clear differentiation between editable and read-only columns.
     - **Guard the `Tab`-in-edit-mode trade-off:** In **navigation mode**, `Tab` must *always* exit the grid (don't accidentally recreate 280 `Tab` presses). In **edit mode**, choose consistently—either `Tab`/`Shift+Tab` commits and exits the grid (strict APG), or commits and advances horizontally within the current row only (spreadsheet hybrid); document the choice clearly and keep `Arrow` keys as the primary cell-to-cell navigation in nav mode.
     - **Scale note:** If sheets ever exceed ~100–200 rows, add row virtualization and set `aria-rowcount` / `aria-colcount` / `aria-rowindex` so screen readers stay accurate.

---

### Unified Keyboard & Event Contract

Implementing these fixes together works best against one explicit state machine (`navigating` | `editing` | `popover-open`):

| Trigger | `popover-open` | `editing` | `navigating` |
| :--- | :--- | :--- | :--- |
| **`Enter`** | Select option → `editing` or `navigating` | Commit + move down 1 row (ignore IME); **never submit form** | Enter `editing` (or open picker for select cols) |
| **`Escape`** | Close popover only → `editing` | Revert cell draft only → `navigating` (focus cell) | Request drawer close (prompt if dirty > 0) |
| **`Tab` / `Shift+Tab`** | Close popover, commit | Commit → next/prev cell *or* exit grid (choose one; document) | **Exit grid immediately** to Save / Toolbar |
| **Arrow keys** | Move highlighted option | Move text caret (no ±1 stepping on numbers) | Move active cell (roving `tabindex="0"`) |
| **Printable key / `F2` / double-click** | Filter or ignore | Normal typing | Enter `editing` (printable key seeds draft) |
| **Mousewheel** | Scroll options | Scroll sheet/drawer; **never mutate value** | Scroll sheet/drawer |
| **Drawer `×` / backdrop** | Prompt if dirty > 0 (after closing popover) | Prompt if dirty > 0 | Prompt if dirty > 0 |

---

### Recommended Rollout Order & Verification

1. **Immediate patch (same day):** Ship **#2**, **#3**, and **#5** (low effort, eliminates live spend/data-loss risk) plus the sticky toolbar/skip-link interim fix for **#1**.
2. **Next PR:** Ship **#4** (high-contrast border + icon + `aria-invalid`/`aria-describedby` + sheet error summary + live region).
3. **Structural PR:** Ship **#1** (single roving-tabindex `role="grid"` with on-demand single editor, focus restoration, and editability signifiers).

**Acceptance checks to automate:**
- `Enter` inside any budget/select cell calls publish **0 times** and moves focus down 1 row (verify with an active IME composition event too).
- `Escape` with 12 dirty rows and 1 cell in edit mode keeps the drawer open, reverts only the active cell, and leaves the other 12 rows intact; a second `Escape` prompts before discarding.
- Dispatching a `wheel` event over a focused budget cell leaves its value byte-for-byte unchanged; pasting `"$1,250.50"` stores `125050` cents cleanly.
- Automated `axe-core` audit reports 0 contrast/form-label/ARIA errors on invalid cells; invalid border passes ≥3:1 contrast and renders both an icon and `aria-describedby` message; clicking the summary link focuses an off-screen invalid cell.
- Starting on the last toolbar control, pressing `Tab` reaches **Save** in **≤2 presses** (toolbar → grid → Save), and arrow keys traverse all 35 × 8 cells without losing focus.
