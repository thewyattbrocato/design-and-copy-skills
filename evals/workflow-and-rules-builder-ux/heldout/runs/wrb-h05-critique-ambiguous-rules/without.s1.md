This editor has two **silent correctness bugs** (users can save a rule that targets the wrong audience without noticing) and three **usability/recovery defects** (input friction, unreadable structure, dead-end validation).

Using your example rule:
`[Region] [equals] [EMEA] (AND) [Spend] [>] [5000] (OR) [VIP] [equals] [true] (AND) [Last Login] [>] [30 days]`

---

### 1. Flat Per-Row Combinators + No Grouping → Precedence Ambiguity *(Critical)*

**What’s broken**
- Mixing `AND` and `OR` between flat sibling rows has no single obvious interpretation:
  - **SQL / standard precedence (`AND` before `OR`):** `(Region = EMEA AND Spend > 5000) OR (VIP = true AND Last Login > 30 days)` — includes non-EMEA VIPs and ignores `Last Login` for EMEA big spenders.
  - **Left-to-right chaining:** `(((Region = EMEA AND Spend > 5000) OR VIP = true) AND Last Login > 30 days)` — excludes EMEA big spenders who logged in yesterday.
  - **Common human intent:** `Region = EMEA AND (Spend > 5000 OR VIP = true) AND Last Login > 30 days`.
- Toggling a single dropdown in the middle silently re-groups unrelated rows if the backend uses standard precedence.
- With no indentation, background tints, or group boundaries, users cannot tell which conditions scope together.

**Specific changes**
- **Switch to a group-level AST (`Match ALL / ANY`):** Every group owns **one** combinator applied to all its direct children. Remove independent per-row combinator dropdowns.
  - Optional: support `NONE` (or a `Not` toggle on a group) if exclusions are needed.
  - If you still render `AND`/`OR` pills between sibling rows for scannability, make them **read-only labels** driven by the group header (or changing any pill updates every sibling pill in that group together, never just one row).
- **Visual hierarchy (instead of raw editable parentheses):**
  - Alternating subtle card backgrounds per nesting level (e.g., canvas → light surface → white inset).
  - Left vertical connector rail per group with consistent `24px–32px` indentation.
  - Explicit group controls: `+ Add rule`, `+ Add group`, drag-and-drop between groups, plus keyboard-accessible Move Up/Down and Wrap in Group / Ungroup actions.
- **Guardrails:**
  - Cap nesting depth at 2–3 levels (with an explanatory tooltip) so queries stay readable and performant.
  - Auto-unwrap single-child groups (or offer one-click flatten) when deleting leaves only one row in a subgroup.
  - Hide the group combinator selector until a group contains ≥2 items.
- **Legacy migration:** Convert existing flat rules deterministically using the **exact precedence the backend currently executes**, so live audience membership never shifts silently. Show a one-time notice (*"Grouped to match how this rule currently evaluates"*).

**Example redesigned layout (Interpretation C — likely intent):**
```text
┌─ Match [ALL ▾] of the following ─────────────────────────────────────────┐
│  ┃  1. [Region ▾]      [is any of ▾]  [EMEA ×]                           │
│  ┃                                                                       │
│  ┃  ┌─ Match [ANY ▾] of the following ────────────────────────────────┐  │
│  ┃  │  2. [Spend ▾]    [is greater than ▾]  [$ 5,000] USD (lifetime)  │  │
│  ┃  │  3. [VIP ▾]      [is ▾]               (•) Yes   ( ) No          │  │
│  ┃  └───────────────────────────────── [+ Add rule] [+ Add group] ────┘  │
│  ┃                                                                       │
│  ┃  4. [Last Login ▾]  [is more than ▾]     [30] [days ▾] ago            │
└─────────────────────────────────────── [+ Add rule] [+ Add group] ───────┘
```
*(If SQL precedence was actually intended, rows 1–2 sit in an `ALL` subgroup, rows 3–4 sit in a second `ALL` subgroup, and the outer group is `ANY`.)*

---

### 2. Plain Text Inputs for Every Value → Data Errors & Operator Inversion *(Critical)*

**What’s broken**
- Free text accepts invalid formats (`emea`, `EMEA `, `$5,000`, `5k`, `YES`, `30d`, `last month`), risks string vs. numeric comparison (`"900" > "5000"`), and forces users to guess internal serialization (`true` vs `True` vs `1`).
- **`[Last Login] [>] [30 days]` is a classic inversion bug:** does `>` mean **more than 30 days ago** (churn-risk/inactive) or **more recent than 30 days ago** (active)? Users routinely flip this and send win-back emails to active users or vice versa.
- **`[Spend] [>] [5000]` hides units and scope:** currency (`USD` vs `EUR`, especially next to `EMEA`), inclusive vs. exclusive (`>` vs `>=`), and time window (lifetime vs. trailing 12 months).

**Specific changes — drive both operators and input controls from field metadata:**

| Field Type | Example | Allowed Operators | Recommended Value Control | Validation / Normalization |
| :--- | :--- | :--- | :--- | :--- |
| **Enum / Categorical** | `Region` | `is`, `is not`, `is any of`, `is none of`, `is set`, `is not set` | Searchable single/multi-select combobox (token chips) backed by canonical values | No free text; disallow unknown values; show display label + key if helpful |
| **Numeric / Currency** | `Spend` | `=`, `≠`, `>`, `≥`, `<`, `≤`, `is between`, `is set`, `is not set` | Numeric input with explicit currency badge (e.g., `USD`), plus metric window label (e.g., `lifetime` / `last 12 mo`) | Strip pasted commas/`$`; reject non-numeric text and invalid negatives; clarify decimal/rounding rules |
| **Boolean** | `VIP` | `is` (drop redundant `equals` text box) | Segmented toggle (`True` / `False`, or domain-phrased `Yes` / `No`) or single binary dropdown | Impossible to mistype; always defaults to a valid choice |
| **Date / Timestamp** | `Last Login` | **Relative:** `is more than [N] [unit] ago`, `is within the last [N] [unit]`, `is exactly [N] [unit] ago`<br>**Absolute:** `before`, `after`, `on`, `between`<br>**Null:** `has never occurred` / `is not set` | Mode switch (`Relative` / `Absolute`); relative uses integer stepper + unit dropdown (`hours`, `days`, `weeks`, `months`); absolute uses date picker | **Never render `>` / `<` for relative dates.** Always show timezone (e.g., `UTC`) and rolling-window vs. calendar-day basis |

**Field-switch behavior:** When a user changes a row's field (e.g., `Spend` → `Region`), reset incompatible operators/values and select a sensible default operator for the new type. Preserve the value only when the data types match.

---

### 3. No Human-Readable Preview Sentence → Blind Saves *(High)*

**What’s broken**
- Users have to mentally compile nested rules, combinators, and date math to verify who gets targeted.

**Specific changes**
- **Pinned, deterministic plain-English summary** (generated directly from the rule AST—never free-form or LLM-written, so it cannot drift from evaluation):
  - Bold field names, values, and combinator keywords (`ALL`, `ANY`, `and`, `or`).
  - Use indented clauses when depth > 1 or > 3 rules instead of a single run-on sentence.
  - **Resolve relative dates inline** so inversions jump out immediately.
  - Example:
    > Matches users where:
    > - **Region** is **EMEA**, **and**
    > - (**Spend** is greater than **$5,000 USD** *lifetime* **or** **VIP** is **Yes**), **and**
    > - **Last Login** was **more than 30 days ago** *(before Nov 28, 2026 UTC)*.
- **Optional power-user toggle:** Plain English (default) / Read-only boolean expression (`region IN ("EMEA") AND (spend > 5000 OR vip = true) AND last_login < now - 30d`).
- **Incomplete state:** Highlight missing clauses inline in amber (e.g., *"[missing value for Row 3]"*) and mark any audience estimate as stale/unavailable rather than computing a misleading partial match.
- **Estimated audience count & sanity alerts:** Show debounced live match count (e.g., `~1,420 of 48,300 users (2.9%)`) plus non-blocking warnings when a rule matches **0%** (likely contradiction/inversion) or **100%** (likely missing filter).

---

### 4. Permanently Disabled `Save Rule` Without Inline Explanation *(High)*

**What’s broken**
- A disabled CTA gives no reason, no pointer to which row failed, and is typically skipped in keyboard tab order / invisible to screen-reader users hunting for the error.

**Specific changes**
- **Make `Save Rule` clickable** (either standard enabled submit that validates on click, or `aria-disabled="true"` with a click handler) instead of silently disabling it.
- **Timing rule to avoid nagging:** Do **not** show red errors the instant a user clicks `+ Add rule`. Validate a row on **blur after interaction** or on **Save click**.
- **On invalid Save attempt:**
  1. Show an inline error under **every** incomplete/invalid row with icon + border + specific copy (e.g., *"Select at least one Region"*, *"Enter a dollar amount for Spend"*, *"Enter a whole number of days for Last Login"* — never just *"Required"*).
  2. Display a summary alert adjacent to `Save Rule` with jump links: *"2 rules are incomplete — [Row 2: Spend] · [Row 4: Last Login]"*.
  3. Smooth-scroll and move keyboard focus to the first failing control.
  4. Wire `aria-invalid="true"` + `aria-describedby` on each failing input and `role="alert"` / `aria-live="polite"` on the summary banner. Do not rely on color alone.
- **Add `Save as Draft`:** Let users save incomplete work-in-progress rules without losing state, while keeping **Publish / Activate** blocked until all validation passes.

---

### 5. Secondary Edge Cases to Cover

- **Null / missing value semantics:** Specify whether `Region is not EMEA` includes users whose `Region` is empty/null, and expose explicit `is set` / `is not set` (and `never logged in`) operators.
- **Contradiction & redundancy lints:** Show non-blocking inline warnings for impossible combos on single-value fields (e.g., `Region is EMEA AND Region is APAC`) or redundant bounds (`Spend > 5000 AND Spend > 1000`).
- **Safe editing:** Keep persistent row numbers (matching validation jump links), one-click duplicate, delete with an **Undo** toast, and an unsaved-changes guard when leaving the editor.

---

### Prioritized Rollout

| Priority | Change | Primary Risk Mitigated |
| :--- | :--- | :--- |
| **P0** | Typed inputs + relative-date phrasing (no `>`/`<` on durations) + currency/window labels | Silent date inversion, type bugs, typos |
| **P0** | Group-based `ALL`/`ANY` AST + legacy migration preserving current precedence | Silent audience mismatch from flat `AND`/`OR` |
| **P1** | Deterministic plain-English preview with resolved absolute dates | Undetected logic errors before launch |
| **P1** | Clickable `Save Rule` validation + per-row messages + summary jump links + `aria-*` wiring | Dead-end UX & accessibility failure |
| **P2** | Live match count (`0%`/`100%` alerts), `Save as Draft`, null-semantics clarity, contradiction lints | Operational confidence & large-rule ergonomics |
