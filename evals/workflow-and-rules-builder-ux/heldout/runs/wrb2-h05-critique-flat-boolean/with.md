**Severity ranking:** Findings are ranked by operational risk—**Critical** (silent misrouting from ambiguous boolean logic), **High** (silent match failures from bad input values or unverified intent), and **Medium** (blocked authoring workflow with no recovery path).

**How these defects compound:** Flat combinators with no plain-language summary remove every clue about which clauses bind together. Worse, pairing free-text inputs with a silently disabled `Publish Policy` button encourages adjusters to type dummy values (`0`, `"any"`, `"N/A"`) just to re-enable the button—and because free-text accepts anything, broken policies publish cleanly without a summary to catch them.

---

### 1. Critical — Ambiguous flat `AND`/`OR` combinators with zero visual grouping

**Problem:** Placing independent `(AND)` / `(OR)` dropdowns between rows with no containers, indentation, or parentheses makes `State is TX (AND) Claim amount >= 8500 (OR) Prior claims >= 3 (AND) Policy active is yes` structurally ambiguous. With `A = State is TX`, `B = Claim amount >= 8500`, `C = Prior claims >= 3`, and `D = Policy active is yes`, all 5 binary parenthesizations collapse into **4 distinct policies**:

1. **Standard precedence (`AND` before `OR`):** `(A AND B) OR (C AND D)`
2. **Left-to-right:** `((A AND B) OR C) AND D`
3. **`OR` before `AND` (two associative parse trees):** `(A AND (B OR C)) AND D` and `A AND ((B OR C) AND D)` (both evaluate as `A AND (B OR C) AND D`)
4. **Right-to-left:** `A AND (B OR (C AND D))`

One concrete claim splits the interpretations down the middle—**TX, $9,200 claim, 0 prior claims, Policy active = No** (`A=T, B=T, C=F, D=F`):
- **Matches** readings **1** and **4** (an inactive policy routes automatically).
- **Fails** readings **2** and **3**.

Adding a second claim separates the remaining pairs—**CA, $1,200 claim, 4 prior claims, Policy active = Yes** (`A=F, B=F, C=T, D=T`):
- **Matches** readings **1** and **2**.
- **Fails** readings **3** and **4**.

**Concrete changes:**
- **Switch to group-level combinators.** Replace inter-row dropdowns with scoped containers carrying one header operator (`Match ALL` / `AND` vs `Match ANY` / `OR`) governing only direct child rows and subgroups. Visual nesting then maps 1:1 to parentheses.
- **Scope visually without box soup or color-only cues.** Indent nested groups by ~20–28px, shift each nesting level to a subtly different background tint with a crisp 1px border or left vertical rail tying it to its parent operator, and distinguish `Match ALL` vs `Match ANY` with wording **plus** distinct icons/structural weight (e.g., funnel/stack icon for narrowing `ALL`, fork/split icon for broadening `ANY`) alongside any optional tint shift.
- **Keep headers quiet and rows scannable.** Place `+ Add rule` (primary) and `+ Add subgroup` (secondary) in the group header, tuck `Ungroup` / `Remove group` at the header's right end, and keep rows strictly `[Field] [Operator] [Value] [Remove]`.
- **Guardrails & edge cases:**
  - **Nesting cap:** Limit nesting to **2–3 levels**; once reached, hide or clearly explain why `+ Add subgroup` is unavailable (e.g., *Max depth reached — simplify or split into separate policies*).
  - **Negation:** Avoid group-level `NOT` toggles by default; use positive per-field operators (`is not`, `is none of`). Keep group `NOT` behind an advanced setting only if adjusters genuinely need negated subtrees.
  - **Empty subgroup cleanup:** Auto-remove a subgroup when its last rule is deleted and show an undo toast (`Removed empty group — Undo`), or display an inline prompt (`Empty group · Add a rule or remove this group`) if newly added and blank. Never leave an orphaned empty group evaluating to `true`.
  - **Separate `Ungroup` from `Delete group`:** `Ungroup` promotes child rules into the parent group safely; `Delete group` removes the group and its children (offer immediate undo, or state the exact rule count removed if confirming).
  - **Legacy migration:** When moving existing flat rules into grouped containers, auto-wrap them using the engine's exact current evaluation order, flag migrated policies once for human review, and never silently change live routing behavior.
  - **Accessibility:** Wrap groups in semantic fieldsets announcing operator and depth (e.g., `Subgroup level 2: Match all of these rules`), and give repeated actions unique accessible labels (`Remove rule: Claim amount >= 8500`, not bare `Remove`).

---

### 2. High — Untyped free-text inputs invite silent matching bugs

**Problem:** Plain text inputs force adjusters to memorize exact formats for `8500`, `yes`, and `TX`. Entries like `"$8,500"`, `"8,500"`, `"Yes"`, `"true"`, `"Texas"`, or `"tx "` silently fail to match, risk string-vs-number comparison bugs, or diverge across policies.

**Concrete changes:**
- **Match operators and value controls to field data types:**

  | Field | Type | Default operators | Value control |
  | --- | --- | --- | --- |
  | `State` | Enum / category | `is`, `is not`, `is any of`, `is none of` | Single-select dropdown or searchable multi-select chips (canonical codes/names, never free text). |
  | `Claim amount` | Currency / number | `equals`, `at least (>=)`, `at most (<=)`, `greater than`, `less than`, `between` | Numeric input with `$` prefix (gracefully handling or blocking non-numeric chars); two bounded inputs for `between`. |
  | `Prior claims` | Integer / number | `equals`, `at least (>=)`, `at most (<=)`, `greater than`, `less than`, `between` | Non-negative whole-number input; two bounded inputs for `between`. |
  | `Policy active` | Boolean / flag | `is true`, `is false` (or `is` with `Yes`/`No`) | Segmented toggle or select—never a text box. |

- **Follow the same rule for future fields:** Use date pickers for calendar dates, numeric + unit dropdowns (`hours`, `days`, `weeks`) with unambiguous phrasing (`older than 30 days`) for relative time, tag/list pickers for reference lists, and collapse/hide the value slot completely for valueless operators (`is empty`, `is known`). Add a `Value` / `Field` toggle if field-to-field comparisons are needed.
- **Guard mid-edit field-type switches.** Changing a row's field from one type to another (e.g., `State` → `Claim amount`) must reset the operator and value to a compatible blank state with a quiet inline cue (`Value cleared because field type changed — Undo`) instead of carrying `"TX"` into a numeric input. Preserve values only across fields sharing the exact same type and allowed domain.
- **Surface contradictions gently.** Warn inline (without auto-deleting) when sibling rules under `Match ALL` cannot both hold (e.g., `Claim amount >= 8500` and `Claim amount < 5000`) or duplicate one another.

---

### 3. High — No live plain-language summary of policy logic

**Problem:** Without a readable translation of the rule tree, adjusters cannot verify whether their grouping actually matches intended routing policy—especially once policies grow beyond 3–4 rows.

**Concrete changes:**
- **Add a compact read-only summary bar** near the top of the editor or directly above `Publish Policy` that updates on every edit and prints explicit parentheses matching the group tree. For example, under the standard `AND`-before-`OR` intent:
  > Route claim when **`(State is TX AND Claim amount is at least $8,500) OR (Prior claims is at least 3 AND Policy active is Yes)`**
- **Flag incomplete clauses honestly inline.** Render missing values explicitly (e.g., `[missing amount]` with underline/text marker) rather than silently omitting the row or substituting defaults like `0` or `"all"`, with a quiet notice that the policy cannot publish until completed.
- **Use live data checks where supported.** When backed by live policy data, resolve any relative-date phrases inline (e.g., `older than 30 days → before Nov 27`) and offer a debounced match-count preview to catch overly broad or zero-match policies before publishing. Do not show placeholder or invented match counts if no live preview exists.
- **Announce updates accessibly** via a polite live region without interrupting active typing on every keystroke.

---

### 4. Medium — Silently disabled `Publish Policy` button with no inline hints

**Problem:** Using a hard `disabled` state whenever any row is blank hides the reason publishing is blocked, forces adjusters to scan every row manually, and breaks keyboard discoverability (disabled native buttons cannot receive focus).

**Concrete changes:**
- **Keep `Publish Policy` pressable.** Reserve true disabled locking strictly for in-flight publish requests. If muted styling is required while incomplete, apply `aria-disabled="true"` so the button stays focusable and clickable.
- **Make clicking reveal and navigate to errors.** Pressing `Publish Policy` with incomplete rules should:
  1. Show a concise error-count summary bar or expandable diagnostics list (e.g., `2 incomplete rules · Row 2: Enter a claim amount · Row 4: Select Yes or No`) where each item is a clickable/Enter-activatable jump link.
  2. Scroll to, highlight, and move keyboard focus directly to the first incomplete input.
- **Mark incomplete rows at the source.** Attach persistent non-color cues (border style change + icon + plain inline message) to every incomplete row, wired programmatically with `aria-invalid="true"` and `aria-describedby` (or `aria-errormessage`) pointing to that row's message, plus polite screen-reader announcement on submit.

---

### What already works and should stay

- **Row-based boolean editor:** A structured rule tree fits pure claims matching criteria without overbuilding a node-and-wire canvas.
- **Compact `[Field] [Operator] [Value]` row grammar:** Familiar and scannable once placed inside grouped containers with typed inputs.
- **Plain domain labels:** `State`, `Claim amount`, `Prior claims`, and `Policy active` already speak adjuster language rather than exposing database column names.
- **Gating live publication:** Blocking incomplete policies from going live is the right safeguard—replace only the *silent* disabled state with actionable, jump-to-row feedback.
