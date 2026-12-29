Here is a concise guide for handling each edge case so the builder stays predictable and readable for non-technical users:

### 1. Deleting the last rule inside a nested subgroup
- **Auto-remove empty subgroups immediately**—empty groups add clutter and ambiguous logic (`true`/`false` edge cases). Pair the removal with an **Undo** toast.
- **At the root level**, deleting the last rule should reset to either a blank starter row or an explicit empty state (e.g., *"No filters — matches all records"*), never a dead-end empty screen.
- **Single-child cleanup:** If deleting a rule leaves a subgroup with only one rule, leave it intact while the user is actively editing (so they can add a replacement), or auto-flatten it on save—just keep the behavior consistent.

### 2. Removing a subgroup while keeping its rules
- Provide two clearly labeled actions in the group menu: **Ungroup (keep rules)** and **Delete group and rules**.
- **Ungroup** splices the subgroup's rules directly into its parent at the same position, adopting the parent's `AND`/`OR` logic.
- **Flag logic shifts:** If the subgroup's operator differed from its parent (e.g., an `OR` group inside an `AND` group), show a toast warning that precedence changed alongside **Undo** (e.g., *"Moved 3 rules into the outer AND group — logic may have changed"*).
- **Guard negated groups:** Don't silently unwrap a `NONE` / `NOT` group, as that inverts every rule inside it; require a quick confirmation explaining the inversion or convert its rules explicitly.

### 3. Maximum nesting depth
- Cap nesting at **2 levels** by default (root group + one level of subgroups) or **3 levels** at most if ops workflows regularly need exceptions inside exceptions. Anything deeper is hard for non-technical readers to audit.
- **Disable rather than hide** the **"Add group"** control at max depth, with a plain-language tooltip explaining why (e.g., *"Max 3 levels reached — split into a separate rule or saved view"*).
- Pair the cap with alternating subtle card shading and connector labels (`AND` / `OR`) so hierarchy reads at a glance, and enforce the same depth limit on API/import validation.

### 4. Supporting negation (`NOT` / `NONE`)
- **Prefer negative field operators first** (`is not`, `does not contain`, `is not one of`)—they avoid forcing users to reason about De Morgan's Law.
- For group-level negation, skip raw `NOT(...)` wrappers and expose plain-English group modes in one dropdown:
  - **All of** (`AND`)
  - **Any of** (`OR`)
  - **None of** (`NOT (A OR B)` — usually the only negative group mode ops managers actually need)
  - *(Optional)* **Not all of** (`NOT (A AND B)`) only if real use cases demand it.
- Visually distinguish negated groups (e.g., a subtle warning/accent border and bold **None of** badge) so negation can't be overlooked when scanning.

### 5. Switching a rule's field from text to date with an existing value
- **Never carry over incompatible operators or values** (e.g., `contains` + `"Acme"` on a date field).
- On type mismatch, immediately switch the operator to the default date operator (e.g., `is on` or `is after`), swap in the date picker, clear the value, and show a subtle inline message or toast with **Undo** (*"Cleared text value because Signup date expects a date"*).
- **Preserve a per-session draft** keyed by field type (or previous field) so if the user misclicked and switches right back to `Customer name`, their operator and `"Acme"` value reappear.
- *(Only preserve values when types are compatible—e.g., text → text, or single-select → multi-select by wrapping the value in a list.)*

### 6. Plain-language summary when a rule is incomplete or invalid
- **Never blank out or hide the whole summary**, and **never silently omit** the broken rule (omitting it hides the fact that the filter is incomplete and misrepresents its final scope).
- Render all valid clauses normally and insert an inline, highlighted placeholder at the exact spot of the problem, preserving surrounding `AND`/`OR` connectors:
  - *e.g., `Customer name contains "Acme" AND [pick a Signup date] AND Status is Active`*
  - For invalid values, explain briefly inside the chip (e.g., `[end date must be after start date]`).
- Make each placeholder **clickable** to jump straight to that row, display a summary-level status badge (*"1 rule needs attention"*), and block Publish/Apply (allowing **Save as Draft** if supported) until resolved.
