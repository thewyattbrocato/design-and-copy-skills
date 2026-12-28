Below is the exact keystroke, ARIA, and focus-transition specification scoped strictly to these four bugs.

---

### Bug 1 — `ArrowDown` inside `Cmd+K` moves DOM focus off the search input

Use the **editable combobox with `aria-activedescendant`** pattern instead of moving DOM focus onto result buttons. DOM focus remains on the search `<input>` for the entire time the palette is open.

#### ARIA & DOM contract
- **Palette container:** `role="dialog"`, `aria-modal="true"`, `aria-label` (or `aria-labelledby` pointing to an existing heading).
- **Search `<input>`** (sole focused element while navigating results):
  - `role="combobox"`
  - `aria-autocomplete="list"`
  - `aria-expanded="true"` while results listbox is rendered (`"false"` if hidden)
  - `aria-controls="<listbox-id>"`
  - `aria-activedescendant="<active-option-id>"` — **remove the attribute completely** (not `""`) when there are 0 matching options or no active item.
- **Results container:** `role="listbox"`, `id="<listbox-id>"`, `aria-label="Commands"` (or active subpage label, e.g., `"Add tag"`). If grouped, wrap each section in `role="group"` with `aria-labelledby="<group-heading-id>"` (group headings are non-interactive and not `role="option"`).
- **Each result item:**
  - Put `role="option"`, a unique stable `id`, `tabindex="-1"`, and `aria-selected="true" | "false"` directly on the clickable option element (do **not** nest a focusable `<button>` inside `role="option"`, and use `aria-disabled="true"` rather than native `disabled` for unavailable commands).
  - Never call `.focus()` on an option. Style the highlight from `[aria-selected="true"]` and keep the active item visible via `activeEl.scrollIntoView({ block: 'nearest' })`.
  - On option `mousedown`, call `event.preventDefault()` so pointer clicks do not pull focus off `<input>` before executing.
  - Optional: pointer hover (`onPointerMove` / `onMouseEnter`) may update `aria-activedescendant` and `aria-selected` without calling `.focus()`.

#### Exact keystroke transitions (focus stays on `<input>`)
| Key / event | Behavior | Focus & ARIA transition |
| --- | --- | --- |
| Palette opens (non-empty list) | Activate index `0`. | DOM focus → `<input>`. Set `aria-activedescendant` to option `0`'s `id`, `aria-selected="true"` on option `0`. |
| `ArrowDown` | If `event.isComposing`, ignore. Otherwise `event.preventDefault()` (stops caret jump). Advance active index (`+1`, wrapping `last → 0`; if none active, set `0`). No-op if 0 options. | DOM focus stays on `<input>`. Update `aria-activedescendant` and `aria-selected`; `scrollIntoView({ block: 'nearest' })`. |
| `ArrowUp` | If `event.isComposing`, ignore. Otherwise `event.preventDefault()`. Move active index (`-1`, wrapping `0 → last`; if none active, set `last`). No-op if 0 options. | DOM focus stays on `<input>`. Update `aria-activedescendant` and `aria-selected`; `scrollIntoView({ block: 'nearest' })`. |
| Typing, `Space`, `Backspace` (non-empty), `Delete`, `Home`, `End`, `ArrowLeft`, `ArrowRight`, paste | Handled natively by `<input>`. On query change, re-filter options and reset active index to `0` (or unset if 0 matches). | DOM focus stays on `<input>`. Update `aria-activedescendant` to new index `0` or remove it if 0 matches. |
| `Enter` | If `event.isComposing`, ignore. Otherwise `event.preventDefault()` (prevents synthetic follow-on click/submit). Execute the option referenced by `aria-activedescendant` unless unset or `aria-disabled="true"`. | Handled by command action (see Bug 3 for `'Inspect run'`). |
| `Tab` / `Shift+Tab` | Do not tab into result options (`tabindex="-1"`). Keep focus trapped inside the dialog (prevent default if `<input>` is the only tabbable control in the palette). | DOM focus stays inside palette dialog. |

*(Optional: announce empty-result transitions via a persistent `role="status"` / `aria-live="polite"` node without moving focus.)*

---

### Bug 2 — Empty `Backspace` inside `'Add tag'` closes the whole palette

Track palette navigation as a stack and decouple empty `Backspace` from palette dismissal.

#### State & DOM contract
- Keep a navigation stack of frames: `pageStack`, where each frame stores `{ pageId, query, activeOptionId }` (root = `[{ pageId: 'root', ... }]`; entering `'Add tag'` pushes `'add-tag'`).
- Keep a **single `<input>` DOM node** mounted across root ↔ subpage transitions (do **not** key `<input>` by `pageId`, which unmounts and blurs it to `document.body`).
- Keep the `role="dialog"` / `aria-modal="true"` container mounted continuously so assistive tech does not hear a close/reopen cycle.

#### Exact keystroke transitions for `Backspace`
Guard condition for popping:
```ts
const isAtStart =
  input.value.length === 0 &&
  (input.selectionStart ?? 0) === 0 &&
  (input.selectionEnd ?? 0) === 0;
```

| Condition | Action | Focus & ARIA transition |
| --- | --- | --- |
| `event.isComposing` or `event.keyCode === 229` | Ignore (IME handles it). | No stack/focus change. |
| `input.value.length > 0` or `!isAtStart` | Native deletion inside `<input>`. Do **not** pop or close. | DOM focus stays on `<input>`. Re-filter current page; update/clear `aria-activedescendant`. |
| `isAtStart` and (`event.repeat` or `event.metaKey` or `event.ctrlKey` or `event.altKey`) | `event.preventDefault()` and ignore. Prevents holding `Backspace` past the last character (or word-deleting) from accidentally popping out of `'Add tag'`. | DOM focus stays on `<input>`; stay on current page. |
| `isAtStart`, unmodified, non-repeat, `!isComposing`, and `pageStack.length > 1` | `event.preventDefault(); event.stopPropagation();` Pop `'add-tag'` off `pageStack` to return to `'root'`. **Never call `closePalette()`.** | DOM focus stays on `<input>`. Restore root frame's `query` and `activeOptionId` (fall back to index `0` if missing, or unset if 0 matches). Synchronously switch listbox `aria-label` (and input placeholder/`aria-label`) back to root so `aria-activedescendant` never points at an unmounted `'add-tag'` option `id`. |
| `isAtStart` and `pageStack.length === 1` (root) | Do nothing. **Never close the palette on `Backspace`.** | DOM focus stays on `<input>`. |

#### Live-region announcement (subpage push/pop)
Use a polite status region (`role="status"`, `aria-live="polite"`, `aria-atomic="true"`) inside the palette:
- On push to `'Add tag'`: set listbox `aria-label="Add tag"`, announce `"Add tag"`.
- On pop back to root: restore listbox `aria-label="Commands"`, announce `"Returned to commands"`.

---

### Bug 3 — `Cmd+K` → `'Inspect run'` snaps focus back to row 12 behind the drawer, then `Esc` drops focus to `document.body`

Both failures stem from the same broken handoff: the palette runs its return-focus restore during/after opening the drawer, and the drawer either has no valid opener ref (or captured the unmounting palette `<input>`) or calls `.focus()` while the table is still `inert`.

#### 1. Capture on `Cmd+K` open (starting from row 12)
Store an opener record on the palette instance:
```ts
type ReturnFocusMeta = {
  element: HTMLElement | null;   // exact row 12 element/control focused before Cmd+K opened
  runId: string;                 // stable experiment run identifier for row 12
  rowIndex: number;              // 0-based index in the currently displayed (filtered/sorted) rows (row 12 -> 11)
  controlKey?: string;           // optional column/control identifier if row has multiple focusables
};
```
*(If the drawer is opened directly from the table without `Cmd+K`, the drawer captures this same record from the triggering control.)*

#### 2. Exact palette → drawer handoff (`Enter` or click on `'Inspect run'`)
Separate close reasons so only non-handoff closes restore focus:
- `closePalette({ restoreFocus: true })` — unchanged for `Escape` at root, backdrop click, or commands that do not open another overlay.
- `closePalette({ restoreFocus: false })` — required when executing `'Inspect run'` (or any command that opens the drawer).

Strict execution sequence:
1. Copy `origin = palette.returnFocusMeta` **before** clearing or unmounting palette state.
2. Suppress palette focus restoration: set `restoreFocus = false`, cancel any pending `requestAnimationFrame` / `setTimeout` focus restore, and prevent focus-library auto-restore (e.g., `onCloseAutoFocus: (e) => e.preventDefault()`).
3. Close/unmount the palette and release its focus trap **while keeping the background app/table container `inert`** (ownership of background `inert` transfers to the drawer so focus cannot leak onto row 12 during the transition frame).
4. Open the run-detail drawer and pass `origin` as the drawer's `returnFocusMeta`. **Never** initialize the drawer's return target from `document.activeElement` during a palette handoff (that element is the dying palette `<input>`).
   - Drawer ARIA: `role="dialog"`, `aria-modal="true"`, `aria-labelledby="<drawer-title-id>"`.
   - Background sibling wrapper (containing the table): remains `inert` (plus `aria-hidden="true"` if supporting environments without native `inert`).
5. **Post-commit** (after the palette trap is torn down and the drawer DOM is mounted), move focus **once** into the drawer:
   - Focus the drawer's existing non-destructive initial target (e.g., the run title `<h2 id="<drawer-title-id>" tabindex="-1">` or the drawer's Close button — **never** a Delete/destructive button).
   - Contain `Tab` / `Shift+Tab` inside the drawer (wrap last ↔ first).

#### 3. Exact `Esc` close transition on the drawer (row 12 still present)
Handle `Escape` inside the drawer (and route the Close button through the same close function):
1. If `event.defaultPrevented || event.isComposing`, ignore (lets any nested widget inside the drawer handle `Escape` first).
2. `event.preventDefault(); event.stopPropagation();`
3. Unmount/close the drawer and release its focus trap.
4. **Remove `inert` (and `aria-hidden`) from the table/main container BEFORE calling `.focus()`.** Calling `.focus()` on an element inside an `inert` subtree silently fails and leaves focus on `document.body`.
5. **Post-commit** (same frame after imperative `inert` removal, or in a post-commit effect/`requestAnimationFrame` when React state drives `inert`), resolve the target via Bug 4's ladder:
   - For an existing row 12, focus `origin.element` (if still connected, visible, enabled, non-inert) or re-query `[data-run-id="<origin.runId>"]` (matching `controlKey` if present, otherwise the row's primary focusable element or `tr[tabindex="-1"]`).
   - Call `target.scrollIntoView({ block: 'nearest' })` then `target.focus()`.
   - Confirm `document.activeElement === target` (never `document.body`).

---

### Bug 4 — Row 12 deleted while the drawer was open strands focus at the top of the page

Do **not** yank focus while the drawer is open if row 12 is deleted externally; retain `returnFocusMeta` (and do not let an in-drawer delete-confirmation modal overwrite it). Run the fallback ladder below when the drawer closes (`Esc` or Close button), **after** removing `inert` / `aria-hidden` from the table/main container and committing the updated table DOM.

#### Deterministic return-focus fallback ladder
1. **Original element:** `origin.element` if non-null, `isConnected === true`, visible, not `disabled`, and not inside an `inert` ancestor.
2. **Same run re-rendered:** re-query `[data-run-id="<origin.runId>"]` in the table (handles sorts, polling, or DOM node replacement without deletion; if the table is virtualized and `origin.runId` still exists in the backing dataset, scroll it into view before concluding it was deleted). Focus matching `controlKey`, else the row's primary focusable control, else `tr[tabindex="-1"]`.
3. **Next surviving row at same slot (`origin.rowIndex`, i.e., old row 13 shifted into position 12):** query current visible data rows in `<tbody>`. If `currentRows.length > 0 && origin.rowIndex < currentRows.length`, focus that row's matching `controlKey`, primary focusable control, or `tr[tabindex="-1"]`.
4. **Previous surviving row (deleted row was the last row):** if `currentRows.length > 0 && origin.rowIndex >= currentRows.length`, focus `currentRows[currentRows.length - 1]`'s matching `controlKey`, primary focusable control, or `tr[tabindex="-1"]`.
5. **Empty table (0 rows remain):** focus the table's empty-state heading/message (`tabindex="-1"`), or if none exists, the table container (`tabindex="-1"`). Do **not** jump to the page header, skip link, or top navbar.
6. **Hard last-resort guard (table region itself unmounted):** focus `<main tabindex="-1">` — never leave focus on `document.body`.

#### Post-selection synchronization & ARIA
- **Scroll visibility:** call `target.scrollIntoView({ block: 'nearest' })` before `target.focus()`.
- **Programmatic focusability:** every fallback row/empty-state/container target must either be a native focusable control or carry `tabindex="-1"`.
- **Roving `tabindex` sync (if the table uses one):** update the table's roving `tabindex="0"` row/cell to the chosen fallback target (step 3 or 4) when focusing it, so a subsequent `Tab` away and `Shift+Tab` back returns to that surviving row rather than resetting to row 1.
- **Polite announcement (steps 3–5 only):** after `inert` is removed, write one message to a persistent `role="status"` / `aria-live="polite"` / `aria-atomic="true"` region **outside** the unmounting drawer and outside any `inert` ancestor:
  - Step 3/4: `"<Run name or ID> was deleted. Focus moved to <neighbor run name or ID>."`
  - Step 5: `"<Run name or ID> was deleted. No experiments remain."`

---

### Summary matrix

| Bug | Keystroke / event | Guarantee |
| --- | --- | --- |
| 1 | `ArrowDown` / `ArrowUp` / typing in `Cmd+K` | Focus stays on `role="combobox"` `<input>`; `aria-activedescendant` + `aria-selected` move across `tabindex="-1"` `role="option"` items. |
| 2 | `Backspace` in `'Add tag'` (empty, unmodified, non-repeat, non-composing) | Stops propagation, pops `pageStack` to `'root'`, keeps dialog and `<input>` mounted/focused, never closes palette. |
| 3 | `Enter` on `'Inspect run'` → drawer open → `Esc` close | Palette suppresses focus restore and transfers row 12's `returnFocusMeta` to drawer while keeping background `inert`; drawer focuses inside post-commit; `Esc` removes `inert` before restoring row 12. |
| 4 | Drawer close after row 12 deletion | Post-`inert` fallback ladder: exact ref → same `runId` → `currentRows[rowIndex]` → last row → empty-state (`tabindex="-1"`) → `<main tabindex="-1">`, plus polite status announcement. |

**Out of scope (unchanged):** palette visual layout, command ranking/filtering logic, `Escape` semantics inside palette subpages, table columns/sorting/virtualization design, and any other drawer interactions.
