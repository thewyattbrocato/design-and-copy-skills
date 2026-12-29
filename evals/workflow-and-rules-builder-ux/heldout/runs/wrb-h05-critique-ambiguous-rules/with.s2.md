### Severity rationale & compounding effects

Findings are ranked by **silent audience-targeting risk** (shipping logic that targets the wrong users without an error) ahead of authoring friction and error recovery:

1. **Critical** — Flat per-row `AND`/`OR` combinators (precedence ambiguity that silently changes who matches)
2. **High** — Untyped plain-text value inputs & ambiguous relative-date operator (`Last Login > 30 days`)
3. **High** — Missing visual grouping, indentation, and parentheses
4. **High** — No live plain-language summary preview
5. **Medium** — Permanently disabled `Save Rule` button with no inline error feedback

**How these defects compound:** Because there is no group structure (1 + 3), no plain-English preview (4), and free-text inputs with an ambiguous `>` date operator (2), an author can save a syntactically valid rule containing a silently flipped precedence tree, an unparseable value (`"5,000"`, `"True"`, `"30d"`), and inverted login recency—while the UI gives zero confirmation of what the rule actually targets. Conversely, when a value is accidentally blank, the silently disabled `Save Rule` button (5) hides which row blocks saving.

---

### What already works (keep)

- **Compact `[Field] [Operator] [Value]` row grammar:** Clauses read naturally left-to-right inside a dedicated rule editor without modal forms or unnecessary diagram/canvas chrome.
- **Business-readable field names:** `Region`, `Spend`, `VIP`, and `Last Login` are recognizable audience attributes rather than raw schema keys (though currency/window and date direction need clarification).
- **Explicit `Save Rule` commit model:** Authors can finish editing multiple clauses before committing rather than altering live targeting mid-keystroke.

---

### Ranked audit findings & unified fixes

#### 1. Critical — Flat per-row `AND`/`OR` combinators create silent precedence bugs
Between-row dropdowns in `[Region] [equals] [EMEA] (AND) [Spend] [>] [5000] (OR) [VIP] [equals] [true] (AND) [Last Login] [>] [30 days]` expose **5 syntactic parenthesizations** that collapse to **4 logically distinct interpretations** (assuming `A` = `Region equals EMEA`, `B` = `Spend > 5000`, `C` = `VIP equals true`, `D` = `Last Login > 30 days ago`):

| Interpretation | Rule logic | Record 1: `EMEA`, `6000`, `VIP: false`, `5 days ago` | Record 2: `APAC`, `1200`, `VIP: true`, `45 days ago` |
| --- | --- | --- | --- |
| Standard `AND`-before-`OR` | `(A AND B) OR (C AND D)` | **Match** | **Match** |
| Left-to-right | `((A AND B) OR C) AND D` | **No match** | **Match** |
| Middle `OR` *(2 equivalent trees)* | `A AND (B OR C) AND D` | **No match** | **No match** |
| Right-to-left | `A AND (B OR (C AND D))` | **Match** | **No match** |

**Fix:**
- Replace per-row combinators with **group-level containers**, each carrying a single header operator (`Match ALL` / `AND` or `Match ANY` / `OR`) that applies to all direct children. Only keep independent row combinators if strict legacy compatibility forces it—and even then, draw explicit precedence brackets around every sub-expression.
- **Migrate existing flat rules deterministically:** Auto-wrap saved flat expressions to match the evaluation engine's *exact current* precedence, flag migrated rules once so reviewers can verify intent, and never silently alter live match behavior.

---

#### 2. High — Plain text boxes break values silently and invert `Last Login > 30 days`
Free-text inputs invite silent formatting and typing errors (`"emea"`, `"$5,000"`, `"tru"`, `"30d"`, `"last month"`). Separately, **`[Last Login] [>] [30 days]` is polarity-ambiguous**: some authors read `>` as *elapsed duration > 30 days* (inactive / lapsed users), while others read `>` as *date later than 30 days ago* (recently active users).

**Fix:** Match every operator list and value control to the field's data type:

| Field (data type) | Recommended operators | Value control |
| --- | --- | --- |
| **`Region` (enum)** | `is`, `is not`, `is any of`, `is none of` | Single-select dropdown (or searchable multi-select chips for `is any of` / `is none of`). |
| **`Spend` (number / currency)** | `equals`, `at least (>=)`, `at most (<=)`, `greater than`, `less than`, `between` | Numeric input with currency/timeframe cue (e.g., `$` prefix; two bounded inputs for `between`). |
| **`VIP` (boolean)** | `is true`, `is false` *(or `is` with `Yes` / `No`)* | Segmented toggle or select—never free-typed `true`/`false`. |
| **`Last Login` (date / relative time)** | `before`, `after`, `on`, `in the last`, `older than` | Calendar date picker for absolute dates; numeric input + unit dropdown (`hours`, `days`, `weeks`) for relative durations. Replace raw `> 30 days` with **`older than 30 days`** or **`in the last 30 days`**. |

Also cover these control guardrails:
- **Valueless operators:** For operators like `is empty` or `is known`, collapse/hide the value slot instead of leaving an empty input.
- **Mid-edit field-type switches:** Switching a row from e.g. `Region` (enum) to `Spend` (number) must reset the operator and value to a compatible blank state with a quiet inline notice (`Value cleared because field type changed — Undo`); preserve values only when type and allowed domain match.
- **Contradictions and duplicates:** Warn gently inline (without auto-deleting) when sibling `Match ALL` clauses conflict (e.g., `Spend less than 1000` and `Spend greater than 5000`) or duplicate each other.

---

#### 3. High — No indentation, background grouping, or parentheses
Even after moving to group-level combinators, a flat list of identical rows fails to communicate nesting, scope, or operator differences—especially for color-blind or grayscale readers.

**Fix:**
- **Progressive scoping:** Indent each child subgroup by **20–28px** and step its surface tint subtly from its parent (e.g., white root → very light tint level 1 → neutral light surface level 2) with a crisp 1px border or left vertical rail linking back to the parent operator. Avoid heavy identical outlines around every level.
- **Non-color combinator badges:** Pair wording (`Match ALL` / `AND` vs `Match ANY` / `OR`) with distinct icons/shapes (e.g., funnel/stack icon for narrowing `ALL`, fork/split icon for broadening `ANY`)—never rely on color shift alone.
- **Quiet headers, clean rows:** Put `+ Add rule` (primary) and `+ Add subgroup` (visually secondary) on the group header, with `Ungroup` / `Remove group` tucked at the header's right edge so rows stay `[Field] [Operator] [Value] [Remove]`.
- **Example restructured tree** *(assuming intended logic is standard `(A AND B) OR (C AND D)`—confirm intent before migrating)*:
  ```text
  [Match ANY (OR)]                                  + Add rule  + Add subgroup
  ├── [Match ALL (AND)]                             + Add rule  Ungroup  Remove
  │   ├── Region     [is]          [EMEA ▾]         [Remove]
  │   └── Spend      [greater than] [$ 5000]        [Remove]
  └── [Match ALL (AND)]                             + Add rule  Ungroup  Remove
      ├── VIP        [is true]                      [Remove]
      └── Last Login [older than]  [30] [days ▾]    [Remove]
  ```
- **Edge cases & semantics:**
  - *Nesting cap:* Enforce a soft or hard cap of **2–3 levels**; once reached, hide `+ Add subgroup` or state why it is unavailable (`Max depth reached — simplify or split into separate rules`).
  - *Empty subgroup cleanup:* When the last rule inside a subgroup is deleted, auto-remove the empty box with an undo toast (`Removed empty group — Undo`) rather than leaving an orphaned `Match ALL` of nothing (or show an inline prompt if the user just added a blank subgroup).
  - *Ungroup vs Delete:* Keep `Ungroup` (lifts children into the parent) visibly distinct from `Delete group` (removes nested rules; provide immediate undo or name the count of rules removed).
  - *Cautious `NOT`:* Prefer positive per-field negation (`is not`, `is none of`). Tuck group-level `NOT` behind an advanced option or omit it to avoid De Morgan errors.
  - *Accessibility:* Wrap each group in a semantic `<fieldset>`/`<legend>` (or `role="group"` with label) announcing depth and operator (e.g., `Subgroup level 2: Match all of these rules`). Give repeated row/group buttons unique accessible names (e.g., `Remove rule: Region is EMEA`).

---

#### 4. High — No human-readable preview sentence
Without a live summary, authors must mentally parse nested controls to spot an inverted `ALL`/`ANY`, an unintended subgroup boundary, or an off-by-direction relative date.

**Fix:**
- Add a compact, read-only summary bar near the top or directly above the `Save Rule` bar that updates on every edit and renders explicit parentheses for groups:
  - *Complete example (assuming `(A AND B) OR (C AND D)`):*
    `Match users where (Region is EMEA AND Spend is greater than $5,000) OR (VIP is true AND Last Login is older than 30 days [e.g., before Nov 28, 2026]).`
- **Resolve relative dates inline** when live date context exists (shown above as an example resolved date 30 days before Dec 28, 2026). If backed by live audience queries, optionally show a debounced match-count placeholder (`[N matching users]`) to catch overly broad or zero-match rules—never fabricate counts without data.
- **Show incomplete clauses honestly:** Render blank values inline (e.g., `Spend is greater than [missing amount]`, styled with text/underline—not omitted and never defaulted to `0` or `"all"`), paired with a short notice that the rule cannot be saved until completed.

---

#### 5. Medium — Permanently disabled `Save Rule` button with no inline error feedback
Native `disabled` silently strands users who have to scan every row to find a blank value, and prevents keyboard/screen-reader users from focusing the button to learn why saving is blocked.

**Fix:**
- **Keep `Save Rule` pressable** (disable it only while a save request is in flight). If design standards require muted visual styling before completion, use `aria-disabled="true"` so the button stays focusable and clickable.
- **Inline error + focus jump on click:** Pressing `Save Rule` with incomplete rows highlights every offending row (icon + border style + short inline text, never color alone—e.g., `Row 2: Enter a Spend amount`), displays a persistent count summary beside the save bar when multiple rows need attention (e.g., `2 incomplete rules`), and scrolls/moves focus directly to the first invalid control.
- **Assistive tech wiring:** Mark invalid controls with `aria-invalid="true"` and `aria-describedby` (or `aria-errormessage`) linked to the row's inline error text, and announce group changes, pruning, and validation results via a polite live region.
