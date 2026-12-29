Here is how the UI should handle each edge case for non-technical operations managers:

1. **Deleting the last rule in a nested subgroup**
   - **Auto-remove the subgroup immediately** instead of leaving an orphaned empty `Match ALL` / `Match ANY` box (which can silently evaluate to `true` or break compilation). Show an inline/toast recovery control (`Removed empty group — Undo`), move focus to the parent group or previous sibling, and announce the change to screen readers.
   - **Exception:** if the user explicitly clicked `+ Add subgroup` and hasn't filled it in yet, keep it visible with an inline prompt (`Empty group · Add a rule or remove this group`) with direct action buttons—and flag it as invalid if they try to save while still empty.

2. **Removing a subgroup while keeping its rules**
   - Provide two distinct, clearly labeled actions in the subgroup header's right end (separate from individual row delete icons):
     - **`Ungroup`**: promotes the subgroup's direct children up into the parent group, preserving the rules safely with an `Undo` option. If the parent uses a different combinator (e.g., ungrouping an `OR` group into an `AND` parent), tell the user the combined logic will change before or as they confirm.
     - **`Delete group`**: removes the subgroup and all rules inside it, offering immediate `Undo` (or a confirmation naming the exact rule count removed).
   - Give both actions unique accessible labels (e.g., `Ungroup subgroup (2 rules)` / `Delete group (2 rules)`).

3. **Maximum nesting depth**
   - **Cap nesting at 2–3 levels** (for example, the root group plus up to 2 nested subgroup levels). Unbounded nesting quickly becomes unreadable for non-technical authors.
   - Once the cap is reached, hide or clearly disable `+ Add subgroup` with a plain inline explanation (*"Max depth reached — simplify or split into separate policies"*).
   - Keep allowed levels legible using indentation (20–28px), subtle progressive surface tints, a vertical rail back to the parent, and explicit `Match ALL` / `Match ANY` labels paired with icons (never color alone).

4. **Supporting negation (`NOT` / `NONE`)**
   - **Default to positive, per-field negated operators** (`is not`, `does not contain`, `excludes`, `is none of`, `is not in list`). Group-level `NOT (A OR B)` triggers frequent De Morgan logic mistakes for non-technical users.
   - Only expose group-level `NOT` / `Match NONE` if the domain genuinely requires negated subtrees—and tuck it behind an optional advanced setting while spelling it out unmistakably in the live summary (e.g., `none of these match: (A OR B)`).

5. **Switching a rule's field from text (`Customer name`) to date (`Signup date`) after entering a value**
   - **Reset both the operator and the value** to a compatible blank state (e.g., date operator dropdown defaulting to `before`, `after`, `on`, `in the last`, or `older than`, paired with an empty date picker—or numeric input + unit selector for relative durations). Never carry text into a date input, and phrase relative durations unambiguously (`older than 30 days`, not `> 30 days`).
   - Show a quiet inline notice with recovery: `Value cleared because field type changed — Undo` and prompt for the new date.
   - Preserve an existing operator and value **only** when switching between two fields of the exact same data type and allowed domain.

6. **Rendering the plain-language summary when a rule is incomplete or invalid**
   - **Mark the gap plainly inline** using bracketed text and an underline (not color alone)—for example: `Match when Customer name is "Acme" AND Signup date is [missing date]`. Never silently drop the incomplete rule or substitute an invented default (`0`, `"all"`, today's date).
   - Display a subtle notice near the preview stating the rule cannot be applied until completed (and resolve relative dates like `older than 30 days → before Nov 27` when backed by live data).
   - Keep **`Save` / `Apply` pressable** (use `aria-disabled="true"` rather than native `disabled` if styling it muted). Clicking it while errors remain focuses and highlights the first incomplete row with a specific inline message (e.g., `Row 2: Select a signup date`), wired with `aria-invalid="true"` and `aria-describedby`, plus a count if multiple rows need attention.
