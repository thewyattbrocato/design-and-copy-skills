## Core Fix at a Glance

Before detailing both parts, four structural fixes resolve every current pain point:

1. **Move discovery out of `Preferences > General > Advanced`** into `Help > Keyboard Shortcuts`, `?`, a layout-safe `Mod+/` fallback, the Command Palette, and a top-level `Preferences > Keyboard Shortcuts` section (leave a brief redirect line in `General > Advanced` for one release only).
2. **Stop showing `"None"` anywhere.** Separate the **18 bound shortcuts** from the **15 palette-only commands**, and use blank space or a subtle `Run via ⌘K` / `Run via Ctrl+K` affordance on palette-only rows.
3. **Render every keybinding from one platform-aware registry** using logical modifiers (`Mod`, `Alt`, `Shift`, `Ctrl`) so macOS, Windows, and Linux never drift or show foreign glyphs.
4. **Make bare single-key shortcuts (`m`, `s`) safe by default** via automatic suppression in text-editing contexts plus a one-click pause switch.

---

## (1) Passive Shortcut Teaching Across the Workspace (Zero Clutter)

Teach shortcuts **at the moment of intent** inside surfaces users already open—no onboarding tours, no permanent hotkey walls, and no nagging modals.

### Surface-by-Surface Rules

| Surface | What to show | Guardrails to prevent clutter |
|---|---|---|
| **Native Menu Bar** (`macOS`, `Windows`, `Linux`) | Right-aligned OS-formatted accelerators for every bound shortcut that maps to a menu command. Add `Help > Keyboard Shortcuts` showing `?` and `Mod+/`. | Do **not** list `"None"` beside palette-only items; omit accelerator space completely. |
| **Command Palette** (`Mod+K` — *or current palette binding*) | Right-aligned keycap badges on the **18 bound commands**. Blank right column on the **15 palette-only commands** (optional muted area tag like `Timeline` next to the label). Single muted footer line: `↑↓ Navigate · ↵ Run · ? All shortcuts · Esc Close`. | Never display `"None"`. Match searches by action name, synonyms (e.g., `"cut"` → Split), and area name. |
| **Tooltips** (toolbar, transport, timeline controls, episode actions) | Label + muted keycap chip after a small gap: `Mute track  M`, `Split at playhead  S`. If single-key shortcuts are paused, show `Mute track  M · paused` (never lie that `M` is active). | **400–600 ms** hover delay (instant only when sweeping between adjacent controls in the same toolbar). Also reveal on keyboard focus. Show shortcut only if it applies to the active pane or is Global; otherwise append scope (`S · Timeline`). |
| **Right-Click Context Menus** | Show shortcuts valid strictly for the clicked target (e.g., `Split at playhead  S` on a Timeline clip, never inside Episode List). | Leave right column blank on palette-only commands. |
| **Empty States & Footer Status Bar** | Empty states get at most **1–2 inline keycap hints** next to the primary CTA. An optional quiet 26 px bottom status strip shows **at most 2–3 contextual hints** for the currently focused pane (e.g., Timeline focused: `M Mute · S Split · ? Shortcuts`; Transcript text editing: `Single-key shortcuts paused while editing text`). | Swap hints dynamically with focus instead of piling up a static legend. Never place keycaps on every secondary inspector button. |
| **Post-Action Micro-Toast (Rate-Limited)** | After the user clicks the **same** toolbar/menu action **3–5 times in one session** without using its shortcut, show one non-blocking bottom-right toast for 4 s: `Tip: Press S to split at the playhead.` + `Don't show tips`. | Hard cap: **max 1 tip per session**, **max 1 tip ever per shortcut**. Suppress during recording, export, or open dialogs. Tie to a `Show shortcut tips` setting in `Preferences > Keyboard Shortcuts`. |
| **First-Use Confirmation for Bare Keys** | On the first accidental or intentional `m` / `s` press (or via subtle status flash), show a tiny undoable inline confirmation: `Muted (M) · Undo` / `Split at 02:14 (S) · Undo`. | Reinforces what key fired and defuses panic if a user bumped `m` or `s` by accident. |

### Safe Pause & Suppression for Bare Single-Key Shortcuts (`m`, `s`)

- **Automatic text-entry suppression (always on):** Suspend all bare single-key shortcuts whenever focus is inside any text input, Transcript Editor text-edit mode (active caret), Episode rename field, search bar, Command Palette input, modal input, or active IME composition (`compositionstart` → `compositionend`).
- **Scope gating:** Bare keys fire **only** when their owning non-text pane has focus (e.g., `s` on Timeline / non-editing playback mode), never globally stealing keystrokes from dialogs or text editing.
- **One-click manual pause (persistent):**
  - Place a compact status indicator in the bottom status bar **as a clickable toggle**—quiet `Single-key: On` (or keyboard icon) normally, clearly highlighted `Single-key paused` when off.
  - Also place the exact same switch in the **`?` dialog footer**, inside **`Preferences > Keyboard Shortcuts`**, and as a searchable Command Palette action (`Pause single-key shortcuts` / `Resume single-key shortcuts`).
  - **Pause affects only bare single-key shortcuts (`m`, `s`, etc.).** Modified shortcuts (`Mod+Z`, `Mod+K`, `Mod+/`) keep working.
  - Persist manual pause across restarts, and visually distinguish **manual off** (`Single-key shortcuts paused`) from **automatic text-field suspension** (`Auto-paused while editing text`) so users aren't confused.
  - *Optional new modified chord (verify no collision with existing 18):* assign a modified toggle shortcut (e.g., `Mod+Shift+.`) rather than a bare key so users can pause without touching the mouse.

### What Not to Do

- No first-run modal tours listing shortcuts.
- No multi-row pinned cheat sheets around the timeline or transcript.
- No `"None"` badges on palette-only commands anywhere in the product.
- No tooltips that stay accurate only on macOS or claim `M` works while paused.

---

## (2) `?` Shortcut Reference Dialog Specification

### A. Entry & Exit Behavior

| Action | Trigger | Exact Behavior |
|---|---|---|
| **Open (Primary)** | `?` (character match) | Listen for **`event.key === '?'`**, **not** physical US `Shift+Slash`, so ISO, AZERTY, QWERTZ, Dvorak, and JIS layouts all work. Ignore inside editable inputs, Transcript text-edit mode, IME composition, or other modals. |
| **Open (Fallback — always available)** | `Mod+/` *(proposed new chord; `⌘/` macOS, `Ctrl+/` Win/Linux — verify against existing 18)* | Works **even while typing inside the Transcript Editor or when single-key shortcuts are paused**. Note: double-check non-US layouts where `/` needs `Shift`; resolve via OS/Chromium keyboard layout mapping. |
| **Open (GUI / Menu / Palette)** | `Help > Keyboard Shortcuts`, Command Palette command `Keyboard Shortcuts` (aliases: `Hotkeys`, `Shortcuts`), status bar `?` button, or link in `Preferences > Keyboard Shortcuts` | Opening from the Command Palette closes the palette first in the same frame so modals never stack. |
| **Close (Cancel / Escape)** | `Esc` | **Two-step when filter has text:** first `Esc` clears the filter query and keeps focus in the filter input; second `Esc` closes the dialog. When filter is empty, first `Esc` closes immediately. |
| **Close (Toggle)** | `?` (only when focus is **not** in the filter input) or `Mod+/` (anywhere inside the dialog, including the filter input) | Clean toggle close. |
| **Close (Pointer)** | Click backdrop scrim or top-right `×` Close button | Immediate close. |
| **Click Palette-only row** | Click / `Enter` on an expanded palette-only item | Closes the dialog and opens the Command Palette pre-filled with that command name (safe preview before running; never silently executes a rare command). |
| **Focus restoration** | Any close method | Save `previouslyFocusedElement` **plus** Transcript caret/selection before open; restore focus and exact caret/selection on close (never drop focus to `<body>`). |
| **Background state** | While dialog is open | Keep audio playback running so editors can check shortcuts while listening, but **trap all workspace shortcuts** so `Space`, `m`, and `s` never mutate the Timeline or Transcript behind the dialog. |

### B. Exact Layout & Wireframe

- **Container:** Centered modal dialog, `width: min(780px, 92vw)`, `max-height: min(680px, 85vh)`, `border-radius: 12px`, `1px` crisp hairline border, elevated studio surface, soft scrim backdrop.
- **Structure:** Fixed header + fixed search/filter bar + independently scrollable body + fixed footer.
- **Above-the-fold goal:** All **18 bound shortcuts** render in a **2-column CSS grid** (`grid-template-columns: repeat(2, minmax(0, 1fr))`, `gap: 20px 28px`) so all 4 groups fit without scrolling on a standard `1280×720`+ desktop window. The **15 palette-only commands** sit in a **collapsed disclosure drawer** beneath them—keeping the default view clean and readable.
- **Single-column reflow:** Below `640px` wide (or at 200% zoom), collapse to 1 column and allow filter pills to wrap cleanly.

*(Below, `Mute track` → `M` and `Split at playhead` → `S` are confirmed from your prompt; bracketed rows are illustrative layout slots—do not treat them as Meadowbrook's real remaining 16 bindings.)*

```text
┌────────────────────────────────────────────────────────────────────────────┐
│ Keyboard Shortcuts                                                     [×] │
│ Showing macOS shortcuts · 18 shortcuts, 15 in Command Palette              │
├────────────────────────────────────────────────────────────────────────────┤
│ [ Search shortcuts or commands…                                      [×] ] │
│ (All)  (Global)  (Episode List)  (Transcript Editor)  (Timeline) (Palette) │
├────────────────────────────────────────────────────────────────────────────┤
│                                                                            │
│ GLOBAL                              TRANSCRIPT EDITOR                      │
│ [Command Palette]            ⌘ K    [Illustrative action]           [key]  │
│ [Illustrative action]      [key]    [Illustrative action]           [key]  │
│ [Illustrative action]      [key]    [Illustrative action]           [key]  │
│ [Illustrative action]      [key]    [Illustrative action]           [key]  │
│                                                                            │
│ EPISODE LIST                        ▎ TIMELINE · Current area              │
│ [Illustrative action]      [key]    ▎ Mute track · Single-key         [M]  │
│ [Illustrative action]      [key]    ▎ Split at playhead · Single-key  [S]  │
│ [Illustrative action]      [key]    ▎ [Illustrative action]         [key]  │
│ [Illustrative action]      [key]    ▎ [Illustrative action]         [key]  │
│                                     ▎ [Illustrative action]         [key]  │
│                                                                            │
│ ▸ Command Palette only (15)                            Run via ⌘K          │
│   No default shortcut — expand to browse, or start typing to search        │
│                                                                            │
├────────────────────────────────────────────────────────────────────────────┤
│ [●━━] Single-key shortcuts (M, S)              Customize in Preferences    │
│       Active outside text fields               Esc to close                │
└────────────────────────────────────────────────────────────────────────────┘
```

#### Zone Details

1. **Header (fixed):**
   - `h2`: `Keyboard Shortcuts`
   - Muted one-line summary: `Showing <OS> shortcuts · 18 shortcuts, 15 in Command Palette` (auto-detected OS; no OS-switcher dropdown cluttering normal use).
   - Right: `×` Close button (`32×32px` min target, `aria-label="Close keyboard shortcuts"`).
2. **Search + Filter Bar (fixed):**
   - Filter input receives **initial focus on open** so power users can type `?` then `split` immediately (documented tradeoff: because typing `?` inserts a character in the input, `Esc` and `Mod+/` serve as the always-available close keys; `?` toggles closed when focus moves outside the input).
   - Matches: action label, synonyms, scope name, and key names (`cmd`, `ctrl`, `opt`, `alt`, `shift`, `space`, `m`, `s`).
   - Scope pill bar (`role="group" aria-label="Filter by workspace area"` using `aria-pressed` toggle buttons): `All`, `Global`, `Episode List`, `Transcript Editor`, `Timeline`, `Palette only (15)`.
   - **Auto-expand on search:** Typing into the filter input automatically expands `Command Palette only (15)` and shows any matching palette-only rows under their own heading (never mixed silently into bound rows).
3. **Body (scrollable):**
   - Keep the **4 group positions stable** (`Global`, `Episode List` in column 1; `Transcript Editor`, `Timeline` in column 2; logical DOM reading order follows those 4 areas) so spatial memory never shifts.
   - Highlight whichever workspace area had focus before `?` opened with a **`2px` left accent rail + `Current area` pill**—do not reorder the groups.
   - **Shortcut row:** Action name on left (sentence case, verb-first), keycap `<kbd>` tokens on right (`white-space: nowrap`, `min-width: 24px` for single keys like `M`, `S`, `1px` border + subtle bottom bevel).
   - When bare single-key shortcuts are **manually paused**, keep `M` and `S` readable (muted tint + dashed keycap border, still ≥ 4.5:1 text contrast—**never** low-opacity faded text!) and display a crisp inline **`Paused`** badge beside the action.
   - When auto-paused only because the user opened `?` from inside the Transcript text editor, leave the footer switch **On** and show `Auto-paused while editing text` beneath the toggle label.
   - **`Command Palette only (15)` disclosure row:** A `<button aria-expanded="false" aria-controls="palette-only-list">` (`44px` tall). When expanded (or when `Palette only` pill is active, or during search), it renders in the **same 2-column grid**: action name + subtle area tag on the left, **blank right column** (hover/focus reveals a quiet `Run via ⌘K` / `Run via Ctrl+K` action chip; never `"None"`).
   - **Empty filter state:** `No shortcuts or commands match "<query>".` + `Clear filter` button.
4. **Footer (fixed):**
   - Left: **`Single-key shortcuts (M, S)`** switch (`role="switch"`, `aria-checked`), immediately updating runtime handling, dialog keycaps, status bar indicator, and tooltips.
   - Right: **`Customize in Preferences`** button/link (closes dialog and opens `Preferences > Keyboard Shortcuts`—omit or swap for `Print cheat sheet` if remapping is not built yet) + quiet `Esc to close` hint.

### C. Grouping & Ordering Rules

- **4 bound groups (18 total):** `Global` (works anywhere except text fields/modals), `Episode List`, `Transcript Editor` (note which shortcuts work in read/playback vs text-editing mode if any differ), `Timeline` (includes `M` Mute and `S` Split).
- **1 separate collapsed tier (15 total):** `Command Palette only`. Optionally display each item's workspace tag (`Global`, `Episode List`, `Transcript`, `Timeline`) when expanded.
- **Within-group order:** Order by **frequency and paired workflow**, not alphabetically—keep pairs adjacent (e.g., `Undo`/`Redo`, `Zoom in`/`Zoom out`, `Previous`/`Next`). Within the 15-item palette-only drawer, sort by area or alphabetically for quick scanning.

### D. OS Adaptation (`macOS`, `Windows`, `Linux`)

Store each shortcut once using logical tokens (`Mod`, `Alt`, `Shift`, `Ctrl`, `isSingleKey`, `paletteOnly`) and run **one shared formatter** (`formatShortcut(binding, platform, mode: 'visual' | 'sr' | 'tooltip')`) across menus, Command Palette, tooltips, status bar, and the `?` dialog.

| Logical Token | macOS (visual) | Windows (visual) | Linux (visual) | Spoken (`sr`) |
|---|---|---|---|---|
| `Mod` | `⌘` | `Ctrl` | `Ctrl` | `Command` / `Control` |
| `Alt` | `⌥` | `Alt` | `Alt` | `Option` / `Alt` |
| `Ctrl` | `⌃` | `Ctrl` | `Ctrl` | `Control` |
| `Shift` | `⇧` | `Shift` | `Shift` | `Shift` |
| `Enter` | `↩` | `Enter` | `Enter` | `Return` / `Enter` |
| `Backspace` | `⌫` | `Backspace` | `Backspace` | `Delete` / `Backspace` |
| `ForwardDelete` | `⌦` | `Delete` | `Delete` | `Forward Delete` / `Delete` |
| `Escape` | `Esc` | `Esc` | `Esc` | `Escape` |
| `Space` | `Space` | `Space` | `Space` | `Space` |
| Arrows | `↑` `↓` `←` `→` | `↑` `↓` `←` `→` | `↑` `↓` `←` `→` | `Up Arrow`, etc. |
| **Separator** | Tight caps, no `+` (`⌘ K`) | Explicit `+` (`Ctrl + K`) | Explicit `+` (`Ctrl + K`) | `"plus"` |
| **Modifier order** | `⌃` → `⌥` → `⇧` → `⌘` → Key | `Ctrl` → `Alt` → `Shift` → Key | `Ctrl` → `Alt` → `Shift` → Key | Same order |
| **Multi-key sequence** *(if added later)* | `G` `then` `E` | `G` `then` `E` | `G` `then` `E` | `"G, then E"` |

**Platform-specific gotchas to handle explicitly:**

- **OS detection:** Read runtime native platform (`process.platform` in Electron: `'darwin'`, `'win32'`, `'linux'`); fall back to user-agent/platform only in sandboxed views.
- **macOS reserved chords:** Never bind `⌘Q`, `⌘H`, `⌘M` (Minimize), or `⌘Space` (Spotlight). Bare `M` (Mute) does not collide with `⌘M`, and any modified replacement/remap suggestion for Mute should use `⌥M` or `⌃⇧M`—not `⌘M`.
- **Windows / Linux reserved chords:** Never rely on `Super`/`Win`/`Meta` (owned by OS shells and GNOME/KDE), and avoid bare `Alt+F`/`E`/`H` menu mnemonics. Verify all 18 bindings against GNOME/KDE defaults (`Ctrl+Alt+Arrows` workspace switch, `Ctrl+Alt+L` lock, `Alt+Space` window menu, `Alt+Click` drag).
- **Bare-key capitalization & Caps Lock:** Render `M` and `S` uppercase inside keycaps to match physical keyboards. At runtime, match `event.key.toLowerCase()` when no modifiers (`ctrl`, `meta`, `alt`, `shift`) are held so accidental Caps Lock doesn't silently break `m` or `s` (assuming `Shift+M` / `Shift+S` are either separate bindings or unused).
- **Linux font safety:** Linux displays text tokens (`Ctrl`, `Alt`, `Shift`, `Enter`, `Esc`), avoiding missing-glyph boxes from `⌘`/`⌥`/`⌃` in minimal system fonts. Bundle a reliable glyph fallback for macOS symbols if using custom webfont stacks.

### E. Accessibility Controls

1. **WCAG 2.1 SC 2.1.4 — Character Key Shortcuts (Level A):**
   - **Turn off:** Immediate, persistent `Single-key shortcuts` switch in the `?` dialog footer, mirrored in the status bar, Command Palette, and `Preferences > Keyboard Shortcuts`.
   - **Active only on focus:** Bare keys (`m`, `s`) fire only when their non-text pane is focused and never inside inputs, Transcript text-edit mode, menus, or modals.
   - **Remap *(if/when keybinding editing ships)*:** Let users add a modifier (`Mod`, `Alt`, `Ctrl`, or `Shift`) to any bare key or unbind it inside `Preferences > Keyboard Shortcuts`. *(Shipping Turn Off + Focus Scoping satisfies SC 2.1.4 Level A immediately even before full remapping is built.)*
2. **Dialog Semantics & Focus Management (WAI-ARIA Modal Pattern):**
   - `role="dialog"`, `aria-modal="true"`, `aria-labelledby="shortcuts-title"`, `aria-describedby="shortcuts-summary"`.
   - Mark the background workspace **`inert`** (plus `aria-hidden="true"` fallback) so Tab and screen-reader browse cursors cannot leak behind the modal.
   - Trap `Tab` / `Shift+Tab` inside the dialog in clean top-to-bottom order: Filter input (initial focus) → Clear button (if shown) → Scope pills → `Command Palette only` disclosure (+ expanded palette rows) → Footer `Single-key shortcuts` switch → `Customize in Preferences` → Close `×` → wraps back to Filter input.
   - Restore exact focus element and Transcript caret/selection on close.
3. **Screen-Reader Pronunciation & Semantics:**
   - Never expose raw glyph Unicode (`⌘`, `⌥`, `⌃`, `↩`, `⌫`) to screen readers. Render `<kbd aria-hidden="true">` visually, paired with a visually hidden (`sr-only`) spoken phrase generated by the formatter—e.g., `"Command plus K"`, `"Control plus K"`, `"Mute track, single-key shortcut M"`, or `"Mute track, single-key shortcut M, paused"`.
   - Use **`<section aria-labelledby="...">`** per group with semantic **`<dl>` (`<dt>` action, `<dd>` shortcut)** rather than a 33-row `<table>` or grid—far cleaner traversal in screen readers and matches the 2-part label/key structure.
   - One polite live region (`aria-live="polite" aria-atomic="true"`): announces **debounced (150–250 ms)** filter counts (`"3 matching shortcuts"` / `"No matches"`), disclosure state (`"15 palette-only commands shown"`), and single-key toggle changes (`"Single-key shortcuts paused. Modified shortcuts remain active."`).
4. **Visual Contrast, Zoom, Targets & Motion:**
   - **Contrast (WCAG 2.1 AA):** Text and keycap labels **≥ 4.5:1**; keycap borders, focus rings, toggle borders, and active-pane rail **≥ 3:1** in both light and dark themes. Never dim paused keycaps below 4.5:1 with low opacity—use muted tint + dashed border + explicit **`Paused`** text.
   - **Forced Colors Mode:** Support `@media (forced-colors: active)` using system color keywords (`Canvas`, `CanvasText`, `ButtonBorder`, `Highlight`, `HighlightText`) so keycaps and active filter pills remain distinct on Windows High Contrast.
   - **No color-only meaning:** Active filter pill = inverted fill + weight + `aria-pressed="true"`; current pane = left rail + `Current area` label; paused shortcut = dashed border + `Paused` text.
   - **Focus ring:** Crisp `2px` `:focus-visible` outline with `2px` offset on every interactive element.
   - **Zoom & Reflow (WCAG 1.4.4 / 1.4.10):** Use `rem`/`em` sizing; hold up at **200% zoom** with no horizontal scroll or clipped keycaps (collapse 2 columns → 1 column below `640px`; stack label above keycap only if row width drops under ~`240px`).
   - **Hit targets (WCAG 2.5.8 AA):** Minimum **`32×32px`** on `×`, filter pills, switch, and links; **`44px`** row height on the `Command Palette only` disclosure bar.
   - **Reduced motion:** Honor `@media (prefers-reduced-motion: reduce)` with `0ms` open/close and disclosure swaps.
5. **Screen-Reader QA Matrix:** Verify entry, initial announcement, filtering, `Command Palette only` expand/collapse, `Single-key shortcuts` toggle, and focus restore on **macOS VoiceOver**, **Windows NVDA**, and **Linux Orca**.
6. **Optional Paper Desk Card:** Place a quiet **`Print cheat sheet`** link inside `Preferences > Keyboard Shortcuts` (not the `?` footer) so editors who prefer a physical reference—or benefit from a non-modal memory aid—can print a clean OS-matched sheet without cluttering the dialog.
