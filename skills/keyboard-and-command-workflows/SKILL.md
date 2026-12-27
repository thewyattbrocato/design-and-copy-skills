---
name: keyboard-and-command-workflows
description: >-
  Use when designing, building, reviewing or fixing keyboard workflows and command palettes in a desktop web app, in any words - "Cmd+K palette", "keyboard shortcuts", "hotkeys clash with screen readers", "j/k list triage", "shortcut cheat sheet", "Vim navigation", "WCAG 2.1.4", "shortcuts fire while typing". Covers whether shortcuts belong at all, tiered shortcut grammars, browser, OS, assistive-tech and non-US collisions, single-key safeguards and IME guards, command palette zero-state, grouping, subpages and async search, active cursor vs multi-selection, focus handoff across overlays, and passive teaching with a reference dialog. Not for baseline Tab order or focus-ring fixes (ui-polish-pass), general navigation or bulk actions (interface-behavior), form fields (form-design), copy wording (ux-microcopy), or motion timing (ui-motion).
---

# Keyboard and command workflows

Fast keyboard workflows serve people who live in a desktop application every day. They work when every shortcut is a quiet extra route beside a visible control, bindings follow one predictable grammar, and focus never vanishes when a menu, palette or drawer opens and closes. The usual draft fails in both directions: it wires bare single letters to destructive actions, hijacks reserved browser keys, drops focus onto the page body, or freezes a command palette behind a slow network call — or it bolts a command bar and chorded hotkeys onto a tiny public website or a phone-only app.

## Do not produce

- A command palette, `j`/`k` cursoring, floating keycap pill or shortcut cheat sheet bolted onto a small public site, a short one-off form or a phone-first consumer app.
- An irreversible or destructive action (permanent delete, send, irreversible charge) bound to a bare single key or run without confirmation or undo.
- Unmodified single-character global shortcuts (letters, numbers, punctuation or symbols) with no way to turn them off, remap them with a modifier, or limit them to when a single control has focus.
- Overrides of reserved browser or OS shortcuts (closing tabs, opening windows, reloading, focusing the address bar, quitting), or `Ctrl+Alt+<letter>` combos that block `AltGr` character entry on non-US keyboards.
- `role="application"` placed on `<body>` or around a whole page to suppress screen-reader navigation keys.
- Shortcuts that fire while typing inside inputs, textareas, `contenteditable` regions, open dialogs, or mid-IME composition.
- A blank command palette waiting on a minimum character count or blocking local actions until a remote search finishes, or a huge flat alphabetical dump where every rare command also gets a dedicated hotkey.
- A command palette that moves DOM focus off its search input when arrowing through results, or drops focus onto `document.body` after closing an overlay or removing a row.
- Invented numbers (adoption rates, speed gains, or timings nobody supplied); numbers here are starting points.

## When to use

- Designing, building, critiquing or fixing a `Cmd/Ctrl+K` command palette, quick switcher or nested command subpages.
- Designing a shortcut map, auditing shortcut collisions, fixing WCAG 2.1.4 or screen-reader browse-mode conflicts, or handling non-US keyboards and IME input.
- Designing keyboard-first list or split-pane triage (active cursor distinct from multi-selection), focus handoffs across chained overlays, inline shortcut discovery or a `?` shortcut reference overlay.
- Deciding whether a product should add a shortcut layer at all.

## When not to use

- Baseline Tab order, positive `tabindex` removal, focus-ring contrast, skip links or fixing a single standalone modal's `Esc` and focus trap: `ui-polish-pass`, if installed. When a request only asks to fix those bugs, fix only those bugs and add no shortcuts.
- General navigation structure, primary destinations, search/filter mechanics, undo policy or bulk-action bar rules: `interface-behavior`, if installed.
- Form field layout, labels, validation timing and settings-screen save controls: `form-design`, if installed.
- Rewriting button labels, tooltips or error copy alone: `ux-microcopy`, if installed. Motion and transition timing: `ui-motion`, if installed.
- Explicit user instructions, an existing design system or platform conventions beat defaults here. If an existing shortcut layer is already clean and safe, say so and change at most one thing.

## When facts are missing

Infer the primary device, session frequency, operating systems and action stakes from the brief, and state the assumption in one line. Never invent adoption percentages, time-saved figures or latency numbers; use clearly sample data in mockups or bracketed placeholders in specs.

## Decisions, in order

Start at the decision the request touches. Open a reference file only when the task actually enters that topic — skip all three on a refusal, guard scenario, or narrow single-topic fix.

1. **Confirm a shortcut layer earns its place.** Default: ship plain, visible links and buttons with standard browser keyboard access (`Tab`, `Enter`, `Space`, native scrolling). Change to adding a command palette or custom shortcuts only for dense, repeat desktop work tools where people run the same actions across long sessions — not small public marketing sites, casual one-off pages or phone-first touch apps. When a shortcut layer does not belong, stop here: do not open the reference files, do not recite low-level keyboard implementation mechanics (such as IME guards, `AltGr`, `aria-activedescendant`, focus stacks or stepwise `Esc`), and do not design a hypothetical internal admin tool. Say plainly why the shortcut layer fails for this audience, state that no command palette, keycap badges or shortcut guide should be added as a compromise, and recommend the fitting plain-navigation or touch pattern.
2. **Use a tiered shortcut grammar, not a key per command.** Default: keep the long tail of infrequent commands palette-only with no dedicated hotkey. Assign dedicated bindings across at most three narrow tiers: global modifier chords (`Cmd/Ctrl+...`) for universal commands that must work anywhere; sequential two-key chords (such as `g` then a destination letter) for navigating between views; and optional bare single-key actions strictly for rapid triage outside editable fields. Every bound action stays reachable through a normal focusable control. See [shortcut grammar and safety](references/shortcut-grammar-and-safety.md).
3. **Pass safety, collision and international-input checks.** Default: check every binding against OS and browser defaults, screen-reader browse-mode quick keys and `AltGr` (`Ctrl+Alt`) character entry; never put irreversible actions on bare keys. Whenever any unmodified single-character shortcut exists, satisfy WCAG 2.1.4 with at least one safeguard: a setting to turn them off, remapping to include a non-printable modifier, or active only while the owning widget has focus. Ignore unmodified shortcuts inside text inputs and while another modal holds scope, and ignore keystrokes during IME composition (`event.isComposing` or legacy `keyCode === 229`). See [shortcut grammar and safety](references/shortcut-grammar-and-safety.md).
4. **Design the command palette for zero-wait execution.** Default: open with `Cmd/Ctrl+K` (inside a rich-text or Markdown editor where `Cmd/Ctrl+K` inserts a link, either keep it for links and provide a secondary remappable chord — checked against browser DevTools and `AltGr` — or make the precedence configurable), focus the input immediately, and populate the zero-state with recent/frequent items (frecency) plus actions tied to the current record or selection. Group results by meaning rather than one flat alphabetical list, filter from the first character with fuzzy, acronym and synonym matching plus matched-character highlighting, and render local commands immediately while streaming remote matches into a separate lower section with an inline loading cue. Move multi-step choices into nested subpages (with a breadcrumb and `Backspace` on an empty input popping one level) or a secondary item-actions step (`Tab`). Show unavailable commands dimmed with a short inline reason when discoverability helps, and offer a clear no-match fallback. See [command palette patterns](references/command-palette-patterns.md).
5. **Separate the active cursor from multi-selection.** Default: in triage lists and split views, give the single active keyboard cursor row (`j`/`k` or `↑`/`↓`, synced with the detail preview) a distinct indicator from checked multi-select rows (`x`) using more than color alone (for example a crisp focus bar or outline versus checked boxes and a subtle fill). Moving the cursor scrolls the row into view without wiping checked rows; `Enter` opens or enters the active record. See [cursoring, focus and discovery](references/cursoring-focus-and-discovery.md).
6. **Hold DOM focus steady and chain overlay returns.** Default: inside a typing-based command palette, keep DOM focus on the combobox input and track the highlighted option with `aria-activedescendant` so continued typing still filters. Outside typing inputs (toolbars, menus, non-filtering lists), use roving `tabindex`. Store a focus-return stack of opener elements or IDs: cancelling with `Esc` restores the opener, while running a palette command that opens a drawer or dialog hands focus into the new overlay and carries the original opener forward so closing that overlay returns there. If the opener row was removed, move focus to the next row, then the previous row, then the list container or empty-state action — never `document.body`. See [cursoring, focus and discovery](references/cursoring-focus-and-discovery.md).
7. **Teach shortcuts passively and keep the `?` guide honest.** Default: teach each shortcut next to its slow pointer route — trailing keycaps inside menus, hover-and-focus tooltips on buttons, and right-aligned pills in the command palette — rather than plastering badges onto calm screens or forcing a tour. Open a `?` reference dialog from `?` (outside inputs) and a visible menu or footer trigger; list only actually bound shortcuts (point to `Cmd/Ctrl+K` for palette-only commands), grouped by context, using OS-appropriate glyphs (`⌘`/`⌥` on macOS, `Ctrl`/`Alt` elsewhere) with simultaneous chords clearly separated from sequential presses, and place the toggle to disable single-character shortcuts right inside the dialog. See [cursoring, focus and discovery](references/cursoring-focus-and-discovery.md).
8. **Stay proportionate to the ask.** Default: for a small fix, a clean design or a guard scenario (public site, phone-first app, baseline Tab bug), say so directly and change only what belongs to the problem.

## Judgment calls

- **`event.key` vs `event.code`.** Default: match `event.key` for mnemonic letter shortcuts (`Cmd/Ctrl+S`, `Cmd/Ctrl+K`, `Cmd/Ctrl+Z`) so users on AZERTY, QWERTZ or Dvorak press the printed letter they expect. Change to `event.code` for positional pairs (bracket stepping, canvas tool clusters) or `Alt`/`Option`-modified bindings on macOS where `event.key` emits accented symbols.
- **`aria-activedescendant` vs roving `tabindex`.** Default: use `aria-activedescendant` whenever the user types while moving a highlight (command palettes, filterable comboboxes). Change to roving `tabindex` when no text input is active (menus, toolbars, triage row lists, grids).
- **Stepwise `Esc` vs instant close.** Default: when a palette holds a non-empty query or sits inside a nested subpage, `Esc` clears or steps up one level (or offer `Backspace`-on-empty to step up and `Esc` to close — pick one consistent rule and state it; stepwise `Esc` prevents wiping a multi-step pick on one stray press). Change to instant close only when the palette is at root with an empty query.
- **Dimming vs hiding unavailable commands.** Default: hide commands that never apply to the user's role or product tier; keep temporarily unavailable contextual commands visible in a dimmed disabled state with a short inline reason when knowing why prevents confusion.
- **Bare single-character shortcuts on vs opt-in.** Default: keep unmodified single-character shortcuts opt-in (off by default) in high-stakes, unfamiliar or mixed-audience workspaces. Change to on by default — always paired with an immediate turn-off toggle in both the `?` guide and settings — only in dedicated, repeat-use triage apps where speed is the primary job.

## Output

- Lead with what was asked: a working self-contained HTML file for a build (inline CSS, system fonts only, no external requests, key states visible cleanly inside 1280×800), findings ranked worst-first with concrete fixes for a critique (opening with what works, if anything), a single committed recommendation per item for a choice, or an exact state/layout spec for a polish or layout request.
- Match the reader's scope and role: on a focused bug fix or critique, mention only the mechanisms involved and do not drag in untouched features from this skill (such as zero-state ranking, synonym search or multi-select when the question is only about focus handoff).
- When a shortcut layer does not belong — or an existing minimal setup already fits the app — say so up front, keep the answer proportionate to the product, and leave what works alone.
- Honor every stated word cap or item count by checking it rather than guessing.
- Only when returning code or reviewing a specific implementation, close with at most one or two short lines stating what was assumed or not tested live (never claim a page is verified accessible without running a live keyboard, screen-reader and non-US-layout pass). Omit that closing note on conceptual refusals, strategy choices and strict word-cap answers.

## Quick checks

- Does repeat desktop use justify a shortcut layer here, or should plain navigation or touch controls handle it?
- Are rare commands kept palette-only instead of crowding the keyboard with obscure chords?
- Are destructive actions off bare single keys, and protected by undo or specific confirmation?
- Can every unmodified single-character shortcut be turned off, remapped with a modifier, or scoped to focus, and do listeners skip inputs, modals, `AltGr` and IME composition?
- Does the design avoid reserved browser/OS keys and avoid `role="application"` on `<body>`?
- Does the command palette show an immediate zero-state, highlight matched characters, render local items without waiting on remote search, and keep DOM focus in the input while arrowing?
- Are active cursor and multi-select visually distinct beyond color, and do `Esc`, `Backspace` and chained overlays restore focus cleanly (including if the trigger row disappears)?
- Are shortcut labels adapted to the user's OS, shown passively beside pointer routes, and free of unbound rows inside the `?` guide?

## References

Open only the file that matches the request; skip all three when advising against shortcuts or handling a single bug covered above.

- [command-palette-patterns.md](references/command-palette-patterns.md): load when designing or reviewing a command palette's trigger, zero-state, grouping, nested subpages, async search, matching, disabled actions or combobox ARIA.
- [shortcut-grammar-and-safety.md](references/shortcut-grammar-and-safety.md): load when choosing shortcut tiers, auditing WCAG 2.1.4 or browser, OS and screen-reader collisions, or handling non-US layouts, AltGr and IME input.
- [cursoring-focus-and-discovery.md](references/cursoring-focus-and-discovery.md): load when designing list or split-pane cursoring, multi-select separation, overlay focus handoffs, removed-row recovery, inline teaching or a `?` shortcut reference overlay.
