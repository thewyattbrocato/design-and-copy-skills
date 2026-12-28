# Command palette patterns

Load when designing, building or reviewing a command palette, quick switcher or nested command menu: triggers, zero-state ranking, grouping, subpages, async results, fuzzy matching, disabled actions and combobox semantics. Examples below are invented starting patterns.

## Opening and editor conflict

- Default trigger: `Cmd+K` on macOS and `Ctrl+K` on Windows/Linux, callable from anywhere in the workspace, paired with a visible trigger button in the header or sidebar (never shortcut-only).
- Rich-text and Markdown editors commonly use `Cmd/Ctrl+K` to insert a hyperlink. Inside those focused editors, either keep `Cmd/Ctrl+K` for links and offer a secondary remappable chord (for example `Cmd/Ctrl+Shift+P` or another chord checked against browser DevTools and `AltGr` conflicts) to open the palette, or make the precedence explicit and configurable.
- On open, show the palette over a subtly dimmed backdrop, move DOM focus directly into the search input, and select any retained text only if you intentionally preserve the last query (default: start clean with an empty input and a short scope hint).
- When invoked while viewing or selecting a specific record, show a compact context chip or label at the top of the palette (for example `Draft #14` or `3 items selected`) so scoped commands make sense immediately.

## Zero-state and ranking

Never show an empty box waiting for two or three characters before displaying anything.

- Populate the zero-state on open with:
  1. **Contextual actions** for the current record, view or selection (highest relevance first).
  2. **Recent and frequent items (frecency)** — combining how recently and how often the person ran an action or opened an object, rather than pure alphabetical order.
  3. **Core jump destinations** when a workspace is brand new and has no history yet.
- Start filtering on the very first character typed. Pure alphabetical dumps hide common actions behind rare ones; keep grouping semantic instead (for example `This record`, `Actions`, `Go to`, `Recent`, `Workspace`).

## Matching and highlighting

- Match substrings, word-start acronyms (typing `np` finds `New project`), and common synonyms or aliases (typing `dark` finds `Switch appearance`; typing `remove` finds `Archive` or `Delete`).
- Tolerate minor typos without matching everything randomly; rank exact prefix matches above loose acronym matches and local commands above stale remote objects.
- Bold or subtly tint the matched characters inside each result label so the user sees immediately *why* a row matched.

## Local-first rendering and async remote results

Slow server search must never stall instant local commands.

- Render client-side commands, cached views and recently opened items synchronously on every keystroke.
- Fetch remote records (such as older archived files or full-text database hits) asynchronously and append them in a **separate lower section** with a quiet inline loading cue (inside the input or on that section header), not a blocking spinner covering the whole palette.
- **Protect the user's active highlight against late arrivals.** If the person already moved down to a row or is about to press `Enter` on the top local command, never insert an async result above it and hijack the `Enter` press. Pin local commands above the async group, keep the highlighted item keyed by ID, and announce settled result counts politely if they change meaningfully (debounced so screen readers are not flooded on every keystroke).
- Debounce remote requests lightly (a brief pause such as roughly 150–250 ms as a starting point) while cancelling stale responses so an older, slower reply never overwrites a newer query.

## Nested subpages and secondary actions

Do not flatten every parameterized variant into one endless scrolling list (`Set status: Open`, `Set status: Waiting`, `Set status: Done` for dozens of fields).

- **Nested subpages:** Give parent commands that pick a value or target a trailing chevron or ellipsis (`Move to folder...`). Pressing `Enter` pushes a subpage showing a compact breadcrumb (`Draft #14 › Move to folder`), clears and focuses the input to filter the choices, and keeps the user inside the palette.
- **Stepping back:** Pressing `Backspace` when the subpage input is empty (with no text selected and no active IME composition) pops one level back to the parent list — never closing the whole palette or triggering browser history back.
- **Secondary item-actions panel:** When a highlighted object supports several actions (Open, Copy link, Rename, Archive), keep `Enter` for the single default action and offer a secondary action menu via `Tab` (or a clearly labeled modifier shown in the footer) instead of repeating four rows per object.

## Disabled actions and empty results

- **Unavailable contextual actions:** Keep them visible in a muted, non-clickable disabled row (`aria-disabled="true"`) with a brief inline reason (`Needs one approval`, `Offline`) when hiding the command would make a user wonder if it broke or moved. Skip disabled rows or allow reading them without executing on `Enter` (keep the reason announced).
- **Zero-match fallback:** When no command matches, say what was searched and offer one or two concrete next steps — such as creating a new item with that text, clearing a scope chip, or running a full-workspace search — never a bare `No results`.

## Visual row anatomy and combobox ARIA

- Keep each row single-line and compact: optional muted icon on the left, action label (with matched characters highlighted and optional short group/context subtitle) in the middle, and right-aligned OS-appropriate shortcut keycaps (only for commands that actually have a hotkey) or a subpage chevron on the far right. Align trailing keycaps cleanly along the same right edge (place any quiet sub-step hint before the keycap or chevron rather than offsetting sibling keycaps into ragged columns), use one OS convention consistently across the whole palette, and avoid duplicating loading spinners or status badges in both the header and section bar.
- Mark the active row with more than a faint background fill (for example a clear left accent bar or inner border plus strong contrast) so it reads cleanly on low-contrast displays and in forced-colors mode.
- End the palette with a slim, quiet footer strip summarizing only the keys active right now (such as move, run, actions, back or close).
- Wire semantics as a modal dialog (`role="dialog"`, `aria-modal="true"`, accessible label) containing a combobox input (`role="combobox"`, `aria-expanded="true"`, `aria-controls="<listbox-id>"`, `aria-activedescendant="<active-option-id>"`, `aria-autocomplete="list"`) paired with a `role="listbox"` of `role="option"` rows (grouped with `role="group"` and `aria-labelledby`). Keep DOM focus inside the input at all times while arrowing.
