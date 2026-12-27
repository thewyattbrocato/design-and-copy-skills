# Shortcut grammar and safety

Load when deciding which commands earn shortcuts, designing a shortcut grammar, checking WCAG 2.1.4 and browser, OS or screen-reader collisions, or handling international keyboard layouts and IME input. Examples below are invented starting patterns.

## Tiered shortcut grammar

Giving every command a hotkey turns the shortcut map into noise people cannot remember and multiplies browser collisions. Start small and reserve dedicated bindings for high-frequency actions.

| Tier | Shape | When to use | Works inside text inputs? |
| --- | --- | --- | --- |
| Universal chords | `Cmd/Ctrl + Key` (add `Shift` only when safe and consistent) | Opening the palette, saving, finding, undo/redo, toggling a primary sidebar | Yes (except where the editor owns that chord, such as `Cmd/Ctrl+K` for links) |
| Sequential navigation | Two plain keys pressed in order (for example `g` then `i`, `g` then `s`) | Jumping between top-level views without inventing obscure modifier combos | No — pause inside inputs and require the single-key toggle |
| Single-key triage | One unmodified key (for example `c`, `e`, `x`, `/`, `?`) | Rapid, repeat desktop triage on the active row or list | No — pause inside inputs, dialogs and when single-key shortcuts are off |
| Palette-only | No dedicated shortcut | Infrequent commands, settings toggles, exports, multi-step admin tasks | Accessed via `Cmd/Ctrl+K` |

- Keep the timeout window for sequential chords generous enough for comfortable typing without feeling sluggish (roughly 800–1,000 ms as a starting point), and cancel a pending first key on `Esc` or on any invalid second key. A brief subtle status hint (`g …`) helps without stealing focus.
- Keep destructive or irreversible actions (permanent deletion, revoking access, publishing externally, finalizing a payment) **off** bare single keys. Put them behind a menu or palette entry, or at minimum a deliberate multi-key chord plus undo or specific confirmation naming what will be lost.

## WCAG 2.1.4: character key shortcuts

Any shortcut triggered using **only** a letter (upper or lower case), punctuation, number or symbol can misfire when someone uses speech recognition (dictated words arrive as character streams) or when a user with a motor impairment brushes a key. To satisfy WCAG 2.1.4 (Level A), provide **at least one** of:

1. **Turn off:** a clear, discoverable toggle (in settings and inside the `?` reference overlay) that disables all single-character and sequential character shortcuts globally, persisting across sessions.
2. **Remap:** a control letting the person change the shortcut to include at least one non-printable modifier key (`Ctrl`, `Alt`, `Cmd`). Note that `Shift` alone still produces a printable character and does **not** remove the conflict.
3. **Active only on focus:** the shortcut listens only while the specific owning interactive widget has keyboard focus, rather than globally across the page.

Default recommendation: keep bare single-character shortcuts **off by default (opt-in)** in high-stakes, unfamiliar or mixed-audience apps (such as clinical, financial or legal workspaces); in dedicated repeat-use triage apps, turn them on only when paired with a prominent global **Turn off** toggle (persisted per account or device, reachable from both `?` and accessibility settings). Treat **Remap** as a worthwhile extra when users run custom setups.

## Browser, OS and assistive-tech collisions

Before assigning any chord, test it against what the user's browser, OS and screen reader already own:

- **Reserved browser shortcuts (avoid overriding):** `Cmd/Ctrl+W` (close tab), `Cmd/Ctrl+T` (new tab), `Cmd/Ctrl+Shift+T` (reopen closed tab), `Cmd/Ctrl+N` (new window — browsers often block pages from intercepting these entirely), `Cmd/Ctrl+R` (reload), `Cmd/Ctrl+L` (address bar), `Cmd/Ctrl+P` (print, unless replacing with a print view), `Cmd/Ctrl+F` (find in page — hijack only in virtualized editors where native find cannot see off-screen text, and then provide an escape to native find), `Cmd/Ctrl+1–9` (switch tabs), `Cmd/Ctrl++`/`-`/`0` (zoom), and `Ctrl+Shift+I`/`J` or `Cmd+Opt+I` (DevTools).
- **Reserved OS and platform-AT shortcuts:** `Cmd+Tab`, `Cmd+Q`, `Cmd+Space`, `Cmd+H`, `Cmd+M` on macOS; `Alt+Tab`, `Alt+F4`, `Win+...`, `Ctrl+W`, `Ctrl+Esc` on Windows; common window-manager bindings on Linux. On macOS, also avoid `Ctrl+Option` (`Ctrl+Alt`) because it is VoiceOver's default modifier, and avoid overriding macOS native Emacs-style text-editing bindings (`Ctrl+A`, `Ctrl+E`, `Ctrl+F`, `Ctrl+B`, `Ctrl+K`, `Ctrl+N`, `Ctrl+P`) inside text inputs.
- **Screen-reader browse-mode quick keys:** In browse/reading mode, NVDA, JAWS and similar tools intercept single letters to jump across landmarks and elements (for example headings `h`, links `k` or `u`/`v`, buttons `b`, form controls `f`, lists `l`, tables `t`, graphics `g`, landmarks `d`, regions `r`).
  - **Never** put `role="application"` on `<body>` or a whole page to bypass those interceptions; doing so breaks normal screen-reader reading, heading jumps and cursor navigation for the entire document. Reserve `role="application"` strictly for rare, self-contained widgets whose interaction has no standard ARIA pattern (such as a drawing canvas), and even then keep surrounding chrome outside it.
  - Because screen readers may still intercept bare letters in browse mode, treat every shortcut strictly as an **enhancement**, never the sole route. Every action must remain exposed as a standard focusable button, link or menu item (WCAG 2.1.1).

## Input, modal and overlay scoping

Attach one centralized shortcut dispatcher instead of scattered ad-hoc `window` listeners so precedence is predictable:

- **Editable-field guard:** Skip unmodified single-key and sequential shortcuts whenever `event.target` (or the composed path inside Shadow DOM) is an `<input>`, `<textarea>`, `<select>`, or inside `[contenteditable="true"]` (or `role="textbox"` / `role="searchbox"` / `role="combobox"`). Let `Esc` and a tiny allow-list of explicit universal chords (such as `Cmd/Ctrl+K`, `Cmd/Ctrl+S`, `Cmd/Ctrl+Enter`) pass through only when intended.
- **Modal/overlay scope:** When a modal dialog, confirmation prompt or command palette is open, pause background page shortcuts completely so pressing `e` or `j` behind a dialog cannot mutate hidden rows.
- **Already-handled events:** Return early when `event.defaultPrevented` is true so an inner widget or editor that already consumed the keystroke does not also trigger a global shortcut.
- **IME composition guard:** For Chinese, Japanese, Korean and other composed scripts, pressing `Enter`, `Space`, `Esc` or `Backspace` confirms or edits an in-progress candidate window rather than invoking an app command. Return early whenever `event.isComposing` is true or `event.keyCode === 229` (the legacy fallback emitted by some browsers during composition). Because Safari can fire `keydown` for `Enter` immediately after `compositionend` with `isComposing` already false, also ignore the single `Enter` `keydown` directly following `compositionend` (for example via a brief flag cleared on the next frame or tick).
- **Repeat-key safety:** Ignore `event.repeat` on destructive, toggle, submit or dialog-opening shortcuts so holding a key down does not fire them dozens of times; allow `event.repeat` only on directional movement (`j`/`k`, arrow keys).

## International keyboards and `AltGr`

- **Avoid `Ctrl+Alt+<letter>`:** On Windows, pressing `AltGr` to type essential symbols on European and other non-US keyboards (such as `@`, `€`, `{`, `}`, `[`, `]`, `\`, `~`) reports **both** `ctrlKey` and `altKey` as true. Check `event.getModifierState("AltGraph")` and avoid mapping shortcuts to `Ctrl+Alt+<letter>` (or guard against `AltGraph` plus `ctrlKey && altKey`).
- **`event.key` vs `event.code`:** Use `event.key` (normalized for case when matching letters) for mnemonic chords (`Cmd/Ctrl+S`, `Cmd/Ctrl+K`) so users on AZERTY, QWERTZ or Dvorak press the labeled letter they expect. Use `event.code` for physically positional bindings (such as adjacent keys or canvas navigation clusters) and for macOS `Option` (`Alt`) shortcuts, where `event.key` produces symbols instead of the underlying letter.
- **Do not rely on `Shift`-dependent punctuation alone:** Keys like `/`, `?`, `[` and `]` sit in very different places on non-US layouts (for example requiring `Shift+7` on some keyboards). Pair `?` with a visible menu/footer trigger and test punctuation shortcuts against `event.key === "?"` (ignoring whether `Shift` was required) rather than hardcoding `Slash + Shift`.
