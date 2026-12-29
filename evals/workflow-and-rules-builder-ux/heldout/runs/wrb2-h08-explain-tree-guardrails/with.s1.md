Here is how the rule editor should handle each edge case:

1. **Deleting the final clause in a nested subgroup**
   - Never leave an orphaned empty `Match ALL` / `Match ANY` box that silently evaluates to `true` or breaks rule compilation.
   - Auto-remove the empty subgroup immediately and show an inline/toast **Undo** action (`Removed empty group — Undo`) with a polite screen-reader announcement.
   - *Exception:* If the manager just clicked `+ Add subgroup` and hasn't added a rule yet, keep it visible with an inline prompt (`Empty group · Add a rule or remove this group`) and clear action buttons. Block saving until empty groups are filled or removed.

2. **Removing a subgroup container while keeping its inner rules**
   - Expose two distinct, clearly labeled actions on the right side of each nested group header (never on the root group): **`Ungroup`** and **`Delete group`**.
   - **`Ungroup`** promotes the subgroup's direct children up into the parent group, keeping all rules intact, with an immediate **Undo** option. If the parent uses a different combinator (e.g., promoting `OR` clauses into an `ALL` parent), surface that change immediately in the live summary or a brief inline warning because it changes evaluation logic.
   - **`Delete group`** removes the container and its nested rules, backed by immediate **Undo** (or naming the exact count of rules removed if you confirm first). Give both buttons unique accessible labels (e.g., `Ungroup subgroup level 2`).

3. **Bounding maximum nesting depth**
   - Enforce a cap of **2–3 nesting levels** (e.g., root group plus up to 2 nested subgroup levels).
   - Once a group hits the cap, hide `+ Add subgroup` or keep it unavailable with a plain inline note (e.g., *Max depth reached — simplify or split into separate eligibility rules*) instead of allowing deep, unreadable trees or silently ignoring clicks.
   - Pair progressive indentation/tinting with semantic labels (e.g., `Subgroup level 2: Match all of these rules`) so depth reads clearly without color alone.

4. **Supporting group-level negation (`NOT`) without logic mistakes**
   - Default to positive, per-field negation (`is not`, `is none of`, `excludes`), because group-level `NOT (A OR B)` frequently causes De Morgan mistakes for non-technical authors.
   - If negated subtrees are genuinely required, tuck group-level negation behind an optional advanced toggle on the group header, phrased plainly (e.g., **`Exclude items matching…` / `NOT`** paired with `Match ALL` or `Match ANY`) and echoed with explicit parentheses in the live summary (e.g., `NOT (Department is Apparel OR Department is Footwear)`).
   - Distinguish negated groups with text and an icon/border cue (not color alone) and announce negation in the group's accessible label.

5. **Switching a rule's field from `Department` (category) to `Unit margin %` (number)**
   - Reset the operator and value to a compatible blank state for numbers (e.g., default operator `at least (>=)` and an empty numeric input with a `%` suffix). Never carry a category string into a numeric input or invent a fallback like `0`.
   - Show a quiet inline notice with undo (`Value cleared because field type changed — Undo`) and prompt for the new numeric value.
   - Only preserve an existing value when switching between fields that share the exact same data type and allowed domain.

6. **Rendering the live plain-language summary with a blank or invalid clause**
   - Keep rendering the full rule tree with explicit parentheses matching visual nesting, and mark incomplete or invalid values honestly inline using text plus non-color styling (underline/icon/badge)—for example: `… AND Unit margin % is at least [missing value]` (or `[invalid value]`). Never omit the broken clause silently or substitute a default like `0` or `"all departments"`.
   - Show a concise notice next to the summary (e.g., `1 rule needs attention before saving`) and keep **`Save` / `Apply`** pressable (using `aria-disabled="true"` rather than native `disabled` if styled muted). Clicking it focuses the first invalid control, wires `aria-invalid="true"` and `aria-describedby` to a plain row-level error (e.g., *Enter a unit margin %*), and announces the issue via a live region.
