*Assumed context: Cobalt Inventory runs on desktop browsers across Windows/Linux and macOS for repeat daily warehouse and procurement sessions, with mixed user roles and real operational stakes (sending purchase orders, receiving stock, posting adjustments, and changing admin settings).*

## Verdict across the four proposals

| # | Engineering proposal | Decision | Rationale |
| --- | --- | --- | --- |
| 1 | Unique `Alt+<Key>` or `Ctrl+Shift+<Key>` for all 55 commands | **Drop** 1:1 bindings (**keep** hotkeys only for a narrow core) | 55 modifier chords are unlearnable, collide with browser/OS/international keyboards (`AltGr`, macOS `Option` symbol output, `Ctrl+Shift+T`/`I`/`J`/`N`), and turn shortcuts into noise. |
| 2 | Flat alphabetical list of all 55 commands + flattened parameterized variants | **Change** (**keep** `Ctrl/Cmd+K` as the single home for all 55 commands) | Alphabetical order buries daily PO/transfer actions behind rare commands, and flattening status/format/warehouse variants bloats the list into an unscannable wall. |
| 3 | Blank `Ctrl+K` dropdown until 2 characters are typed | **Drop** | Hides context actions and recents at the moment of opening, forces recall instead of recognition, and breaks 1-character and acronym filtering. |
| 4 | Hold back all results until the ~750 ms remote PO API returns | **Change** (**keep** the anti-row-shift goal, **drop** the blocking wait) | Blocking instant local commands for ~750 ms ruins palette speed. Solve row shifting structurally by pinning local groups above a separate async section. |

Cobalt clearly earns a shortcut layer and command palette because it is a dense, repeat-use desktop tool—every shortcut just needs to stay an **optional accelerator** alongside visible, focusable UI controls.

---

## Committed shortcut grammar

Use a **three-tier grammar plus palette-only** instead of assigning chords to all 55 commands. Every bound action stays reachable by pointer and `Tab`.

### Tier 1 — Universal modifier chords (work anywhere, including inside inputs unless an editor owns the chord)
- `Cmd+K` (macOS) / `Ctrl+K` (Windows/Linux) — Open command palette (paired with a visible header/sidebar button). *If Cobalt adds rich-text/Markdown note fields where `Cmd/Ctrl+K` inserts links, keep `Cmd/Ctrl+K` for links inside that editor and add a secondary remappable chord—verifying it does not clash with Firefox `Ctrl+Shift+K` Web Console, Firefox `Ctrl+Shift+P` Private Window, DevTools, or `AltGr`.*
- `Cmd/Ctrl+S` — Save current draft PO, transfer, or settings form.
- `Cmd/Ctrl+Enter` — Submit the active safe form (never bypass confirmation on irreversible send/close/post steps).
- `Cmd/Ctrl+Z` — Undo last reversible change (native inside text inputs; app undo stack outside inputs).

**Do not override:** `Cmd/Ctrl+W`, `T`, `Shift+T`, `N`, `R`, `L`, `P` (keep native print unless explicitly replacing with a print view), `F` (keep native browser Find unless virtualized rows break it, with an escape hatch), `1–9`, `+`/`-`/`0`, `Ctrl+Shift+I`/`J`, `Cmd+Opt+I`, or `Ctrl+Alt+<letter>` (breaks `AltGr` symbol entry like `@`, `€`, `{`, `}` on non-US Windows keyboards and collides with VoiceOver on macOS). Do not override macOS Emacs text-editing keys (`Ctrl+A`/`E`/`F`/`B`/`K`/`N`/`P`) inside inputs.

### Tier 2 — Sequential navigation chords (`g` then letter)
Paused inside text fields, open overlays, and when single-key shortcuts are off. Timeout starting point: **800–1,000 ms**; cancel on `Esc` or any invalid second key; show a subtle, non-focus-stealing `g …` hint.
- `g` then `p` — Purchase orders
- `g` then `t` — Stock transfers
- `g` then `s` — Suppliers
- `g` then `c` — Cycle counts
- `g` then `b` — Barcodes

### Tier 3 — Bare single-key triage & help (outside inputs and modals only)
Because Cobalt mixes high-stakes inventory/procurement mutations with varied user roles, ship single-key shortcuts **opt-in (off by default)** with a persistent global **Turn off** toggle in both Settings and the `?` reference dialog (satisfying **WCAG 2.1.4**; note `Shift` alone does not satisfy it, and modifier-based remapping is a good future extra). If leadership later defaults them on for dedicated triage operators, keep that toggle visible in both places first.
- `/` — Focus the current view's filter/search input
- `j` / `k` (and `↑` / `↓`) — Move the active cursor row in list queues (visually distinct from checked multi-select rows beyond color alone; `event.repeat` allowed only here)
- `x` — Toggle selection checkbox on the active row
- `Enter` — Open active row
- `?` — Open shortcut reference dialog (match `event.key === "?"`, ignoring whether `Shift` was required across layouts; pair with a visible footer/menu trigger)
- `Esc` — Cancel pending chord, step back, or close top overlay

**Keep strictly off bare single keys:** send PO, receive/post stock, close/cancel PO, delete supplier/record, bulk export, batch print, and admin permission changes.

### Tier 4 — Palette-only (the remaining long tail)
Exports, admin settings, secondary barcode operations (reprint label, printer setup, templates), supplier archive/merge, infrequent PO actions (duplicate, reopen, audit log), and all parameterized mutations (`Set status…`, `Move to warehouse…`, `Export as…`).

### Dispatcher, safety & international-input rules
- **One centralized `keydown` listener**, not scattered per-component listeners.
- **Guards:** return early if `event.defaultPrevented`, if a modal/palette is open (pausing background shortcuts), or for Tiers 2–3 when target (or Shadow DOM composed path) is `<input>`, `<textarea>`, `<select>`, `[contenteditable="true"]`, or `role="textbox"` / `"searchbox"` / `"combobox"`.
- **IME guard:** return early when `event.isComposing` is true or `event.keyCode === 229`; also ignore the single `Enter` `keydown` immediately following `compositionend` (for Safari).
- **Repeat guard:** ignore `event.repeat` on toggles, submits, destructive actions, and dialog openers.
- **`event.key` vs `event.code`:** match normalized `event.key` for mnemonic chords (`Cmd/Ctrl+K`, `S`, `Z`, `?`) so AZERTY/QWERTZ/Dvorak users get the printed key they expect. Reserve `event.code` for positional pairs (or any future macOS `Option` binding where `event.key` emits accented symbols). Also check `event.getModifierState("AltGraph")`.
- **Screen readers:** never put `role="application"` on `<body>` or the whole page to suppress browse-mode quick keys.

### Passive discovery & `?` guide
Teach shortcuts inline beside pointer routes: trailing keycaps in menus, hover-and-focus tooltips on buttons, and right-aligned pills inside `Ctrl/Cmd+K`. The `?` dialog lists **only actually bound shortcuts**, grouped by context, using OS-appropriate glyphs (`⌘`/`⌥` on macOS, `Ctrl`/`Alt` elsewhere), visually separating simultaneous chords from sequential presses, pointing to `Cmd/Ctrl+K` for palette-only commands, and housing the **Turn off single-character shortcuts** toggle.

---

## Committed command-palette structure

### Trigger, context & zero-state
- Open with `Cmd/Ctrl+K` (or the header/sidebar button) over a subtly dimmed backdrop with an **empty, immediately focused** search input.
- Show a compact context chip when invoked on a record or selection (e.g., `PO #4821` or `3 transfers selected`).
- Populate the **zero-state immediately** (0 characters typed) in this order:
  1. **This record / Selection** — contextual mutations for what is open or selected
  2. **Recent & frequent** — frecency-ranked commands and recently opened POs/transfers/suppliers
  3. **Go to** — core destinations so new accounts without history never see an empty box

### Semantic grouping & row anatomy
Group commands under meaningful headings (`role="group"` + `aria-labelledby`), never one flat A–Z list:
- `This record` / `Selection`
- `Purchase orders`
- `Stock transfers`
- `Suppliers`
- `Cycle counts`
- `Barcodes`
- `Exports`
- `Go to`
- `Admin settings` *(hide entirely for roles that never have access)*
- `Purchase orders (search)` *(separate lower async section, only shown while querying)*

**Unavailable commands:** hide role/tier-inapplicable commands; keep temporarily blocked contextual commands visible, dimmed (`aria-disabled="true"`), with a short inline reason (e.g., `Receive items — Already closed`, `Post adjustment — Needs manager approval`).

**Single-line row anatomy:** optional muted icon | label (matched characters highlighted + optional short subtitle) | clean right-aligned column holding **either** an OS-adapted shortcut keycap (only for bound commands) **or** a trailing chevron/ellipsis (`›`) for nested subpages. Keep any quiet sub-step hint before the chevron/keycap so trailing badges stay flush. Mark the active row with more than a faint fill (e.g., left accent bar or inner border + strong contrast).

### Nested subpages & secondary actions
- **Collapse parameterized families** into one parent row with a trailing chevron:
  - `Set status…` → pushes subpage with breadcrumb `PO #4821 › Set status`, clears and focuses input, lists `Draft`, `Sent`, `Partially received`, `Closed` (confirmation or undo still applies to irreversible transitions).
  - Same pattern for `Print label…`, `Export current view…`, `Move to warehouse…`, `Assign buyer…`, and `Filter by status…`.
- **Secondary object actions:** on any PO, transfer, or supplier row, `Enter` runs the default action (Open); **`Tab`** opens its secondary actions subpage (`Open`, `Copy link`, `Set status…`, `Print label…`, `Duplicate`, `Export PDF`) instead of listing multiple rows per record.
- **Navigation rule (consistent across palette):** `Backspace` on an empty subpage input (no text selected, no IME composition) pops one level up without closing the palette or triggering browser Back. **Stepwise `Esc`:** inside a subpage, steps up one level; at root with a query, clears the query; at root with an empty query, closes the palette.

### Filtering, matching & zero-match fallback
- Filter from the **first character**.
- Support exact prefix (ranked highest), substring, word-start acronyms (`npo` → `New purchase order`, `cc` → `Cycle counts`), common synonyms/aliases (`csv` → `Export current view`, `ship` → `Dispatch transfer`), and minor typo tolerance. Rank local commands above remote PO records and highlight matched characters inside each label.
- **Zero-match fallback:** echo the query and offer 1–2 concrete next steps (e.g., `Search purchase orders for "…"`, `Clear PO #4821 scope`, or `Create new purchase order`)—never a bare `No results`.

### Local-first async remote PO search (no ~750 ms block, no row shift)
- Render local commands, cached views, and recents **synchronously on every keystroke**.
- Debounce the remote PO search API lightly (**150–250 ms** as a starting point) and cancel stale in-flight requests (`AbortController` / sequence check) so an older reply never overwrites a newer query.
- Append remote PO hits in the **separate lower `Purchase orders (search)` section** with one quiet inline loading cue on that section header (do not block the palette or duplicate spinners in both the input and section bar).
- **Prevent row shifts:** pin all local groups above the async section and track the highlighted option by **stable item ID**, never index, so late-arriving PO rows never jump above local commands or hijack `Enter`. Announce settled remote result counts via a debounced polite live region.

### Combobox ARIA, focus return & footer
- Wrap the palette in `role="dialog"` (`aria-modal="true"`, accessible label).
- **Keep DOM focus on the input at all times while arrowing**: `role="combobox"`, `aria-expanded="true"`, `aria-controls="<listbox-id>"`, `aria-activedescendant="<active-option-id>"`, `aria-autocomplete="list"` over a `role="listbox"` of `role="option"` rows.
- **Focus-return stack:** `Esc` restores the opener. Running a command that opens a drawer/modal (e.g., `New purchase order` or `Print label…`) moves focus into that overlay while carrying the original opener forward so closing it returns there. If the opener row was removed, move focus to the next row, then previous row, then the list container/empty-state action—never `document.body`.
- End with a slim footer strip showing only active keys (`↑↓ Move · ↵ Run · Tab Actions · Esc Close` at root; `↑↓ Move · ↵ Apply · Backspace Back · Esc Back` in a subpage).
