Here is a low-fidelity wireframe specification and state coverage map for an internal HR policy search page covering **leave rules, expense limits, and benefits eligibility** across laptop and narrow phone viewports.

---

### Notation Legend & Structural Assumptions

- `[ ]` = UI control, input, badge, or action slot (not final copy)
- `{ }` = dynamic content/data slot populated from search or HRIS profile
- `(i)` / `[lock]` / `[warn]` = structural icon placeholders
- **Viewport assumptions:** Desktop/laptop = wide two-column layout (`max reading measure` inside a centered container); Narrow phone = single-column stacked layout with drawer-based filtering.
- **Core domain constraint:** Policy applicability depends on employee profile attributes (**Location/Jurisdiction**, **Employment Type**, **Role/Access Tier**). Showing the active profile scope is a persistent structural requirement so employees do not act on the wrong rule.

---

## 1. Page Regions & Desktop Structural Map

```text
+------------------------------------------------------------------------+
| [R1] GLOBAL SHELL HEADER                                               |
| [Co/HR Home]   [Nav: Policies | Forms | Benefits | Help]   [Role/User] |
+------------------------------------------------------------------------+
| [R2] SEARCH & SCOPE BAND (persistent across all search states)         |
|  {Page Title: HR Policy Search}                                        |
|  [ (search) Search input field                     [x] [Search] ]      |
|  [R2b] Scope Bar: {Auto-applied: Location · Emp Type · Tier} [Change]  |
+------------------------------------------------------------------------+
| [R3] CONTEXT / ALERT SLOT (conditional: status, alerts, stale notice)  |
+------------------+-----------------------------------------------------+
| [R4] FILTER RAIL | [R5] MAIN CONTENT COLUMN                            |
| (~25% width)     | (~75% width, capped measure for snippet readability)|
|                  |                                                     |
| - Active summary | [R5a] Toolbar: {N results} | [Active chips] | [Sort]|
| - Facet groups   | [R5b] Optional Quick-Rule / Answer Slot             |
|   (collapsible)  | [R5c] Primary State Body (cards / empty / skeleton /|
| - [Reset all]    |       restricted / category browse)                 |
|                  | [R5d] Pagination / Load More                        |
+------------------+-----------------------------------------------------+
| [R6] ESCALATION & FOOTER BAND                                          |
| {Didn't find it?} [Ask HR / Submit Ticket]   [Glossary] [Policy Index] |
+------------------------------------------------------------------------+
```

### Region Breakdown

| ID | Region | Purpose | Persistent? | Desktop Behavior |
|---|---|---|---|---|
| **R1** | Global Shell Header | Orientation, HR portal navigation, user/profile indicator | Always | Single top row; minimal nav links; right-aligned profile menu showing current role context |
| **R2** | Search & Scope Band | Primary query input + active employee applicability scope (`R2b`) | Always (except full-page auth wall) | Top-weighted; input spans main focus width; scope strip sits directly beneath input so scope is checked before trusting results |
| **R3** | Context / Alert Slot | Slow-load banner, stale-results notice, degraded index notice, profile-incomplete prompt, or suppressed-results notice | Conditional (collapsed when empty) | Full-width or column-aligned inline banner; non-blocking |
| **R4** | Filter Rail | Faceted narrowing (Category, Location/Jurisdiction, Employment Type, Audience/Role, Document Status, Owner) | Active Results & Zero-Results (hidden on Initial & Full-Page Restricted; optional dimmed on Slow Load) | Fixed/sticky narrow left column; scrollable independently if tall |
| **R5** | Main Content Column | Holds Toolbar (`R5a`), optional Quick-Rule summary (`R5b`), primary state body (`R5c`), and Pagination (`R5d`) | Always | Fluid primary column with constrained inner text measure for comfortable scanning of snippets |
| **R6** | Escalation & Footer Band | Human fallback (`Ask HR`) and secondary references (glossary, full policy index, accessibility/feedback) | Always | Full-width anchor below main content; keeps dead-end recovery reachable |

---

## 2. Core Desktop State Wireframes

### 2.1 Initial State (Before Searching)

No query entered yet. **R4 (Filter Rail)** is omitted so the entry surface stays uncluttered and centered around search + fast browse paths.

```text
+------------------------------------------------------------------------+
| [R1] [Co/HR]       [Policies] [Forms] [Benefits] [Help]    [User/Role] |
+------------------------------------------------------------------------+
| [R2]  {Page Title: HR Policy Search}                                   |
|       [ (search) Search placeholder: leave, expenses...    [Search] ]  |
|       [R2b] Scope: {Location · Emp Type · Role Tier}    [Change scope] |
|       Quick suggestions: [ {Popular term} ] [ {Term} ] [ {Term} ]      |
+------------------------------------------------------------------------+
| [R5] BROWSE & ENTRY BODY (single centered column, no left filter rail) |
|                                                                        |
|  Core Policy Categories (3-column equal grid)                          |
|  +--------------------+ +--------------------+ +--------------------+  |
|  | {Icon} Leave &     | | {Icon} Expense     | | {Icon} Benefits    |  |
|  | Time Off           | | Limits & Travel    | | Eligibility        |  |
|  | {Doc count}        | | {Doc count}        | | {Doc count}        |  |
|  | {Top 2 sub-topics} | | {Top 2 sub-topics} | | {Top 2 sub-topics} |  |
|  +--------------------+ +--------------------+ +--------------------+  |
|                                                                        |
|  Secondary Categories (compact row / list of links)                    |
|  [Conduct & Ethics] [Equipment & WFH] [Payroll] [Manager Guides*]      |
|  (*shown only if user holds role)                                      |
|                                                                        |
|  +----------------------------------+ +------------------------------+ |
|  | Most Used / Pinned Policies      | | Recent / Recently Viewed     | |
|  | - {Policy link}  {Updated date}  | | - {Policy link}  {Date}      | |
|  | - {Policy link}  {Updated date}  | | - {Policy link}  {Date}      | |
|  | - {Policy link}  {Updated date}  | | (or empty-history prompt)    | |
|  +----------------------------------+ +------------------------------+ |
+------------------------------------------------------------------------+
| [R6] {Need help?} [Ask HR / Open Ticket]   [Glossary] [All Policies]   |
+------------------------------------------------------------------------+
```

**Structural Notes**
- Initial focus lands cleanly in the `[Search]` input (with optional keyboard shortcut hint).
- Core 3 domains (`Leave`, `Expenses`, `Benefits`) get primary visual weight above secondary HR categories.
- **Role-aware browse:** Links to manager/exec/HR-only categories appear only for eligible roles, or carry a `[lock]` marker if intentionally discoverable.
- **First-time employee slot:** Inside `Recent / Recently Viewed`, show a compact fallback (`{Top onboarding policies}` or `{No recent views yet}`) rather than leaving an empty box.

---

### 2.2 Active Results State

User has submitted a query (and optionally selected filters). **R4** opens on the left; **R5** renders toolbar, optional high-confidence Quick-Rule card, ranked results, and pagination.

```text
+------------------------------------------------------------------------+
| [R1] [Co/HR]       [Policies] [Forms] [Benefits] [Help]    [User/Role] |
+------------------------------------------------------------------------+
| [R2]  [ (search) {Active query string}              [x]    [Search] ]  |
|       [R2b] Scope: {Location · Emp Type · Role Tier}    [Change scope] |
+------------------------------------------------------------------------+
| [R3]  (optional) {(i) Showing current policies only. [Include archived]|
|       or (i) Some matches require higher access — see bottom notice.}  |
+------------------+-----------------------------------------------------+
| [R4] FILTERS     | [R5a] {N results for "query"}     [Sort: Relevance] |
|  [Clear all]     | Active: [Chip: Category x] [Chip: Loc x] [Clear]    |
|                  +-----------------------------------------------------+
| Category         | [R5b] OPTIONAL QUICK-RULE CARD (high-confidence)    |
| [x] {Cat A (n)}  | +-------------------------------------------------+ |
| [ ] {Cat B (n)}  | | {Rule label}  [Tag: Applies to your scope]      | |
| [ ] {Cat C (n)}  | | {Structured key value / limit / summary row}    | |
|                  | | Source: [Policy title] · {Eff. date} [View full]| |
| Applicability    | +-------------------------------------------------+ |
| [x] {User Loc}   +-----------------------------------------------------+
| [ ] {All Locs}   | [R5c] RESULT LIST (ranked stack)                    |
|                  |                                                     |
| Employment Type  | +-------------------------------------------------+ |
| [ ] {FTE (n)}    | | [Policy Title Link]            [Category] [Loc] | |
| [ ] {Part-time}  | | {2-line excerpt with highlighted query matches} | |
| [ ] {Contractor} | | {Effective/Updated} · {Owner} · {Doc ID/Ver}    | |
|                  | | [Quick action: Open PDF / Related Form]         | |
| Audience / Role  | +-------------------------------------------------+ |
| [ ] {All Staff}  |                                                     |
| [ ] {Managers}   | +-------------------------------------------------+ |
|                  | | [Policy Title Link]      [Category] [Status*]   | |
| Doc Status       | | {2-line excerpt with highlighted query matches} | |
| [x] {Current}    | | {Effective/Updated} · {Owner} · {Doc ID/Ver}    | |
| [ ] {Archived}   | +-------------------------------------------------+ |
|                  | (*e.g., [Updated recently] or [Superseded])         |
| Owner (collapsed)|                                                     |
| [+] Policy Owner | (If restricted items match -> see Section 2.4-A)    |
|                  +-----------------------------------------------------+
|                  | [R5d] {Showing 1-10 of N}   [<] [1] [2] [3] ... [>] |
+------------------+-----------------------------------------------------+
| [R6] {Policy unclear?} [Ask HR / Submit Ticket]  [Feedback on results] |
+------------------------------------------------------------------------+
```

**Structural Notes**
- **Two-way filter visibility:** Filter rail holds *all available facets* with live match counts `(n)`; active filter chips sit directly above results (`R5a`) so applied constraints stay visible even if the rail scrolls.
- **Quick-Rule Card (`R5b`):** Rendered *only* when query maps cleanly to a structured policy fact (e.g., daily meal cap, accrual rate, waiting period). Must always include **Scope Tag**, **Effective Date**, and **Source Link** — never an unattributed snippet.
- **Result Card Anatomy (fixed hierarchy):**
  1. Title link + Category & Applicability/Status tags (right-aligned)
  2. Excerpt (max 2 lines) with match marker slots
  3. Metadata row: Effective/Updated date · Owning team · Policy ID/Version
  4. Optional single secondary action (e.g., linked form or section jump)
- **Live region / focus:** Result count updates are announced cleanly; query stays in the input for quick refinement.

---

### 2.3 Zero-Results Recovery State

Query returned **0 accessible matches** under current query/filters/scope. Layout preserves the query and active filter state so users see *why* nothing matched and get immediate recovery paths.

```text
+------------------------------------------------------------------------+
| [R1] [Co/HR]       [Policies] [Forms] [Benefits] [Help]    [User/Role] |
+------------------------------------------------------------------------+
| [R2]  [ (search) {User query string}                [x]    [Search] ]  |
|       [R2b] Scope: {Location · Emp Type · Role Tier}    [Change scope] |
+------------------+-----------------------------------------------------+
| [R4] FILTERS     | [R5a] {0 results for "query"}                       |
|  [Clear all]     | Active: [Chip: Filter A x] [Chip: Filter B x]       |
|                  +-----------------------------------------------------+
| (Active facet    | [R5c] ZERO-RESULTS RECOVERY PANEL                   |
|  controls stay   |                                                     |
|  checked so user |  {No matching policies found in current view.}      |
|  can uncheck     |  {Echo: query + active filters + scope}             |
|  individually;   |                                                     |
|  0-count options |  -- Spelling / Synonym Recovery (if available) --   |
|  shown as (0))   |  {Did you mean:} [Suggested term] [Alt HR term]     |
|                  |                                                     |
|                  |  -- Relax Constraints (shown only if hits exist) -- |
|                  |  {N matches exist outside your current filters:}    |
|                  |  [Clear all filters]  [Search all locations]        |
|                  |  [Include archived policies]                        |
|                  |                                                     |
|                  |  -- Search Tips (compact 1-block list) --           |
|                  |  - {Tip slot: broader keywords / synonym}           |
|                  |  - {Tip slot: check policy ID or form name}         |
|                  |                                                     |
|                  |  -- Browse Core Categories Instead --               |
|                  |  [Leave & Time Off] [Expense Limits] [Benefits]     |
|                  |                                                     |
|                  |  -- Human Escalation --                             |
|                  |  {Can't find a policy covering your situation?}     |
|                  |  [Ask HR / Request clarification]                   |
+------------------+-----------------------------------------------------+
| [R6] {Footer utility links} [Glossary] [Full Policy Index]             |
+------------------------------------------------------------------------+
```

**Structural Notes**
- **Relaxed-scope probe:** Before showing a hard dead end, the UI structurally supports displaying counts from relaxed criteria (e.g., all locations, archived status, removed facet) with one-click recovery buttons.
- **Security distinction (important):** If matching policies exist *only* behind role restrictions, do **not** leak confidential titles or exact restricted counts when policy existence itself is sensitive. Use a neutral closing helper link (`[Check access or ask HR]`) unless security policy explicitly allows a generic gated-results notice (see 2.4-A).
- **Never clear the query** automatically; preserve it so typos or synonyms are easy to edit.

---

### 2.4 Restricted / Role-Gated Policy State

Covers **both** structural encounter modes: **(A)** restricted policy matching inside a normal search results page, and **(B)** landing directly on a gated policy (from a bookmark, Slack/email link, or clicking a stub card).

#### (A) Inline Mixed-Results Variant (inside `R5c` of Active Results)

Choose **one** security posture per policy tier:
1. **Discoverable-Locked Stub** (title/tier safe to expose, content hidden)
2. **Suppressed-Results Notice** (titles/counts confidential — only generic or threshold-safe notice)

```text
+------------------------------------------------------------------------+
| [R5c] (Allowed result cards appear normally above/below)               |
|                                                                        |
|  Option 1: Discoverable-Locked Stub Card (metadata-safe only)          |
|  +------------------------------------------------------------------+  |
|  | [lock] {Policy Title OR Generic Label}    [Role: Managers / HR]  |  |
|  | {Access reason: restricted to [Role/Region/Entity]}              |  |
|  | (NO excerpt, NO quick-rule summary, NO match highlights, NO PDF) |  |
|  | [Request access]   [View eligibility / contact owner]            |  |
|  +------------------------------------------------------------------+  |
|                                                                        |
|  Option 2: Suppressed-Results Notice (when titles cannot be shown)     |
|  +------------------------------------------------------------------+  |
|  | [lock] {Generic notice: Additional policies may be restricted    |  |
|  |         based on your current role or location.}                 |  |
|  | [Contact HR / Verify access tier]                                |  |
|  +------------------------------------------------------------------+  |
+------------------------------------------------------------------------+
```

#### (B) Full-Page / Direct-Link Restricted State

User navigated directly to a gated policy URL or clicked `[Request access]` / a locked stub. **R4 (Filter Rail)** is hidden; focus shifts to explaining access tier and safe next steps.

```text
+------------------------------------------------------------------------+
| [R1] [Co/HR]       [Policies] [Forms] [Benefits] [Help]    [User/Role] |
+------------------------------------------------------------------------+
| [R2]  [ (search) Search other policies...                  [Search] ]  |
|       [R2b] Scope: {Location · Emp Type · Role Tier}                   |
+------------------------------------------------------------------------+
| [R5] RESTRICTED ACCESS PANEL (single centered column, capped width)    |
|  +------------------------------------------------------------------+  |
|  | [lock] {Heading: Access Restricted}                              |  |
|  | {Policy ID / safe label — omitted if confidential}               |  |
|  |                                                                  |  |
|  | Why you are seeing this:                                         |  |
|  | +------------------------------+------------------------------+  |  |
|  | | Required access              | Your current profile         |  |  |
|  | | {Role / Group / Region}      | {User Role / Loc / Emp Type} |  |  |
|  | +------------------------------+------------------------------+  |  |
|  |                                                                  |  |
|  | Primary actions:                                                 |  |
|  | [Request temporary/role access]   [Return to search results]     |  |
|  |                                                                  |  |
|  | Safe fallback / alternatives:                                    |  |
|  | - {Public summary or employee-facing version link, if one exists}|  |
|  | - {Owner / HR team contact channel for exceptions}               |  |
|  | - {Wrong account/role? Switch profile / Report profile mismatch} |  |
|  +------------------------------------------------------------------+  |
+------------------------------------------------------------------------+
| [R6] {Footer utility links} [Ask HR] [Access Policy]                   |
+------------------------------------------------------------------------+
```

**Structural Notes**
- **Strict leakage rule:** Locked stubs and full-page gates never expose body text, highlighted snippets, attachments, or policy numeric limits.
- **Wrong-profile escape hatch:** Include `[Report profile mismatch]` / `[Switch scope]` where HRIS attributes (e.g., recently promoted manager or relocated employee) cause stale gating.
- **Request-access flow:** Keeps reference to the blocked policy ID/context so the employee does not retype details.

---

### 2.5 Slow Search Loading State

Prevents layout jump, keeps input/navigation usable, and escalates gracefully as latency grows.

```text
+------------------------------------------------------------------------+
| [R1] [Co/HR]       [Policies] [Forms] [Benefits] [Help]    [User/Role] |
+------------------------------------------------------------------------+
| [R2]  [ (search) {Active query string}              [x]  [Cancel/Stop]]|
|       [======== indeterminate progress strip across input bottom ====] |
|       [R2b] Scope: {Location · Emp Type · Role Tier}    (locked/active)|
+------------------------------------------------------------------------+
| [R3]  PROLONGED-WAIT BANNER (appears only after slow threshold)        |
|       {(i) Search is taking longer than usual...}  [Retry]  [Cancel]   |
+------------------+-----------------------------------------------------+
| [R4] FILTERS     | [R5a] {Status: Searching policies...}   [Sort (dis)]|
|  (keep mounted   |       Active: [Chip: Category x] (editable/queued)  |
|   at full layout +-----------------------------------------------------+
|   height; facet  | [R5c] FIXED-HEIGHT SKELETON LIST (matches card box) |
|   counts show    |                                                     |
|   placeholder    | +-------------------------------------------------+ |
|   dashes/bars)   | | [########## skeleton title ##########] [######] | |
|                  | | [############## skeleton line 1 ##############] | |
| - Category       | | [######### skeleton line 2 #########]           | |
|   [x] {--}       | | [####] · [######] · [#####]                     | |
|   [ ] {--}       | +-------------------------------------------------+ |
|                  |                                                     |
| - Applicability  | +-------------------------------------------------+ |
|   [ ] {--}       | | [######## skeleton title ########]     [######] | |
|   [ ] {--}       | | [############## skeleton line 1 ##############] | |
|                  | | [########### skeleton line 2 ###########]       | |
|                  | | [####] · [######] · [#####]                     | |
|                  | +-------------------------------------------------+ |
|                  |                                                     |
|                  | +-------------------------------------------------+ |
|                  | | [### skeleton title ###]               [######] | |
|                  | | [############## skeleton line 1 ##############] | |
|                  | +-------------------------------------------------+ |
|                  |                                                     |
|                  | FALLBACK SHORTCUTS (appears with prolonged banner)  |
|                  | {Jump directly while waiting:}                      |
|                  | [Leave & Time Off] [Expense Limits] [Benefits]      |
+------------------+-----------------------------------------------------+
| [R6] {Need urgent help?} [Ask HR / Open Ticket]                        |
+------------------------------------------------------------------------+
```

**Three-Stage Loading Structure**
1. **Fresh search / cold load:**
   - **Brief wait:** Keep search bar + filters mounted; suppress jarring spinner flashes before showing fixed-shape skeleton cards matching `R5c` card heights (prevents layout shift on resolve).
   - **Slow threshold:** Surface `R3` prolonged-wait banner with `[Retry]`, `[Cancel]`, and inline **core category shortcuts** so employees can bypass search and open Leave/Expenses/Benefits directly.
2. **Updating existing results (re-query or filter toggle):**
   - **Do NOT wipe existing results into skeletons immediately.** Keep prior result cards visible in a clearly marked **stale/dimmed state** with an `R3` banner (`{Updating results for "new query"...}`) and the progress strip under `R2` so users never mistake old results for answers to the new query.
3. **Timeout / failure handoff:**
   - If request exceeds hard timeout, swap skeletons cleanly for the **Error / Retry** state (preserving query and category fallback links).

---

## 3. Additional Edge & Sub-States (Full Coverage Matrix)

| State | Trigger | Structural Changes to Regions | Required Actions / Safeguards |
|---|---|---|---|
| **Typeahead / Suggestions Open** | User focuses and types in `R2` before submitting | Floating dropdown anchored directly beneath `R2` search input; grouped slots: `[Recent queries]`, `[Suggested terms]`, `[Direct policy jump (max 3)]` | Keyboard arrow/Enter/Esc support; clicking a direct jump navigates to policy without waiting for results page; hides restricted policy titles |
| **Profile / Scope Incomplete** | HRIS lacks user location, employment type, or role (e.g., new hire / contractor) | Persistent banner in `R3` prompting scope selection; `R2b` shows `{Location: Not set — select}` | `[Set temporary scope]` opens inline selector; never silently default to a single country's leave/benefits rule |
| **Superseded / Archived Policy Warning** | User toggles `Include archived` or hits a legacy policy | Result card carries `[Archived / Replaced]` badge + inline link to current version; `R3` stays visible explaining archived docs are included | Visual separation from active policies so expired expense caps aren't copied by mistake |
| **Degraded / Partial Search** | Excerpt service, facet counts, or quick-rule engine is unavailable while core index works | `R3` slim notice (`{Some metadata/filters temporarily unavailable}`); results still render title + category + updated date without snippet or `R5b` | Keep core policy links usable; degrade gracefully rather than failing the whole page |
| **Hard Error / Timeout** | Network failure or search backend error | `R5c` replaced by error panel: `{Search unavailable}`, echoed query, `[Retry search]`, plus core category browse links and `[Ask HR]` | Never lose typed query or selected filter state; retry replays exact request |
| **Session Expired / SSO Re-auth** | Idle token expiry while searching or filtering | Modal or full-panel intercept over `R5` preserving intended query/URL params; `[Sign in again]` | Return user directly to their query/policy post-auth rather than resetting to home |
| **Empty Category Browse** | User selects a category + filter combination with 0 docs | Same structure as **Zero-Results Recovery (2.3)**, except query echo shows selected `{Category + Scope}` instead of keyword text | Offer `[Remove scope filter]` and `[View all in Category]` |
| **No-Results + Restricted Link Ambiguity** | 0 public hits on query that may have gated docs | Same as **2.3**, without exposing gated policy names or exact counts (unless policy tier permits) | Neutral prompt: `[Need access to a restricted policy? Contact HR]` |

---

## 4. Narrow Phone Stacking & Responsive Reflow

### Desktop → Narrow Phone Region Mapping

| Desktop Region | Narrow Phone Stack Position | Structural Adaptation |
|---|---|---|
| **R1** Global Shell Header | **1. Compact Top Bar** | Collapse nav links into `[Menu]` drawer; keep `[HR Portal Home]` label + `[User/Role]` icon button |
| **R2** Search Input | **2. Sticky Search Strip** | Full-width input + inline `[x]` clear + compact search icon button; pins compactly during scroll (no giant header hero once scrolled) |
| **R2b** Scope Bar | **3. Inline Control Row** | Compresses into a tappable `[Scope: US · FTE v]` pill sharing a single horizontal strip with `[Filters (N)]` and `[Sort]` |
| **R4** Left Filter Rail | **Collapsed → Bottom Sheet / Full-Screen Drawer** | **Never stacked vertically above results.** Triggered by `[Filters (N)]` button in Control Row; active count badge reflects applied facets |
| **R5a** Active Chips | **4. Horizontal Scroll Chip Row** | Shown only when `N > 0` filters active; single swipeable row + trailing `[Clear all]` — never wraps into a tall multi-line stack |
| **R3** Context / Alert Slot | **5. Full-Width Compact Banner** | Slim stacked notice (message on top, single action link/button underneath if long) |
| **R5a** Result Count | **6. Compact Meta Line** | `{N results}` left-aligned; quiet info/lock icon opens restricted info sheet if applicable |
| **R5b** Quick-Rule Card | **7. Full-Width Summary Card** | Key-value pairs stack vertically inside card; scope tag + source link remain visible |
| **R5c** Result Cards | **8. Single-Column Vertical Stack** | Full-width cards; max 2 tags next to/below title; excerpt capped cleanly; metadata condensed onto 1–2 wrapping lines; secondary quick action kept to 1 link or moved into policy detail |
| **R5d** Pagination | **9. `[Load more]` + Count** | Single full-width `[Load more (showing X of N)]` button (replaces multi-page numbered strip on narrow screens) |
| **R6** Escalation & Footer | **10. Compact Footer Stack** | Full-width `[Ask HR]` button above vertical utility links |

### Phone Default Stack Wireframe (Active Results)

```text
+------------------------------------+
| [Menu]  HR Policies         [User] |  <- R1 Compact Header
+------------------------------------+
| [ (search) {Query string} [x] [>] ]|  <- R2 Sticky Search Strip
+------------------------------------+
| [Filters (2)]  [Sort v] [Scope v]  |  <- Control Row (opens drawers)
| (Leave x) (Current x) [Clear all]  |  <- Scrollable Chip Row (if >0)
+------------------------------------+
| {N results}                        |  <- Meta line
+------------------------------------+
| [R3 Conditional Banner slot]       |  <- Collapsed when unused
+------------------------------------+
| [R5b Quick-Rule Card]              |  <- Optional high-conf answer
|  {Rule label} [Applies to you]     |
|  {Key limit / value}               |
|  Source: [Policy] · {Eff date}     |
+------------------------------------+
| [R5c Result Card 1]                |
|  [Policy Title Link]               |
|  [Category] [Loc]                  |
|  {2-line matching excerpt...}      |
|  {Updated} · {Owner} · {Doc ID}    |
+------------------------------------+
| [R5c Result Card 2]                |
|  [Policy Title Link]               |
|  [Category] [Updated badge]        |
|  {2-line matching excerpt...}      |
|  {Updated} · {Owner} · {Doc ID}    |
+------------------------------------+
| [lock] {Restricted stub if allowed}|
|  {Title / Generic label}           |
|  {Role tier} · [Request access]    |
+------------------------------------+
|   [ Load more (10 of N) ]          |  <- R5d Touch-friendly paging
+------------------------------------+
| {Can't find it?}                   |  <- R6 Escalation
|   [ Ask HR / Open Ticket ]         |
| [Glossary]  [All Policies]         |
+------------------------------------+
```

### Phone Filter Drawer (Overlay Opened via `[Filters (N)]`)

```text
+------------------------------------+
| Filters                 [Close x]  |  <- Drawer Header (sticky)
+------------------------------------+
| Category                           |  <- Scrollable Facet Body
|  [x] {Leave & Time Off (n)}        |
|  [ ] {Expense Limits (n)}          |
|  [ ] {Benefits Eligibility (n)}    |
| ---------------------------------- |
| Applicability / Location           |
|  [x] {User Location (n)}           |
|  [ ] {All Locations (n)}           |
| ---------------------------------- |
| Employment Type              [+]   |  <- Collapsed accordions keep
| Audience / Role              [+]   |     drawer scannable
| Document Status              [+]   |
+------------------------------------+
| [Clear all]   [Show {N} results]   |  <- Sticky Footer (live count)
+------------------------------------+
```

### Narrow Phone State Adaptations (All Remaining States)

- **Initial State:** 3 core category cards stack **vertically** (or 1-line rich list rows with icon + title + count) so all 3 core domains fit on the first screen under the search box; `Most Used` and `Recent` stack vertically (or behind a compact 2-tab switcher `[Popular | Recent]`).
- **Zero-Results Recovery:** Buttons (`[Clear filters]`, `[Search all locations]`, `[Include archived]`) stack **full-width** vertically in priority order; category fallback renders as compact stacked links; `[Ask HR]` pinned cleanly below.
- **Restricted (Full Page):** Comparison table (`Required access` vs. `Your profile`) stacks as two labeled rows instead of side-by-side columns; `[Request access]` sits above `[Return to search]` as stacked full-width buttons.
- **Slow Search Loading:** Keep sticky search bar + Control Row mounted; render **2–3 skeleton cards** sized to phone card anatomy (avoiding excessive empty scrolling); prolonged-wait banner puts `[Retry]` and `[Cancel]` side-by-side beneath the status text, with stacked category fallback links below.
- **Typeahead on Phone:** Expands into a clean full-width list below the sticky input (occupying available space above the soft keyboard) with large tap targets and an explicit `[Cancel]` control to dismiss.

---

## 5. Structural State-Transition Summary

| Current State | Trigger | Next State | State Data Preserved |
|---|---|---|---|
| Initial | Type characters | Typeahead Open | Input text |
| Initial / Typeahead | Submit query or click category | Slow Loading → Active Results | Query, scope |
| Initial | Open direct policy link (unauthorized) | Full-Page Restricted | Target policy ref |
| Active Results | Edit query / toggle filter | Slow Loading (stale-results mode) → Active Results | Previous results (dimmed) + new query/filter set |
| Slow Loading | Delay exceeds slow threshold | Slow Loading + Prolonged Banner + Browse Fallback | Query, filters, scope |
| Slow Loading | User clicks `[Cancel]` | Previous state (Initial or Active Results) | Restored prior query/results |
| Slow Loading | Hard timeout / backend error | Error / Retry | Query, filters, scope |
| Any Search | 0 accessible hits returned | Zero-Results Recovery | Query, active filters, scope |
| Zero-Results | Click `[Clear filters]` / `[Search all locations]` | Slow Loading → Active Results (or Zero-Results if still 0) | Query (updated filters/scope) |
| Active Results | Match hits restricted policy | Active Results + Inline Locked Stub or Suppressed Notice | Allowed results + query |
| Inline Locked Stub | Click `[Request access]` or stub title | Full-Page Restricted (or Request Drawer) | Origin search URL for `[Return]` |
| Any State | Viewport narrows to phone width | Single-column stack; `R4` moves into Filter Drawer | Query, active filters, sort, scope |

### Open Structural Decisions to Confirm Before High-Fidelity Design
1. **Restricted visibility policy:** For each restricted category (e.g., Executive Comp, HR Investigations, Manager PIP guides), should search show **discoverable-locked stubs** or **suppress titles entirely** with a generic notice?
2. **Quick-Rule Card (`R5b`) scope:** Should structured rule answers (e.g., dollar meal caps, leave day counts) ship in v1, or start with ranked document results + excerpts only?
3. **Scope editing (`R2b`):** Can employees freely switch location/employment type to preview rules for another group (e.g., relocating or managing a remote report), or should switching be locked to HRIS profile?
