Here is how the editor should handle each edge case to protect non-technical managers from silent logic bugs while keeping editing fluid:

### 1. Deleting the final clause inside a nested subgroup
- **Auto-remove the empty subgroup** rather than leaving an empty container (which causes ambiguous vacuous `AND`/`OR` or dangling `NOT ()` evaluation), and show an **Undo** toast.
- **Root group exception:** If the user deletes the very last rule in the entire editor, transition to an explicit empty state (e.g., *"No rules set — choose whether this applies to all items or add a rule"*) instead of silently matching everything or nothing.
- **Bonus cleanup:** If deleting a clause leaves a *non-negated* subgroup with only one remaining clause, leave it only briefly or offer/perform automatic unwrapping into its parent to avoid pointless wrapper clutter.

### 2. Removing a subgroup container while keeping its inner rules
- Provide a distinct **Ungroup** action separate from **Delete group** (which removes the container *and* its rules).
- **Lossless case (instant):** When the subgroup is not negated and uses the same combinator as its parent (`AND` inside `AND`, `OR` inside `OR`), splice its inner rules directly into the parent at the same position with an **Undo** toast.
- **Meaning-changing case (confirm first):** When the combinator differs (e.g., `A AND (B OR C)` → `A AND B AND C`) or the subgroup is negated, show a brief plain-language before/after confirmation before flattening so logic never shifts silently. For a negated group, explicitly ask whether to **drop the exclusion** or **invert the inner rules** rather than silently discarding the negation.

### 3. Bounding maximum nesting depth
- Enforce a shallow cap (typically **2–3 levels** total) proactively in every mutation path:
  - **Disable** the "Add subgroup" button at the max depth with an inline tooltip explaining the limit (e.g., *"Max 3 levels — use `is one of` to combine multiple values instead"*).
  - **Block** drag-and-drop and paste/duplicate actions whose combined subtree depth would exceed the cap.
- If a saved rule ever exceeds the cap (e.g., imported via API or lowered limit), render it intact with only **Ungroup/Delete** actions available until brought back within bounds—never auto-truncate it.

### 4. Supporting group-level negation (`NOT`) without logic mistakes
- **Replace `NOT` syntax with plain-language modes** on the group header:
  - *"Match **all** of"* (`AND`)
  - *"Match **any** of"* (`OR`)
  - *"Match **none** of"* (`NOT (OR)` — covers most merchandising exclusions)
  - Only expose *"Exclude items matching **all** of"* (`NOT (AND)`) if truly needed, worded explicitly rather than as `NOT (AND ...)`.
- **Make scope unmistakable:** Give negated groups a distinct tinted container, left border, and header label (e.g., `EXCLUDE WHEN`) so managers immediately see every clause covered by the negation.
- **Discourage double negatives:** Prefer leaf-level negative operators (`is not`, `is not one of`) for single conditions, and either disable or warn when nesting a negated group inside another negated group.

### 5. Switching a field across incompatible types (`Department` → `Unit margin %`)
- **Reset immediately:** Clear the incompatible value and reset the operator to the new type's sensible default (e.g., `is at least` or `is greater than` for numbers). Never carry over mismatched operators or stale strings.
- **Avoid harsh errors or lost accidents:** Mark the empty input neutrally as needing a value rather than flashing an error toast. Keep a **transient, UI-only memory** of each row's previous field values during the edit session (or an **Undo** toast) so accidentally clicking the wrong field and switching back restores `Department` cleanly without ever saving stale data.
- Only show a confirmation modal before clearing if the user would lose a large multi-value selection (e.g., 10+ picked categories).

### 6. Rendering the live plain-language summary with blank or invalid clauses
- **Never hide or drop incomplete clauses** from the summary—omitting `AND Unit margin % > ___` makes a rule look far broader than intended.
- **Render inline placeholder chips** inside the sentence using distinct visual states:
  - Incomplete (amber): *"...and Unit margin % is greater than `[enter value]`"*
  - Invalid (red): *"...and Unit margin % is between `[10]` and `[5 — must be ≥ 10]`"*
- Make each chip **clickable** to scroll to and focus the matching rule row, show a concise count (*"1 rule needs attention"*), and **disable Publish/Save** (while optionally allowing *Save as draft*) until every clause is valid.
