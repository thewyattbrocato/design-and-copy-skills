*Assumption: Cobalt Inventory is a repeat-use desktop workspace spanning macOS, Windows, and Linux (potentially non-US keyboards and IMEs), with high-stakes procurement and inventory actions where mis-triggers carry real cost.*

Because operators run the same workflows across long desktop sessions, a shortcut layer and `Cmd/Ctrl+K` palette earn their place—provided they stay layered onto standard focusable controls (never shortcut-only).

---

## Decisions on Engineering's 4-Part Proposal

| Part | Verdict | What to do instead |
| --- | --- | --- |
| **1. Unique `Alt+<Key>` or `Ctrl+Shift+<Key>` for all 55 commands** | **Drop** (keep palette access to all 55) | Use a narrow **tiered shortcut grammar** for high-frequency universal, navigation, and triage actions. Leave the long tail palette-only. |
| **2. Flat alphabetical list of 55 commands + all parameterized variants** | **Drop** (keep single-entry discoverability) | **Group semantically**, move parameterized variants into **nested subpages** (`Set status…`), and put per-object actions behind **`Tab`**. |
| **3. Blank dropdown until 2 characters typed** | **Drop** | Render a populated **zero-state** on open (contextual actions, frecency, core destinations) and filter from **character 1**. |
| **4. Hold all results until remote PO API returns (~750 ms)** | **Change** (keep row stability; drop the wait) | Render local matches **synchronously**, stream remote PO hits into a **pinned lower group**, and key highlights by **item ID** so nothing shifts under `Enter`. |

### Why each call

1. **Part 1 — All 55 commands on `Alt+` / `Ctrl+Shift+`:** Assigning a chord to every command creates a map nobody memorizes, assigns arbitrary letters to rare admin/export tasks, and multiplies collisions: `Ctrl+Shift+T`/`I`/`J`/`N` (browser tabs, DevTools, private window), `Alt+Tab`/`Alt+F4`/Windows menu mnemonics, macOS `Option` (`Alt`) emitting dead keys or accented symbols, and `Ctrl+Alt+<letter>` hijacking `AltGr` symbol entry (`@`, `€`, `{`, `}`, `[`, `]`, `\`, `~`) on non-US keyboards and VoiceOver (`Ctrl+Option`) on macOS. Stop hardcoding `Ctrl` across OSes too—use `Cmd` on macOS and `Ctrl` on Windows/Linux (on macOS, `Ctrl+K` inside text inputs is native kill-to-end-of-line).
2. **Part 2 — Flat alphabetical + expanded variants:** Alphabetical sorting buries core tasks (receiving, PO triage, transfers) behind `Admin:` and `Export:` entries. Expanding every status/supplier/warehouse option into top-level rows floods the viewport with near-duplicates.
3. **Part 3 — Blank until 2 characters:** A blank modal forces recall over recognition, hides actions tied to the current record or selection, and wastes the opening keystroke for high-frequency 1–2 letter acronyms (`po`, `cc`).
4. **Part 4 — Blocking on the 750 ms PO search API:** Engineering is right to prevent late rows from hijacking an `Enter` press, wrong to stall local commands to get it. Synchronous local rendering plus a separate lower async group solves both latency and row stability.

---

## Committed Shortcut Grammar

Only high-frequency actions get dedicated bindings; the rest of the 55 commands stay **palette-only**. Every bound action must also exist as a normal focusable button, link, or menu item (WCAG 2.1.1).

| Tier | Binding | Scope / Action | Works in text inputs? |
| --- | --- | --- | --- |
| **1. Universal chords** | `Cmd/Ctrl+K` | Open command palette *(paired with a visible header/sidebar button)* | Yes *(if a rich-text notes field owns `Cmd/Ctrl+K` for links, yield to it and expose a remappable secondary chord verified clear of browser/DevTools/`AltGr` conflicts—note `Ctrl+Shift+P` collides with Print/Private Window in some browsers)* |
| | `Cmd/Ctrl+S` | Save current draft/record *(views with explicit save)* | Yes |
| | `Cmd/Ctrl+Z` / `Cmd/Ctrl+Shift+Z` (`Ctrl+Y` Win/Linux) | Undo / Redo *(native inside text fields; app-level outside)* | Native inside fields |
| | `Cmd/Ctrl+B` | Toggle primary navigation sidebar | No inside rich-text editors (yield to bold) |
| | `Cmd/Ctrl+Enter` | Submit active form, drawer, or confirmation | Yes (scoped to owning form) |
| **2. Sequential nav** *(800–1,000 ms starting-point timeout; `Esc` or invalid key cancels; subtle `g …` hint)* | `g` then `p` | Purchase orders | No |
| | `g` then `t` | Stock transfers | No |
| | `g` then `s` | Suppliers | No |
| | `g` then `c` | Cycle counts | No |
| | `g` then `b` | Barcodes | No |
| | `g` then `e` | Exports | No |
| | `g` then `a` | Admin settings *(active/shown only if role permits)* | No |
| **3. Single-key triage** *(unmodified; **off by default / opt-in**)* | `j` / `k` *(arrows `↑`/`↓` always active)* | Move active cursor row (distinct from checked selection) | No |
| | `x` | Toggle multi-select checkbox on active row | No |
| | `Enter` | Open active row / enter detail pane | No |
| | `/` | Focus view search/filter input | No |
| | `?` | Open shortcut reference dialog *(matched via `event.key === "?"`, paired with one visible Help/utility trigger)* | No |
| | `c` | Create new draft record in current view *(reversible)* | No |
| | `e` | Archive draft *(only if reversible with undo)* | No |
| **4. Palette-only** | *(no hotkey)* | Remaining commands: status changes, supplier edits, barcode templates, bulk exports, cycle-count reconciliations, admin configs, and all destructive/external actions | Via `Cmd/Ctrl+K` |

### Non-negotiable safety & dispatcher rules

- **Default off for character shortcuts (WCAG 2.1.4):** Ship Tiers 2 and 3 **off by default (opt-in)** with a persisted global toggle in both Accessibility/Keyboard settings and the `?` dialog (plus modifier remapping as an optional enhancement). This protects speech-dictation users, motor-impairment users, and warehouse desks that may use keyboard-wedge barcode scanners streaming character input.
- **No destructive bare keys:** `Send PO`, `Commit stock transfer`, `Post cycle count`, `Void PO`, `Delete supplier`, and permission revocations never get unmodified single keys; they stay behind palette/menu/button actions with undo or confirmation naming the affected record and impact.
- **Reserved keys stay untouched:** Never override `Cmd/Ctrl+W/T/N/R/L/1–9/+/−/0`, `Cmd/Ctrl+F` (native find, unless inside a virtualized grid with an escape hatch), `Cmd/Ctrl+P` (native print, unless intentionally replaced with a PO/label print view), `Ctrl+Shift+I/J/T/N`, OS shortcuts (`Cmd+Tab`, `Cmd+Q`, `Alt+Tab`, `Alt+F4`, `Win+…`), or `Ctrl+Alt+<letter>` (`AltGr` / VoiceOver). Never set `role="application"` on `<body>` to suppress screen-reader browse keys.
- **One centralized dispatcher:**
  - Ignore Tier 2/3 shortcuts inside `<input>`, `<textarea>`, `<select>`, `[contenteditable="true"]`, `role="textbox"` / `"searchbox"` / `"combobox"`, and whenever any modal, palette, or confirmation dialog is open.
  - Bail on `event.defaultPrevented`.
  - **IME guard:** Return early on `event.isComposing || event.keyCode === 229`, and ignore the single `Enter` `keydown` immediately following `compositionend` (Safari timing quirk).
  - **Repeat guard:** Ignore `event.repeat` on toggles, submits, dialog opens, and destructive actions; allow repeat only on `j`/`k` and arrow keys.
  - **Layout & `AltGr`:** Match `event.key` (case-insensitive) for mnemonic chords so AZERTY/QWERTZ/Dvorak match printed keys; reserve `event.code` only if positional or macOS `Option` chords are ever added. Guard against `event.getModifierState("AltGraph")` (and `ctrlKey && altKey`).

### List cursor vs. multi-selection (for `j`/`k` + `x`)

- Keep the **active cursor** (one row, left focus bar/outline + contrast, synced with detail pane) visually and semantically separate from **checked multi-select** (zero or many rows, checkbox + soft secondary fill). Moving the cursor scrolls the row into view without clearing checked boxes. Both indicators remain readable when a row is both active and checked.

---

## Committed Command-Palette Structure

### 1. Open state & zero-state (query empty)

- Opens via `Cmd+K` (macOS) / `Ctrl+K` (Windows/Linux) and one visible header/sidebar trigger, over a subtly dimmed backdrop. Starts with an empty, focused input and an optional **removable context chip** at the top when scoped to a record or selection (e.g., `PO-4821` or `4 POs selected`).
- Ordered semantic groups:
  1. **`This record` / `Selection`** *(only when contextual)* — e.g., `Set status…`, `Receive items…`, `Assign supplier…`, `Print barcode labels…`, `Post transfer` *(dimmed with inline reason if blocked)*
  2. **`Recent & frequent`** — frecency-ranked commands and recently opened POs/transfers/suppliers
  3. **`Go to`** — core destinations (Purchase orders, Stock transfers, Suppliers, Cycle counts, Barcodes, Exports, Admin settings — role-gated)

### 2. Active search (filters on character 1)

- **Matching & ranking:** Match substrings, word-start acronyms (`po` → Purchase orders, `cc` → Cycle counts, `st` → Stock transfers), and synonyms/aliases (`remove`/`void` → Archive, `check in` → Receive stock), with minor typo tolerance. Rank exact prefix > acronym > fuzzy, and local commands above remote records. Highlight matched characters inside each label.
- **Section order (local pinned above async):**
  1. `This record` *(contextual matches)*
  2. `Actions` *(local commands)*
  3. `Go to` *(local destinations)*
  4. `Purchase orders` *(remote API — **always pinned below local groups**)*
- **Async PO search rules:** Lightly debounce remote calls (starting point: ~150–250 ms) and abort/ignore stale in-flight responses. Show a quiet inline loading cue inside the `Purchase orders` section header only (never duplicated in the input, never a full-palette spinner). Preserve the active highlight **by item ID** (never array index) so arriving remote rows never displace the highlighted local command under a pending `Enter`. Announce settled result-count changes via a debounced `aria-live="polite"` region.

### 3. Parameterized commands & per-object actions

- **Nested subpages:** Collapse parameterized variants into one parent row with a trailing `›` chevron (e.g., `Set status…`, `Assign supplier…`, `Transfer stock to…`, `Export as…`, `Print barcode format…`). Selecting it pushes a breadcrumb (`PO-4821 › Set status`), clears and keeps focus in the input, and lists options (`Draft`, `Sent`, `Partially received`, `Closed`, etc.). Pressing `Backspace` on an empty input (no text selection, not mid-IME) pops one level back.
- **Secondary object actions (`Tab`):** On PO/transfer/supplier rows, `Enter` runs the default action (`Open PO-4821`). Pressing `Tab` opens an inline actions step (`Open`, `Copy link`, `Set status…`, `Print barcode`, `Archive`) instead of multiplying top-level rows per object.

### 4. Unavailable rows & zero-match fallback

- **Role/tier-inapplicable commands** (e.g., Admin settings for unauthorized roles): **hide**.
- **Temporarily unavailable contextual commands:** keep visible, **dimmed** (`aria-disabled="true"`) with a short inline reason (e.g., `Post transfer — Needs warehouse approval`, `Export selected — No rows checked`). Do not execute on `Enter`; keep the reason announced.
- **Zero matches:** state what was searched and offer 1–2 concrete exits (e.g., `No commands or purchase orders match "acme-99"` → `Create purchase order "acme-99"` or `Clear PO-4821 scope`), never a bare `No results`.

### 5. Row anatomy, `Esc` contract & footer

- **Single-line row:** muted left icon | label (matched chars bold/tinted) + optional short subtitle | right edge aligned cleanly with OS-appropriate keycaps (`⌘`/`⌥`/`⇧`/`⌃` on macOS; `Ctrl`/`Alt`/`Shift` elsewhere — **only** for genuinely bound commands) or `›` chevron for subpages (any quiet sub-step hint sits *before* the aligned keycap/chevron column).
- **Active highlight:** clear left accent bar or inner border + strong contrast (not just a faint background fill).
- **Consistent stepwise `Esc` rule:** non-empty query → clear query; empty query on subpage → pop one level; empty query at root → close palette and restore focus.
- **Slim dynamic footer:** show only active hints for the current state (root: `↑↓ Move · ↵ Run · Tab Actions · Esc Close`; subpage: `↑↓ Move · ↵ Apply · Backspace Back · Esc Back`).

### 6. Accessibility, focus retention & chained overlays

- **Combobox semantics:** `role="dialog"` + `aria-modal="true"` wrapper; input has `role="combobox"`, `aria-expanded="true"`, `aria-controls="<listbox-id>"`, `aria-activedescendant="<active-option-id>"`, `aria-autocomplete="list"`. List uses `role="listbox"`, `role="group"` with `aria-labelledby`, and `role="option"`. **DOM focus stays inside the input** while arrowing (use `aria-activedescendant`, not roving `tabindex`, inside the palette; use roving `tabindex` on non-typing lists/toolbars).
- **Focus-return stack:** Push the opener element ref + record ID on open.
  - *Cancel (`Esc`/backdrop/Close):* pop and restore focus to the opener.
  - *Handoff (palette command opens a drawer/modal):* close palette with a handoff flag (no flash back to the background row), set background `inert`, move focus into the new overlay, and keep the original opener on the stack. When the drawer/modal closes, remove `inert` *before* restoring focus.
  - *Removed opener fallback:* if the saved row was deleted/archived/filtered out, focus moves to next row → previous row → list container (`tabindex="-1"`) or empty-state button—never `document.body`.

### 7. Passive discovery & `?` guide

- Teach bound shortcuts beside their slow pointer routes: trailing keycaps in menus, hover-and-focus tooltips on icon/toolbar buttons, and right-aligned pills inside `Cmd/Ctrl+K`—not plastered across calm table rows.
- The `?` dialog (also reachable from one visible Help/utility trigger) lists **only bound shortcuts** grouped by context (`Global`, `Navigation`, `List triage`) with OS-specific glyphs + readable accessible text, visually distinguishes simultaneous chords (`Ctrl + K`) from sequences (`g` *then* `p`), includes the persisted `Single-key & sequential shortcuts` toggle, and ends with one line pointing to `Cmd/Ctrl+K` for all other commands.
