### Executive Summary

As designed, this editor creates a high risk of **silent audience mis-targeting**: flat mixed `AND`/`OR` rows produce ambiguous precedence, plain-text inputs let typos and ambiguous operators (`Last Login > 30 days`) silently match the wrong cohort, and a permanently disabled `Save Rule` button blocks recovery with zero feedback.

---

### Audit Findings & Specific Changes

#### 1. Linear per-row `AND`/`OR` combinators & missing grouping (`High — Correctness`)
**What's wrong**
- Your example expression has **at least three plausible interpretations** depending on evaluation order:
  - Standard precedence (`AND` before `OR`): `(Region = EMEA AND Spend > 5000) OR (VIP = true AND Last Login > 30 days)`
  - Left-to-right: `(((Region = EMEA AND Spend > 5000) OR VIP = true) AND Last Login > 30 days)`
  - Grouped middle clause: `Region = EMEA AND (Spend > 5000 OR VIP = true) AND Last Login > 30 days`
- Non-technical users frequently read rules top-to-bottom (left-to-right), whereas query engines usually bind `AND` tighter than `OR`. That mismatch can expose or drop entire segments without any visual clue.
- Deleting or reordering a row with a per-row combinator silently alters how neighboring rows combine.

**Recommended changes**
- **Replace per-row combinator dropdowns with group-level operators.** Each group owns one toggle in its header: `Match ALL (AND)` or `Match ANY (OR)` (optionally `Match NONE` if negation is required).
  - Render **read-only connector labels** (`AND` / `OR`) between sibling rows derived from the parent group's toggle.
  - Visually encode hierarchy using **bordered cards**, **subtle alternating background tint per nesting level**, **20–24px indentation**, and a **left-edge vertical rail** connecting siblings.
- **Cap nesting depth** (typically 2–3 levels) with a disabled `+ Add Group` button and explanatory hint at the limit.
  - *Backend constraint note:* If your engine only supports 2-level DNF/CNF (e.g., `OR` of `AND` groups), enforce that exact structure in the UI instead of allowing arbitrary nesting.
- **Group lifecycle & actions:** Provide explicit `+ Add condition`, `+ Add group`, duplicate, delete, and drag-and-drop (or keyboard move-to-group) controls. When a group drops to 0 rows, remove it (or flag it inline); when it drops to 1 row, optionally unwrap it.
- **Legacy migration:** If flat rules already exist in production, convert them explicitly using the **engine's actual current precedence** and show a one-time confirmation banner so saved audiences don't silently shift behavior.

---

#### 2. Plain-text value inputs & ambiguous operators (`High — Correctness`)
**What's wrong**
- Every field in your example breaks with free text:
  - **`Region = EMEA`** (categorical): Typing `emea`, `Europe`, `EU`, or trailing spaces silently matches 0 users.
  - **`Spend > 5000`** (numeric/currency): Users type `$5,000`, `5k`, or non-numeric strings; timeframe (`lifetime` vs. `last 30d`) isn't stated.
  - **`VIP = true`** (boolean): Typing `True`, `yes`, or `1` breaks string-matched booleans.
  - **`Last Login > 30 days`** (date/duration — **critical trap**): Does `>` mean *more recent than 30 days ago* (`timestamp > now - 30d`, active users) or *more than 30 days ago* (`days_since_login > 30`, lapsed users)? Those are **opposite audiences**.

**Recommended changes**
Use a **schema-driven field → operator → input** matrix:

| Field Type | Operators | Value Control | Safeguards |
| --- | --- | --- | --- |
| **Enum / Categorical** (`Region`) | `is`, `is not`, `is any of`, `is none of`, `is unknown` | Searchable dropdown (single) or multi-select tag picker | Show valid values only; normalize/display full names (`EMEA — Europe, Middle East & Africa`) |
| **Number / Currency** (`Spend`) | `=`, `≠`, `>`, `≥`, `<`, `≤`, `between` | Numeric input with currency/unit adornment (`$`) and dual inputs for `between` | Store raw number, format on blur; show timeframe metadata (e.g., `Lifetime spend`) |
| **Boolean** (`VIP`) | `is true`, `is false` (or `is` with toggle) | No text box — segmented toggle or operator-only chip | Eliminate typing `true`/`false` entirely |
| **Date / Timestamp** (`Last Login`) | Relative: `within the last`, `more than ... ago` · Absolute: `before`, `after`, `between` · Null: `has never occurred` | Relative: positive integer + unit select (`hours`, `days`, `weeks`, `months`) · Absolute: date picker | Remove raw `>`/`<` on dates; show resolved example date inline (e.g., `before Nov 28, 2026` as of Dec 28, 2026) |

- **Field-change reconciliation:** When a user switches a row's attribute (e.g., `VIP` → `Spend`), automatically reset or coerce the operator and value to compatible defaults rather than leaving stale `"true"` in a numeric field.
- **Explicit null semantics:** Clarify in helper text whether negative operators like `Region is not EMEA` include users where `Region` is unset/null.

---

#### 3. No human-readable preview sentence (`High — Comprehension`)
**What's wrong**
- Users have no way to verify the evaluated logic without mentally parsing stacked controls and inferring precedence.

**Recommended changes**
- Add a persistent, read-only **Live Summary** panel (pinned above the builder or directly above the action bar) that updates synchronously as rules change:
  - Format values naturally (`$5,000`, `more than 30 days ago`, `is true`), not raw tokens (`5000`, `>`, `true`).
  - Make precedence explicit with bolded combinators and parentheses (or indented bullets for nested trees >2 groups):
    > Matches users where **(Region is EMEA *and* Lifetime Spend is greater than $5,000)** **OR** **(VIP is true *and* Last Login is more than 30 days ago)**.
  - **Partial state:** When a row is incomplete, keep rendering the sentence with an inline warning token (e.g., `[value needed]`) rather than hiding the preview.
  - **Accessibility:** Wrap the summary in a debounced `aria-live="polite"` region so updates are announced without chattering on every keystroke.
- **High-value additions (if backend supports):**
  - Estimated audience size (e.g., `~14,280 matching users`) with warnings for `0` or `100%` match rates.
  - Sample matching users preview (2–3 rows) to sanity-check intent.

---

#### 4. Permanently disabled `Save Rule` with no inline error (`High — Usability & Accessibility`)
**What's wrong**
- A disabled button gives no discovery path (users can't click it to jump to the problem), disappears from keyboard Tab order, and obscures *why* saving is blocked (incomplete field vs. invalid format vs. no changes vs. missing permissions).

**Recommended changes**
- **Keep `Save Rule` clickable for validation errors** (or use `aria-disabled="true"` with a click handler). On click when invalid:
  1. Trigger validation on all incomplete/invalid rows.
  2. Display a concise **error summary banner** near the action bar (`role="alert"`) listing the exact issues with **clickable jump links** that scroll to and focus the offending input:
     - *Example:* `Can't save — 2 conditions need attention: Group 1, Row 2 (Enter a Spend amount) · Group 2, Row 2 (Enter a number of days)`
  3. **Mark each invalid row** with an error border, icon (never color alone), `aria-invalid="true"`, and `aria-describedby` pointing to a specific inline message directly below the control:
     - Blank value → `Enter a Spend amount` / `Select a Region` / `Enter a number of days`
     - Bad range/format → `Enter a number greater than 0` / `Start date must be before end date`
     - Empty group → `Add a condition or remove this group`
  4. **Clear errors on fix:** Remove a field's inline error as soon as it becomes valid (and avoid showing errors on a newly added, untouched row until blur or Save).
- **Reserve disabled state only for non-validation cases:** Clean state (no unsaved changes), in-flight save (`Saving…`), or insufficient permissions (with explanatory helper text).
- **Optional workflow support:** Offer `Save as Draft` if users commonly author large rules incrementally.

---

### Before vs. After (Wireframe)

**Before**
```text
[Region v] [equals v] [EMEA    ] (AND v) [Spend v] [> v] [5000] (OR v) [VIP v] [equals v] [true] (AND v) [Last Login v] [> v] [30 days]
                                                                                              [Save Rule (disabled)]
```

**After**
```text
Summary: Matches users where (Region is EMEA and Lifetime Spend > $5,000)
         OR (VIP is true and Last Login is more than 30 days ago).          ~14,280 matching users

┌ Outer Group: Match [ANY (OR) v] of the following ──────────────────────────────┐
│                                                                                │
│  ┌ Group 1: Match [ALL (AND) v] ──────────────────────────── [Dup] [Delete] ┐  │
│  │  │ [Region v]         [is v]         [EMEA v]                       [×]  │  │
│  │  │   AND                                                                 │  │
│  │  │ [Lifetime Spend v] [> v]          [$ |          ]                [×]  │  │
│  │  │                                   ⚠ Enter a Spend amount              │  │
│  │  └ [+ Add condition]                                                     ┘  │
│                                                                                │
│    OR  (set by Outer Group)                                                    │
│                                                                                │
│  ┌ Group 2: Match [ALL (AND) v] ──────────────────────────── [Dup] [Delete] ┐  │
│  │  │ [VIP v]            [is true v]                                   [×]  │  │
│  │  │   AND                                                                 │  │
│  │  │ [Last Login v]     [more than ... ago v] [30] [days v]           [×]  │  │
│  │  │                    Before Nov 28, 2026                                │  │
│  │  └ [+ Add condition]                                                     ┘  │
│                                                                                │
│  [+ Add condition]   [+ Add group]                                             │
└────────────────────────────────────────────────────────────────────────────────┘

⚠ Can't save — 1 condition needs attention: Group 1, Row 2 (Spend) → Jump
                                           [Cancel]  [Save as Draft]  [Save Rule]
```

*(Also wrap groups in `<fieldset>`/`<legend>`, add screen-reader-only numbered labels like `Group 1, Condition 2 field`, and move focus to the new field selector when adding a row.)*

---

### Recommended Rollout Order

| Priority | Scope |
| --- | --- |
| **P0 — Correctness & unblocking** | Group-level `AND`/`OR` containers (with legacy precedence migration); schema-driven controls + unambiguous relative/absolute date operators; clickable `Save Rule` with inline errors and summary jump links. |
| **P1 — Comprehension & accessibility** | Live human-readable preview sentence (`aria-live="polite"`); `<fieldset>`/`<legend>` semantics, focus management, and keyboard reordering; duplicate/contradiction checks (e.g., `Spend > 5000 AND Spend < 1000`). |
| **P2 — Power-user polish** | Live audience count & sample preview; multi-value paste/CSV for `is any of`; drag-and-drop across groups; `Save as Draft`; undo/redo; unsaved-changes guard. |
