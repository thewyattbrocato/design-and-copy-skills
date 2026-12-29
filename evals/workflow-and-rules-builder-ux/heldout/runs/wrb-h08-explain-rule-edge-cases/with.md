Here is how the UI should handle each edge case for non-technical operations managers:

1. **Deleting the last rule inside a nested subgroup**
   - Never leave an orphaned empty group (`Match ALL` / `Match ANY` with zero rules) that could silently evaluate to `true` or break compilation.
   - Auto-remove the empty subgroup immediately, show a brief undo toast (`Removed empty subgroup — Undo`), and announce the change via a polite live region.
   - Only keep an empty group visible when the user explicitly clicked `+ Add subgroup` and hasn't filled it yet; in that case, show an inline prompt (`Empty group · Add a rule or remove this group`) with explicit action buttons.

2. **Removing a subgroup while keeping its rules**
   - Expose two clearly separated actions on the right side of each nested subgroup header:
     - **`Ungroup`**: removes the wrapper and promotes its child rules directly into the parent group, preserving all rules safely.
     - **`Delete group`**: removes the subgroup and its nested rules, backed by immediate undo (or stating the exact count of rules being removed if you require confirmation).
   - Give screen-reader labels that identify the specific group (e.g., `Ungroup subgroup level 2`) and announce the promotion politely.

3. **Maximum nesting depth**
   - Enforce a cap of **2 to 3 nesting levels** (root plus 1–2 nested levels, or up to 3 depending on how you label depth). Beyond that, trees degrade into hard-to-read "box soup."
   - Once the cap is hit, hide `+ Add subgroup` or clearly explain why it is unavailable (e.g., *Max depth reached — simplify or split into separate rules*) rather than silently disabling it without context.

4. **Supporting negation (`NOT` / `NONE`)**
   - Default to **positive/negative per-field operators** (`is not`, `does not contain`, `excludes`, `is none of`) rather than group-level `NOT` / `NONE` wrappers. Negated groups like `NOT (A OR B)` trigger frequent De Morgan mistakes for non-technical users.
   - Only include group-level `NOT` / `NONE` behind an optional advanced setting—or omit it altogether unless your policies genuinely require negated subtrees.

5. **Switching a rule's field from text (`Customer name`) to date (`Signup date`) with a value already entered**
   - Because text and date are incompatible types, clear the text value and swap both the operator list and value control to date-appropriate options (`before`, `after`, `on`, `in the last`, `older than` with a date picker or numeric duration + unit dropdown). Never push the existing string into a date control.
   - Display a quiet inline cue (`Value cleared because field type changed — Undo`) so users understand the reset and can recover if they picked the wrong field. Only carry values over when both fields share the exact same type and allowed domain.
   - Phrase relative-date operators unambiguously (e.g., `older than 30 days` rather than `> 30 days`).

6. **Plain-language summary when a rule is incomplete or invalid**
   - Render the gap explicitly inline using text plus a non-color cue such as brackets, an underline, or a warning icon—for example: `Match when (Customer name contains "Acme") AND (Signup date is [missing date])`. Never silently drop the incomplete rule or substitute an invented default like today's date, `0`, or `"all"`.
   - Show a notice that the rule cannot be applied until completed, and keep `Save` / `Apply` pressable (use `aria-disabled="true"` rather than native `disabled` if styled muted) so clicking it focuses and highlights the first incomplete row with its inline error (`aria-invalid="true"` + `aria-describedby`). When backed by live data, resolve valid relative dates inline (e.g., `older than 30 days -> before Nov 27`).
