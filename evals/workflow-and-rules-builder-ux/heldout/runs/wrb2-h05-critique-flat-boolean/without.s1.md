This spec has one critical correctness flaw—**ambiguous boolean precedence**—compounded by untyped inputs, no visual grouping, no feedback loop to catch logic errors, and a dead-end publish flow. In claims auto-routing, those gaps directly translate to misrouted payouts, missed escalations, and audit risk.

---

### 1. Flat list with independent `AND` / `OR` dropdowns
**Why it's broken:** Mixing `AND` and `OR` between adjacent rows creates silent precedence ambiguity. Using the spec's own example:

```text
[State] [is] [TX] (AND) [Claim amount] [>=] [8500] (OR) [Prior claims] [>=] [3] (AND) [Policy active] [is] [yes]
```

- **Standard precedence (`AND` before `OR`):** `(TX AND >= 8500) OR (Prior claims >= 3 AND Policy active = yes)` → an **inactive** $9,000 TX claim **matches**.
- **Left-to-right:** `(((TX AND >= 8500) OR Prior claims >= 3) AND Policy active = yes)` → that same inactive $9,000 TX claim **does not match**.

**Concrete changes:**
- **Replace per-row operator dropdowns with group-level combinators.** Each group owns a single toggle (`Match ALL` / `AND` vs. `Match ANY` / `OR`) that applies to all direct children inside it.
- **Store an explicit tree (AST), never a flat list.** Bound nesting to **2 levels** (root group + nested subgroups) so rules stay readable for adjusters and auditable for compliance while covering almost all real routing logic.
- **Support negative multi-value operators (`is not`, `is none of`)** on rows instead of relying on adjusters to construct negated groups (`NOT (...)`).
- **Handle legacy flat policies explicitly.** If existing rules use flat chains, migrate them by rendering the engine's actual parsed precedence in a warning banner rather than silently changing routing behavior.

```json
{
  "combinator": "AND",
  "children": [
    { "field": "policy_active", "op": "eq", "value": true },
    {
      "combinator": "OR",
      "children": [
        {
          "combinator": "AND",
          "children": [
            { "field": "state", "op": "eq", "value": "TX" },
            { "field": "claim_amount", "op": "gte", "value": 850000 }
          ]
        },
        { "field": "prior_claims", "op": "gte", "value": 3 }
      ]
    }
  ]
}
```
*(Monetary values stored in minor units/cents or canonical decimal strings to avoid floating-point errors.)*

---

### 2. Plain free-text inputs for every value
**Why it's broken:** Adjusters can enter `tx`, `Texas`, `TX `, `$8,500`, `8.5k`, `True`, or `Y`—producing silent non-matches, type-coercion bugs, and nonsensical pairings like `Policy active >= yes`.

**Concrete changes:** Drive both the **operator list** and **value control** from a central field-schema registry, and enforce the same schema server-side (so imports/APIs cannot bypass UI checks):

| Field type | Example | Control & stored value | Allowed operators |
| --- | --- | --- | --- |
| **Enum / picklist** | `State` | Searchable select / multi-select showing `Texas (TX)`, storing canonical code `TX` | `is`, `is not`, `is one of`, `is none of` |
| **Currency** | `Claim amount` | Numeric input with `$` prefix & locale formatting; strips pasted `$`/`,` safely; stores cents/decimal | `=`, `!=`, `>`, `>=`, `<`, `<=`, `between` |
| **Integer count** | `Prior claims` | Integer input (`min: 0`, `step: 1`), rejects decimals & negatives | `=`, `!=`, `>`, `>=`, `<`, `<=`, `between` |
| **Boolean** | `Policy active` | Segmented toggle (`Yes` / `No` or `Active` / `Inactive`), storing `true` / `false` | `is` (or simplify directly to `is Active` / `is Inactive`) |
| **Date / timestamp** *(if added later)* | `Loss date` | Date picker or relative window (e.g., `within last 30 days`) with explicit timezone | `before`, `after`, `between`, `within last` |

Additional rules:
- **Reset incompatible operators/values on field change** (and prompt before clearing a non-empty value if the new field has a different type).
- **Expose `is empty` / `is not empty`** where fields can be missing on FNOL intake.
- **Flag deprecated enum values** (e.g., if a state/territory or legacy product code is retired) without silently erasing them.

---

### 3. No indentation, group containers, or visual parentheses
**Why it's broken:** Even with a proper tree data model, flat rows hide scope so reviewers cannot scan which conditions belong together.

**Concrete changes:**
- **Render every group as a bordered container** with a subtle background tint alternating by depth, **24px left indentation per level**, and a **vertical connector rail** linking sibling rows.
- **Place the combinator pill once at the group header** (e.g., `Match ALL of the following`), not repeated between every row.
- **Add explicit structural actions:** `+ Add condition`, `+ Add group` (disabled or capped at depth 2 with a short tooltip explaining why), duplicate/remove group, collapse/expand on groups, and move/reorder controls (drag-and-drop plus keyboard alternatives).
- **Auto-unwrap degenerate groups:** If deleting a row leaves a single-item nested group, unwrap or notify the user instead of leaving empty or redundant wrapper shells.
- **Encode hierarchy for accessibility and read-only review:** Wrap each group in `<fieldset>`/`<legend>` or `role="group"` with `aria-label` (e.g., `"Match ANY of 2 conditions"`), never relying on shading alone. Reuse the same indented layout in read-only, diff, and audit views—with an optional parenthesized expression toggle for QA.

Proposed layout:

```text
┌─ Policy Conditions ───────────────────────────────────────────┐  ┌─ Live Summary ──────────────────┐
│ Match [ ALL v ] of the following:                              │  │ Route claim when:               │
│ │  [Policy active] [is] ( • Yes  ○ No )              [x]       │  │ • Policy active is Yes, AND     │
│ │  ┌─ Match [ ANY v ] of the following: ───────────────┐       │  │ • Either of these is true:      │
│ │  │  ┌─ Match [ ALL v ] of the following: ─────────┐  │       │  │   – State is Texas (TX) AND     │
│ │  │  │  [State v] [is v] [Texas (TX) v]       [x]  │  │       │  │     Claim amount is ≥ $8,500.00 │
│ │  │  │  [Claim amount v] [>= v] [$ 8,500.00]  [x]  │  │       │  │   – OR Prior claims is ≥ 3      │
│ │  │  └─────────────────────────────────────────────┘  │       │  │                                 │
│ │  │  [Prior claims v] [>= v] [ 3 ]               [x]  │       │  │ Destination: SIU Triage Queue   │
│ │  │  [+ Add condition]  [+ Add group]                 │       │  │ Est. match: 142 / 12,400 (30d)  │
│ │  └───────────────────────────────────────────────────┘       │  │ [Test sample claim]             │
│ [+ Add condition]  [+ Add group]                               │  │ [View parenthesized expression] │
└────────────────────────────────────────────────────────────────┘  └─────────────────────────────────┘
```

---

### 4. No live plain-language summary
**Why it's broken:** Adjusters reason in natural-language claims rules, not AST nodes. Without a real-time translation, subtle bugs (`>` vs. `>=`, wrong combinator, impossible criteria) make it to production unnoticed.

**Concrete changes:**
- **Add a persistent live summary panel** (right rail on desktop, collapsible bar on narrow viewports) generated directly from the **same canonical AST** executed by the routing engine—never from a separate string template that can drift.
- **Format as indented bullets, not one run-on sentence.** Bold field labels and canonical display values (`Texas (TX)`, `$8,500.00`, `at least 3`). Render incomplete rows visibly as inline placeholders (e.g., `[missing Claim amount]`) rather than omitting them.
- **Include the routing outcome** (target queue/tier) in the summary so rule criteria and action are verified together.
- **Surface non-blocking logic warnings** automatically:
  - Contradictions / unreachable rules (`State is TX AND State is CA`, `Claim amount >= 10000 AND Claim amount < 5000`).
  - Redundancies / tautologies (duplicate rows, `Prior claims >= 0`).
  - High-risk broad rules (e.g., an `OR` branch not gated by `Policy active = Yes`, or a rule matching > X% of recent volume).
- **Add verification tools (high leverage for claims):**
  - Optional toggle showing the exact parenthesized boolean expression (`(policy_active == true) AND ((state == "TX" AND claim_amount >= 8500) OR prior_claims >= 3)`).
  - **Quick sample-claim tester** displaying per-row pass/fail indicators and final verdict.
  - **Historical dry-run count** against recent claims (e.g., last 30 days) with anonymized sample matches.

---

### 5. Silently disabled `Publish Policy` button
**Why it's broken:** A silently disabled button hides *which* rows are incomplete, forces adjusters to hunt through scrolled or collapsed groups, and can be skipped entirely by keyboard/screen-reader users.

**Concrete changes:**
- **Keep `Publish Policy` clickable and validate on click** (or, if disabled is required by your design system, use `aria-disabled="true"` so it stays focusable alongside a visible reason right next to it).
- **Separate `Save Draft` from `Publish Policy`** so adjusters can save incomplete work-in-progress rules without losing state.
- **Add inline field-level errors** (error border, icon, specific message bound via `aria-invalid="true"` and `aria-describedby`, e.g., `"Enter a claim amount of $0 or more"` or `"Select at least one state"`). Trigger errors on blur, edit-clear, or publish attempt—not immediately when a fresh empty row is inserted.
- **Show a clickable error summary banner (`role="alert"`)** when publish fails, e.g., *"2 conditions need attention: Group 2 → Row 1 (State is required), Row 4 (Choose Yes or No)"*. Clicking an item **expands any collapsed parent group**, scrolls the row into view, and **focuses the offending input**.
- **Badge incomplete collapsed groups** and show a compact readiness status near the publish action (e.g., `3 of 4 conditions complete`).
- **Require a quick confirm step before going live** showing the plain-language summary, version diff against the currently active policy, and estimated match volume.

---

### Additional spec gaps worth defining before build
1. **Missing / `null` field semantics:** FNOL claims routinely arrive with missing values. Define explicitly whether `null` evaluates to `false`, triggers a fallback/exception queue, or matches negative operators like `is not TX`.
2. **Cross-policy precedence:** Define what happens when two policies match the same claim (explicit priority order, first-match-wins vs. multi-route, and a default fallback queue).
3. **Empty / catch-all rule guardrail:** Block publishing a policy with zero conditions (or require explicit confirmation for a catch-all rule).
4. **Versioning, audit log, and rollback:** Track author, effective timestamp, structured version diff, and one-click rollback for regulatory/claims auditability.
