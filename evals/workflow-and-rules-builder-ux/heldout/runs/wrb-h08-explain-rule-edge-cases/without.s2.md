### 1. Deleting the last rule inside a nested subgroup
- **Auto-collapse empty subgroups upward** so users never end up staring at an empty `AND ( )` shell that breaks the query or looks ambiguous. If collapsing empties the parent too, keep collapsing up the chain.
- **Keep the root container intact.** When the very last rule overall is deleted, either show a clean blank starter row or an explicit empty state (e.g., *"No filters — matches all records"* + **Add rule**), depending on whether empty queries are valid.
- **Offer a brief Undo toast** whenever auto-collapse removes a subgroup, in case the user only meant to replace that rule with a different one.

### 2. Removing a subgroup while keeping its rules
- Provide an explicit **Ungroup** action in the group header menu, visually separated from **Delete group and rules**.
- **Promote the subgroup's direct children** into the parent group at the subgroup's exact position.
- **Guard against silent logic flips:**
  - If the subgroup's combinator matches the parent's (e.g., `OR` inside `OR`) or it holds only one rule, ungroup immediately with an **Undo** toast.
  - If the combinator differs (e.g., `A AND (B OR C)`) or the group is negated, ask for a quick confirmation explaining the consequence before proceeding: *"These rules use **Any of (OR)**. Ungrouping changes them to **All of (AND)**."*

### 3. Maximum nesting depth
- **Cap at 3 levels** (root → subgroup → sub-subgroup). That covers the vast majority of real ops rules while avoiding horizontal scrolling and unreadable indentation. Only allow 4 if you have concrete user workflows that require it; never allow unbounded nesting.
- **Disable rather than hide** the **Add group** control once a user hits level 3, with a short tooltip (*"Maximum nesting reached (3 levels)"*) so they understand why they can't nest further instead of thinking the feature disappeared.
- Pair the cap with alternating subtle background tints and vertical guide lines so hierarchy stays readable at a glance.

### 4. Supporting negation (`NOT` / `NONE`)
- Avoid standalone Boolean `NOT` toggles around arbitrary groups—De Morgan's laws trip up non-technical users (confusing `NOT (A AND B)` with `NOT A AND NOT B`).
- Handle negation in two plain-language places:
  - **Rule level:** negative operators directly in the dropdown (`is not`, `does not contain`, `is not one of`, `is empty`).
  - **Group level:** a single 3-option selector on the group header: **All of** (`AND`), **Any of** (`OR`), and **None of** (`NOT (A OR B)` — exclude if any rule inside matches).
- Skip **Not all of** (`NAND`) unless a specific ops use case demands it; it is consistently misread.

### 5. Switching a rule's field across incompatible types (`Customer name` → `Signup date`)
- **Same type** (e.g., text → text): preserve both the operator and the value.
- **Different type** (e.g., text → date): **reset the operator** to the new type's default (e.g., `is on` or `is after`), **clear the value**, and render the date picker—never try to coerce or leave `"Acme"` inside a date field.
- Show a quiet inline note (*"Value cleared because Signup date requires a date"*), focus the new value input, and keep the cleared value briefly in session memory so an immediate **Undo** or switching back to `Customer name` restores it.
- Treat the blank new field as **incomplete** (neutral/amber prompt), not a harsh red error before the user has had a chance to pick a date.

### 6. Rendering the plain-language summary with an incomplete or invalid rule
- **Keep rendering the whole summary** so users don't lose context, and never output broken syntax (`AND ( )`) or raw `null`/`undefined`.
- Substitute **distinct, clickable inline chips** for broken parts—clicking one scrolls to and focuses that rule:
  - Incomplete: *"Customer name contains **\"Acme\"** and Signup date is after **[select a date]**"*
  - Invalid: *"Customer name contains **\"Acme\"** and **[Signup date range is invalid]**"*
- Add a concise status badge nearby (e.g., *"1 rule needs attention"*) and **block Save/Activate** until resolved. Never silently strip incomplete rules on save—dropping a filter can unintentionally widen an operational rule to every record.
