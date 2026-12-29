**Severity ranking rationale:** Findings are ordered by operational blast radius on live claims routing—silent logic bugs that misroute claims rank above missing verification aids and dead-end validation feedback.

**How these defects compound:** Flat per-row `AND`/`OR` dropdowns with no indentation or parentheses make evaluation order invisible; omitting the live plain-language summary removes the only check that would expose an inverted reading; and pairing free-text inputs with a silently disabled `Publish Policy` button prevents adjusters from both avoiding silent value mismatches (`"tx"`, `"$8,500"`, `"Yes"`) and spotting which row is blocking publication.

---

### 1. Critical — Ambiguous flat `AND`/`OR` combinators with zero visual scoping *(Bullets 1 & 3)*

Putting independent `AND`/`OR` dropdowns between flat rows with no containers, indentation, or parentheses leaves 4 clauses (`A = State is TX`, `B = Claim amount >= 8500`, `C = Prior claims >= 3`, `D = Policy active is yes`) with **5 binary parenthesizations** yielding **4 logically distinct rules**:

| # | Parenthesization | Reading | Claim 1: `TX`, `$12,000`, `1` prior, `no` active | Claim 2: `CA`, `$1,000`, `4` prior, `yes` active |
| --- | --- | --- | --- | --- |
| 1 | `((A AND B) OR C) AND D` | Strict left-to-right | Does not match | **Matches** |
| 2 | `(A AND B) OR (C AND D)` | Standard `AND`-before-`OR` | **Matches** *(routes inactive policy)* | **Matches** |
| 3 | `(A AND (B OR C)) AND D` ≡ `A AND ((B OR C) AND D)` | Inner `OR` scoped by both `A` and `D` *(2 associative trees)* | Does not match | Does not match |
| 4 | `A AND (B OR (C AND D))` | Strict right-to-left | **Matches** *(routes inactive policy)* | Does not match |

Claim 1 alone shows how standard `AND`-before-`OR` precedence (#2) lets an **inactive** high-dollar Texas policy auto-route when an adjuster may have intended `Policy active is yes` to guard the whole policy (#1 or #3); Claim 2 separates the remaining pairs (#1 vs #3, #2 vs #4).

**Recommended change:**
- **Replace per-row combinators with group-level containers.** Give every container one header combinator (`Match ALL` / `AND` vs `Match ANY` / `OR`) governing all direct children so visual nesting mirrors boolean parentheses directly.
- **Create unmistakable hierarchy without heavy box soup or color alone.** Indent child groups (`20–28px` per level), step down subtle background tints (root white → level 1 very light cool tint → level 2 neutral light surface), and add a crisp `1px` border or left vertical rail connecting each child back to its parent combinator. Encode `ALL` vs `ANY` with both explicit wording (`Match ALL` / `AND` vs `Match ANY` / `OR`) and distinct icons (e.g., funnel/stack for narrowing `ALL`, fork/split for broadening `ANY`).
- **Keep headers quiet and rows focused.** Put `+ Add rule` (primary) and `+ Add subgroup` (secondary) in the group header, with `Ungroup` and `Remove group` tucked at the right edge, leaving each row strictly `[Field] [Operator] [Value] [Remove]`.
- **Specify group edge cases up front:**
  - *Nesting cap:* enforce a 2–3 level cap; once reached, hide or clearly explain why `+ Add subgroup` is unavailable (`Max depth reached — simplify or split into separate policies`).
  - *Empty subgroup cleanup:* deleting the last rule inside a subgroup auto-removes the empty container with an undo toast (`Removed empty group — Undo`), or shows an explicit prompt (`Empty group · Add a rule or remove this group`) if freshly added and untouched.
  - *`Ungroup` vs `Remove group`:* `Ungroup` promotes child rules up into the parent safely; `Remove group` deletes the container and nested children (with undo, or naming the exact count of rules removed).
  - *Negation (`NOT`):* avoid group-level `NOT` by default (frequent De Morgan errors); use positive per-field operators (`is not`, `is none of`). Keep group-level `NOT` omitted or behind an advanced toggle.
  - *Contradictions:* show gentle inline warnings (never silent deletion) when sibling rules under `Match ALL` conflict (e.g., `Claim amount < 5000` and `Claim amount >= 8500`) or duplicate each other.
- **Migrate existing flat policies safely:** auto-wrap legacy rules into explicit groups matching the engine's *exact* current evaluation order, mark migrated policies once for adjuster review, and never silently alter live routing behavior.
- **Accessibility:** wrap each group in a semantic `<fieldset>` / ARIA group announcing operator and depth (e.g., `Subgroup level 2: Match all of these rules`), and give uniquely labeled actions (`Remove rule: Claim amount >= 8500`, not repeated bare `Remove`).

---

### 2. High — Plain free-text inputs invite silent value mismatches *(Bullet 2)*

Manual free text forces adjusters to memorize exact formatting and casing. Entering `"tx"`, `"Texas"`, `"$8,500"`, `"Yes"`, or `"3 prior"` can silently fail equality matching or break numeric comparisons with no author-time warning.

**Recommended change:** Replace free-text inputs with field-type-matched operators and controls:

| Field | Data type | Default operators | Value control |
| --- | --- | --- | --- |
| `State` | Enum / category | `is`, `is not`, `is any of`, `is none of` | Searchable single-select dropdown (`TX — Texas`) or multi-select chips for `is any of` / `is none of`. |
| `Claim amount` | Currency / number | `equals`, `at least (>=)`, `at most (<=)`, `greater than`, `less than`, `between` | Numeric input with visible `$` prefix; two bounded inputs for `between`. |
| `Prior claims` | Integer / count | `equals`, `at least (>=)`, `at most (<=)`, `greater than`, `less than`, `between` | Integer input (`step="1"`, `min="0"`); two bounded inputs for `between`. |
| `Policy active` | Boolean / flag | `is true`, `is false` *(or `is` with `Yes`/`No`)* | Segmented `Yes` / `No` toggle or select—never typed text. |

*(If the policy catalog expands later: use date pickers or numeric duration + unit dropdowns with unambiguous phrasing like `older than 30 days` for dates, named pickers for reference lists, and collapse/hide the value slot for valueless operators such as `is empty`.)*

- **Mid-edit field-type changes:** when switching a row to a field with a different data type (e.g., `State` → `Claim amount`), reset the operator and value to a blank compatible state (never leave `"TX"` inside a numeric box) with a quiet inline notice (`Value cleared because field type changed — Undo`). Preserve values only when both fields share the same type and allowed domain.

---

### 3. High — Silently disabled `Publish Policy` button with no inline hints *(Bullet 5)*

Using native `disabled` removes `Publish Policy` from keyboard focus, offers zero explanation for why it is blocked, and leaves adjusters hunting across rows (and future subgroups) for whichever input is blank.

**Recommended change:**
- **Keep `Publish Policy` pressable** (disable only while a publish request is in flight). If muted visual styling is required by the design system, use `aria-disabled="true"` so the button remains focusable and clickable.
- **Flag incomplete rows inline at the source:** show an icon + short text cue (`Missing value`), a distinct border style (not color alone), and row-specific helper copy (e.g., `Row 2: Enter a claim amount`).
- **Route clicks to actionable jump-to-row errors:** clicking `Publish Policy` with unresolved issues opens a persistent summary/diagnostics strip listing every blocking row (e.g., `2 issues blocking publish` → `Row 2 (Claim amount): Enter a value`, `Row 4 (Policy active): Select Yes or No`). Clicking or pressing `Enter` on an issue scrolls to that row, highlights it, and focuses the offending input. When all checks pass, collapse or calm the strip (`All checks passed`).
- **Accessibility:** bind each invalid input with `aria-invalid="true"` and `aria-describedby` (or `aria-errormessage`) pointing to its inline error text, and announce group edits and validation results via a polite ARIA live region.

---

### 4. Medium — No live plain-language policy summary *(Bullet 4)*

Without a live translation bar, adjusters have to mentally compile conditions and nested groups to confirm they built the policy they meant.

**Recommended change:**
- Place a compact, read-only preview bar near the top or directly above `Publish Policy` that updates on every edit and mirrors group nesting with explicit parentheses:
  - *If intended as Reading #2:* `Route claim when (State is TX AND Claim amount is at least $8,500) OR (Prior claims is at least 3 AND Policy active is Yes).`
  - *If intended as Reading #1:* `Route claim when ((State is TX AND Claim amount is at least $8,500) OR Prior claims is at least 3) AND Policy active is Yes.`
- **Handle incomplete rows honestly:** display blank values inline using text and underline (not color alone), e.g. `[missing amount]`—never silently omit an incomplete clause or substitute defaults like `0` or `"all"`—with a quiet notice that publishing waits until completed.
- **Match sanity checks (when backed by live data):** only add a debounced match-count preview or resolved calendar date cues if connected to real claims data; otherwise leave counts out rather than displaying invented numbers.

---

### Illustrative target structure *(assuming Reading #2 — confirm intended precedence first)*

```text
Live summary: Route claim when (State is TX AND Claim amount is at least $8,500)
              OR (Prior claims is at least 3 AND Policy active is Yes).

┌ Match ANY (OR) · Root group                        [+ Add rule] [+ Add subgroup] ┐
│  ├─ ┌ Match ALL (AND) · Subgroup 1      [+ Add rule] [Ungroup] [Remove group] ┐ │
│  │  │  [State        v] [is          v] [TX — Texas      v] [Remove]          │ │
│  │  │  [Claim amount v] [at least >= v] [$ 8500           ] [Remove]          │ │
│  │  └─────────────────────────────────────────────────────────────────────────┘ │
│  └─ ┌ Match ALL (AND) · Subgroup 2      [+ Add rule] [Ungroup] [Remove group] ┐ │
│     │  [Prior claims  v] [at least >= v] [3                ] [Remove]         │ │
│     │  [Policy active v] [is          v] [(•) Yes ( ) No   ] [Remove]         │ │
│     └─────────────────────────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────────────────────────┘
All checks passed                                                  [Publish Policy]
```

---

### What already works and should stay
- **Domain-accurate rule vocabulary:** `State`, `Claim amount`, `Prior claims`, `Policy active`, `is`, and `>=` match how adjusters think about routing policies.
- **Structured `[Field] [Operator] [Value]` row cadence:** once nested inside group containers and given typed controls, the row layout is clean and scannable—no code expression box or multi-field popovers needed.
- **Preventing publication of incomplete policies:** blocking live publish when a required value is blank is the right safety instinct; only the silent lock and lack of inline error targeting need to change.
