This spec should **not ship as written**. Its most urgent flaw is silent boolean ambiguity—the example rule in the spec itself produces three materially different routing outcomes depending on how operators are grouped.

### Why the flat rule is unsafe (using your example)

Flat rule: `[State] [is] [TX] (AND) [Claim amount] [>=] [8500] (OR) [Prior claims] [>=] [3] (AND) [Policy active] [is] [yes]`

| Interpretation | Effective logic | Claim: TX, $10,000, 0 prior, **inactive** | Claim: **CA**, $500, 4 prior, active |
|---|---|---|---|
| Standard precedence (`AND` before `OR`) | `(TX AND >= 8500) OR (prior >= 3 AND active)` | **Matches** (inactive policy routed) | **Matches** |
| Left-to-right sequential | `(((TX AND >= 8500) OR prior >= 3) AND active)` | No match | **Matches** |
| Common human reading (scoped state + active) | `TX AND (>= 8500 OR prior >= 3) AND active` | No match | No match |

In claims routing, silently matching inactive policies or leaking non-TX claims into a state-specific queue creates financial, compliance, and audit risk.

---

### Concrete Changes by Spec Gap

#### 1. Replace independent row operators with nested `ALL` / `ANY` groups
* **Remove** per-row editable `(AND)` / `(OR)` dropdowns between sibling conditions.
* **Make the boolean operator a property of the group container**, choosing one of:
  * **Match ALL (AND)**
  * **Match ANY (OR)**
* **Read-only connector chips:** Between sibling rows inside a group, display non-interactive connector labels (`AND` or `OR`) inherited from the parent group so adjusters never have to remember which group they're reading.
* **Bound complexity:** Cap nesting depth (e.g., **2 or 3 levels**) and show a clear disabled state with tooltip (`Max 3 nesting levels reached`) when the cap is hit.
* **Add a top-level mandatory scope (recommended):** Consider separating core eligibility gates (e.g., `Policy active`, `State` / jurisdiction) from exception triggers, or surfacing a non-blocking warning whenever a routing branch can match inactive policies.
* **Store an explicit recursive AST**, never a flat token array with precedence left to the runtime:
  ```json
  {
    "op": "AND",
    "conditions": [
      { "field": "policy_active", "operator": "eq", "value": true },
      { "field": "state", "operator": "in", "value": ["TX"] },
      {
        "op": "OR",
        "conditions": [
          { "field": "claim_amount_cents", "operator": "gte", "value": 850000, "currency": "USD" },
          { "field": "prior_claims_count", "operator": "gte", "value": 3 }
        ]
      }
    ]
  }
  ```
* **If migrating existing flat rules:** Define and document one deterministic conversion rule (matching whatever the current production evaluator *actually* executes), flag converted mixed-operator rules for manual review, and require re-approval before editing.

#### 2. Replace free-text inputs with field-typed controls and constrained operators
Free text allows typos, case/whitespace mismatches (`"tx"`, `"TX "`, `"Yes"`, `"true"`), and string-vs-number comparison bugs (`"900" >= "8500"` evaluating `true` lexicographically).

| Field | Control type | Allowed operators | Canonical value & validation |
|---|---|---|---|
| **State** | Searchable multi-select enum (ISO/USPS codes + names, e.g. `TX — Texas`) | `is`, `is not`, `is any of`, `is none of` | Enum code (`"TX"` or `["TX"]`); reject free text |
| **Claim amount** | Formatted currency input with explicit currency unit & basis label (e.g. `USD`, gross vs. net) | `=`, `!=`, `>`, `>=`, `<`, `<=`, `between` | Numeric decimal or integer cents (`850000`); reject negatives, non-numeric text, and `>2` decimals; validate `min <= max` for `between` |
| **Prior claims** | Integer stepper / numeric input with explicit lookback window in label (e.g. `Prior claims (last 24 mo)`) | `=`, `!=`, `>`, `>=`, `<`, `<=`, `between` | Non-negative integer (`>= 0`); reject decimals and negatives |
| **Policy active** | Segmented toggle or select (`Active (Yes)` / `Inactive (No)`) | `is` (optionally `is not`) | Boolean (`true` / `false`); never store `"yes"`/`"no"` strings |

* **Reset or remap safely on field change:** When an adjuster changes a row's field (e.g. `State` → `Claim amount`), clear the incompatible value and reset the operator to that field's default rather than carrying stale data into the new input.
* **Define missing/null-data semantics explicitly:** Decide and surface how each operator behaves when FNOL data hasn't arrived yet (e.g., `Prior claims` is `null`): does it evaluate `false` (fail-closed) or route to a manual-review fallback? Add `is unknown / missing` operators if adjusters need to target incomplete claims.

#### 3. Add visual hierarchy and group-safe editing controls
Replace the flat list with indented group cards connected by a vertical rail:

```text
Matches when ALL of these are true:                             [ALL ▾]
┃ [Policy active ▾] [is ▾] (● Active  ○ Inactive)               [🗑]
┃   AND
┃ [State ▾] [is any of ▾] [TX ×] [Add state…]                   [🗑]
┃   AND
┃ ┌─ ANY of these are true: ──────────────────────── [ANY ▾] [🗑] ┐
┃ │ [Claim amount (USD) ▾] [>= ▾] [$ 8,500.00]                [🗑] │
┃ │   OR                                                           │
┃ │ [Prior claims (24 mo) ▾] [>= ▾] [ 3 ]                     [🗑] │
┃ │ [+ Add condition]   [+ Add group]                              │
┃ └────────────────────────────────────────────────────────────────┘
[+ Add condition]   [+ Add group]
```

Concrete interaction rules:
* **Visual differentiation:** Use distinct subtle border/badge tints or solid vs. dashed rails for `ALL` vs. `ANY` groups (paired with text labels—never color alone).
* **Scoped actions:** Put `+ Add condition` and `+ Add group` *inside* each group container so insertion placement is unambiguous.
* **Drag-and-drop & keyboard reordering:** Include explicit drag handles plus keyboard move options; dragging a group moves all its children together; dropping into an empty target shows a clear insertion line inside the destination group.
* **Delete & unwrap behavior:**
  * Deleting the last condition in a subgroup either removes the empty subgroup or shows an inline error (prefer auto-prompt/undo toast rather than silently deleting the parent rule).
  * Offer a **"Wrap in group"** action on a row (and **"Ungroup"** on a 1-child subgroup) so users can refactor logic without rebuilding rows from scratch.
  * Provide **Undo** on row/group delete.

#### 4. Add a live, AST-driven plain-language summary
* **Single source of truth:** Generate the summary deterministically from the **exact same AST** sent to the routing engine (do not maintain separate prose templates or LLM summaries that can drift).
* **Mirror the structure with formatted prose**, updating on every keystroke/selection:
  > **This policy matches a claim when:**
  > * **Policy active** is **Active**, **AND**
  > * **State** is **TX**, **AND**
  > * **either** of the following is true:
  >   * **Claim amount** is **at least $8,500.00 USD**, **OR**
  >   * **Prior claims (24 mo)** is **at least 3**
* **Call out risky shapes** right underneath the summary as amber warnings (e.g., *"Warning: This branch does not require Policy active = Active—inactive policies can match."*).
* **Optional fast-follow (high value for claims ops):**
  * **Quick test / dry run:** Let adjusters plug in a sample claim (or pick a recent anonymized claim ID) and see which branches turned green/red and the resulting routing destination.
  * **Historical match estimate:** Show *"Would have matched 142 of the last 10,000 claims (1.4%), including 3 inactive policies"* before publishing.

#### 5. Replace the silently disabled `Publish Policy` button with actionable validation
A silently disabled button gives no cue about *why* it's blocked—especially in long policies where the incomplete row is scrolled out of view or collapsed—and breaks keyboard/screen-reader discoverability (disabled buttons are skipped in tab order).

* **Keep `Publish Policy` clickable** (or, if your design system mandates disabling, place a persistent error count + jump link immediately beside it and tie it via `aria-describedby`). Clickable-with-validation is strongly preferred:
  1. Clicking `Publish Policy` runs full validation and keeps the policy unpublished.
  2. **Error summary bar** near the publish footer (or sticky top banner) with `role="alert"`: *"3 issues must be fixed before publishing"* with clickable links (e.g., *"Row 4: Claim amount is required — Jump to row"*).
  3. **Auto-scroll and move keyboard focus** to the first invalid field, expanding any collapsed group containing it.
  4. **Inline field-level errors:** Red border, concise message directly beneath the control (e.g., `"Enter a claim amount of $0.00 or more"`), linked via `aria-invalid="true"` and `aria-describedby`. Clear each error live as soon as the field becomes valid.
* **Validate more than blank values** — separate **blocking errors** from **non-blocking warnings**:
  * *Blocking errors:* blank/unselected value, invalid format or range (`Claim amount < 0`, `between` with `min > max`), empty group, missing routing action/queue, duplicate policy priority conflict (if required by backend), unresolved `null`/schema mismatch.
  * *Non-blocking warnings:* impossible/contradictory branches (e.g. `State is TX AND State is CA`), redundant conditions (`>= 5000 AND >= 8500`), branch missing `Policy active = Active`, overly broad catch-all (`OR` group matching >X% of volume).
* **Separate `Save Draft` from `Publish Policy`:** Adjusters should be able to save incomplete work-in-progress policies as drafts without being blocked by publish validation.
* **Pre-publish confirmation:** Because auto-routing changes take effect on live claims, show a brief confirmation modal summarizing the plain-language rule diff (old vs. new), effective time, and any warnings (with an audit note/reason if regulated).

---

### Suggested Implementation Order

| Priority | Change | Why |
|---|---|---|
| **P0 (Launch blockers)** | Explicit nested `ALL`/`ANY` AST + group containers + read-only connectors | Eliminates silent logic/precedence bugs |
| **P0 (Launch blockers)** | Field-typed controls, canonical backend values, numeric/enum/boolean validation, missing-data policy | Eliminates silent non-matching rules and type bugs |
| **P0 (Launch blockers)** | AST-driven live plain-language summary | Makes logic auditable before publish |
| **P0 (Launch blockers)** | Clickable `Publish Policy` validation + inline errors + jump-to-error + `Save Draft` | Unblocks users and improves accessibility |
| **P1 (Strong follow-ups)** | Contradiction/inactivity warnings, wrap/ungroup, drag-and-drop with undo, publish diff + audit note | Prevents human error during complex edits and reviews |
| **P2 (High-leverage ops)** | Sample-claim evaluator and historical match backtest | Catches unintended routing volume shifts before go-live |
