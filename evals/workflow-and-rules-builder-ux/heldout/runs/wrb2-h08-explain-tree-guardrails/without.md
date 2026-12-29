1. **Deleting the final clause in a nested subgroup**
   - Automatically remove the empty subgroup along with it rather than leaving a dangling empty container that breaks boolean evaluation (`true` vs. `false` ambiguity).
   - Provide an immediate **Undo** toast (or Ctrl/Cmd+Z) in case the manager intended to replace that clause rather than remove the group.
   - Exception: if the rule editor itself becomes completely empty, keep a single blank starter row or an empty-state call-to-action ("Matches all products" vs. "Add your first condition"—make the default explicit).

2. **Removing a subgroup container while keeping its inner rules**
   - Offer an explicit **"Ungroup"** (or "Move rules up one level") action distinct from **"Delete group"**, and clearly label both in the group's menu.
   - On ungroup, splice the inner clauses directly into the parent group in place, preserving their order.
   - If the subgroup's combinator differs from its parent's (e.g., an `OR` group inside an `AND` group) or it carries negation (`NOT`), show a brief inline confirmation or warning—because flattening changes the logic—and keep **Undo** available. If only one clause remains inside a subgroup after a sibling is deleted, consider auto-unwrapping (unless the group is negated) so the tree stays tidy.

3. **Bounding maximum nesting depth**
   - Cap nesting at a low, human-readable depth (typically **2–3 levels**; merchandising rules rarely need more).
   - Once a group sits at the max depth, disable (don't hide) the **"Add group"** button and attach a short tooltip explaining why (e.g., *"Maximum of 3 nesting levels reached"*), while keeping **"Add rule"** active.
   - Enforce the same limit on drag-and-drop/paste targets so users can't drop a nested subgroup into a slot that would push descendants past the cap, and validate the limit server-side on import/API writes.

4. **Supporting group-level negation (`NOT`) without logic mistakes**
   - Frame `NOT` using plain-language combinators in the group header instead of a bare symbol or prefix badge: e.g., **"Matches ALL of" (`AND`)**, **"Matches ANY of" (`OR`)**, **"Matches NONE of" (`NOR` / `NOT (A OR B)`)**, and **"Does NOT match ALL of" (`NAND` / `NOT (A AND B)`)**—or restrict group negation to **"None of these" (`NOT OR`)** if that covers your use cases, since non-technical users routinely confuse *"not (A and B)"* with *"(not A) and (not B)"*.
   - Visually tint/border the negated group and repeat the plain-language negation in the live summary (*"Exclude items where all of the following are true: ..."*).
   - If offering a toggleable `NOT` switch, clearly display the flipped interpretation right beside it, and warn/block silently ungrouping a negated subgroup (since unwrapping strips the negation).

5. **Switching a rule's field across incompatible types (`Department` → `Unit margin %`)**
   - Keep the row in place, immediately **reset the operator** to the default for the new field type (e.g., `equals` / `is greater than`), and **clear the old value**—never coerce a category ID or text value into a number.
   - Swap the input control to match the new type (numeric input with `%` unit adornment and appropriate validation).
   - Focus the new value field automatically so the manager knows they need to re-enter it, and cache the previous operator/value briefly in client state so switching back accidentally (or clicking Undo) restores it. If the user had typed a custom value, show a subtle inline note (*"Value cleared for Unit margin %"*).

6. **Rendering the live plain-language summary with a blank or invalid clause**
   - Never drop the incomplete clause (that would silently misrepresent the rule as broader/narrower) and never crash the summary renderer.
   - Render the incomplete clause inline with a clearly styled **placeholder token**—e.g., *"Unit margin % is greater than `[missing value]`"* or *"Unit margin % `[invalid number: \"abc\"]`"*—highlighted in amber/red and ideally clickable to jump focus straight to that row.
   - Keep the rest of the summary readable with a top-level status indicator (*"Draft — 1 incomplete condition"*), and disable **Save/Publish** (while optionally allowing **Save as draft**) until every clause validates.
