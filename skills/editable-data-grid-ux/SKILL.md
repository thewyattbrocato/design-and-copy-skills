---
name: editable-data-grid-ux
description: >-
  Use when designing, building, critiquing, or fixing spreadsheet-style and inline-editable data grids where people traverse, edit, select ranges, and paste across cells - "make this grid editable", "arrow keys don't move between cells", "pasting breaks our totals", "build a spreadsheet view". Covers semantic grid markup, single-stop roving tabindex, navigation versus edit mode transitions, protected calculated cells, visible cell borders, sticky headers with pinned leading columns, multi-cell range selection, clipboard TSV/HTML copy and bounded paste checks, and atomic undo/redo. Not for read-only lookup or comparison tables (data-tables), standalone forms or checkout fields (form-design), app-wide command palettes (interface-behavior), or live multiplayer cursors.
---

# Editable data grids

A spreadsheet-style grid is for fast, repeatable editing across many cells. Give the whole grid one keyboard entry point, keep navigation mode and edit mode strictly separate, make every editable and locked target obvious without relying on color alone, validate bulk pastes without destroying formulas, and let one undo revert a whole paste.

## Do not produce

- A plain read-only table stamped with `role="grid"`, roving tabindex, or heavy cell borders.
- A permanent live `<input>` rendered inside every cell in the default `Tab` order (input soup and Tab traps).
- Dual-focus cells where both the outer `gridcell` and an inner input are simultaneously tabbable.
- Fake `<div>` rows and cells carrying `role="grid"` instead of layering roles over semantic `<table>` elements.
- Calculated or locked cells that look editable or get overwritten by typing or pasting.
- `Escape` that commits uncommitted input, triggers a blur-to-save race, or drops focus onto `document.body`.
- Silent paste failures: clipped trailing cells with no warning, unflagged invalid values, or one undo step per pasted cell.
- Copy output polluted with display suffixes or unit strings that break numeric pasting in Excel or Sheets.
- Color-only cues for errors, locks, active focus, or selected ranges.
- Invented business figures, SLAs, or usage metrics not supplied by the user.

## When to use

- Building, redesigning, critiquing, or specifying an inline-editable matrix, worksheet, pricing grid, schedule grid, or batch-entry table.
- Defining or fixing keyboard navigation (`Arrow`, `Enter`, `F2`, `Tab`, `Shift+Tab`, `Escape`, `Delete`), roving `tabindex`, and ARIA states (`role="grid"`, `aria-readonly`, `aria-selected`, `aria-invalid`, `aria-errormessage`).
- Designing clipboard copy/paste (TSV/HTML), bounded paste rules, batch error summaries, and atomic undo/redo.
- Deciding whether a screen warrants an inline-editable grid or a standard table with an edit drawer or form.

## When not to use

- Read-only reporting, lookup, invoice, or comparison tables, numeric alignment details, precision rules, and print styling: use `data-tables` if installed. (`data-tables` still governs numeric alignment and tabular figure formatting inside grid cells.) Adding `role="grid"` to a read-only table shifts screen readers out of normal table-browsing shortcuts into widget interaction, complicates plain text selection, and wastes vertical gridline ink; roving tabindex adds an unnecessary widget focus stop (it is not itself a keyboard trap—it solves multi-input tab traps—but read-only tables need no cell stop at all). Keep a visible `<caption>` (never just `aria-label`) carrying the title, period, and unit scale.
- Standalone multi-field forms, checkout steps, or detailed field validation message craft: use `form-design` if installed.
- General product undo, autosave philosophy, confirmation strategy, or app-wide navigation: use `interface-behavior` if installed.
- Live multiplayer cursors, presence indicators, and concurrent-edit conflict resolution, or app-wide `Cmd+K` command palettes and inbox shortcuts: outside this skill.
- When a neighbor skill is not installed, handle that adjacent piece with plain judgment and keep this skill's scope tight.

An explicit user constraint, existing design system, or platform standard overrides every default here. Scale the response to the ask: a one-bug fix changes only that bug; an already-sound grid gets confirmation plus minimal edge checks.

## Procedure

Work through the steps that apply and skip the rest.

1. Confirm that an editable grid fits the task (versus a plain table with an edit drawer or a full form).
2. Anchor `role="grid"` semantics on real `<table>` markup with one roving `tabindex="0"` tab stop.
3. Separate navigation mode from cell edit mode with zero dual focus and a safe `Escape` cancel path.
4. Mark calculated and locked cells `aria-readonly="true"` and shield them visually and in edit/paste handlers.
5. Draw light visible cell borders, freeze headers and the leading identifier column, and add a formula/detail bar when values are long, formatted, or calculated.
6. Support contiguous range selection (`Shift+Arrow` and pointer drag) and TSV/HTML copy with raw numeric values.
7. Make paste bounded, non-destructive to locked cells, per-cell validated, summarized concisely, and reversible as one atomic undo step.
8. Add polite live-region announcements for mode entry, cancellation, copy dimensions, and paste summaries.

## Judgment calls

**Grid or plain table.** Default to a semantic read-only `<table>` (plus an edit drawer or separate detail form) when people mostly read, sort, compare, or occasionally update one complex record with many fields, branching rules, or file uploads. Change to an inline-editable spreadsheet grid when people repeatedly adjust values across rows and columns, paste batches from Excel or Sheets, or scan adjacent cells while editing.

**Semantic anchor and single tab stop.** Default to layering `role="grid"`, `role="row"`, and `role="gridcell"` over native `<table>`, `<thead>`, `<tbody>`, `<tr>`, `<th>`, and `<td>` elements (with `<caption>` or `aria-label` and proper `scope`). Keep `tabindex="0"` on exactly one active cell and `tabindex="-1"` on all others so the entire grid occupies a single stop in the page `Tab` order. Change to a non-table DOM only when virtualization strictly requires it, and then maintain full `aria-rowcount`, `aria-colcount`, `aria-rowindex`, and `aria-colindex`.

**Navigation versus edit mode.** Default to keeping the outer `gridcell` and any inner `<input>`/`<select>` mutually exclusive in focus—mount or activate the input only in edit mode. Enter edit mode on `Enter`, `F2`, double-click, or a printable keystroke (type-to-edit). When editing a formatted numeric cell, expose the raw unformatted number inside the editor (prefer `<input type="text" inputmode="decimal">` over `<input type="number">` to avoid scroll-wheel value changes and spin-button clutter). Inside edit mode, arrow keys move the text caret; `Enter` commits and moves down; `Tab`/`Shift+Tab` commits and moves horizontally; `Escape` discards changes, guards against blur-on-unmount saving, restores the pre-edit value, and returns focus directly to the host `gridcell`. In navigation mode, arrow keys move between cells and `Tab`/`Shift+Tab` exits the grid cleanly. Change for read-only cells: keep them focusable in navigation mode so screen readers can read them, while ignoring all edit triggers. See [references/keyboard-and-focus-model.md](references/keyboard-and-focus-model.md).

**Protected and invalid cells.** Default to marking formula, derived, and locked cells `aria-readonly="true"` with a muted background plus a non-color lock marker (small padlock glyph or `"Locked"` label/note). Mark invalid cells `aria-invalid="true"` linked via `aria-errormessage` to readable error copy, using a non-color marker (dashed/heavy border plus icon/badge/text) rather than red tint alone.

**Borders, frozen panes, and orientation.** Default to light horizontal and vertical cell borders so every cell reads as an editable target (unlike read-only tables). Freeze the column header row and the leading row-identifier column with `border-collapse: separate; border-spacing: 0`, exact cumulative `left` offsets, opaque backgrounds, subtle edge dividers, and non-overlapping overflow cues (edge fade or peek, never pills floating over header text). Right-align numeric columns in `tabular-nums`, putting the unit or currency once in the header. Include a compact, authentic formula/detail bar above the grid showing the active cell coordinate and raw value, evaluated formula, or lock note (no review-legend chips cluttering it), and a restrained bottom status bar for selection stats, Undo/Redo, and quiet save state. See [references/layout-chrome-and-states.md](references/layout-chrome-and-states.md).

**Range selection and clipboard.** Default to contiguous selection via mouse drag and `Shift+Arrow` (anchored at the origin cell, marked with `aria-selected="true"` plus tint and outer bounding border). Copy writes tab-separated plain text (TSV) containing raw unformatted numeric values (plus optional HTML table markup) for clean spreadsheet pasting, and leaves read-only cells readable in the output. Paste maps rightward and downward inside grid bounds (never silently dropping overflow without notice), skips `aria-readonly` cells without overwriting formulas, validates every pasted cell, and reports a concise batch summary listing pasted count, skipped locked count, truncated count if any, and exact error coordinates. See [references/clipboard-paste-and-undo.md](references/clipboard-paste-and-undo.md).

**Atomic undo and live announcements.** Default to treating each single-cell commit and each entire batch paste, range clear, or fill operation as one atomic undo/redo entry. Announce Edit mode entry, `Escape` cancellation, copy dimensions, validation errors, and batch-paste summaries through one polite live region without spamming routine arrow-key movement.

**Working discipline.**
- *Already-clean grid:* When an existing grid already follows these mechanics and has one narrow bug, state clearly that the rest is sound and deliver only the targeted fix—do not redesign selection, borders, or toolbars.
- *Short or word-capped questions:* Hit the stated word or sentence limit strictly (count words before finishing) and omit headings, preambles, and unrelated checklists.
- *Critiques:* Rank defects from highest data-integrity or accessibility risk to lowest, tie each fix to the described markup or cells, and note what to preserve.
- *Pure behavioral specs:* Commit to concrete defaults instead of hedging with open `"pick one"` forks. When asked only for keyboard/focus/ARIA behavior, stay behavioral—do not drift into CSS, border, or sticky-layout styling advice. Reference cells by domain row and column names unless a column-letter header bar is specified.
- *Built mockups:* Keep the entire workspace crisp, dense, and free of hero banners or decorative dashboard cards, fitting cleanly inside a `1280x800` desktop viewport with zero clipping, header collision, broken sticky offsets, floating pills over text, or wrapped numbers. Never let a broad `td`/`th { position: relative; }` rule override `position: sticky` on frozen columns (otherwise `left: <offset>` shifts body cells over their neighbor). State currency/unit once (in the caption or column headers, not duplicated across both or in every cell), make every highlighted paste range and reported cell count (`applied + skipped + clipped + errors`) reconcile arithmetically, and keep any design-review legend subtle in the footer or out of the formula bar.

## Common failures

- **Permanent `<input>` in every cell** → one roving `tabindex="0"` stop; activate the input only in Edit mode.
- **Outer cell and inner input both tabbable** → mutually exclusive focus; `Escape` restores focus to the host `gridcell`.
- **Blur handler saves after `Escape`** → guard blur commit with a cancel flag cleared on mode exit.
- **Fake `<div>` grid or read-only table marked `role="grid"`** → layer grid roles on `<table>` only for editable spreadsheets; leave read-only tables as plain `<table>`.
- **Paste overwrites calculated columns or drops overflow silently** → skip locked cells, bound paste dimensions, and display a batch summary with exact cell coordinates and Undo.
- **Invalid pasted text accepted silently** → validate every cell in the paste, mark `aria-invalid="true"` with a non-color cue, and surface error coordinates.
- **20 Ctrl+Z presses to undo one paste** → group each batch paste into one atomic undo transaction.
- **Copy emits `"$18.50 each"` instead of `18.5`** → serialize raw numeric values in TSV (keeping display formatting in UI).

## Quick checks

- Does the screen genuinely need spreadsheet cell editing rather than a read-only table plus drawer/form?
- Is `role="grid"` layered on real `<table>` markup with one roving `tabindex="0"` stop?
- Are Navigation and Edit modes mutually exclusive, with `Enter`/`F2`/type-to-edit entry and race-free `Escape` revert returning focus to the `gridcell`?
- Do locked/calculated cells carry `aria-readonly="true"`, non-color lock cues, and paste protection?
- Are visible light cell borders, frozen header/ID panes, formula bar, and right-aligned tabular numbers present with no clipping at `1280x800`?
- Does copy emit clean raw TSV and does paste validate, preserve locked cells, summarize skips/errors/truncation, and revert in one undo step?
- Are error, lock, focus, and selection states legible without color alone, with polite live-region announcements?

## References

- [references/keyboard-and-focus-model.md](references/keyboard-and-focus-model.md): load when writing or reviewing keyboard state machines, roving tabindex, `Escape` blur-race guards, ARIA attributes, or live-region announcements.
- [references/clipboard-paste-and-undo.md](references/clipboard-paste-and-undo.md): load when designing or critiquing TSV/HTML copy, bounded multi-cell paste, formula protection, batch validation summaries, or atomic undo/redo.
- [references/layout-chrome-and-states.md](references/layout-chrome-and-states.md): load when building or styling spreadsheet grids, visual cell states, frozen headers/columns, overflow cues, formula bars, and bottom status bars.
