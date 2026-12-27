> **Assumptions:** Desktop-only repeat editing across macOS, Windows, and Linux; exact names were supplied only for `m` (Mute) and `s` (Split), so remaining bindings inside the 18-shortcut map and the 15 palette-only commands are shown as bracketed placeholders. All counts (`18` bound, `15` palette-only) come from your brief; the ~800–1,000 ms sequential-chord timeout is a starting point.

---

## 1. Passive shortcut teaching (without workspace clutter)

Every shortcut stays an optional accelerator beside a visible, focusable control. Replace the buried `Preferences > General > Advanced` table by teaching bindings where users already click and look.

### Where to show shortcuts
1. **Menus (application, dropdown, and context menus)** — Right-align muted, OS-adapted `<kbd>` keycaps in a trailing column beside bound commands only (for example, `Mute    M`, `Split at playhead    S`, `Command Palette    ⌘ + K` / `Ctrl + K`). Leave the 15 palette-only rows blank—never show `None`.
2. **Tooltips on toolbar and icon buttons (hover *and* keyboard focus)** — Trigger tooltips on both pointer hover and keyboard focus via `aria-describedby` (do not rely on hover-only native `title` attributes). Format as `<Action> (<Shortcut>)`, e.g., `Mute (M)`, `Split at playhead (S)`. Omit shortcuts for palette-only commands.
3. **Command palette trailing pills** — Inside the `Cmd/Ctrl+K` palette, render right-aligned keycap pills only on the 18 bound rows so searching by name quietly teaches the direct shortcut. Leave the 15 palette-only rows without a pill.
4. **One discoverable trigger out of `Advanced`** — Expose the `?` guide from the native desktop menu (`Help > Keyboard shortcuts   ?`) plus **one** compact in-window utility control in the bottom status bar or header utility area (do not scatter duplicate `?` buttons or duplicate single-key toggles across multiple corners of the same view). Mirror the single-key toggle inside a top-level `Preferences > Shortcuts` (or `Accessibility`) pane synced with the dialog.
5. **Status-bar cue for sequential chords (if used)** — If any of the 18 shortcuts is a two-key sequence, show a quiet, non-focus-stealing indicator (e.g., `g …`) in the status bar during the ~800–1,000 ms waiting window, cancelling on `Esc` or any invalid second key.

### What to keep quiet
- **No permanent keycap badges on repeated surfaces:** Do not stick floating badges onto Episode List rows, transcript paragraphs/words, speaker labels, or waveform clips.
- **No onboarding tour or toast nags:** Do not block first run with a hotkey tour or show repeated "Tip: press `S`" popups.
- **Keep default chrome calm:** Leave primary Timeline/Transcript buttons free of permanent inline keycap pills; rely on menus, hover/focus tooltips, and palette trailing pills.
- **Keep destructive and palette-only actions bare:** Never attach bare single-key hints to irreversible actions. Confirm `m` (Mute) is a reversible toggle and `s` (Split) is undoable before keeping them on bare single keys; if any of the other 16 shortcuts is irreversible, move it off a bare single key.

### Keeping passive hints truthful
- Format every menu item, tooltip, palette pill, and `?` row from the **same binding registry and OS formatter** so notation never drifts.
- When single-key shortcuts are paused, omit active single-key keycaps (or mark them `(paused)`) in tooltips and menus so passive UI never advertises an inactive key.

---

## 2. The `?` shortcut reference dialog

### A. Exact layout

Use a balanced **two-column grid** inside a single centered modal sized to show all 18 shortcuts cleanly without heavy scrolling (collapsing to **one column** at narrow window widths or high browser zoom so nothing overflows horizontally). At 18 shortcuts, do **not** add a search input—keep scanning instant and let the Command Palette handle command search.

```text
┌─────────────────────────────────────────────────────────────────────────┐
│ Keyboard shortcuts                                                  [×] │
│ 18 bound shortcuts grouped by workspace area                            │
├─────────────────────────────────────────────────────────────────────────┤
│ [●  ] Single-key shortcuts  (On)         [Customize in Preferences →]*  │
│       Applies to bare keys like M, S, and ?. Modifier chords stay on.   │
├────────────────────────────────────┬────────────────────────────────────┤
│ GLOBAL                             │ TRANSCRIPT EDITOR                  │
│ Command Palette            ⌘ + K   │ [Editor chord]           [⌘ + …]   │
│ Keyboard shortcuts             ?   │ [Editor action]          […]       │
│ [Global shortcut]          […]     │ Note: Single-key shortcuts pause   │
│ [Global shortcut]          […]     │ while editing text.                │
│                                    │                                    │
│ EPISODE LIST                       │ TIMELINE                           │
│ [Episode list shortcut]    […]     │ Mute  [Single key]            M    │
│ [Episode list shortcut]    […]     │ Split [Single key]            S    │
│ [Episode list shortcut]    […]     │ [Timeline shortcut]          […]   │
├────────────────────────────────────┴────────────────────────────────────┤
│ 15 additional commands are in the Command Palette.   [Open Palette →]   │
│ Key legend:  + press together  ·  then press in order**                 │
└─────────────────────────────────────────────────────────────────────────┘
```
*\*Include `Customize in Preferences` only if remapping or shortcut preferences live there.*
*\*\*Include `then press in order` only if any of the 18 shortcuts is a sequential two-key press.*

- **Header:** `<h2>` title (`Keyboard shortcuts`), one-line count summary (`18 bound shortcuts grouped by workspace area`), and `×` close button (`aria-label="Close keyboard shortcuts"`).
- **Safety control strip (directly under the header):** Immediately visible without scrolling so anyone who accidentally hit `m` or `s` and pressed `?` can pause bare keys in one step.
- **Body:** 4 context `<section>` groups with `<h3>` headings, pairing left-aligned action names with right-aligned `<kbd>` caps. Mark bare single-key rows with a subtle `Single key` tag linking visually to the toggle above. When single-key shortcuts are **Off**, keep those rows visible (never silently hide them), dim their visual weight, and replace/pair the tag with an explicit **`Paused`** text badge.
- **Footer:** One honest line for the 15 unbound commands (zero `None` rows) paired with a focusable **`Open Command Palette`** button, plus a minimal key-connector legend.

### B. Grouping & handling the 18 vs. 15 split

- Replace the flat 33-row table with **4 context groups** ordered by scope/frequency, and sort rows inside each group by frequency of use (not alphabetically):
  1. **Global** — universal modifier chords (`Cmd/Ctrl+K`, undo/redo, save, etc.) and `?` *(verify whether `Cmd/Ctrl+K` and `?` are already counted inside your 18)*.
  2. **Episode List** — list triage and episode-open bindings active outside text inputs.
  3. **Transcript Editor** — clearly separate chords that work inside text from any bare keys that pause while editing. Never shadow macOS native Emacs text-editing bindings (`Ctrl+A`, `Ctrl+E`, `Ctrl+F`, `Ctrl+B`, `Ctrl+K`, `Ctrl+N`, `Ctrl+P`) inside editable transcript text; if the editor uses `Cmd/Ctrl+K` to insert links, keep it for links and document the secondary remappable chord for the Command Palette.
  4. **Timeline** — includes `m` (Mute) and `s` (Split), visibly flagged as bare single-key shortcuts obeying the pause switch.
- Balance left vs. right columns once all 18 rows are tallied so neither column dwarfs the other.
- **Eliminate all 15 `None` rows:** Do not list palette-only commands inside the table and do not render blank cells or `None`. Handle them solely via the footer line and `Open Command Palette` button.

### C. Entry, exit, focus trap, and overlay handoff

- **Entry:**
  - Keyboard: **`?`** matched via `event.key === "?"` (never hardcoded `Shift+Slash`, because `?` moves across non-US layouts). Ignore `?` when focus is inside `<input>`, `<textarea>`, `<select>`, `[contenteditable="true"]`, `role="textbox"`/`"searchbox"`/`"combobox"`, when another modal/palette is open, during IME composition, on `event.repeat`, or when single-key shortcuts are paused.
  - Pointer / always-on routes: `Help > Keyboard shortcuts` menu item, the single status-bar/utility button, and the Command Palette. (Because `?` is a printable character key, pausing single-key shortcuts pauses `?` too for strict WCAG 2.1.4 compliance; the menu item, utility button, and palette remain available to reopen the dialog and re-enable them. Optionally bind a collision-checked modifier chord like `Cmd/Ctrl+/` only if users need a keyboard trigger while single keys are paused.)
- **Exit (4 paths):** `Esc`, a second `?` (when focus is outside any text control; ignore `event.repeat`), clicking `×`, or clicking the backdrop outside the dialog panel.
- **On open:**
  1. Push the opener element reference (plus record ID and list index if opened from an Episode List row or Transcript block) onto a focus-return stack.
  2. Mark the background workspace **`inert`** and pause all background shortcuts (`m`, `s`, arrows, etc.).
  3. Move initial focus to the dialog container (`tabindex="-1"`) so screen readers announce the heading and count without accidentally toggling the switch. Trap `Tab` / `Shift+Tab` inside: `×` → `Single-key shortcuts` switch → (`Customize in Preferences`, if present) → `Open Command Palette` → wraps to `×`.
- **On cancel/close:** Remove `inert` from the background **before** calling `.focus()` on the popped opener (and only after any exit transition reveals it).
- **On action handoff (`Open Command Palette` button):** Close the `?` dialog with a handoff flag that **skips** `restoreFocus`, keep the original workspace opener on the focus-return stack, and move focus straight into the Command Palette search input. When the palette later closes with `Esc`, remove `inert` and return focus to that original workspace opener.
- **Removed-opener fallback:** Before restoring focus, verify the saved opener is still connected and visible. If the underlying Episode List row or Transcript segment was deleted, archived, or filtered out while chained overlays were open, focus (1) the next remaining row at the saved index, else (2) the previous remaining row, else (3) the list container (`tabindex="-1"`) or empty-state primary button—never `document.body`.

### D. OS adaptation & key notation

Store chords semantically (`Mod+K`) and render per OS at runtime from one schema. Never ship macOS glyphs to Windows or Linux.

| Concept | macOS | Windows | Linux |
| --- | --- | --- | --- |
| Primary modifier (`Mod`) | `⌘` (`Command`) | `Ctrl` | `Ctrl` |
| Alt / Option | `⌥` (`Option`) | `Alt` | `Alt` |
| Shift (in chords) | `⇧` (`Shift`) | `Shift` | `Shift` |
| Control | `⌃` (`Control`) | `Ctrl` | `Ctrl` |
| OS / Meta (only if used) | `⌘` | `Win` | `Super` |
| Modifier order | `⌃` `⌥` `⇧` `⌘` + key | `Ctrl` + `Alt` + `Shift` + key | `Ctrl` + `Alt` + `Shift` + key |

- **Fallback:** If platform detection is unavailable, render explicit word labels (`Ctrl`, `Alt`, `Shift`) rather than macOS symbols.
- **Simultaneous vs. sequential:**
  - Simultaneous chords: separate `<kbd>` caps with a muted `+` (`[⌘] + [K]`, `[Ctrl] + [K]`).
  - Sequential two-key presses: separate `<kbd>` caps with a muted italic `then` (`[G] then [E]`).
  - Shifted printable punctuation: show the resulting glyph (`[?]`), not `Shift + /`.
- **Collision & international-keyboard guardrails:**
  - Check all 18 bindings against reserved browser/OS/AT shortcuts (macOS `Cmd+Tab`, `Cmd+Q`, `Cmd+Space`, `Cmd+H`, `Cmd+M`, VoiceOver `Ctrl+Opt`; Windows `Alt+Tab`, `Alt+F4`, `Win+…`, `Ctrl+Esc`; Linux window-manager bindings).
  - Avoid `Ctrl+Alt+<letter>` combos so `AltGr` character entry (`@`, `€`, `{`, `}`, `[`, `]`, `\`, `~`) keeps working on Windows non-US keyboards; check `event.getModifierState("AltGraph")`.
  - Match `event.key` (case-normalized) for mnemonic shortcuts (`Mod+K`, `m`, `s`, `?`); match `event.code` for positional pairs and macOS `Option` chords (where `event.key` emits accented characters).

### E. Accessibility controls & runtime guards

1. **WCAG 2.1.4 (Level A) pause switch**
   - Implement as `<button role="switch" aria-checked="true|false">` labeled `Single-key shortcuts`, immediately active (no Save button), persisted per device/account, and synced with `Preferences`.
   - **Default state:** Because Meadowbrook Media is a dedicated, repeat-use desktop studio, bare single keys (`m`, `s`) can stay **on by default** only because this global **Turn off** switch sits prominently inside both `?` and `Preferences`. (As an extra safeguard, optionally scope `s` / `m` to Timeline focus or offer remapping to a non-printable modifier—`Ctrl`, `Alt`, or `Cmd`; `Shift` alone still emits a printable character and does **not** satisfy WCAG 2.1.4.)
   - **What it pauses:** All unmodified single-character and sequential character shortcuts (including `?`); universal modifier chords (`Cmd/Ctrl+...`) and standard widget keys (`Tab`, `Enter`, `Space`, arrow navigation inside focused controls) stay active.
   - **Live announcement:** Announce toggle changes in a polite `aria-live="polite"` region inside the dialog (e.g., *"Single-key shortcuts paused. Modifier chords remain active."*).
2. **Dialog & glyph semantics**
   - Use `role="dialog"`, `aria-modal="true"`, `aria-labelledby` (heading), and `aria-describedby` (1-line summary). **Never** place `role="application"` on `<body>` or around the dialog—screen-reader browse navigation must keep working.
   - Render each context group as a `<section>` with an `<h3>` heading and a borderless 2-column `<table>` (`aria-labelledby` referencing the `<h3>`) with visually hidden `<th scope="col" class="sr-only">Action</th>` and `<th scope="col" class="sr-only">Shortcut</th>` headers.
   - Never expose bare modifier glyphs directly to screen readers: pair `<span aria-hidden="true">⌘</span><span class="sr-only">Command</span>` (likewise `Option`, `Shift`, `Control`), `<span aria-hidden="true"> + </span><span class="sr-only"> plus </span>`, and explicit `Single key` / `Paused` text spans rather than opacity/color alone.
   - Respect `prefers-reduced-motion`, high-contrast focus rings, and 200%+ zoom reflow (collapsing to one column cleanly).
3. **Centralized dispatcher guards**
   - Route all 18 shortcuts through **one centralized dispatcher** (no scattered window listeners):
     - Skip when `event.defaultPrevented` is true.
     - Skip single-key and sequential bindings inside `<input>`, `<textarea>`, `<select>`, `[contenteditable="true"]`, `role="textbox"`, `"searchbox"`, or `"combobox"` (critical for the Transcript Editor).
     - Skip background shortcuts whenever any modal or the Command Palette is open.
     - Skip when `event.isComposing === true` or `event.keyCode === 229` (plus the single trailing `Enter` `keydown` right after `compositionend` on Safari/WebKit) for CJK and composed-script IME input.
     - Skip `event.repeat` on `?`, toggles (`m`), one-shot edits (`s`), and dialog openers; allow repeat only on continuous directional navigation.
   - Because screen-reader browse modes (NVDA, JAWS, Orca) intercept bare letters (`h`, `k`, `b`, `f`, `l`, `t`, `g`, `d`, `r`), keep every action reachable via a standard focusable menu item, button, or palette command (WCAG 2.1.1).

---

*Not verified live:* validate this spec once implemented with real keyboard passes on macOS, Windows, and Linux using VoiceOver, NVDA, and Orca, plus non-US layouts (`AltGr` and `?`) and a CJK IME.
