# Nested conditional rule builders

Rule editors turn business policy into executable boolean logic. Unclear grouping, mismatched input controls, and hidden precedence cause silent logic bugs that hurt real operations even when the UI looks tidy.

## Group-level combinators over flat rows

- **Default to scoped group containers.** Give every container one prominent header operator (`Match ALL` / `AND` vs `Match ANY` / `OR`) that governs all direct children inside it. Visual nesting then mirrors boolean parentheses directly so readers see exactly which clauses bind together.
- **Avoid flat per-row combinators.** Do not place independent `AND`/`OR` dropdowns between rows in a single flat list. When mixed conjunctions and disjunctions sit at one visual level without parentheses, readers cannot tell whether conjunction binds tighter than disjunction, evaluation runs strictly left-to-right, or the middle clauses were meant to group together. When auditing a flat rule editor, enumerate **every** conflicting parenthesization and illustrate the bug with one concrete sample record that matches one reading and fails another.
- **Deterministic migration from legacy flat rules.** When replacing an existing flat-combinator editor with nested groups, preserve the legacy engine's exact current evaluation order by auto-wrapping expressions into explicit groups, mark migrated policies once so reviewers can verify intent, and never silently alter live match behavior.

## Visual scoping and non-color hierarchy

Deep nesting quickly degrades into "box soup" if every group uses identical heavy outlines.

- **Progressive background tint + indentation.** Indent each nested child group clearly (starting step around 20–28px) and shift its background subtly from the parent surface (for example, white root -> very light cool tint level 1 -> neutral light surface level 2) with a crisp 1px border or left vertical rail connecting the group back to its parent operator.
- **Distinct `ALL` vs `ANY` badges.** Make the combinator visually unmistakable using both wording (`Match ALL` vs `Match ANY`, with `AND`/`OR` tag if technical users expect it) and structural weight/icon (for example a funnel/stack icon for narrowing `ALL`, a fork/split icon for broadening `ANY`) alongside any optional subtle tint shift. Never rely on blue vs orange alone.
- **Quiet group headers, scannable rows.** Put `+ Add rule` and `+ Add subgroup` cleanly on the group header (keeping `+ Add subgroup` visually secondary to `+ Add rule`), and tuck `Ungroup` / `Remove group` into the header's right end so individual rule rows stay focused on `[Field] [Operator] [Value] [Remove]`.

## Field-type-matched operators and value editors

Never hand users a generic free-text `<input>` for every data type—typos like `"tru"`, `"$1,200"`, or `"last week"` break rules silently.

| Field data type | Default operators | Value control |
| --- | --- | --- |
| **Text / string** | `is`, `is not`, `contains`, `starts with`, `is empty` | Single-line text input (disabled/hidden for `is empty` / `is not empty`). |
| **Enum / category** | `is`, `is not`, `is any of`, `is none of` | Select dropdown (single) or searchable multi-select chips (multiple). |
| **Number / currency** | `equals`, `at least (>=)`, `at most (<=)`, `greater than`, `less than`, `between` | Numeric input with unit/currency prefix or suffix shown clearly; two bounded inputs for `between`. |
| **Boolean / flag** | `is true`, `is false` (or `is` with `Yes`/`No` radio/toggle) | Segmented toggle or select—never ask users to type `true`/`false`. |
| **Date / relative time** | `before`, `after`, `on`, `in the last`, `older than` | Date picker for calendar dates; numeric input + unit dropdown (`hours`, `days`, `weeks`) for relative durations. |
| **List / reference set** | `is in list`, `is not in list` | Select/tag picker naming the maintained list (or inline editable chip list). |
| **Field-to-field comparison** | `equals`, `is not equal to`, `greater than`, `less than` | Toggle between `Value` and `Field` mode so users pick another compatible field from a dropdown rather than typing column names. |

When an operator takes no value (`is empty`, `is known`), hide or collapse the value slot cleanly instead of leaving a dead blank box. For relative-time operators, phrase wording unambiguously to prevent polarity mistakes (prefer `older than 30 days` or `more than 30 days ago` over raw `> 30 days`, which authors routinely invert).

## Live plain-language summary preview

Place a compact read-only preview bar (near the top or directly above the Save/Apply bar) that translates the rule tree into plain English with explicit visual parentheses for nested groups:

- *Example (unrelated domain — warehouse reorder alert):* `Alert when (Stock quantity is less than 25 AND Lead time is at least 7 days) OR (Item category is in list Cold-chain essentials)`.
- Update live on every edit so authors catch inverted `ALL`/`ANY` choices before saving.
- **Resolved values and match sanity checks.** In real products backed by live data, resolve relative dates to concrete calendar dates inline (for example, `older than 30 days -> before Nov 27`) and show a debounced match-count preview when supported so authors catch wildly broad or zero-match rules before saving. In mockups without supplied data, use clearly labeled placeholders and never invent counts.
- **Incomplete or invalid rules in the preview:** render missing values plainly inline (for example, `[missing threshold]` marked with text/underline, not silently omitted and never replaced with an invented default like `0` or `"all"`). Show a subtle notice if the rule cannot be applied until completed.

## Edge cases and guardrails

Plan for seven recurring failure points up front:

1. **Deleting the last rule in a nested subgroup.** Do not leave an orphaned empty boolean box (`Match ALL` of nothing) that silently evaluates to `true` or breaks compilation. Default: auto-remove the empty subgroup immediately with an undo toast (`Removed empty group — Undo`), or display an inline empty-group prompt (`Empty group · Add a rule or remove this group`) with clear buttons if the author explicitly created a blank subgroup and has not yet typed into it.
2. **Ungrouping vs deleting a populated group.** Offer two distinct actions on nested subgroups:
   - `Ungroup` (promote child rules directly up into the parent group, preserving work safely).
   - `Delete group` (removes the group and its nested rules; provide undo immediately, or name the exact count of rules removed if confirmation is truly needed).
3. **Maximum nesting depth.** Unbounded nesting confuses almost every author. Start with a practical soft or hard cap of **2 to 3 nesting levels** (root = level 0 or 1 depending on convention). Once reached, hide or clearly explain why `+ Add subgroup` is unavailable (for example: *Max depth reached — simplify or split into separate policies*) rather than allowing unreadable 6-level trees.
4. **Cautious `NOT` / negation handling.** Group-level `NOT` (`NOT (A OR B)`) triggers frequent De Morgan mistakes for non-technical staff. Default: express negation through positive per-field operators (`is not`, `excludes`, `is none of`). Keep group-level `NOT` toggles tucked behind an optional advanced setting—or omit them entirely unless the audience genuinely needs negated subtrees.
5. **Changing a rule's field mid-edit (type mismatch).** When switching a rule from one data type to another (for example, `Library branch` enum -> `Overdue days` number), reset the operator and value to a compatible blank state (never shove `"Main Branch"` into a numeric input) and show a quiet inline cue (`Value cleared because field type changed — Undo` or prompt for the new unit). Keep compatible values only when both fields share the exact same type and allowed domain.
6. **Pressable Save/Apply with error links.** Never leave `Save` / `Apply` silently grayed out via native `disabled` when a row is missing a value (if a design system requires muted styling, use `aria-disabled="true"` so the button stays focusable and clickable to explain why). Clicking it when errors exist focuses and highlights the first incomplete row with a plain inline message naming what is missing (for example: *Row 3: Enter a reorder quantity*), plus a count summary if multiple rows need attention.
7. **Contradictions and impossible ranges.** Warn gently inline (without silent deletion) when sibling clauses under `ALL` cannot both hold (for example, `Stock quantity less than 10` and `Stock quantity greater than 50`) or when two rules duplicate each other exactly.

## Accessibility and keyboard basics

- Give every group header a semantic fieldset/group label announcing its operator and depth (for example `Subgroup level 2: Match all of these rules`).
- Label every `Remove`, `Ungroup`, `+ Add rule`, and `+ Add subgroup` control uniquely enough for screen readers (for example `Remove rule: Stock quantity less than 25`, not just `Remove` repeated ten times).
- Wire invalid inputs programmatically with `aria-invalid="true"` and `aria-describedby` (or `aria-errormessage`) pointing to the row's inline error text, and move focus to the first invalid control on submit.
- Keep full keyboard navigation through field, operator, value, and group actions with visible focus rings and polite live-region announcements when groups are added, ungrouped, pruned, or validated.
- For HTML mockups, render the complete nested rule tree and live summary directly in static semantic HTML before attaching optional JavaScript, so a runtime issue never leaves an empty screen.
