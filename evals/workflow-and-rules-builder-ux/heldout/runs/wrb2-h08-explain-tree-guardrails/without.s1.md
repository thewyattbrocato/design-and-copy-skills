Here is a concise interaction spec for each edge case, optimized for clarity and low error rates for non-technical managers:

1. **Deleting the final clause inside a nested subgroup**
   - **Auto-collapse the empty container** immediately so managers never see a dangling empty group (`()`). Cascade upward if the parent group also becomes empty.
   - **Show a non-blocking Undo toast** (restoring both the clause and its group wrapper) to recover from accidental clicks without disruptive confirmation modals.
   - At the **root level**, replace the last deleted clause with a clear empty state explaining behavior (e.g., *"No conditions — select whether to match all items or require at least one condition before publishing"*).

2. **Removing a subgroup container while keeping its inner rules**
   - Separate **Ungroup** (dissolve container, keep rules) from **Delete group** (remove container and rules), using explicit labels and icons.
   - **Promote inner rules in place** inside the parent group. If the subgroup used a different combinator than its parent (e.g., ungrouping an `OR` group inside an `AND` group), show an inline note or Undo banner flagging that the match logic changed, alongside the updated summary.
   - If the subgroup is **negated (`NOT`)**, do not silently drop the negation—prompt the manager to choose between **Remove exclusion and keep rules** vs. **Cancel**, or offer to invert each inner rule with a live preview of the result.

3. **Bounding maximum nesting depth**
   - Cap nesting at **2–3 levels** total—deep enough for real promos, shallow enough to stay readable.
   - **Disable rather than hide** the **Add group** button once a group hits the limit, with a plain-language tooltip (*"Max 3 levels reached—flatten a group or split into a separate rule"*).
   - If older or API-imported rules already exceed the limit, **keep them viewable and editable** without auto-flattening; only block adding deeper layers until they are simplified.

4. **Supporting group-level negation (`NOT`) without logic mistakes**
   - Avoid raw `NOT` chips. Phrase it in merchandising terms—e.g., an **Exclude items matching `ALL` / `ANY` of these** toggle—paired with a distinct subtle visual treatment (tinted left border + `EXCLUDE` badge).
   - **Avoid silent double negatives:** if a manager negates a group containing negative operators (`is not`, `excludes`), flag it softly with a plain-language warning or one-click simplification note.
   - Explicitly prevent an empty `Exclude` group from reading as "exclude all items" unless intended; show its exact effect in the summary.

5. **Switching field type (`Department` → `Unit margin %`) after entering a value**
   - **Reset incompatible operator and value immediately** (never coerce `"Shoes"` to `0`): swap to a sensible default numeric operator (e.g., `is at least`), clear the value, display the `%` unit, and focus the new input.
   - **Show a lightweight inline Undo** (or temporarily stash the previous selection in row state while editing) so an accidental switch back to `Department` restores the prior selection without polluting the saved rule payload.
   - Only preserve operators/values when switching between **compatible** types (e.g., two numeric percentage fields or two dropdowns sharing valid options).

6. **Rendering the live plain-language summary with a blank or invalid clause**
   - **Keep rendering the rest of the rule** rather than hiding the summary or throwing a generic error.
   - Substitute only the incomplete clause with a **clickable inline warning token** (e.g., *`[choose Unit margin % value]`* or *`[enter a valid number]`*) that scrolls to and focuses the offending input.
   - Mark the summary header with a clear state badge (e.g., *"Incomplete — 1 condition needs attention"*), allow **Save as draft** if supported, and block **Publish/Activate** until all tokens are resolved.
