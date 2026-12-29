**Severity ranking:** Findings are ranked by operational blast radius and detectability—**Critical** silently targets the wrong audience with no error, **High** drives malformed input or blocks saving without recovery, and **Medium** removes a sanity check that would otherwise expose logic mistakes before shipping.

---

### Ranked Findings & Unified Fixes

#### 1. Critical — Ambiguous flat per-row combinators with no visual grouping or parentheses
*Covers: linear per-row `AND`/`OR` dropdowns; no indentation, background grouping, or parentheses.*

Labeling the four clauses `A = Region equals EMEA`, `B = Spend > 5000`, `C = VIP equals true`, `D = Last Login > 30 days`, the flat sequence `A AND B OR C AND D` admits **5 binary parenthesizations** that collapse (by `AND` associativity) into **4 distinct boolean meanings**:

| Parse tree | Reading | `EMEA · 6000 · VIP=false · 5 days ago` (`A=T, B=T, C=F, D=F`)* |
| --- | --- | --- |
| `(A AND B) OR (C AND D)` | Standard precedence (`AND` tighter than `OR`) | **Matches** |
| `((A AND B) OR C) AND D` | Strict left-to-right | **Does not match** |
| `A AND (B OR (C AND D))` | Strict right-to-left | **Matches** |
| `(A AND (B OR C)) AND D` | Middle `OR` first (left-associated) | **Does not match** |
| `A AND ((B OR C) AND D)` | Middle `OR` first (right-associated; equivalent to row above) | **Does not match** |

*\*Assumes `Last Login > 30 days` means "more than 30 days ago" (see Finding 2 for that separate polarity ambiguity).* On that single record, the same UI matches high-spending EMEA non-VIPs under standard precedence or right-to-left evaluation, and drops them completely under left-to-right or `OR`-first evaluation. *(Conversely, `APAC · 1200 · VIP=true · 45 days ago` matches `(A AND B) OR (C AND D)` and `((A AND B) OR C) AND D`, but fails `A AND (B OR (C AND D))` and `A AND (B OR C) AND D`.)*

**Fix**
- **Replace per-row combinators with scoped group containers.** Give every container one header combinator (`Match ALL` / `AND` vs `Match ANY` / `OR`) governing all direct children so visual nesting equals mathematical parentheses—e.g., an outer `Match ANY` container holding two `Match ALL` subgroups if the intent is `(A AND B) OR (C AND D)`.
- **Encode hierarchy structurally, not by color alone.** Indent nested groups by roughly `20–28px`, step surface backgrounds subtly (e.g., white root → very light cool tint level 1 → light neutral level 2) with a crisp `1px` border or left vertical rail connecting each child back to its parent operator. Pair `Match ALL` vs `Match ANY` badges with distinct wording and icons/shapes (e.g., a funnel/stack icon for narrowing `ALL`, a fork/split icon for broadening `ANY`) alongside any tint shift so grayscale and color-blind scanning remain reliable.
- **Keep group headers quiet and rows focused.** Place `+ Add rule` (primary) and `+ Add subgroup` (secondary) on the group header, with `Ungroup` and `Delete group` tucked at the header's right end, leaving rule rows at `[Field] [Operator] [Value] [Remove]`.
- **Add tree guardrails and edge-case handling:**
  - Cap nesting at **2–3 levels**; once reached, hide or clearly explain why `+ Add subgroup` is unavailable (*Max depth reached — simplify or split into separate rules*).
  - **Distinct `Ungroup` vs `Delete group`:** `Ungroup` promotes child rules directly into the parent without losing work; `Delete group` removes the subtree with immediate undo (or names the exact count of rules being removed).
  - **Empty-group cleanup:** never leave an orphaned `Match ALL` container that silently evaluates to `true` or breaks compilation. When deleting the last rule inside a subgroup, auto-remove the group with an undo toast (`Removed empty group — Undo`), or show an explicit inline prompt (`Empty group · Add a rule or remove this group`) if newly created.
  - **Avoid default group-level `NOT` toggles:** prefer positive per-field negation (`is not`, `is none of`) to prevent De Morgan mistakes; keep group-level `NOT` hidden behind an advanced option only if genuinely required.
- **Migrate legacy flat rules deterministically.** Auto-wrap existing saved flat expressions into explicit groups that match the backend's current exact evaluation order so live targeting never silently shifts, and flag migrated rules once so reviewers can verify intent.
- **Keyboard & screen-reader semantics:** wrap each container in a semantic fieldset/group label announcing operator and depth (e.g., `Subgroup level 2: Match all of these rules`), give row/group actions unique labels (e.g., `Remove rule: Spend greater than 5000`), and announce add/ungroup/prune events via a polite live region.

---

#### 2. High — Unvalidated plain-text value inputs and ambiguous relative-time phrasing
*Covers: every value input being a plain text box (`5000`, `true`, `30 days`).*

Free-text entry lets typos and formatting mismatches break targeting silently—and raw `>` on a date field creates a polarity trap:
- **`Region` (`EMEA`):** casing or naming typos (`emea`, `EU`, extra spaces) silently match zero records.
- **`Spend` (`5000`):** inputs like `$5,000`, `5k`, or non-numeric strings fail parsing or coerce unpredictably, and no currency/unit is displayed.
- **`VIP` (`true`):** users can enter `True`, `tru`, `yes`, or `1` with silent mismatch.
- **`Last Login` (`30 days`):** free-text variants (`30d`, `1 month`, `30 days ago`) break parsing, **and** `Last Login > 30 days` invites inverted polarity—authors frequently mix up *"more than 30 days ago"* (inactive) with *"later than today minus 30 days"* (active within 30 days).

**Fix**
- **Match operators and value controls to each field's data type:**
  - **Region (enum/category):** `is`, `is not`, `is any of`, `is none of` → single-select dropdown or searchable multi-select chips.
  - **Spend (number/currency):** `equals`, `at least (>=)`, `at most (<=)`, `greater than`, `less than`, `between` → numeric input displaying the field's configured unit/currency prefix or suffix (and two bounded inputs for `between`).
  - **VIP (boolean/flag):** `is true`, `is false` (or `is` with a `Yes`/`No` segmented toggle or select)—never ask users to type `true`/`false`.
  - **Last Login (date / relative time):** `before`, `after`, `on`, `in the last`, `older than` → calendar date picker for absolute dates, or numeric input + unit dropdown (`hours`, `days`, `weeks`) for relative durations. Replace raw `> 30 days` with explicit wording (`older than 30 days` vs `in the last 30 days`).
  - **Other schema types (if supported):** text fields get single-line input (hidden/collapsed for no-value operators like `is empty` / `is not empty`); reference lists get a list/tag picker; field-to-field comparisons toggle between `Value` and `Field` dropdown modes.
- **Handle mid-edit field-type changes safely.** Switching a row's field across types (e.g., `Region` enum → `Spend` number) must reset operator and value to a compatible blank state with a quiet inline cue (`Value cleared because field type changed — Undo`) rather than shoving `"EMEA"` into a numeric control.
- **Flag contradictions and duplicates softly.** Under `Match ALL`, warn inline (without auto-deleting) if sibling rules cannot both hold (e.g., `Spend less than 1000` AND `Spend greater than 5000`) or repeat identically.

---

#### 3. High — Silently disabled `Save Rule` button with no inline or jump-to-row errors
*Covers: permanently disabled `Save Rule` whenever any row is blank, with no message identifying which row is incomplete.*

A natively `disabled` button drops out of keyboard tab order and ignores clicks, leaving users unsure whether a rule is blocked by an off-screen blank row, a validation failure, or a broken page.

**Fix**
- **Keep `Save Rule` pressable** except while a save request is in flight. If muted styling is required before completion, apply `aria-disabled="true"` rather than native `disabled` so pointer and keyboard users can still press it to diagnose what is blocking save.
- **Reveal exact inline errors on the source row and summarize counts.** Clicking `Save Rule` while incomplete rows remain should:
  - Flag each offending row persistently with an icon, border cue, and plain text (never color alone), e.g., `Missing value` and `Row 2 (Spend): Enter a numeric Spend amount`.
  - Show a concise error-count summary bar when multiple rows need attention, with clickable jump-to-row links that scroll to and focus the offending row.
  - Move focus straight to the first incomplete control.
- **Wire error semantics programmatically.** Set `aria-invalid="true"` and `aria-describedby` (or `aria-errormessage`) linking each invalid input to its inline message, and announce validation error counts via a polite live region.

---

#### 4. Medium — No human-readable live summary preview
*Covers: no preview sentence explaining what the expression matches.*

Even with proper grouping and typed inputs, authors scanning nested boxes still overlook inverted `ALL`/`ANY` choices or reversed relative dates until they read the rule as a single sentence.

**Fix**
- **Add a read-only live summary bar** directly above the `Save Rule` bar (or beneath the header) translating the tree into plain English with explicit parentheses mirroring the visual groups, updating on every edit:
  - *Illustrative rendering (using the account's configured currency unit for Spend):* `Match users when (Region is EMEA AND Spend is greater than 5,000) OR (VIP is true AND Last Login is older than 30 days).`
- **Represent incomplete clauses honestly.** Show blanks inline with distinct text/underline styling—e.g., `[missing Spend amount]`—never silently omit them and never substitute invented defaults like `0` or `"all"`.
- **Resolve relative dates (and optional match checks) when backed by live data.** Append the concrete cutoff inline (e.g., `older than 30 days (before Nov 28, 2026)` as of Dec 28, 2026) and, where your backend supports it, show a debounced estimated match count so authors catch accidental zero-match or all-users rules before saving.

---

### How These Defects Compound

- **Flat combinators + no summary preview:** Precedence bugs reach production completely unseen because authors have neither visual parentheses in the editor nor a translated sentence to verify intent.
- **Raw `> 30 days` text box + no preview/resolved date:** Operator-polarity inversions stack onto precedence ambiguity, making the same rule unreadable even to its author.
- **Plain-text inputs + silently disabled `Save Rule`:** Users stuck on a dead button with no inline explanation either abandon the rule or enter junk placeholder text (`tru`, `$5,000`, `30d`) just to make `Save Rule` clickable—converting a visible block into a silent targeting bug.

---

### What Works and Should Stay

- **Compact rule-tree footprint:** Avoiding an infinite pan/zoom node canvas or workflow chrome for pure audience matching is the right surface choice—keep it compact and vertically scannable.
- **`[Field] [Operator] [Value]` row cadence:** The left-to-right clause layout inside each row reads naturally and should be preserved inside the new group containers.
- **Explicit `Save Rule` commit step:** Requiring a deliberate save (rather than auto-publishing live audience changes on every keystroke) is a good safeguard once the button stays pressable with actionable diagnostics.
