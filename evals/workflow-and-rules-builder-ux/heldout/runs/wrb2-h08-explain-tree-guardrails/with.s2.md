Handle the six edge cases with explicit recovery, plain wording, and non-color cues so non-technical managers cannot silently publish broken or inverted eligibility logic:

1. **Deleting the final clause in a nested subgroup**
   - Do not leave an orphaned empty group (`Match ALL` of nothing) that silently evaluates to `true` or breaks compilation.
   - Auto-remove the empty subgroup immediately with an undo toast (`Removed empty group — Undo`) and announce the change to screen readers via a polite live region. (Exception: if a manager just clicked `+ Add subgroup` and has not entered a rule yet, keep it temporarily with an inline prompt: `Empty group · Add a rule or remove this group`.)

2. **Removing a subgroup container while keeping its inner rules**
   - Offer two clearly separated header actions on every nested group: **Ungroup** (promotes child rules up one level into the parent, preserving work) and **Delete group** (removes the container and its contents, with immediate Undo or a confirmation naming the exact rule count removed).
   - When **Ungroup** flattens a combinator that differs from its parent (e.g., `ANY`/`OR` inside `ALL`/`AND`), update the live summary immediately—or briefly flag the logic change—and keep Undo one click away so managers see that grouping semantics changed.

3. **Bounding maximum nesting depth**
   - Cap nesting at **2 to 3 levels** (root plus 2–3 nested subgroups).
   - At the cap, remove or visibly explain why `+ Add subgroup` is unavailable (e.g., *Max depth reached — simplify or split into separate eligibility policies*) instead of silently blocking the action or letting unreadable trees grow.
   - Expose depth and combinator in each group's accessible label (e.g., `Subgroup level 2: Match any of these rules`).

4. **Supporting group-level negation (`NOT`) without logic mistakes**
   - Default to positive/negative **per-field operators** (`is not`, `is none of`, `excludes`) because `NOT (A OR B)` frequently causes De Morgan mistakes for non-technical users.
   - If negated subtrees are genuinely required, tuck group-level `NOT` behind an optional advanced setting, phrase it plainly (e.g., `Exclude items matching ANY of` rather than a bare `NOT` chip), pair any color shift with a text badge/icon, and mirror the exact negated boundary in the live summary.

5. **Switching a field from `Department` (category) to `Unit margin %` (number) with a value already entered**
   - Reset both the **operator** and the **value** to a compatible blank numeric state (e.g., numeric input with a `%` suffix and no leftover category value)—never carry `"Outerwear"` into a number field.
   - Show a quiet inline note (`Value cleared because field type changed — Undo`) that restores the previous field, operator, and value as one step if clicked. Preserve existing values only when both fields share the exact same data type and allowed domain.

6. **Rendering the live plain-language summary with a blank or invalid clause**
   - Never drop the broken clause from the summary or fill in a fake default like `0` or `"all departments"`.
   - Render the gap explicitly inline using text plus non-color styling (e.g., underlined bracketed text: `...AND Unit margin % is at least [missing value]`, or `[invalid value]`), paired with a subtle notice that the policy cannot be applied until completed.
   - Keep `Save` / `Apply` **pressable** (use `aria-disabled="true"` rather than native `disabled` if styled muted): clicking it routes focus straight to the first incomplete row, marks the field with `aria-invalid="true"` and `aria-describedby` pointing to a clear inline message (plus an error count if multiple rows need fixes).
