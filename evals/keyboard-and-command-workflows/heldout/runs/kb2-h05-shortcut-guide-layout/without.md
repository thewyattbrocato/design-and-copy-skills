> **Note on bindings:** Because only `m` (mute), `s` (split), and the new `?` trigger are named, all other shortcut bindings shown below (such as `⌘K`/`Ctrl+K` for the command palette) are illustrative placeholders to replace with Meadowbrook’s actual 18-shortcut registry.

---

## 1. Passive Shortcut Teaching (No Workspace Clutter)

Drive every surface—tooltips, menus, command palette, status bar, and the `?` dialog—from a **single command registry** so labels, scopes, and OS-native keycaps never drift apart.

### Core rules
- **Point of intent only:** Show shortcuts where the user is already looking—no tours, coach marks, pulsing dots, or recurring “Did you know?” popups.
- **Never display `None`:** Unbound palette-only commands simply omit the keycap slot.
- **One keycap per control:** Keep keycaps muted and visually quieter than action labels.
- **Never lie about state:** If bare single-key shortcuts (`m`, `s`) are paused or suppressed by text focus, hide or mark them paused in live surfaces.

### Passive surfaces across the workspace

| Surface | What to show | Clutter guardrails |
|---|---|---|
| **Delayed tooltips** (toolbar & pane buttons) | Action name + trailing OS-native keycap: `Mute track  M`, `Split clip at playhead  S`. When single keys are paused, swap the cap for `(single keys paused)`. | Delay ~400–600 ms on hover (~150 ms on focus). Omit keycap entirely for palette-only buttons. Meet WCAG 1.4.13 (hoverable, persistent, dismissible with `Esc`). |
| **Native menu bar & context menus** | Right-aligned OS accelerator beside each bound item in `File`, `Edit`, `View`, `Help`, and right-click menus across Episode List, Transcript Editor, and Timeline. | Leave the accelerator column blank for palette-only items—no `None` or dashes. |
| **Command palette trigger pill** (top chrome) | One quiet search control: `Search commands…` + `⌘K` / `Ctrl+K`. | Doubles as clickable mouse access and passively teaches the master key for all 33 commands. |
| **Inside the command palette** | List all 33 commands, searchable by action name, scope, and synonyms (e.g., `"cut"` → Split). Bound items show right-aligned keycaps; palette-only items leave the keycap slot blank and display only a muted scope tag (`Transcript`, `Timeline`). | Don’t clutter unbound rows with `No shortcut` badges. |
| **Post-palette status echo** | When a user invokes one of the 18 bound commands via the palette, show a whisper-quiet message in the bottom status bar (not a floating toast): `Shortcut: S splits at playhead`. | Cap at **1 echo per session** and **retire permanently** once the user triggers that shortcut directly twice. |
| **Context-aware status bar** (bottom strip) | Show at most **2–3 items** matching the *currently focused pane*, plus a fixed `?` button on the far right: <br>• **Episode List:** `↑↓ Navigate · Enter Open · ? Shortcuts` <br>• **Transcript Editor:** `⌘K / Ctrl+K Commands · ? Shortcuts` *(never advertise `M`/`S` while typing)* <br>• **Timeline:** `M Mute · S Split · ? Shortcuts` | When single-key shortcuts are paused, replace the bare-key hint with a clickable muted pill: **`Single keys paused · Resume`**. |
| **Empty states** | Gentle one-line cue inside empty panels (e.g., `Select an episode to edit, or press Ctrl+K to jump anywhere`). | Empty states only—never overlay active content. |

### Safe defaults & quick pause for bare single-key shortcuts (`m`, `s`)
- **Auto-suppress during text entry:** Disable bare printable shortcuts whenever focus is inside `<input>`, `<textarea>`, `[contenteditable]`, transcript prose editing, rename fields, search inputs, or the command palette.
- **One global pause toggle, persisted across sessions:** Mirror the same `Single-key shortcuts` switch in three reachable places (no longer hidden in `General > Advanced`):
  1. Top control strip of the `?` dialog (see Section 2).
  2. `Help` / `View` menu item and Command Palette action (`Pause/Resume Single-Key Shortcuts`).
  3. Clicking the status-bar `Single keys paused · Resume` pill (or `Preferences > Keyboard Shortcuts`).
  *(Keep any modified toggle chord as an optional future addition rather than inventing a conflict on top of the 18 existing shortcuts.)*
- **What stays active when paused:** Navigation keys (`Tab`, arrows, `Enter`), `Esc`, modified shortcuts (`⌘`/`Ctrl` chords), and **`?`** (so users can always open the dialog to turn single keys back on). Only bare printable action keys (`m`, `s`, etc.) pause.
- **Move preferences out of `General > Advanced`:** Promote to **`Preferences > Keyboard Shortcuts`**, containing:
  - `Enable single-key shortcuts (M, S, …)` (synced with `?` dialog)
  - `Show shortcut hints in tooltips and status bar` (on by default)
  - `Open Quick Reference (?)` button
  *(Optionally leave a one-release redirect line under `General > Advanced` pointing to `Preferences > Keyboard Shortcuts`.)*

---

## 2. The `?` Shortcut Reference Dialog

### Exact Layout

A centered modal overlay (`role="dialog"`) with a subtle workspace scrim behind it so users stay oriented.

- **Dimensions:**
  - Width: `min(820px, calc(100vw - 48px))`
  - Max height: `min(760px, calc(100vh - 64px))`
  - Responsive breakpoint: 2-column grid at `≥ 720px`; collapses to a single stacked column below `720px` (including 200%+ zoom / narrow windows).
- **Vertical structure:** Fixed header + fixed control strip + scrollable body + fixed footer.
- **Visual weight:** Quiet typographic hierarchy (small uppercase scope headings, hairline row dividers, aligned keycaps)—no nested boxed cards.

```text
+--------------------------------------------------------------------------------+
| Keyboard Shortcuts                                                         [×] |
| 18 shortcuts · 15 palette commands                                             |
|--------------------------------------------------------------------------------|
| [ Search shortcuts or commands…                       ]  Single keys [  ON  ]  |
|                                                          Off while typing      |
|--------------------------------------------------------------------------------|
|                                                                                |
|  GLOBAL                                   TRANSCRIPT EDITOR                    |
|  --------------------------------------   ----------------------------------   |
|  Command palette                  ⌘ K     [Action label]              [Keys]   |
|  Shortcut reference                 ?     [Action label]              [Keys]   |
|  [Action label]                [Keys]     [Action label]              [Keys]   |
|                                           ...                                  |
|  EPISODE LIST                                                                  |
|  --------------------------------------   TIMELINE             • Active pane   |
|  [Action label]                [Keys]     ----------------------------------   |
|  [Action label]                [Keys]     Mute track *                     M   |
|  ...                                      Split clip at playhead *         S   |
|                                           [Action label]              [Keys]   |
|                                                                                |
|  ----------------------------------------------------------------------------  |
|  ▸ Command Palette only (15)                 No shortcut — run with ⌘ K        |
|    (Collapsed by default. Auto-expands when search matches a command.)         |
|                                                                                |
|--------------------------------------------------------------------------------|
| Open Command Palette (⌘ K)        Keyboard Preferences…       Esc or ? to close|
+--------------------------------------------------------------------------------+
```

**Expanded Tier 2 (`Command Palette only (15)`) layout:**
- Two-column compact list (1-column below `720px`).
- Each row shows **only** the command name (left) and a quiet muted scope tag (right, e.g., `Timeline`, `Transcript`, `Episode List`, `Global`). **Zero `None`, zero blank keycaps, zero dashes.**
- Optional direct action: clicking a palette-only row (or pressing `Enter`) closes `?` and opens the command in the palette (or executes immediately if non-destructive).

**When `Single keys` is switched `OFF`:**
- Affected keycaps (`M`, `S`) stay in place so users still see what exists, but switch to a dashed border + dimmed tone + visible muted **`Paused`** tag right beside the cap—never relying on color/opacity alone.

**Zero-results search state:**
- Body shows: `No shortcuts or commands match "xyz".` with a `Clear filter` button and secondary `Open Command Palette` button.

**Active-pane hint:**
- Whichever workspace pane had focus when `?` was opened gets a quiet `Active` dot/label on its section heading (still showing all 4 groups).

---

### Entry & Exit Behavior

**Entry points (all open the same dialog):**
1. Pressing **`?`** anywhere outside text entry (match produced character `event.key === '?'` with no `Cmd`/`Ctrl`/`Alt` modifiers and `!event.isComposing`—so Shift works on US/UK keyboards and non-US layouts like AZERTY/QWERTZ trigger from their actual `?` key).
2. **`Help > Keyboard Shortcuts`** in the native menu bar (searchable via macOS Help).
3. Command palette query matching `shortcuts`, `keyboard`, `help`, or `?`.
4. Clicking the fixed **`?` button** in the bottom-right status bar.
5. `Open Quick Reference (?)` button inside `Preferences > Keyboard Shortcuts`.

**Opening behavior:**
- Record `lastFocusedEl` and `activePane` before opening.
- Never stack multiple instances if `?` is pressed while already open.
- Place initial focus inside the **search input** so users can filter immediately.
- Mark the underlying workspace `inert` (or `aria-hidden="true"`).

**Exit & key edge cases:**
- **`Esc`:**
  - If search input is focused and **non-empty**: clear the query, stay open, announce `"Filter cleared, showing 18 shortcuts"`.
  - Otherwise (empty search, or focus outside search): close immediately.
- **`?` toggle-close:**
  - If search is **empty** (or focus is outside the search input): close the dialog instead of typing `?`.
  - If the user already typed characters into search: allow normal typing.
- **Backdrop click** or **`×` button:** Close immediately in one action.
- **Clicking `Open Command Palette`, `Keyboard Preferences…`, or a palette-only row:** Close `?` first, then launch the destination so modals never stack.
- **Window blur / app switch:** Keep the dialog open so users can reference it side-by-side with notes.
- **On close:** Restore focus synchronously to `lastFocusedEl` (or nearest surviving ancestor if unmounted), swallow the closing `keyup` event so it never triggers an unintended workspace shortcut, and reset search text + re-collapse the palette-only drawer so the next open is always predictable.

---

### Grouping & Content Model

Replace the ungrouped 33-row table with a **two-tier structure** backed by a structured command schema (`id`, `label`, `scope`, `shortcut | null`, `isSingleKey`, `keywords[]`, `availabilityNote?`).

- **Tier 1 — Keyboard Shortcuts (18, always visible):**
  - Left column: **Global**, **Episode List**
  - Right column: **Transcript Editor**, **Timeline**
  - Balance column split around actual counts once all 18 bindings are mapped (if one pane dominates, adjust pairing without hiding scopes).
  - Keep bare single keys (`m`, `s`) **inside their true workspace scope** (e.g., `Timeline`), not isolated into a mystery group; attach a subtle `*` / `Single key` cue tied to the header toggle (`* Off while typing or when paused`).
- **Tier 2 — Command Palette only (15, separated & collapsed by default):**
  - Header disclosure: `▸ Command Palette only (15)` + `No shortcut — run with ⌘K` (OS-adapted).
  - Auto-expands whenever a search query matches any of the 15 commands (and hides empty Tier 1 groups).
  - If Tier 1 has 0 matches and Tier 2 has ≥ 1 match, show a brief line: `No keyboard shortcuts match — showing Command Palette matches.`
- **Cross-vocabulary search:** Match against verb labels, scope names, synonyms (`"razor"`/`"cut"` → Split), keycap labels, *and* cross-OS modifier aliases (`"cmd"` finds `Ctrl` on Windows/Linux and vice versa).

---

### OS Adaptation (macOS, Windows, Linux)

Detect platform from the desktop shell runtime (e.g., `process.platform`), not fragile user-agent sniffing, and pass every binding through one formatter:

| Abstract Key | macOS | Windows | Linux |
|---|---|---|---|
| Primary command (`mod`) | `⌘` | `Ctrl` | `Ctrl` |
| Control (`ctrl`) | `⌃` | `Ctrl` | `Ctrl` |
| Alt / Option (`alt`) | `⌥` | `Alt` | `Alt` |
| Shift (`shift`) | `⇧` | `Shift` | `Shift` |
| Confirm / Enter | `↩` | `Enter` | `Enter` |
| Backward / Forward Delete | `⌫` / `⌦` | `Backspace` / `Delete` | `Backspace` / `Delete` |
| Tab | `⇥` | `Tab` | `Tab` |
| Escape / Space | `Esc` / `Space` | `Esc` / `Space` | `Esc` / `Space` |
| Arrows | `↑` `↓` `←` `→` | `↑` `↓` `←` `→` | `↑` `↓` `←` `→` |
| Visual separator | Adjacent caps, no `+` (`⌘` `⇧` `K`) | Caps joined with subtle `+` (`Ctrl` + `Shift` + `K`) | Caps joined with subtle `+` (`Ctrl` + `Shift` + `K`) |
| Modifier order | `⌃` → `⌥` → `⇧` → `⌘` → Key | `Ctrl` → `Alt` → `Shift` → Key | `Ctrl` → `Alt` → `Shift` → Key |

**Platform-specific details:**
- **Never render macOS glyphs on Windows or Linux.** Both GNOME and KDE use word labels (`Ctrl+S`), and distro fonts vary in glyph coverage for `⌘`/`⌥`/`⌃`.
- **macOS font stack:** Use `-apple-system, BlinkMacSystemFont` so modifier glyphs sit centered with consistent metrics.
- **Linux window manager conflicts:** Avoid binding `Super`/`Meta` for any app shortcut (intercepted by GNOME/KDE).
- **Windows/Linux `Alt` quirk:** Verify no single-key or `Alt` chord collides with menu-bar mnemonic activation.
- **Non-US keyboard layouts:** Trigger `?` by `event.key === '?'` (never physical `code === 'Slash'`), match letters case-insensitively (`event.key.toLowerCase()`), and use `Keyboard.getLayoutMap()` where available for accurate keycap legends (with US fallback). Watch for `AltGr` (`Ctrl+Alt`) collisions on European layouts.

---

### Accessibility Controls

1. **WCAG 2.1 SC 2.1.4 (Character Key Shortcuts — Level A):**
   - Satisfied directly for `m` and `s` via (a) auto-suppression during text entry and (b) the persistent, immediately reachable **`Single-key shortcuts`** off switch in the `?` dialog header strip, menus, palette, and `Preferences > Keyboard Shortcuts`.
   - *Future remapping note:* If you later add a “Require modifier for single keys” option, avoid `⌘M` on macOS (system Minimize) and `⌥S` on macOS (produces `ß` on US layouts); prefer `⌃M`/`⌃S` on macOS or user-assigned remapping.
2. **Modal dialog semantics & focus trap:**
   - `role="dialog"`, `aria-modal="true"`, `aria-labelledby` → `Keyboard Shortcuts`, `aria-describedby` → `18 shortcuts and 15 palette commands. Single-key shortcuts are currently on.`
   - Set `inert` on the app behind the modal.
   - Trap `Tab` / `Shift+Tab` in natural visual/DOM order: Close `×` → Search input → Single-key switch → `Command Palette only` disclosure (and rows when expanded) → Footer buttons → Close `×`.
   - Show clear `:focus-visible` outlines (≥ 3:1 contrast) never clipped by scroll container overflow.
3. **Screen-reader-safe markup:**
   - Group each scope inside `<section aria-labelledby="...">` with an `<h3>` and a `<dl>` (`<dt>` = action label, `<dd>` = `<kbd>` shortcut + visible/hidden state). This avoids noisy empty cells on palette-only items.
   - Use **dual visual/spoken markup** inside `<kbd>` so VoiceOver, NVDA, JAWS, and Orca never skip or mispronounce `⌘`, `⌥`, `⇧`, `⌃`, `⌫`, `↩`, or arrows:
     ```html
     <kbd>
       <span aria-hidden="true">⌘</span>
       <span class="sr-only">Command </span>
       <span aria-hidden="true">K</span>
       <span class="sr-only">K</span>
     </kbd>
     ```
     *(More reliably supported across older screen readers than relying solely on `aria-label` on `<kbd>`.)*
   - For the palette-only disclosure, use `<button type="button" aria-expanded="false" aria-controls="palette-only-list">`.
   - For the single-key toggle, use `<button type="button" role="switch" aria-checked="true">` with a visible text label.
4. **Polite live-region announcements (`aria-live="polite" aria-atomic="true"`):**
   - Search filter (debounced ~250–300 ms): `"Showing 3 shortcuts and 2 palette commands"` or `"No matches for 'xyz'"`.
   - Single-key toggle: `"Single-key shortcuts paused. M and S are disabled until turned back on."` / `"Single-key shortcuts enabled."`
   - First-`Esc` clear: `"Filter cleared, showing 18 shortcuts."`
5. **Contrast, scaling, targets & motion:**
   - Action labels and keycap text ≥ **4.5:1** contrast; keycap borders/surfaces ≥ **3:1**; full `@media (forced-colors: active)` support using system colors (`Canvas`, `CanvasText`, `ButtonText`) so keycaps stay visible in Windows High Contrast mode.
   - Use `rem`/`em` sizing (body ≥ 13–14 px, keycaps ≥ 11–12 px) so 200% zoom and OS font scaling reflow cleanly to a single column with zero clipping or horizontal scroll.
   - Keep interactive controls at ≥ 32×32 px desktop click targets (~40 px height for search input and disclosure bar).
   - Respect `prefers-reduced-motion: reduce` with instant open/close and instant disclosure expand/collapse.

---

If you share the exact 18 shortcuts and 15 palette-only commands, I can balance the exact two-column split, draft the final command-registry JSON schema, and verify no macOS/Windows/Linux modifier collisions.
