*Assumption: Desktop keyboard/pointer studio used in long repeat sessions on macOS, Windows, and Linux; `m` (mute) and `s` (split) are reversible via toggle/undo, and exact assignments for the other 16 bound shortcuts are represented with `[placeholder]` entries because only `m`, `s`, and the 4 context names were supplied.*

Keeping the 15 rarer commands palette-only is already the right design—do not invent chords for them. The problem is surfacing them as 15 `None` rows in an ungrouped, Mac-only table buried inside `Preferences > General > Advanced`, with no inline teaching and no quick pause for bare single-key shortcuts.

---

## 1. Passive shortcut discovery (zero clutter)

Teach each of the 18 bound shortcuts directly beside its slow pointer route, synced to the user's OS and live single-key toggle state. Never force a blocking onboarding tour or glue keycap badges across every row, clip, or word.

### Where to show shortcuts

| Surface | What to show | What to omit |
| --- | --- | --- |
| **Dropdown & context menus** (app menu bar, Episode List row overflow/right-click, Transcript selection menu, Timeline clip menu) | Right-aligned, muted keycap label beside any item with one of the 18 bound shortcuts (e.g., `Mute` · `M`, `Split at playhead` · `S`). | Blank badges, `None`, or hyphens beside the 15 palette-only or unbound commands. Never hint bare single keys on destructive actions (e.g., permanent episode delete). |
| **Toolbar & transport icon buttons** (Global controls, Timeline strip, Transcript formatting/action bar) | **Hover *and* keyboard-focus** tooltip with action name + OS-adapted shortcut (e.g., `Mute (M)`, `Split at playhead (S)`). Keep subtle inline keycaps on at most a couple of primary, safe, high-frequency buttons if the transport strip is explicitly a repeat editing bar. | Hover-only tooltips (invisible to keyboard users), inline keycaps on every secondary icon button, or hints on unbound/destructive controls. |
| **Command palette (`⌘+K` / `Ctrl+K`)** | Right-aligned muted keycap pills on the 18 bound rows when surfaced by search or frecency, quietly teaching the faster direct key after the user looks up a command by name. | Keycap pills or `None` text on the 15 palette-only commands—leave their trailing space clean. |

### Anti-clutter & live-state rules

- **Keep calm surfaces calm:** No floating keycap pills stamped onto every row in the Episode List, every speaker turn/word in the Transcript Editor, or every waveform clip on the Timeline.
- **No nagging overlays:** Skip day-one hotkey tours and repeating "Tip: press `S` to split" toast popups.
- **One truthful state everywhere:**
  - When **Single-key shortcuts** is turned **off**, hide bare single-key hints (and sequential key hints, if any) across menus, tooltips, and palette rows—or explicitly tag them `(paused)` in tooltips—so the UI never advertises a dead shortcut.
  - Inside the Transcript Editor's editable text field, keep passive shortcut hints from implying bare `m`/`s` fire while typing.
  - Mirror active bindings with `aria-keyshortcuts` on the workspace controls/menus, and omit `aria-keyshortcuts` for paused bare single-key shortcuts so screen readers stay accurate.
- **One help entry point:** Add **one** visible trigger for the shortcut reference (e.g., `Help > Keyboard shortcuts` or a single subtle utility icon/button in the footer or header utility area). Do not duplicate identical `?` buttons across multiple panes or corners.

---

## 2. `?` shortcut reference dialog spec

### Layout & wireframe

With only **18 bound shortcuts**, a compact, centered modal with a **balanced 2-column grid** lets users scan every shortcut at once with no filter box needed. Add a lightweight filter input only if the bound set later grows past ~30–40 shortcuts.

- **Size & overflow:** `max-width: 720px`, `max-height: 85vh`, pinned header and footer, scrollable body. Below `~640px` viewport width (or at high zoom), collapse the 2-column grid to a single vertical stack with zero horizontal overflow.
- **Column pairing:** Use `grid-template-columns: repeat(2, minmax(0, 1fr))` with `align-items: start` and explicit column wrappers (not CSS `columns:` auto-flow, which can split a heading from its rows).

```text
+----------------------------------------------------------------------+
| Keyboard shortcuts                                              [ x ] |  <- pinned header
| Active layout: macOS   (or: Windows & Linux)                          |
+----------------------------------------------------------------------+
| [●━━] Single-key shortcuts  (On)             Customize bindings...    |  <- pinned safety strip
|       Pause bare-key shortcuts such as M, S, and ? while editing      |     (link shown only if
+----------------------------------------------------------------------+      remapping is shipped)
|                                                                      |
|  GLOBAL                                 TRANSCRIPT EDITOR            |  <- scrollable 2-col body
|  Command palette         [⌘] + [K]      [Bound action]   […]         |     (illustrative 5/4/4/5
|  Keyboard shortcuts            [?]      [Bound action]   […]         |      split = 18 rows;
|  [Bound action]                […]      [Bound action]   […]         |      zero "None" rows)
|  [Bound action]                […]      [Bound action]   […]         |
|  [Bound action]                […]      Bare keys pause while typing |
|                                                                      |
|  EPISODE LIST                           TIMELINE                     |
|  [Bound action]                […]      Mute                     [M] |
|  [Bound action]                […]      Split at playhead        [S] |
|  [Bound action]                […]      [Bound action]           […] |
|  [Bound action]                […]      [Bound action]           […] |
|                                         [Bound action]           […] |
|                                                                      |
+----------------------------------------------------------------------+
| 15 more commands live in the Command Palette.   [Open palette (⌘+K)] |  <- pinned footer
| Keys joined with + are pressed together; "then" means in order.      |  <- legend (if sequences
+----------------------------------------------------------------------+      exist)
```

*(Note: Place each real shortcut in the single context where it executes—e.g., if `M` mutes global playback rather than a focused timeline track, place it in `Global` instead of duplicating it across both groups.)*

### Grouping, ordering & retiring the old table

- **Groups:** Match Meadowbrook's 4 workspace contexts exactly:
  1. **Column 1:** `Global` (always active) → `Episode List`
  2. **Column 2:** `Transcript Editor` → `Timeline`
  *(Rebalance the columns only if actual counts are heavily lopsided so neither side is twice as tall.)*
- **Order within each group:** Sort by editing frequency and core workflow (e.g., Command Palette / Undo / Save before `?`; `M` and `S` near the top of `Timeline`)—not alphabetically.
- **Zero unbound rows:** Remove all 15 `None` rows. Replace them with the single pinned footer sentence referencing the 15 palette-only commands plus an interactive **`Open palette (⌘+K)` / `(Ctrl+K)`** button.
- **Paused visual state:** When **Single-key shortcuts** is toggled **off**, keep bare single-key (and sequential) rows visible in place so users know what resumes—dim them subtly **and** add a readable `Paused` pill next to the keycap (not color/opacity alone). Do not confuse them with `None` or remove them.
- **Clean up Preferences:** Remove the buried ungrouped 33-row table from `Preferences > General > Advanced`. Promote a dedicated **`Keyboard`** section under `Preferences > General` (or `Preferences > Keyboard`) housing the **same synced** `Single-key shortcuts` toggle, any optional modifier-based remapping controls, and a button that opens this same dialog.

### Entry, exit & focus behavior

- **Entry (two paths + palette):**
  1. Pressing **`?`** anywhere outside editable controls (`<input>`, `<textarea>`, `<select>`, `[contenteditable="true"]`, `role="textbox"`, `role="searchbox"`, `role="combobox"`), while no other modal holds focus, **and** while `Single-key shortcuts` is **on**. Match `event.key === "?"` (never hardcode `Shift+Slash`, because `?` sits on different physical keys and shift layers on non-US keyboards).
  2. The **one** visible UI trigger (e.g., `Help > Keyboard shortcuts` or single utility trigger), plus the `Keyboard shortcuts` command inside the command palette and the button in `Preferences > General > Keyboard`. These always work even when `Single-key shortcuts` is **off**.
- **Dispatcher guards on entry:** Ignore the keystroke if `event.defaultPrevented` is true, during IME composition (`event.isComposing` or `event.keyCode === 229`), on `event.repeat` (so holding `?` does not flicker the modal open/closed), or if `event.getModifierState("AltGraph")` is true.
- **Exit:**
  - `Esc`
  - Pressing `?` a second time (when `Single-key shortcuts` is on and focus is not in an editable input)
  - Clicking the visible Close button (`×`, accessible name `Close keyboard shortcuts`)
  - Clicking the backdrop outside the dialog
- **Focus trap & return stack:**
  1. **On open:** Push the opener element (plus stable record ID if launched from a list row) onto the focus-return stack. Mark the background workspace `inert` (native `<dialog>.showModal()` handles this plus top-layer stacking) so `Tab` stays trapped inside and background shortcuts (`m`, `s`, etc.) cannot fire.
  2. **Initial focus & tab order:** Place initial focus on the dialog container/heading (`tabindex="-1"`, announced via `aria-labelledby`), *not* directly on the toggle switch (prevents an accidental `Space` press from flipping it). `Tab` cycles: Close button → `Single-key shortcuts` switch → `Customize bindings…` link (if present) → `Open palette` footer button → back to Close.
  3. **Normal dismiss:** Remove `inert` from the background **before** calling `.focus()` on the popped opener (and wait until the element is visible if animating out). If the opener row was removed or filtered away while the dialog was open, fall back to the next remaining row, then the previous row, then the list container (`tabindex="-1"`)—never `document.body`.
  4. **Chained handoff (`Open palette` button or `Customize bindings…`):** Close the `?` dialog with an explicit handoff flag that **skips** `restoreFocus`, keep the original opener on the return stack, and place focus directly into the command palette input (or Keyboard preferences heading). When the user later dismisses the palette with `Esc`, restore focus to the original workspace opener. Likewise, if `?` was launched *from* the command palette, closing `?` with `Esc` returns cleanly to the pre-palette opener.

### OS & keyboard layout adaptation

Detect the platform via the desktop shell's native OS API (falling back to `navigator.userAgentData?.platform` / `navigator.platform` in a webview) and apply the same map across the dialog, menus, tooltips, and palette pills. **Never show macOS glyphs to Windows or Linux users.**

| Key | macOS | Windows & Linux |
| --- | --- | --- |
| Primary modifier | `⌘` | `Ctrl` |
| Option / Alt | `⌥` | `Alt` |
| Shift | `⇧` | `Shift` |
| Control | `⌃` | `Ctrl` |
| Return / Enter | `↵` | `Enter` |
| Delete / Backspace | `⌫` | `Backspace` |
| Escape | `Esc` | `Esc` |

- **Chord vs. sequence vs. shifted key:**
  - **Simultaneous chords:** Discrete `<kbd>` keycaps joined with a subtle `+` (e.g., `[⌘] + [K]` on macOS, `[Ctrl] + [K]` on Windows/Linux). Never use `-`, which reads as the Minus key.
  - **Sequential presses** (if any of the 18 bindings are two-key sequences): Discrete keycaps separated by the muted lowercase word `then` (e.g., `[G] then [E]`), with an ~800–1,000 ms timeout and `Esc`/invalid-key cancel in the dispatcher.
  - **Shifted characters:** Show `[⇧] + [S]` / `[Shift] + [S]` for modified letters; show `[?]` rather than `[⇧] + [/]` because `?` moves across layouts.
- **No `Ctrl+Alt+<letter>` on Windows/Linux:** It collides with `AltGr` character entry (`@`, `€`, `{`, `}`, `[`, `]`, `\`, `~`) on European and non-US keyboards. Always guard on `event.getModifierState("AltGraph")`.
- **`event.key` vs. `event.code`:** Match `event.key` (case-normalized for letters) for mnemonic shortcuts (`m`, `s`, `Cmd/Ctrl+K`) so AZERTY/QWERTZ/Dvorak users hit the printed letter. Use `event.code` only for positional pairs (brackets, adjacent canvas keys) or macOS `Option` chords where `event.key` emits accented symbols.
- **Transcript Editor check:** If the Transcript Editor reserves `Cmd/Ctrl+K` for inserting links, decide precedence explicitly or offer a secondary remappable chord rather than silently breaking either command.
- **Dynamic bindings:** If remapping is enabled, render each row from the user's live binding store—never hardcoded strings.

### Accessibility controls & semantics

1. **WCAG 2.1.4 single-key safeguard:**
   - **Immediate toggle:** Use `<button role="switch" aria-checked="true|false">` right inside the dialog's pinned top safety strip—no Save button, instant effect across all bare single-key and sequential character shortcuts (including `m`, `s`, and `?`), persisted per account/device and synced with `Preferences > General > Keyboard`. Announce changes through a polite `aria-live="polite"` status message (e.g., `"Single-key shortcuts paused"` / `"Single-key shortcuts enabled"`).
   - **Default state:** Keeping single-key shortcuts **on by default** fits a dedicated repeat-use editing studio *only* because this global off switch sits one step away inside both `?` and `Preferences > General > Keyboard`. (If Meadowbrook has many casual/guest or dictation-heavy users, make them opt-in/off by default instead.)
   - **Optional remap rule:** If you ship remapping in `Preferences > General > Keyboard`, require at least one non-printable modifier (`Cmd`, `Ctrl`, or `Alt`) to satisfy WCAG 2.1.4—`Shift` alone still produces a printable character and does not remove the conflict.
   - **Input, modal & IME safety:** Suppress bare single-key and sequential shortcuts whenever focus is in any editable control, during another modal/palette, during IME composition (`isComposing`, `keyCode === 229`, plus a one-tick guard on `Enter` right after `compositionend` for Safari/WebKit), and on `event.repeat` for toggles (`m`, `s`, `?`).
   - **Destructive-action rule:** Confirm no irreversible action sits on a bare single key; keep `m` and `s` fully reversible.

2. **Dialog & screen-reader markup:**
   - Use native `<dialog>` (via `.showModal()`) or `role="dialog" aria-modal="true"`, with `aria-labelledby` pointing to the `<h2>` (`Keyboard shortcuts`) and `aria-describedby` pointing to the active-layout/scope subtitle.
   - Inside each group: `<section aria-labelledby="...">` → `<h3>` → `<dl>` with each action/shortcut pair inside a wrapper `<div>` (`<dt>` = action name, `<dd>` = shortcut). This gives clean reading order without table-header noise for 4–5 rows per group.
   - **Readable glyphs:** Wrap bare symbols (`⌘`, `⌥`, `⇧`, `⌃`, `↵`, `+`) in `aria-hidden="true"` and provide visually hidden plain words (`<span class="sr-only">`) so NVDA, JAWS, and VoiceOver never skip them:
     ```html
     <dd>
       <span aria-hidden="true"><kbd>⌘</kbd> + <kbd>K</kbd></span>
       <span class="sr-only">Command plus K</span>
     </dd>
     ```
     For paused rows when the switch is off, append `<span class="sr-only"> (paused)</span>` alongside the visible `Paused` tag.
   - *(Optional setting)* Offering a plain-word key-label option (`Command`, `Option`, `Shift`) helps sighted users unfamiliar with macOS symbols too.

3. **Assistive-tech coexistence (NVDA, JAWS, VoiceOver):**
   - **Never** add `role="application"` to `<body>` or the app shell to force `m`/`s` through screen-reader browse mode.
   - Keep all 18 bound actions (and the 15 palette-only commands) reachable through normal focusable buttons, links, or menu items (WCAG 2.1.1).
   - On macOS, avoid `Ctrl+Option+<letter>` (VoiceOver VO modifier) and macOS Emacs text-editing chords (`Ctrl+A`, `E`, `F`, `B`, `K`, `N`, `P`) inside editable Transcript Editor fields.

4. **Visual & motion accessibility:**
   - Maintain readable contrast on muted keycaps, borders, `Paused` badges, and focus rings (never dim keycap text or `Disabled`/`Paused` labels into invisibility).
   - Express switch state and paused-row state with **text + shape** (`On`/`Off` + thumb position; `Paused` label), never color alone.
   - Respect `prefers-reduced-motion` on dialog open/close transitions, and ensure focus restoration never runs while a fading element is still hidden.

---

### Assumptions & unverified items
This spec covers design and semantics only; before shipping, verify the real 18 bindings against reserved OS/browser/VoiceOver shortcuts, NVDA/JAWS browse mode, and live non-US keyboard + IME typing passes on macOS, Windows, and Linux.
