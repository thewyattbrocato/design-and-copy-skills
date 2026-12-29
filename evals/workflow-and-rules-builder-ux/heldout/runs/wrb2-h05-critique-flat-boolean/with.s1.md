### Severity ranking rationale

Findings are ranked by **risk of silent misrouting in production**: ambiguous logic that publishes cleanly and routes the wrong claims ranks highest; unvalidated text inputs that pass a non-blank check while silently failing to match come next; missing comprehension checks and dead-end submit feedback follow because they raise error rates or block completion rather than corrupting live traffic on their own.

**Compounding interactions:**
- **Flat combinators × no plain-language summary (#1 + #3):** With neither visual parentheses nor an English readout, adjusters have no mechanism to spot an inverted precedence before publishing.
- **Free-text inputs × blank-only gating (#2 + #4):** Typos and formatting errors (`"TX "`, `"$8,500"`, `"true"`) satisfy the non-blank check and ship silently, while genuinely empty rows lock `Publish Policy` with zero clue where to look.
- **Adding nesting × silent disabled publish (#1 + #4):** Once groups are introduced, an incomplete row inside a nested subgroup becomes even harder to locate if the publish button stays silently disabled.

---

### 1. Ambiguous flat combinators and absent visual grouping — **Critical**
*Covers: flat list with independent operator dropdowns; zero indentation, group containers, or visual parentheses.*

**Problem:** Placing independent `AND` / `OR` dropdowns between four flat rows leaves precedence undefined. Letting `A = State is TX`, `B = Claim amount >= 8500`, `C = Prior claims >= 3`, and `D = Policy active is yes`, there are **5 syntactic parenthesizations** (4 logically distinct interpretations, since #3 and #4 are equivalent by `AND` associativity):

1. **`(A AND B) OR (C AND D)`** — standard `AND`-before-`OR` precedence
2. **`((A AND B) OR C) AND D`** — strict left-to-right evaluation
3. **`(A AND (B OR C)) AND D`** — `OR`-before-`AND` / middle clauses grouped
4. **`A AND ((B OR C) AND D)`** — logically identical to #3
5. **`A AND (B OR (C AND D))`** — strict right-to-left evaluation

**Why it fails in practice:** Two concrete claims prove all four distinct readings behave differently:

| Sample claim | `A, B, C, D` | #1 `AND`-first | #2 Left-to-right | #3/#4 Middle/`OR`-first | #5 Right-to-left |
| --- | --- | --- | --- | --- | --- |
| `TX`, `$10,000`, `0` prior, `no` active | `T, T, F, F` | **Match** *(routes inactive policy)* | No match | No match | **Match** *(routes inactive policy)* |
| `CA`, `$4,000`, `4` prior, `yes` active | `F, F, T, T` | **Match** | **Match** | No match | No match |

**Concrete changes:**
- **Replace per-row operator dropdowns with group-level containers.** Every container owns a single header combinator (`Match ALL` / `AND` or `Match ANY` / `OR`) governing all direct children, so visual structure matches boolean parentheses 1:1.
- **Visual scoping without color reliance.** Indent each nested group ~20–28px, step its background tint subtly from the parent surface, and connect it with a crisp 1px border or left vertical rail. Pair any tint shift on `Match ALL` vs `Match ANY` badges with wording and distinct icons (e.g., funnel/stack icon for narrowing `ALL`, fork/split icon for broadening `ANY`) so grayscale and color-blind scanning stay unmistakable.
- **Keep headers quiet and rows scannable.** Put `+ Add rule` (primary) and `+ Add subgroup` (secondary) on the group header, and tuck `Ungroup` / `Delete group` on the header's right end so individual rows stay `[Field] [Operator] [Value] [Remove]`.
- **Illustrative target structure** *(confirm intended business meaning before finalizing — this reflects reading #2, which gates everything on an active policy)*:
  ```text
  [Match ALL · AND]                                    + Add rule   + Add subgroup
  ├── [Match ANY · OR]                       + Add rule   Ungroup   Delete group
  │   ├── [Match ALL · AND]                  + Add rule   Ungroup   Delete group
  │   │   ├── [State]         [is]  [TX]                                     [×]
  │   │   └── [Claim amount]  [>=]  [$ 8500]                                 [×]
  │   └── [Prior claims]      [>=]  [3]                                      [×]
  └── [Policy active]         [is]  [Yes]                                    [×]
  ```
- **Edge cases and migration guardrails:**
  - *Deterministic migration:* Auto-wrap existing flat policies into explicit groups matching the legacy engine's **exact** current evaluation order (do not silently change live routing behavior), and badge migrated policies once so reviewers verify intent.
  - *Nesting cap:* Limit depth to 2–3 levels (e.g., root + 2 subgroup levels); once reached, hide or explain why `+ Add subgroup` is unavailable (*"Max depth reached — simplify or split into separate policies"*).
  - *Empty subgroup cleanup:* Deleting the last rule inside a subgroup should auto-remove the empty subgroup immediately with an undo toast (*"Removed empty group — Undo"*), rather than leaving an orphaned `Match ALL` box. If an author explicitly creates a new blank subgroup, show an inline prompt (*"Empty group · Add a rule or remove this group"*).
  - *`Ungroup` vs `Delete group`:* Expose both as separate actions—`Ungroup` promotes child rules into the parent group safely; `Delete group` removes the group and its rules with immediate undo (or names the exact rule count removed if confirming).
  - *Cautious negation:* Express negation through per-field operators (`is not`, `is none of`, `is false`) rather than group-level `NOT` toggles, which trigger De Morgan mistakes; omit group-level `NOT` or tuck it behind an optional advanced setting.
  - *Contradictions and duplicates:* Warn gently inline (never auto-delete) when sibling clauses under `ALL` conflict (e.g., `Claim amount >= 8500` and `Claim amount < 5000`) or duplicate each other.
  - *Accessibility:* Wrap each container in a semantic fieldset/group announcing combinator and depth (e.g., *"Subgroup level 2: Match all of these rules"*), give buttons unique labels (*"Remove rule: State is TX"*), and announce add/ungroup/prune events via a polite live region.

---

### 2. Plain free-text inputs for every value — **High**
*Covers: manual typing of `8500`, `yes`, and `TX`.*

**Problem:** Unconstrained text boxes accept values that look valid (and are non-blank) yet silently fail matching: lowercase or padded strings (`"tx"`, `"TX "`, `"Texas"`), formatted numbers (`"$8,500"`, `"8,500"`, `"8.5k"`), negative or decimal counts (`"2.5"`, `"three"`), or inconsistent booleans (`"Y"`, `"true"`, `"active"`).

**Concrete changes:**
- **Match operators and value controls to each field's data type:**

| Field | Data type | Operators | Value control |
| --- | --- | --- | --- |
| `State` | Enum / category | `is`, `is not`, `is any of`, `is none of` | Single-select dropdown or searchable multi-select chips backed by the valid state/jurisdiction code list (e.g., `TX — Texas`) |
| `Claim amount` | Currency / number | `equals`, `at least (>=)`, `at most (<=)`, `greater than`, `less than`, `between` | Numeric input with persistent currency prefix (e.g., `$` if USD), safely ignoring pasted separators; two bounded inputs for `between` |
| `Prior claims` | Integer / number | `equals`, `at least (>=)`, `at most (<=)`, `greater than`, `less than`, `between` | Whole-number input (`min: 0`, rejects decimals/text); two inputs for `between` |
| `Policy active` | Boolean / flag | `is true` / `is false` (or `is` with `Yes` / `No`) | Segmented toggle or select dropdown (`Yes` / `No`) |

- **Conventions for future field types:** When date/relative-time fields are added, use a date picker or numeric + unit dropdown (`hours`, `days`, `weeks`) with unambiguous phrasing (`older than 30 days`, not `> 30 days`); hide/collapse the value slot for valueless operators (`is empty`, `is known`); use a `Value` / `Field` toggle for field-to-field comparisons; use pickers/chip lists for maintained reference sets.
- **Field-type change recovery:** When an adjuster changes an existing row's field to a different data type (e.g., `State` → `Claim amount`), reset the operator and value to a compatible blank state instead of forcing `"TX"` into a numeric input, with an inline notice (*"Value cleared because field type changed — Undo"*). Keep the value only when both fields share the same type and allowed domain.
- **Validation & accessibility:** Keep unit prefixes/symbols visible outside placeholder text, enforce type constraints cleanly, and connect format errors programmatically via `aria-invalid="true"` and `aria-describedby`.

---

### 3. No live plain-language summary — **Medium**
*Covers: missing live translation of what the policy matches.*

**Problem:** Without a human-readable readout, adjusters must mentally trace operators and nested groups to confirm intent, making inverted `Match ALL` / `Match ANY` settings and wrong thresholds easy to miss until claims misroute.

**Concrete changes:**
- **Add a compact read-only summary bar** directly above the `Publish Policy` bar (or anchored above the rule tree) that updates live on every edit and renders explicit parentheses mirroring the nested groups.
  - *Example (matching the illustrative grouping in #1):*
    `Route claim when ((State is TX AND Claim amount is at least $8,500) OR Prior claims is at least 3) AND Policy active is Yes`
- **Represent incomplete clauses honestly:** Never silently drop a blank row or plug in an invented default (like `0` or `"any"`). Render gaps explicitly inline with text and underline/border styling—e.g., `Claim amount is at least [missing amount]`—paired with a quiet notice that the policy cannot be published until completed.
- **Optional live-data sanity checks:** If backed by historical/live claims data, consider adding a debounced match-count preview (and resolving relative dates to concrete calendar dates inline) so adjusters catch zero-match or overly broad policies before publishing. Do not display fabricated placeholder counts as real data.
- **Accessibility:** Expose the summary as a clearly labeled read-only region and avoid announcing every keystroke to screen readers (debounce or announce on blur/commit).

---

### 4. Silently disabled `Publish Policy` button with no inline hints — **Medium**
*Covers: button silently disabled whenever any row is blank.*

**Problem:** A natively `disabled` button removes the control from keyboard focus order and gives zero feedback about which row is incomplete—forcing adjusters (and assistive-technology users) to manually scan every row.

**Concrete changes:**
- **Keep `Publish Policy` pressable.** Disable it natively only while a network request is in flight. If muted visual styling is required by your design system, apply `aria-disabled="true"` so the button stays focusable and clickable.
- **Turn failed clicks into actionable jump-links.** Clicking `Publish Policy` with unresolved issues should:
  1. Show a persistent inline validation summary naming the exact issue count (e.g., *"2 incomplete rules must be fixed before publishing"*).
  2. List each issue as a clickable/keyboard-focusable jump link naming the rule and what is missing (e.g., *"Row 2 (Claim amount): Enter an amount"*).
  3. Scroll to, visually highlight, and focus the first offending input immediately.
- **Mark incomplete and invalid rows inline at the source.** Add a persistent icon + short text cue (not red border color alone) and row-level guidance (*"Select a state"*, *"Enter a whole number"*) instead of fleeting toasts.
- **Accessibility:** Connect every invalid input to its row error with `aria-invalid="true"` and `aria-describedby` (or `aria-errormessage`), and announce validation failures via a polite live region when triggered.

---

### What already works and should stay
- **Row predicate grammar (`[Field] [Operator] [Value]`):** Clear left-to-right reading order; keep this anatomy inside the new group containers.
- **Plain domain labels:** `State`, `Claim amount`, `Prior claims`, and `Policy active` use adjuster-friendly language rather than raw schema identifiers.
- **Pre-publish completeness gating (intent):** Blocking incomplete policies from going live is the right safeguard—keep the gate, and replace the silent disabled state with pressable inline validation.
- **Rule-tree scope:** Modeling this as a pure boolean rule editor (rather than a multi-node canvas) matches the matching-only task; keep the lightweight editor surface.
