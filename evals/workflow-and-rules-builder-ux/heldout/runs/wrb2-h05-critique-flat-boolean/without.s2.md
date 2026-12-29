This spec should **not ship as written**. As designed, it allows adjusters to publish valid-looking policies that silently misroute claims—most severely because mixed flat operators have ambiguous precedence, free-text inputs bypass exact matching, and the UI hides both what a rule means and why publishing is blocked.

---

### 1. Flat list with mixed operators + no grouping/parentheses
*(Combines spec items 1 and 3, since they share one root cause.)*

**Why it breaks**  
The sample rule has **three plausible interpretations** that route very different claims:

| Evaluation model | Actual grouping | Sample claim impact |
|---|---|---|
| **Standard precedence (`AND` > `OR`)** | `((State = TX) AND (Amount ≥ $8,500)) OR ((Prior ≥ 3) AND (Active = Yes))` | An **inactive** TX policy with a $9,000 claim **matches**; an active CA policy with 3 prior claims **matches**. |
| **Left-to-right** | `(((State = TX) AND (Amount ≥ $8,500)) OR (Prior ≥ 3)) AND (Active = Yes)` | An inactive TX policy is excluded, but an active CA policy with 3 prior claims still **matches**. |
| **Likely adjuster intent** | `(Active = Yes) AND (State = TX) AND ((Amount ≥ $8,500) OR (Prior ≥ 3))` | Only active TX claims meeting either threshold match. |

Independent operator dropdowns between flat rows guarantee silent mismatches between what an adjuster thinks they wrote and how the engine evaluates it.

**Concrete changes**
- **Remove per-row operator dropdowns** and replace them with **nested condition-group containers**, each with a single header selector: `Match ALL of the following (AND)` or `Match ANY of the following (OR)`.
- **Visualize scope structurally**: indent child rows/groups inside bordered cards with a left vertical rail, subtle depth shading, and explicit `AND` / `OR` pills on the rail between siblings (read-only mirrors of the group header, never independently editable).
- **Cap nesting depth** (recommend **max 2 levels** by default, hard cap of **3**). For example, an outer `ALL` containing `ANY` subgroups handles the vast majority of routing logic without creating unreadable trees.
- **Model as a typed AST, not a flat token list**, and reject flat mixed-operator arrays at API validation time:
  ```json
  {
    "type": "group",
    "operator": "AND",
    "children": [
      { "field": "policy_active", "operator": "is_true" },
      { "field": "state", "operator": "eq", "value": "TX" },
      {
        "type": "group",
        "operator": "OR",
        "children": [
          { "field": "claim_amount_cents", "operator": "gte", "value": 850000 },
          { "field": "prior_claims_count", "operator": "gte", "value": 3 }
        ]
      }
    ]
  }
  ```
- **Provide safe editing actions**: `Add condition`, `Add group`, duplicate, remove, and drag/move-to-group. Enforce clean edge-case behavior:
  - Deleting down to an empty policy or empty group must **never** silently evaluate to "match all claims" (require an explicit `Route all claims (catch-all)` toggle for that).
  - Prompt to unwrap or delete a group reduced to 1 child to keep rules tidy.
  - If legacy flat rules exist, force the author to pick the intended grouping via a migration dialog before re-publishing rather than silently guessing precedence.

---

### 2. Plain free-text inputs for every value

**Why it breaks**  
Free text produces silent false negatives and type bugs:
- `State`: `Texas`, `tx`, `TX `, or `XX` fail exact equality against `TX`.
- `Claim amount`: `$8,500`, `8.5k`, or non-numeric text break parsing; if compared as strings, `"900" >= "8500"` evaluates `true` lexicographically.
- `Prior claims`: decimals (`2.5`), negatives (`-1`), or words (`three`) corrupt counts.
- `Policy active`: `yes`, `Yes`, `Y`, `true`, `1`, and `active` cause mismatches.

**Concrete changes**  
Replace free-text fields with **schema-driven, type-coupled controls** and restrict operators to those valid for each field type:

| Field | Control | Valid operators | Stored canonical format & guardrails |
|---|---|---|---|
| `State` (enum) | Searchable select showing `TX — Texas` (multi-select chip input for `is one of` / `is not one of`) | `is`, `is not`, `is one of`, `is not one of`, `is missing` | Canonical 2-letter USPS code (`"TX"`). Support pasted comma-separated codes with per-token error highlighting for unknown codes. |
| `Claim amount` (currency) | Numeric input with fixed `$` prefix; `min`–`max` paired inputs for `between` | `=`, `≠`, `>`, `≥`, `<`, `≤`, `between`, `is missing` | Integer cents (`850000`) or fixed-precision decimal—never floats or strings. Strip `$`, commas, and whitespace safely on blur; reject non-numeric input and negatives unless explicitly permitted; validate `min ≤ max`. |
| `Prior claims` (integer) | Integer input (`inputmode="numeric"`, `min="0"`, `step="1"`) | `=`, `≠`, `>`, `≥`, `<`, `≤`, `between`, `is missing` | Non-negative integer (`3`). Display lookback scope in field metadata (e.g., *Last 36 months*). |
| `Policy active` (boolean) | Unary operator (no value input) **or** constrained toggle (`Yes` / `No`) | `is active` / `is inactive` *(preferred)*, or `is` `[Yes ▾]` | Boolean (`true` / `false`). Eliminates invalid states completely. |

Also define **field-change behavior**: switching a row's field (e.g., `State` → `Claim amount`) must reset incompatible operators and clear the old value with a subtle inline note (never leave `"TX"` inside a numeric field).

---

### 3. No live plain-language summary

**Why it breaks**  
Without a human-readable readout, neither the adjuster nor a reviewer/auditor can verify intent at a glance—especially after editing or reviewing nested groups.

**Concrete changes**
- Add a **sticky, read-only summary panel** (right rail on wide viewports, collapsible pinned bar on narrow screens) rendered **deterministically from the same AST** executed by the backend engine (single source of truth—no separate formatting logic that can drift).
- **Use structured, indented phrasing rather than a run-on English sentence** (prose can reintroduce `A and B or C` ambiguity):
  ```text
  Routes matching claims to: [Selected Queue]

  Match ALL of:
    • Policy active is active
    • State is TX (Texas)
    • Match ANY of:
        • Claim amount is ≥ $8,500.00
        • Prior claims (last 36 mo) is ≥ 3
  ```
- **Render incomplete rows inline as warning tokens** (e.g., `Claim amount is ≥ [missing value]`) instead of omitting them or printing broken grammar.
- **Cross-highlight builder and summary**: hovering or clicking a line in the summary highlights and scrolls to the corresponding row/group in the editor.
- **Add advisory logic checks** (non-blocking warnings where legal, blocking where impossible):
  - Contradictions / dead branches: `State is TX AND State is CA`, `Amount ≥ $10,000 AND Amount < $5,000`.
  - Redundant clauses: `Amount ≥ $8,500 AND Amount ≥ $5,000`.
  - High-risk omission callout: flag if an `OR` branch bypasses `Policy active is active` (e.g., *"Can match inactive policies"*).

---

### 4. Silently disabled `Publish Policy` button

**Why it breaks**  
A disabled button with no explanation forces users to scan the whole form (including scrolled-off or collapsed groups) for blank fields, prevents keyboard focus, and exposes nothing to screen readers.

**Concrete changes**
- **Separate `Save Draft` from `Publish Policy`**: always allow saving incomplete work as a draft so adjusters never lose progress.
- **Keep `Publish Policy` clickable** (instead of native `disabled`) and validate on click—plus validate individual fields gently on blur (not on untouched brand-new rows) and clear errors immediately as the user fixes them.
- **On invalid publish attempt**:
  1. Auto-expand any collapsed groups containing errors.
  2. Display a **validation summary bar** above the footer with issue count and clickable jump-links (e.g., *"2 issues block publishing: Group 1, Row 2 missing Claim amount · Group 2 has no conditions"*).
  3. Mark each offending row with an error border, icon (never color alone), and specific message tied to the input via `aria-invalid="true"` and `aria-describedby`.
  4. Scroll to and focus the first invalid control, announcing the error count in an `aria-live="polite"` region.
- **Validate beyond blank values**: check empty groups, invalid ranges (`min > max`), invalid enum codes, missing policy name / target routing queue, and impossible contradictions.
- **Require a publish confirmation modal** showing the final structured summary and (when editing an existing rule) a **diff against the currently live version**.

---

### Suggested editor layout

```text
┌─────────────────────────────────────────────┬──────────────────────────────┐
│ Rule builder                                │ Live summary (read-only)     │
│                                             │                              │
│ Match [ALL ▾] of the following:             │ Routes to: Senior Review     │
│ │ • [Policy active ▾] [is active ▾]    [×]  │                              │
│ │  AND                                      │ Match ALL of:                │
│ │ • [State ▾] [is ▾] [TX — Texas ▾]    [×]  │  • Policy active is active   │
│ │  AND                                      │  • State is TX (Texas)       │
│ │ ┌ Match [ANY ▾] of the following:    [×]  │  • Match ANY of:             │
│ │ │ • [Claim amount ▾] [≥ ▾] [$ 8,500] [×]  │     • Claim amount ≥ $8,500  │
│ │ │    OR                                   │     • Prior claims ≥ 3       │
│ │ │ • [Prior claims ▾] [≥ ▾] [   ]     [×]  │       ⚠ missing value        │
│ │ │   ⚠ Enter a whole number (≥ 0)          │                              │
│ │ └ [+ Add condition]                       │                              │
│ [+ Add condition]  [+ Add group]            │                              │
├─────────────────────────────────────────────┴──────────────────────────────┤
│ ⚠ 1 issue blocks publishing: [Jump to Prior claims (missing value)]        │
│                                         [Save Draft]  [Publish Policy]     │
└────────────────────────────────────────────────────────────────────────────┘
```

---

### Priority & open spec questions

**P0 — Required before launch**
- Nested `ALL`/`ANY` group containers (max depth 2–3) backed by a typed AST and API rejection of flat mixed operators.
- Typed, operator-aware controls for enum, currency, integer, and boolean fields + field-change reset.
- Deterministic structured live summary rendered from the same AST.
- Draft saving + clickable `Publish Policy` with validation summary bar, inline row errors, focus jump, and WCAG semantics (`role="group"` with labels, `aria-invalid`, `aria-describedby`, `aria-live`).

**P1 — High-value follow-ons**
- Dry-run / impact preview (*"Matches 142 of the last 10,000 claims (1.4%)"*) before publishing.
- Contradiction/redundancy detection and unguarded-branch warnings (e.g., inactive-policy match alert).
- Rule version history, publish diff, and audit trail (essential for regulated claims workflows).

**Open questions to resolve in the spec before engineering starts**
1. **Missing claim data at intake**: If `Claim amount` or `State` is null/pending, does the condition evaluate `false`, or route to a dedicated fallback queue?
2. **`Prior claims` definition**: What lookback window and claim statuses count (e.g., paid only vs. opened/denied, last 36 months vs. lifetime)?
3. **Currency & amount basis**: Always USD, and is `Claim amount` claimed, reserved, paid, or net of deductible?
4. **Cross-policy ordering**: When two published policies both match a claim, does priority order, first-match-wins, or specificity decide the target queue?
