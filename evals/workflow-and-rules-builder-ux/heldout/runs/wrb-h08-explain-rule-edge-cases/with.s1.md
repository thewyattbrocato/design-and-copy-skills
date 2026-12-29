1. **Deleting the last rule inside a nested subgroup**
   - Never leave an orphaned empty boolean box (`Match ALL` of nothing) that can silently evaluate to `true` or break saving.
   - Auto-remove the empty subgroup immediately, announce the removal to screen readers, and show an undo toast (`Removed empty group — Undo`).
   - Only show an inline empty-group state (`Empty group · Add a rule or remove this group`) with explicit buttons when the user manually creates a brand-new blank subgroup and has not yet added a rule; still block saving until it is filled or removed.

2. **Removing a subgroup while keeping its rules**
   - Provide two distinct, uniquely labeled actions on the right side of the subgroup header: **`Ungroup`** (promotes its child rules directly into the parent group) and **`Delete group`** (removes the subgroup and all nested rules, showing the exact rule count if confirming, or offering immediate undo).
   - If the subgroup uses a different combinator than its parent (e.g., ungrouping `Match ANY` inside `Match ALL`), note inline or in the undo toast that those rules will now follow the parent's operator—otherwise meaning changes silently.

3. **Maximum nesting depth**
   - Cap nesting at **2 to 3 levels** (e.g., root group plus up to 2 nested subgroup levels).
   - At the cap, hide or deactivate `+ Add subgroup` with a clear inline explanation (`Max depth reached — simplify or split into separate policies`) rather than permitting unreadable trees.
   - Within the cap, indent each level (~20–28px) with a subtle alternating background tint or left rail, and label every container with both text and an icon (`Match ALL` vs `Match ANY`) so hierarchy never relies on color alone.

4. **Supporting negation (`NOT` / `NONE`)**
   - Default to **field-level negative operators** (`is not`, `does not contain`, `is none of`, `is not in list`) instead of group-level `NOT` wrappers, because non-technical users routinely trip over De Morgan's rules with `NOT (A OR B)`.
   - Omit group-level negation by default. If workflows genuinely require negated subtrees, tuck it behind an optional advanced setting and label it plainly (`Match NONE of these`) rather than `NOT (Match ANY)`, so the live summary stays intuitive.

5. **Switching a rule's field from `Customer name` (text) to `Signup date` (date)**
   - Reset the operator to a compatible date operator (`before`, `after`, `on`, `in the last`, `older than`) and clear the previously entered text value—never push free text into a date control or substitute a default date.
   - Swap the input to a type-matched control: a date picker for calendar dates, or a number + unit picker (`days`, `weeks`, `months`) for relative durations (phrased unambiguously, e.g., `older than 30 days`).
   - Show a quiet inline notice with recovery (`Value cleared because field type changed — Undo`). Only preserve a value when switching between fields of the exact same type and allowed domain.

6. **Rendering the plain-language summary with an incomplete or invalid rule**
   - Keep updating the summary live, **explicitly marking** the incomplete slot instead of omitting the clause or filling in a placeholder default (like today's date or `"all"`). Use text plus non-color styling (e.g., underline or icon), such as:
     `Match when Customer name is "Acme" AND (Signup date is after [missing date])`
   - Pair it with a short notice that the rule cannot be applied until completed, and flag the row's input with `aria-invalid="true"` linked to its inline error text via `aria-describedby`.
   - Keep **`Save` / `Apply`** pressable (using `aria-disabled="true"` if styled as muted). Clicking it while errors remain shows an error-count summary and moves focus directly to the first incomplete row.
