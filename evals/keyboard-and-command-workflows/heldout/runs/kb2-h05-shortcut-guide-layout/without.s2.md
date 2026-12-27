Stop trying to make one 33-row table do two jobs. Split **passive teaching** (surfacing the right keycap at the moment of intent in the workspace) from **active lookup** (a scoped `?` reference dialog), remove `'None'` everywhere, promote shortcuts out of `Preferences > General > Advanced`, and make bare single-key shortcuts (`m`, `s`) easy to pause and automatically silent while typing.

*(Note: Because only `m` (Mute) and `s` (Split) are specified in the prompt, other modifier combinations below like `⌘K` / `Ctrl+K` are labeled as **illustrative format examples**—bind them to your actual 18-shortcut registry.)*

---

## 1. Passive Shortcut Teaching Across the Workspace

The rule for passive teaching is simple: **put the shortcut in the peripheral layer of a control the user is already using, only when that shortcut is currently active, and stay silent everywhere else.** No welcome tours, modal tips, or floating popups over waveforms.

| Surface | What to show | How to keep it clutter-free |
|---|---|---|
| **Native menu bar & right-click context menus** | Right-aligned OS-adapted keycap beside each of the 18 bound commands. | Leave the shortcut slot blank for any palette-only command—never print `None`, `—`, or `Unbound`. |
| **Toolbar & icon tooltips** | Single line after ~400–600 ms hover (immediate on keyboard focus): `Mute` **`M`** or `Split at playhead` **`S`**. | No prose tips ("Did you know..."). Omit the keycap if a button maps to a palette-only command, or if single-key shortcuts are paused (see below). |
| **Command palette** | Quiet top-bar trigger (`Search commands…` + e.g. `⌘K` / `Ctrl+K`). Bound commands show their right-aligned keycap; the 15 palette-only commands show the command name with an empty trailing slot. | Footer carries one quiet inline line: `↑↓ Navigate · ↵ Run · Esc Close · ? All shortcuts`. Running a bound command from the palette repeatedly teaches its keycap organically. |
| **Pane empty states & search inputs** | At most **one** relevant inline hint per empty pane or field placeholder (e.g., Episode List empty state or transcript find bar placeholder). | Never cross-contaminate scopes (don't surface Timeline's `S` while focused in Episode List). |
| **Bottom status bar** | Silent when idle—never a scrolling shortcut ticker. Show at most 1–2 active-context hints during a relevant selection (e.g., `S` Split · `M` Mute while a Timeline region is selected), plus a quiet `?` icon button on the far right. | When bare single-key shortcuts are **paused**, swap idle hints for one subtle, clickable pill: `Single-key shortcuts off · Turn on`. |
| **Optional post-action hint (strictly capped)** | Only for repeated toolbar clicks on the top 2–3 actions (e.g., clicking Split 3+ times in one session), flash a small non-blocking text hint inside the existing status strip (never a toast over the timeline). | Max once per shortcut; stop permanently once the user presses the shortcut once or clicks `Hide hints`. Omit entirely if you want zero dynamic UI. |

### Safe behavior for bare single-key shortcuts (`m`, `s`)
Because Meadowbrook Media pairs text editing with timeline editing, passive hints and execution must follow one shared state:
- **Automatic suppression in text contexts:** Disable bare single-key shortcuts whenever focus is in any text field, rename input, search bar, command palette filter, IME composition (`event.isComposing`), or active transcript word/line edit cursor.
- **Keep hints honest:** Dynamically hide bare-key badges on tooltips, status bar hints, and `aria-keyshortcuts` attributes whenever single-key shortcuts are paused (or append `paused` inside the `?` dialog) so the UI never advertises a key that won't fire.
- **Never hide a bare key behind another bare key:** Do not assign a bare key to pause/resume single-key shortcuts—once paused, users couldn't press it to resume.

---

## 2. The `?` Shortcut Reference Dialog

### A. Entry, Relocation & Exit Behavior

**Entry points (replacing `Preferences > General > Advanced`):**
1. **`?` key (primary):** Trigger on `event.key === '?'` (not `Shift` + `event.code === 'Slash'`, so AZERTY, German, Nordic, and Dvorak keyboards work). Allow `Shift` (required on many layouts), ignore if `Ctrl`, `Alt`, or `Meta` is held (avoids colliding with macOS's native `⌘?` Help search).
2. **Non-character fallback (if unassigned):** Pair `?` with one modifier combo (e.g., `⌘/` on macOS, `Ctrl+/` on Windows/Linux) so users can still open the dialog when single-key shortcuts are paused.
3. **Quiet `?` button** in the top-right header utility cluster or bottom-right status bar (`aria-label="Keyboard shortcuts"`).
4. **Native menu bar:** `Help > Keyboard Shortcuts` (standard on macOS, Windows, and Linux).
5. **Command palette:** Searchable entry `Show Keyboard Shortcuts` (matches *shortcuts, keys, hotkeys, help*).
6. **Settings relocation:** Move shortcut configuration from `Preferences > General > Advanced` to a top-level **`Preferences > Keyboard`** pane containing the single-key toggle and a button to open the reference dialog. *(Leave a one-line link in `Advanced` for one release if existing users have muscle memory for the old path.)*

**Suppression rules when opening:**
- Ignore `?` when focus is inside any text input, `textarea`, `contenteditable`, transcript edit cursor, search field, command palette, or during IME composition.
- Ignore `?` while a native menu, popover, or blocking modal (e.g., Export) is open, or while dragging a Timeline clip/playhead.
- **Pause interaction:** For strict WCAG 2.1.4 and voice-dictation safety, pausing single-key shortcuts pauses **all** bare character shortcuts—including `m`, `s`, and `?`. Users always retain the `?` toolbar button, `Help > Keyboard Shortcuts`, Command Palette, and the modifier fallback (`⌘/` / `Ctrl+/`) so they can never get locked out.
- **Do not pause audio playback** when opening `?`; editors frequently glance at shortcuts mid-playback.

**Exit behavior:**
- **`Esc`:** If the dialog's filter input contains text, **first `Esc` clears the filter**; **second `Esc` closes the dialog**.
- **`?`:** Toggles the dialog closed *only* when focus is not inside the filter input.
- **`×` close button** or **clicking the backdrop scrim** closes immediately.
- **Clicking a palette-only row** (`Open in palette →`) closes the `?` dialog and opens the Command Palette **pre-filtered to that command** (never silently executes a rare/destructive action).
- **Focus & state restoration:** Save `document.activeElement` (plus active transcript cursor or timeline selection/playhead) on open and restore it exactly on close (unless transitioning to the Command Palette). Reset the filter query on close so the next open shows the clean default view.

---

### B. Exact Layout

Centered modal over a soft backdrop scrim (`rgba(..., 0.45)`), **not** a full-screen takeover or docked drawer.

- **Width:** `min(820px, calc(100vw - 48px))` — 2-column grid for the 4 shortcut groups; collapses cleanly to 1 column below `680px` or at high zoom.
- **Height:** `max-height: min(760px, calc(100vh - 64px))` — Header, utility row, and footer stay pinned (`flex-shrink: 0`); only the body scrolls (`overflow-y: auto`), showing a subtle hairline divider when scrolled.
- **Default view:** All **18 real shortcuts** sit above the fold with no scrolling. The **15 palette-only commands** sit below a clear divider in a **collapsed disclosure by default**—and **auto-expand** as soon as the user types in the filter box or clicks to reveal them.

```text
┌──────────────────────────────────────────────────────────────────────────┐
│  Keyboard shortcuts        [In Timeline]                            [×]  │  ← Pinned Header
├──────────────────────────────────────────────────────────────────────────┤
│  [🔍 Filter shortcuts and commands…          ]   Single-key keys  [●━━]  │  ← Pinned Utility Row
├──────────────────────────────────────────────────────────────────────────┤
│  (Scrollable body)                                                       │
│                                                                          │
│  GLOBAL  (n)                               EPISODE LIST  (n)             │
│  Command palette        [⌘] [K]            [Action]          [key]       │  ← 2-col fixed order
│  [Action]               [key]              [Action]          [key]       │     (examples shown;
│  [Action]               [key]                                            │      replace with real 18)
│                                                                          │
│  TRANSCRIPT EDITOR  (n)                    TIMELINE  (n)  · Current area │  ← Active scope gets
│  [Action]               [key]              Mute                [M]       │     subtle tint + badge
│  [Action]               [key]              Split at playhead   [S]       │     (no jumping order)
│                                            [Action]          [key]       │
│                                                                          │
│  ──────────────────────────────────────────────────────────────────────  │
│  ▸ Command palette only  (15)                                   Show ▾   │  ← Collapsed by default;
│    Run these with [⌘] [K] — no shortcut assigned.                        │     auto-expands on filter
│                                                                          │
│  (Expanded state — clean 2-col list, zero "None" column)                 │
│    [Rarer command name]                           Open in palette →      │
│    [Rarer command name]                           Open in palette →      │
├──────────────────────────────────────────────────────────────────────────┤
│  Single-key shortcuts on · View keys: macOS ▾    Keyboard settings  Esc  │  ← Pinned Footer
└──────────────────────────────────────────────────────────────────────────┘
```

**Paused state inside the dialog** (when the user switches `Single-key shortcuts` off):
- Bare single-key rows (`M`, `S`, etc.) stay visible at reduced emphasis with an inline text badge (`Mute` **`Paused`** `[M]`)—they never vanish or falsely look active.
- The footer status flips to `Single-key shortcuts paused · Modifier shortcuts still work` with a quick `Turn on` link.

**Empty filter state:**
- Single calm block: `No shortcuts or commands match "xyz".` + `Clear filter` button + `Try searching in the command palette (⌘K).`

---

### C. Grouping Rules (18 Real Shortcuts vs. 15 Palette-Only Commands)

1. **Two distinct tiers, never one 33-row table:**
   - **Tier 1 — Keyboard Shortcuts (18):** Fixed 2×2 spatial grid (`Global`, `Episode List`, `Transcript Editor`, `Timeline`) with per-group counts. Keep group positions **fixed** across opens so visual memory holds; mark whichever pane had focus when `?` opened with a subtle surface tint and a `Current area` text badge.
   - **Tier 2 — Command Palette Only (15):** Visually separated beneath a divider with count `15` and one explanatory line (*"Run these with `⌘K` / `Ctrl+K` — no shortcut assigned."*).
2. **Zero `'None'` text:** Delete `'None'`, `'N/A'`, `'—'`, and empty keycap boxes from the 15 palette-only rows. On hover or keyboard focus, reveal a quiet `Open in palette →` button (also Tab-reachable—never hover-only).
3. **One filter across both tiers:** Typing `"loudness"` or `"export"` searches all 33 items simultaneously, auto-expands the `Command palette only` section if any of the 15 match, hides empty groups while filtering, and shows the combined match count.
4. **Row discipline:** One line per action; left-aligned sentence-case label, right-aligned `<kbd>` caps. Separate alternate bindings with muted `or` rather than slashes or commas.

---

### D. OS Adaptation (macOS, Windows, Linux)

Store every binding once as **abstract semantic tokens** (`mod`, `alt`, `shift`, `ctrl`, `key`, `scope`, `isCharacterKey`, `paletteOnly`). One shared formatter renders menus, tooltips, the palette, the status bar, and the `?` dialog so surfaces can never disagree.

| Concept | macOS (`darwin`) | Windows (`win32`) | Linux (`linux`) |
|---|---|---|---|
| **Primary modifier (`mod`)** | `⌘` *(never shown on Win/Linux)* | `Ctrl` | `Ctrl` |
| **Alt / Option (`alt`)** | `⌥` | `Alt` | `Alt` |
| **Control (`ctrl`)** | `⌃` *(distinct from `⌘`)* | `Ctrl` | `Ctrl` |
| **Shift (`shift`)** | `⇧` | `Shift` | `Shift` |
| **Canonical modifier order** | `⌃` `⌥` `⇧` `⌘` Key | `Ctrl` + `Alt` + `Shift` + Key | `Ctrl` + `Alt` + `Shift` + Key |
| **Key joining syntax** | Separate `<kbd>` caps, no `+` | Separate `<kbd>` caps joined by `+` | Separate `<kbd>` caps joined by `+` |
| **Named editing keys** | `↵`, `⌫`, `⌦`, `Esc`, `Space` | `Enter`, `Backspace`, `Delete`, `Esc`, `Space` | `Enter`, `Backspace`, `Delete`, `Esc`, `Space` |
| **Example combo** *(illustrative)* | `⇧` `⌘` `K` | `Ctrl` + `Shift` + `K` | `Ctrl` + `Shift` + `K` |
| **Bare single keys** | `M`, `S` (no `⇧` / `Shift`) | `M`, `S` (no `Shift`) | `M`, `S` (no `Shift`) |

**Additional platform details:**
- **Reliable detection:** Read host OS from the desktop runtime API (`process.platform` or equivalent), not user-agent heuristics.
- **Subtle manual switcher:** Include `View keys: macOS ▾` in the footer (defaults to host OS) for editors who jump between machines, work over remote desktop, or write team docs.
- **Bare-key capitalization:** Render `M` and `S` uppercase like physical keyboard legends, and only show `⇧` / `Shift` when Shift is actually required; clarify in spoken labels (below) so uppercase never implies Shift.
- **OS collision checks (especially Linux):** Avoid binding `Super+*` on Linux window managers, `Ctrl+Alt+Arrow` (workspace switching on GNOME/XFCE), `Ctrl+Alt+T` (terminal), `Ctrl+Shift+U` (GTK/IBus Unicode input), `Alt+F4` / `Ctrl+Shift+Esc` on Windows, and `⌘?` / `⌘H` / `⌘Q` on macOS.

---

### E. Accessibility Controls

1. **Character-key shortcut control (WCAG 2.1.4 Level A):**
   - `Single-key shortcuts` switch (`role="switch"`, `aria-checked`), persisted across restarts, placed prominently in the `?` dialog's pinned utility row (and mirrored in `Help`, the Command Palette, and `Preferences > Keyboard`).
   - Combined with automatic suppression inside text/transcript editing inputs and the dynamic `Single-key shortcuts off` status-bar pill, this gives both explicit turn-off and focus-scoped protection. *(If you later add custom key remapping, `Preferences > Keyboard` is the natural home.)*
2. **Screen reader semantics (VoiceOver, NVDA, JAWS, Orca):**
   - Container uses `role="dialog"`, `aria-modal="true"`, `aria-labelledby` (heading `Keyboard shortcuts`), and `aria-describedby` (concise count line: `"18 shortcuts in 4 areas and 15 command palette commands."`). Mark background workspace `inert` / `aria-hidden="true"`.
   - **Speak key names, not glyphs:** Set `aria-hidden="true"` on visual `<kbd>` glyph nodes (`⌘`, `⌥`, `⇧`, `⌃`, `↵`) and pair them with `.sr-only` text (e.g., `"Command plus Shift plus K"`, `"Control plus Shift plus K"`, `"M"`—never `"Shift M"` for bare `M`, and `"or"` for alternates).
   - **Use `<section>` + `<h3>` + `<dl>`**, not a 33-row `<table>`, so screen readers pair action (`<dt>`) and shortcut (`<dd>`) cleanly without noisy `"column 2, row 14"` announcements.
   - **Debounced live region:** A `role="status"` `aria-live="polite"` element announces filtered counts after ~250–300 ms (e.g., `"5 shortcuts and 2 palette commands"` or `"No matches"`), plus confirmation when single-key shortcuts are toggled.
   - **Dynamic `aria-keyshortcuts`:** Attach `aria-keyshortcuts` to workspace toolbar controls *only while those shortcuts are active*; remove the attribute from bare-key controls (`m`, `s`) when paused.
3. **Keyboard navigation & focus trap:**
   - Focus lands in the **filter input** on open so users can start typing `"mute"` immediately; Tab cycles cleanly: `Filter input` → `Single-key switch` → `Palette disclosure / visible Open in palette buttons` → `View keys switcher` → `Keyboard settings` → `Close ×`.
   - No hover-only controls; `Open in palette →` is visible and activatable on keyboard focus (`Enter` / `Space`).
   - Exact focus restoration to the triggering control/caret on close.
4. **Visual, motor & motion standards:**
   - **Contrast:** ≥ 4.5:1 on all labels, keycap characters, placeholders, and `Paused` badges (avoid washed-out grey-on-grey dark-mode keycaps); ≥ 3:1 on keycap borders, switch tracks, and ≥ 2 px focus rings.
   - **Never color-only state:** `Paused` rows use an explicit `Paused` badge; the active pane uses a `Current area` text badge in addition to tint.
   - **Targets & reflow:** Min `32×32px` hit targets (`36–40px` row height preferred), `rem` typography, and `minmax(0, 1fr)` columns so `200%` zoom collapses cleanly to 1 column with no clipped keycaps or horizontal scrolling.
   - **OS preferences:** Honor `forced-colors: active` (Windows High Contrast), macOS Increase Contrast, and `prefers-reduced-motion: reduce` (instant open/close and disclosure expand instead of motion).

---

### Suggested Build Order
1. **Unify shortcut data model** (18 bound semantic records + 15 `paletteOnly` records + `isCharacterKey` flag + OS formatter).
2. **Add the single-key pause state** (text-focus suppression, persistence, `aria-keyshortcuts` sync, paused status-bar pill).
3. **Ship the `?` dialog** (fixed 2×2 groups, collapsed-by-default palette section, OS adaptation, screen-reader labels, `Esc` layering, focus restoration) and relocate `Preferences > General > Advanced` → `Preferences > Keyboard`.
4. **Enable passive surfaces** (menus, hover/focus tooltips, command palette rows with no `'None'`, empty-state hints).
