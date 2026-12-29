Here is how to handle each edge case in a way that stays predictable and readable for non-technical users:

1. **Deleting the last rule inside a nested subgroup**
   - Automatically remove the now-empty subgroup instead of leaving an orphaned box with a dangling `AND`/`OR` toggle.
   - Show a brief toast with **Undo** in case the deletion was accidental.
   - Never delete the *root* group; instead, fall back to a clear empty state ("Add a rule") and explicitly state what zero rules means (e.g., *Matches everything* vs. *Required before saving*).

2. **Removing a subgroup while keeping its rules**
   - Provide a distinct **Ungroup** action alongside **Delete group** that lifts the subgroup's rules into the parent group in place.
   - If the subgroup uses a different combinator than its parent (e.g., `ANY` inside `ALL`) or is negated (`NONE`), ungrouping changes the logic—show a brief confirmation or inline notice (*"These rules will now match **all** instead of **any**"*), and provide **Undo**.
   - If a non-negated subgroup is reduced to a single rule, you can auto-flatten it silently since the wrapper is redundant.

3. **Maximum nesting depth**
   - Cap nesting at **2–3 levels** total (root + 1 or 2 levels of subgroups). Most operational rules fit in 2 levels (`ALL` of rules plus an `ANY` group); deeper trees cause indentation crowding and logic mistakes.
   - At the limit, hide or disable **Add group** with a short tooltip explaining why (e.g., *"Max 3 levels. Split into separate rules if you need more complexity"*).
   - Use subtle color-coded left rails or tinting so each level is scannable at a glance.

4. **Supporting negation (`NOT` / `NONE`)**
   - Avoid exposing raw `NOT (...)` wrappers or separate `NOT` checkboxes, which force users to reason through De Morgan's laws.
   - Handle single-rule negation via **plain-language operators** (*"is not"*, *"does not contain"*, *"is before"*).
   - Handle group-level negation as a third plain-language combinator option alongside `ALL` and `ANY`: **Match none of these** (`NONE`). Disallow (or warn against) nesting `NONE` inside `NONE` to prevent confusing double negatives.

5. **Switching a field from text to date after entering a value**
   - Reset the **operator** to the new type's default (e.g., *is after* or *is in the last*) and clear the **value**—never leave an incompatible operator or invalid string behind.
   - Show a subtle inline hint (*"Cleared text value for date field"*) and offer **Undo** so an accidental dropdown change is painless to recover.
   - Only preserve the operator and value when switching between compatible types (e.g., `Customer name` → `Email`, both text).

6. **Plain-language summary with an incomplete or invalid rule**
   - Keep rendering the valid parts of the sentence so users don't lose context.
   - Render the broken clause as a distinct, clickable placeholder chip (e.g., `Signup date is [missing date]` or `[incomplete rule]`) that scrolls to and focuses the offending row.
   - Label the summary with a subtle warning (*"1 incomplete condition"*), and block **Save / Activate** (offering **Save as draft** only if drafts are supported) so incomplete rules can never silently evaluate as match-all or match-none.
