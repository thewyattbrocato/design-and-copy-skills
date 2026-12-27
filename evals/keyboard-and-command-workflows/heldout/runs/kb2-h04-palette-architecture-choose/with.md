**Assumption:** Cobalt Inventory is a dense, repeat-use desktop web app used across Windows/Linux and macOS workstations (likely alongside keyboard-wedge barcode scanners) where actions like sending POs, closing transfers, posting cycle counts, and editing admin settings carry real operational and financial stakes. A shortcut layer belongs here—just not this one.

---

### Keep / Change / Drop Across All Four Proposals

| Proposal item | Verdict | Why | Committed replacement |
| --- | --- | --- | --- |
| **1. Unique `Alt+<Key>` or `Ctrl+Shift+<Key>` for all 55 commands** | **Drop** (keep the narrow principle that repeat work warrants shortcuts) | 55 arbitrary chords are unlearnable; `Alt+<Key>` collides with Windows menus/access keys and macOS `Option` dead keys/symbols (and `Ctrl+Alt+<Key>` breaks `AltGr` on non-US keyboards plus VoiceOver on macOS); `Ctrl+Shift+<Key>` collides heavily with browsers (`T`, `N`, `W`, `I`, `J`, `C`, `R`, `B`, `P`). | **4-tier shortcut grammar** below: a small set of safe global chords, `g` navigation sequences, opt-in single-key triage keys, and **palette-only** for the rest. Every action stays a focusable button/link/menu item (WCAG 2.1.1). |
| **2. Flat alphabetical list of all 55 commands + flattened parameterized variants** | **Change** | Alphabetical order buries frequent actions behind rare exports/settings, and expanding `Set status: *` (plus warehouses, suppliers, formats) creates an unscannable scroll wall. | **Semantic groups** + **nested subpages** (`Set status…` with breadcrumb and `Backspace` back) + **`Tab` secondary actions** on record rows. |
| **3. Blank `Ctrl+K` dropdown until 2 characters are typed** | **Drop** | Forces recall over recognition at the moment of highest intent, hides contextual actions for the open PO/transfer, and slows short/1-character lookups. | **Populated zero-state** on open (contextual → frecency → core destinations) and **first-character filtering** with acronym, synonym, and fuzzy matching. |
| **4. Hold all results until remote PO API returns (~750 ms)** | **Drop** the hold (**keep** the anti-shift goal) | Stalling instant client-side commands and recent views behind a ~750 ms network call makes local work like `Set status…` or `Cycle counts` feel broken. | **Local-first rendering** synchronously on every keystroke; remote PO matches stream into a **separate pinned lower section** with a quiet inline loader and ID-keyed active highlight so rows never shift under the user's cursor. |

---

### Committed Shortcut Grammar

Use **one centralized shortcut dispatcher** (never scattered `window` listeners). Bind **`Cmd`** on macOS and **`Ctrl`** on Windows/Linux—never hardcode `Ctrl+K` for everyone—and match **`event.key`** (case-normalized) for mnemonic shortcuts so AZERTY, QWERTZ, and Dvorak users hit the printed letter they expect (reserve `event.code` only for future positional pairs or platform-specific `Option`/`Alt` chords).

| Tier | Shape | Cobalt Inventory bindings | Fires inside text inputs? |
| --- | --- | --- | --- |
| **1. Universal chords** | `Cmd/Ctrl + <Key>` (browser-safe only) | • `Cmd/Ctrl+K`: Open command palette (paired with visible header button)<br>• `Cmd/Ctrl+S`: Save draft PO, transfer, or cycle count<br>• `Cmd/Ctrl+Z` / `Cmd/Ctrl+Shift+Z` (`Ctrl+Y` on Windows): Undo / Redo reversible edits<br>• `Cmd/Ctrl+Enter`: Submit active form/composer | Only allow-listed (`Cmd/Ctrl+K`, `Cmd/Ctrl+S`, `Cmd/Ctrl+Enter`); `Cmd/Ctrl+Z` stays native in inputs |
| **2. Sequential navigation** | `g` then `<key>` (timeout: **800–1,000 ms** starting point; subtle non-focus-stealing `g …` hint; `Esc` or invalid key cancels) | • `g` then `p`: Purchase orders<br>• `g` then `t`: Stock transfers<br>• `g` then `s`: Suppliers<br>• `g` then `c`: Cycle counts<br>• `g` then `b`: Barcodes<br>• `g` then `h`: Home / dashboard | **No** |
| **3. Single-key triage** | Bare single key — **off by default (opt-in)** | • `j` / `k`: Move active row cursor (arrow keys `↑`/`↓` and `Home`/`End` work even when single-key shortcuts are off)<br>• `x`: Toggle multi-select checkbox on active row<br>• `c`: Open *New* draft composer in current view (never commits/sends)<br>• `/`: Focus current view filter/search input<br>• `?`: Open shortcut reference dialog (match `event.key === "?"`, not `Shift+Slash`) | **No** |
| **4. Palette-only** | No hotkey (`Cmd/Ctrl+K` + normal UI) | All remaining commands: every status transition, exports (CSV/PDF/accounting), barcode printing/config, supplier edits, bulk adjustments, cycle-count posting, and all admin settings. | Accessed via `Cmd/Ctrl+K` |

**Hard bans & exclusions**
- **Zero `Alt+<Key>` or `Ctrl+Alt+<Key>` bindings in v1** (avoids Windows menu collisions, macOS `Option` dead keys/symbols, non-US `AltGr` characters like `@ € { } [ ] \ ~`, and macOS VoiceOver's `Ctrl+Option`).
- **No reserved browser/OS overrides** (`Cmd/Ctrl+W`, `T`, `N`, `R`, `L`, `P`, `1–9`, `+/-`/`0`, `Ctrl+Shift+T/N/W/I/J/C/R/B/P`, `Alt+Tab`, `Alt+F4`, `Cmd+Q/Tab/Space/H/M`). Do not bind sidebar toggle to `Ctrl+B` without checking Firefox (bookmarks sidebar).
- **No destructive or irreversible actions on bare single keys.** `Send PO`, `Close`, `Void`, `Delete`, `Post cycle count`, and permission revocations stay in menus/palette and require undo or specific confirmation naming the target record and consequence.
- **No `role="application"` on `<body>`.** Screen-reader browse-mode keys (e.g., `g` for graphics) remain intact; shortcuts are strictly an enhancement.

**WCAG 2.1.4 & dispatcher guards**
- **Off by default (opt-in):** All character-key shortcuts (Tier 2 and Tier 3, including `?`) start **off** and are controlled by a single persisted **`Single-key shortcuts`** toggle inside both Settings and the `?` reference dialog (note: adding `Shift` alone does not satisfy WCAG 2.1.4). Because Cobalt likely handles high-stakes procurement and keyboard-wedge barcode scanners (which send rapid character bursts ending in `Enter`), opt-in prevents accidental triggers on day one. Keep one visible Shortcuts trigger in the header utility menu or footer so users can always open the dialog even while single-key shortcuts are off.
- **Editable-field guard:** Skip Tier 2 and Tier 3 when `event.target` (or composed path for Shadow DOM) is `<input>`, `<textarea>`, `<select>`, `[contenteditable="true"]`, or `role="textbox"` / `searchbox` / `combobox`.
- **Modal & `defaultPrevented` guards:** Pause all background page shortcuts while any modal, confirmation dialog, or command palette is open, and return early when `event.defaultPrevented` is true.
- **IME composition guard:** Return early when `event.isComposing` is true or `event.keyCode === 229`, and ignore the single `Enter` `keydown` immediately following `compositionend` (Safari fires it after `isComposing` resets to `false`).
- **`event.repeat` guard:** Ignore repeated keydowns on toggles, submits, dialog openers, and sequential triggers; allow repeat only on directional movement (`j`/`k`, `↑`/`↓`).
- **List cursor vs multi-selection:** Style the single active cursor row (left focus bar/outline + high contrast) distinctly from checked multi-select rows (`x`, checkbox + softer fill) using more than color alone. Moving the cursor scrolls into view without clearing checkboxes.

**Discovery & `?` shortcut reference dialog**
- Teach shortcuts passively next to pointer routes: trailing keycaps in menus, hover + focus tooltips on toolbar buttons, and right-aligned pills inside the command palette. Do not plaster keycaps across dense tables/cards or run blocking tours.
- In the `?` dialog, list **only actually bound shortcuts** (no blank/`None` rows for palette-only commands), grouped by context (`Global`, `Navigation`, `List`), ordered by frequency, using OS-appropriate glyphs (`⌘`/`⌥`/`⇧`/`⌃` with accessible labels on macOS; `Ctrl`/`Alt`/`Shift` elsewhere) and visually separating simultaneous chords (`Ctrl + K`) from sequences (`g` *then* `p`). Put the `Single-key shortcuts` toggle and a one-line footer pointing to `Cmd/Ctrl+K` for remaining commands inside the dialog.

---

### Committed Command-Palette Structure

**1. Trigger, context & editor conflict**
- Open via `Cmd+K` (macOS) / `Ctrl+K` (Windows/Linux) **plus** a visible header trigger button.
- Start with an empty input and short placeholder (`Search commands, POs, transfers, suppliers…`).
- When invoked on an open record or selection, pin a compact context chip at the top (e.g., `PO-4821` or `4 POs selected`), removable if the user wants global actions.
- If Cobalt includes a rich-text or Markdown notes editor where `Cmd/Ctrl+K` inserts a hyperlink, keep `Cmd/Ctrl+K` for links inside that focused editor and either make precedence configurable or pair it with a secondary chord verified against browser Print/DevTools and `AltGr` conflicts before shipping.

**2. Zero-state (0 characters typed)**
Never blank, never alphabetical. Render immediately in three semantic bands:
1. **`This record` / `Selection`** — contextual actions for the active PO, transfer, supplier, or checked rows (e.g., `Receive items…`, `Set status…`, `Export PDF`).
2. **`Recent & frequent`** — frecency-ranked actions and recently opened records.
3. **`Go to`** — core destinations (`Purchase orders`, `Stock transfers`, `Suppliers`, `Cycle counts`, `Barcodes`), serving as the cold-start default for new users.

**3. Semantic groups (when searching/browsing)**
Replace the flat alphabetical list with:
- `This record` / `Selection`
- `Actions` (POs, transfers, cycle counts, barcodes, suppliers)
- `Go to`
- `Exports`
- `Admin & settings`
- `Purchase orders` *(async remote section, always pinned below all local groups)*

**4. Nested subpages & secondary item actions**
- **Nested subpages:** Collapse parameterized variants into one parent row with a trailing chevron (`›`):
  - `Set status…` → pushes subpage with breadcrumb `PO-4821 › Set status`, clears and focuses input to filter `Draft`, `Sent`, `Partially received`, `Closed`.
  - `Transfer to warehouse…`, `Assign supplier…`, `Export…`, `Print barcode labels…` follow the same pattern.
- **One consistent back/close rule:**
  - `Backspace` on an **empty** subpage input (with no text selected and no active IME composition) pops one subpage level—never closing the palette or triggering browser history back.
  - **Stepwise `Esc`:** inside a subpage, pops one level; at root with a non-empty query, clears the query; at root with an empty query, closes the palette and restores focus.
- **Secondary actions (`Tab`):** On record rows (e.g., a PO match), `Enter` runs the default action (`Open PO-4821`); `Tab` opens a compact actions subpage (`Open`, `Receive items…`, `Set status…`, `Copy link`, `Export PDF`) rather than repeating separate top-level rows per PO.

**5. Matching, unavailable states & empty fallback**
- Filter from the **first character** with substring, word-start acronym (`np` → `New purchase order`, `cc` → `Cycle counts`), and synonym/alias matching (`intake` → `Receive items`, `sku` → `Barcodes`, `cancel`/`remove` → `Void`/`Archive`), plus minor typo tolerance.
- Rank **exact prefix > acronym/word-start > fuzzy/synonym**, and **local commands > cached items > remote POs**. Highlight matched characters inside each label.
- **Hidden vs dimmed:** Hide commands that never apply to the user's role/tier (e.g., admin settings for receiving clerks). Keep temporarily unavailable contextual actions visible in a dimmed row (`aria-disabled="true"`) with a short inline reason (e.g., `Set status: Closed — Receive remaining units first`, `Send PO — Needs manager approval`, `Sync — Offline`), skipping execution on `Enter` while keeping the reason announced.
- **Zero-match fallback:** Name the query and offer 1–2 concrete next steps (e.g., `Search all purchase orders for "inv-99"`, `Clear PO-4821 scope`, or `Create new purchase order`)—never a bare `No results`.

**6. Local-first async remote PO search (~750 ms API)**
- Render local commands, cached views, and recents **synchronously** on every keystroke.
- Debounce remote PO requests lightly (roughly **150–250 ms** as a starting point) and abort/ignore stale responses so late replies never overwrite newer queries.
- Append remote PO hits strictly in the lower `Purchase orders` section with **one** quiet inline loading cue on that section header (`Searching purchase orders…`)—no blocking full-palette spinner and no duplicate spinners.
- **Anti-shift guarantee:** Key the active highlight by stable item ID and never insert async rows above local results, so pressing `Enter` on a local command is never hijacked by late arrivals. Announce settled count changes via a debounced `aria-live="polite"` region.

**7. Row anatomy, ARIA & focus handoff**
- **Single-line row:** optional muted left icon → label (with matched characters highlighted) + optional short context subtitle → trailing sub-step hint/chevron or right-aligned OS-appropriate shortcut keycap (aligned on one right edge; omit keycaps on palette-only rows).
- **Active row cue:** left accent bar or inner border plus strong contrast (not just a faint tint) so it holds up on warehouse displays and forced-colors mode.
- **Slim footer:** show only active controls (`↑↓ Move`, `↵ Run` / `↵ Choose`, `Tab Actions`, `⌫ Back` in subpages, `Esc Clear / Back / Close`).
- **Combobox semantics:** `role="dialog"` + `aria-modal="true"` with an accessible label, containing an input with `role="combobox"`, `aria-expanded="true"`, `aria-controls="<listbox-id>"`, `aria-activedescendant="<active-option-id>"`, `aria-autocomplete="list"`, paired with `role="listbox"`, `role="group"` (`aria-labelledby`), and `role="option"`. **Keep DOM focus on the input at all times while arrowing.**
- **Chained overlay focus stack:** Push the opener element and record ID when opening the palette. On cancel, pop and restore focus. When a palette command opens another overlay (e.g., `Receive items` drawer or `Send PO` confirmation modal), close the palette with a handoff flag (do not snap focus back to the table), move focus into the new overlay with the background marked `inert`, and keep the original opener on the stack; remove `inert` *before* restoring focus when the second overlay closes. If the opener row was removed or filtered out, fall back to the next row (same index) → previous row → list container (`tabindex="-1"`) or empty-state action—never `document.body`.
