Below is the low-fidelity wireframe structure and state specification for an internal HR policy search page covering leave rules, expense limits, and benefits eligibility. Everything stays at the structural level (regions, slots, hierarchy, and behavior) without visual styling tokens.

---

### 1. Page Regions & Desktop Master Skeleton

Use a **single-column search header** above a **2-column core** (left filter rail + main content canvas). On very wide monitors, an optional right utility rail can hold "Ask HR" and "Related Forms"; on standard laptops, keep it stacked beneath results so the reading column stays comfortable.

```text
+--------------------------------------------------------------------------+
| [Logo] HR Policy Portal    [Profile Scope]      [Ask HR] [Account/Menu]  |
+--------------------------------------------------------------------------+
| [ Search: leave rules, expense limits, benefits...      (x)  [Search] ]  |
| Scope: [US-TX / Full-Time / IC] [Change scope]   [? Search tips]         |
+--------------------------------------------------------------------------+
| [ Contextual strip: Quick-browse topics (pre-search) or collapsed bar ]  |
+--------------------+-----------------------------------------------------+
|                    | [ Results Summary | Active Filter Chips | Sort v ]  |
| LEFT FILTER RAIL   +-----------------------------------------------------+
| (Hidden/collapsed  | [ Status / Version / Scope Notice Banner (opt.)  ]  |
|  on pre-search;    +-----------------------------------------------------+
|  sheet on phone)   | [ Pinned Quick-Answer / Policy Snapshot (opt.)   ]  |
|                    +-----------------------------------------------------+
| - Category         |                                                     |
| - Location/Region  |  MAIN CONTENT / RESULTS CANVAS                      |
| - Worker Type      |  (Repeatable single-column policy cards)            |
| - Role Level       |                                                     |
| - Doc Type         |  [ Result Card ] ...                                |
| - Status / Date    |  [ Pagination / Load More ]                         |
|                    +-----------------------------------------------------+
| [Reset rail]       | [ Fallback Block: Ask HR / Related Forms/Tickets ]  |
+--------------------+-----------------------------------------------------+
| Footer: [Governing policy note] [Full Handbook] [HR Support] [Archive]   |
+--------------------------------------------------------------------------+
```

| Region | Role / Purpose | Key Structural Slots | Laptop | Narrow Phone |
| :--- | :--- | :--- | :--- | :--- |
| **Global App Bar** | Orient & expose account/help | Portal link, scope badge, Ask HR, menu/profile | Single top row | Compact row; icons + short title |
| **Search Header** | Primary task entry & scope control | Search input, clear `(x)`, submit, active scope chip + `[Change]` | Full-width; compacts after search | Full-width; sticky on scroll |
| **Topic / Quick Strip** | Browse entry before typing | Leave, Expenses, Benefits, Equipment, Conduct | Horizontal pills or tile grid | 2-col compact tiles or scroll strip |
| **Left Filter Rail** | Narrow by HR applicability | Facets w/ counts, section toggles, group reset | Sticky left rail (active states) | Hidden behind `[Filters (N)]` sheet |
| **Summary & Chip Bar** | Feedback on active query/filters | Result count, removable query/filter/scope chips, sort dropdown | Above results canvas | Count + `[Filters]`/`[Sort]` row; horizontal chip strip |
| **Notice Banner (opt.)** | System, scope, or version alerts | Upcoming policy notice, slow-search alert, scope-broadened warning | Full width of main column | Full width above cards |
| **Quick-Answer Slot (opt.)** | Surface exact numeric rules fast | Rule headline, key limits/dates, eligibility tag, source section link | Top of main column | Compact collapsible card |
| **Main Content Canvas** | Primary scannable list / state view | Result cards, empty recovery panel, gated panel, skeletons | Single readable column | Full-width vertical card stack |
| **Fallback / Utility Block** | Catch unresolved HR questions | `Ask HR` (passes query), quick forms (request leave, submit expense) | Below results (or wide right rail) | Bottom stacked card |
| **Governance Footer** | Legal/version clarity | Effective policy disclaimer, full handbook PDF, archive, HR channel | Bottom bar | Vertical link list |

> **Why scope lives inside the Search Header:** Leave accruals, expense thresholds, and benefits eligibility depend heavily on **location/jurisdiction, worker type (FTE vs. contractor), and role level**. Making the auto-applied employee profile visible directly beneath the search bar prevents employees from reading a policy that does not apply to them.

---

### 2. Initial State (Before Searching)

The filter rail is **intentionally omitted or collapsed** here so the landing state feels actionable rather than presenting an empty list with dead checkboxes.

```text
+--------------------------------------------------------------------------+
| [Logo] HR Policy Portal    [Profile Scope]      [Ask HR] [Account/Menu]  |
+--------------------------------------------------------------------------+
|  Find HR Policies                                                        |
|  +--------------------------------------------------------------------+  |
|  | [o] Search leave rules, expense limits, benefits...     [ Search ] |  |
|  +--------------------------------------------------------------------+  |
|  Showing defaults for: [US-TX / Full-Time / IC]  [Change]                |
|  Try: [parental leave]  [meal per diem]  [dental eligibility]            |
+--------------------------------------------------------------------------+
|  Browse by topic                                                         |
|  +----------------------+ +----------------------+ +------------------+  |
|  | [Icon] Leave & Time  | | [Icon] Expenses &    | | [Icon] Benefits  |  |
|  | PTO, parental, sick  | | Travel, meals, caps  | | Health, 401k     |  |
|  +----------------------+ +----------------------+ +------------------+  |
|  +----------------------+ +----------------------+ +------------------+  |
|  | [Icon] Remote/Equip  | | [Icon] Pay & Tax     | | [Icon] Conduct & |  |
|  | Stipends, hardware   | | Cycles, bonuses      | | Compliance       |  |
|  +----------------------+ +----------------------+ +------------------+  |
+------------------------------------------+-------------------------------+
|  Recent Policy Updates                   |  Quick Lookups / Saved        |
|  - [Date] [Title] [Updated/Upcoming]     |  - [Saved policy link]        |
|  - [Date] [Title] [Updated/Upcoming]     |  - [Most viewed policy link]  |
|  [View all policy changes]               |  - [Open HR ticket / Ask HR]  |
+------------------------------------------+-------------------------------+
| Footer: [Governing policy note] [Full Handbook] [HR Support] [Archive]   |
+--------------------------------------------------------------------------+
```

**Structural notes:**
- **Typeahead layer (on focus/typing):** Dropdown anchored directly under the input with 3 grouped slots: `Recent searches`, `Matching policy titles` (direct jump), and `Suggested synonyms` (e.g., `"mat leave"` -> `Parental Leave`).
- **Unknown profile edge case:** If HRIS metadata (location/worker type) is missing, swap the `Showing defaults for` line into an inline prompt asking the employee to pick a location/worker type before filtering rules out silently.

---

### 3. Active Results State

The search header compacts vertically so the summary bar, optional quick-answer slot, and at least 1–2 result cards sit above the fold on a laptop.

```text
+--------------------------------------------------------------------------+
| [Logo] HR [Search: hotel expense limit     (x) [Search]] [Ask HR] [Acct] |
| Scope: [US-TX / Full-Time / IC] [Change]                                 |
+--------------------+-----------------------------------------------------+
| FILTERS   [Reset]  | 14 results for "hotel expense limit"  Sort:[Rel. v] |
|                    | Chips: [Expenses x] [US-TX / FTE x]  [Clear all]    |
| v Category         +-----------------------------------------------------+
|   [x] Expenses (8) | [Notice (opt.): 2027 Travel Policy effective Jan 1] |
|   [ ] Leave    (2) +-----------------------------------------------------+
|   [ ] Benefits (0) | QUICK ANSWER  [Applies to you]   [Effective Date]   |
|                    | [Topic Headline: Domestic Hotel Nightly Limit]      |
| v Jurisdiction     | [Key value: $X / night]  | [Approval rule: >$X]     |
|   [x] US-TX    (9) | Source: [Travel & Expense Policy > Lodging]         |
|   [ ] All US   (5) +-----------------------------------------------------+
|   [ ] Global   (0) | RESULT CARD (repeatable anatomy)                    |
|                    | [Expenses] [Policy] [Applies to you]  [Bookmark]    |
| v Worker Type      | [Title: Domestic & International Travel Policy]     |
|   [x] FTE      (11)| Path: Expenses Handbook > Lodging > Nightly Caps    |
|   [ ] Contr.   (3) | Snippet: "...matches [hotel expense limit]..."      |
|                    | Jump: [Eligibility] [Caps table] [How to submit]    |
| v Role Level       | Effective: YYYY-MM-DD | Updated: YYYY-MM-DD | Owner |
|   [ ] All      (12)+-----------------------------------------------------+
|   [ ] Manager  (2) | [INLINE RESTRICTED CARD — see State 4, Variant A]   |
|                    | [Lock] [Policy Category] [Manager role required]    |
| > Doc Type         | [Generic title / Opaque title]  [Ask / Request]     |
| > Status / Version +-----------------------------------------------------+
|                    | [Showing 1-10 of 14]   [< Prev  1  2  Next >]       |
+--------------------+-----------------------------------------------------+
| [ Didn't find the exact rule? Ask HR (includes current query) | Forms ]  |
+--------------------------------------------------------------------------+
```

**Result Card Slot Rules:**
- **Eyebrow row:** Category tag + Document type (`Policy`, `FAQ`, `Table`, `Form`) + Applicability badge (`Applies to you`, `All US`, `Managers only`) + quiet save/bookmark control.
- **Title + breadcrumb path:** Always shows where the document sits in the HR hierarchy (disambiguates identical titles like `"Parental Leave"` across countries).
- **Excerpt / snippet:** Text region highlighting matched terms; **never rendered for restricted cards**.
- **Jump anchors (optional):** 2–3 direct section links for long policies so users skip straight to `Eligibility`, `Limits`, or `Request Process`.
- **Metadata row:** Effective date, last updated date, and policy owner/team (signals whether the rule is current).
- **Dual-version policies:** When a rule has a scheduled revision, attach an inline `[Upcoming version: Jan 1]` tag rather than mixing conflicting excerpts silently.
- **Zero-count facets:** Keep unchecked zero-count facets visible but muted (or collapsed) rather than hiding them suddenly, unless they cause confusion.

---

### 4. Zero-Results Recovery State

Preserve the query text inside the input and keep active filter/scope chips visible so the user immediately sees *why* nothing matched. Recovery actions are ordered **from least destructive to broadest**.

```text
+--------------------------------------------------------------------------+
| [Logo] HR [Search: sabatical pto           (x) [Search]] [Ask HR] [Acct] |
| Scope: [US-TX / Full-Time / IC] [Change]                                 |
+--------------------+-----------------------------------------------------+
| FILTERS   [Reset]  | 0 results for "sabatical pto"                       |
|                    | Chips: [Leave x] [Managers only x] [US-TX x]        |
| (Keep active       +-----------------------------------------------------+
|  filters visible   |                                                     |
|  so user can       |   No matching policies found                        |
|  uncheck them;     |   Reason: No hits within active filters & scope.    |
|  mute 0-count      |                                                     |
|  options)          |   1. Broaden your search:                           |
|                    |      [Remove "Managers only" (3 matches)]           |
|                    |      [Search all locations instead of US-TX (5)]    |
|                    |      [Clear all filters]                            |
|                    |                                                     |
|                    |   2. Did you mean / Try related terms:              |
|                    |      [sabbatical leave]   [extended unpaid leave]   |
|                    |                                                     |
|                    |   3. Browse core policy areas:                      |
|                    |      [Leave & Time] [Expenses] [Benefits]           |
|                    |                                                     |
|                    |   4. Still stuck?                                   |
|                    |      [Ask HR about "sabatical pto"]                 |
|                    |      (Pre-fills ticket with query & active scope)   |
|                    |                                                     |
+--------------------+-----------------------------------------------------+
| Footer: [Governing policy note] [Full Handbook] [HR Support] [Archive]   |
+--------------------------------------------------------------------------+
```

**Recovery Hierarchy Rules:**
1. **Explain the empty state** — distinguish *"no hits under active filters/scope"* from *"no policy matches this term anywhere"*.
2. **Preview-counted relaxations** — only show buttons for active constraints; showing match counts prevents blind toggling.
3. **Spelling & HR jargon bridge** — map informal employee terms (`"mat leave"`, `"WFH stipend"`, `"bereavement"`) to official policy wording.
4. **Category fallback** — quick links back to Leave, Expenses, and Benefits without requiring a fresh search.
5. **Context-carrying HR escalation** — pass the failed query string and employee scope into the Ask HR ticket slot (and optionally log it internally to spot missing policy terms).

---

### 5. Restricted / Role-Gated Policy State

HR policies require gating for **role** (People Manager vs. IC), **worker type** (FTE vs. contractor), **jurisdiction** (EU/CA vs. TX), and **HR/Exec-only SOPs**. Keep this state structurally distinct from Zero Results so employees know when access—not policy existence—is the blocker.

#### Variant A: Inline Restricted Card (Mixed Results)
Appears inside an otherwise normal Active Results list when a matching policy is outside the employee's access group.

```text
+-----------------------------------------------------+
| [Lock] [Category Tag]  [Role/Group Required Badge]  |
| [Safe Title — OR "Restricted Policy Match"]         |
| Eligibility: Requires [People Manager] access.      |
| (No excerpt, no numeric limit, no file preview)     |
| [Request access]   [Ask HR]                         |
+-----------------------------------------------------+
```

#### Variant B: Blocked Policy Detail View / All-Matches-Restricted Search View
Used when an employee opens a gated policy link directly, or when a search yields matches that are *all* gated.

```text
+--------------------------------------------------------------------------+
| [Logo] HR [Search: manager separation guide (x) [Search]] [Ask HR][Acct] |
| Scope: [US-TX / Full-Time / IC] [Change]                                 |
+--------------------------------------------------------------------------+
|  < [Back to search results]                                              |
|                                                                          |
|  +--------------------------------------------------------------------+  |
|  |  [Lock Icon]  Access Restricted                                    |  |
|  |  [Policy Label or "Restricted HR Policy"]  [Ref ID: POL-XXX]       |  |
|  |                                                                    |  |
|  |  Why you see this:                                                 |  |
|  |  Signed in as [US-TX / Full-Time / IC].                            |  |
|  |  Required access: [People Manager] or [HRBP].                      |  |
|  |                                                                    |  |
|  |  (No policy body, snippet, dollar cap, or download slot rendered)  |  |
|  |                                                                    |  |
|  |  [ Primary: Request Access / Contact Policy Owner ]                |  |
|  |  [ Secondary: Check Account / Return to Results   ]                |  |
|  |                                                                    |  |
|  |  Expected path: Request goes to [People Ops / Manager approval].   |  |
|  +--------------------------------------------------------------------+  |
|                                                                          |
|  +--------------------------------------------------------------------+  |
|  |  Allowed Alternative / Overview (optional — show only if public)   |  |
|  |  [Employee Overview: Transitions & Offboarding]  [Open summary]    |  |
|  +--------------------------------------------------------------------+  |
+--------------------------------------------------------------------------+
```

**Confidentiality / metadata-leak rule (wireframe constraint):**
- **Non-sensitive existence** (e.g., Manager Hiring Guide, FTE Benefits Plan): show generic title, eligibility group, and `Request access` slot.
- **Sensitive existence** (e.g., restructuring, executive comp, confidential HR investigation SOPs): **omit from result counts and hide lock cards entirely**; fall through to standard Zero Results instead of revealing that a restricted document exists.

---

### 6. Slow Search Loading State (and Timeout Companion)

Do **not** lock the screen with a modal spinner. Keep the search bar, scope pill, and filter rail stable and interactive while scaling feedback across delay tiers.

| Delay Tier | UI Response | Interactivity Rule |
| :--- | :--- | :--- |
| **Tier 1 (< 300ms)** | Keep previous results visible; subtle hairline progress indicator under search bar | Fully interactive; avoids skeleton flash |
| **Tier 2 (0.3s–3s)** | Replace results canvas with layout-matched skeleton cards; dim/mark filter counts as updating | Input editable, clearable, filters toggleable (latest request wins) |
| **Tier 3 (> 3s–5s)** | Add quiet inline status banner above skeletons + non-blocked fallback links | User can `[Cancel]`, `[Retry]`, or jump to static category/handbook links |
| **Tier 4 (Timeout/Err)** | Replace skeletons with inline Error Recovery panel (separate from Zero Results) | Query & filters stay intact; `[Retry search]`, browse categories, Ask HR |

```text
+--------------------------------------------------------------------------+
| [Logo] HR [Search: parental leave          (x) [Search]] [Ask HR] [Acct] |
| Scope: [US-TX / Full-Time / IC] [Change]                                 |
| [==== thin progress bar across bottom edge of search header ====         |
+--------------------+-----------------------------------------------------+
| FILTERS (stay      | [=======]  results...              Sort:[Rel. v]   |
|  enabled; counts   | [Chips remain visible & removable]                  |
|  dimmed/pending)   +-----------------------------------------------------+
|                    | [Tier 3 banner — appears only after ~3s delay]      |
| v Category         | [o] Still searching policy index...  [Cancel]       |
|   [x] Leave   (--) | Browse now: [Leave] [Expenses] [Benefits] [PDF]     |
|   [ ] Expense (--) +-----------------------------------------------------+
|                    | [SKELETON QUICK-ANSWER — exact reserved height]     |
| v Jurisdiction     | [=========]   [======]                              |
|   [x] US-TX   (--) | [===========================]                       |
|   [ ] All US  (--) | [==================]                                |
|                    +-----------------------------------------------------+
| v Worker Type      | [SKELETON RESULT CARD 1]                            |
|   [x] FTE     (--) | [====] [====] [========]                            |
|                    | [========================]                          |
|                    | [=======================================]           |
|                    | [=================================]                 |
|                    | [==============] [========]                         |
|                    +-----------------------------------------------------+
|                    | [SKELETON RESULT CARD 2]                            |
|                    | [====] [====] [========]                            |
|                    | [=========================]                         |
|                    | [======================================]            |
+--------------------+-----------------------------------------------------+
```

**Timeout / Search Service Error Slot (Tier 4 replacement inside main canvas):**
- Heading: `Search is temporarily unavailable`
- Body: `Your query "[query]" wasn't lost. Try again or browse static guides.`
- Actions: `[Retry search]` + direct links to `[Leave Handbook]`, `[Expense Guide]`, `[Benefits Summary]`, and `[Ask HR]`.

**Layout stability rule:** Skeleton blocks match the height/slot structure of the real Quick-Answer and Result Card so content never shifts vertically when results resolve.

---

### 7. Narrow Phone Screen Stacking (~320px–430px)

On mobile, the left filter rail collapses into a **bottom sheet drawer**, chips become a **single-line horizontal scroll strip**, and cards drop secondary metadata to prioritize fast thumb-scanning.

#### Phone Active Results Stack + Filter Bottom Sheet

```text
 Active Results (Phone)               Filter Drawer (Bottom Sheet)
+------------------------------+     +------------------------------+
| [Menu]  HR Policies  [Help]  |     |         [  grab bar  ]       |
+------------------------------+     |  Filters            [Reset]  |
| [ Search: hotel limit (x) ]  |     +------------------------------+
| [US-TX / FTE / IC  Edit v]   |     |  Category                    |
+------------------------------+     |  [x] Expenses           (8)  |
| [Filters (2)]   [Sort: Relv] |     |  [ ] Leave              (2)  |
| [Expenses x][US-TX x]  -->   |     |  [ ] Benefits           (0)  |
+------------------------------+     |  --------------------------  |
| 14 results                   |     |  Jurisdiction                |
+------------------------------+     |  [x] US-TX              (9)  |
| QUICK ANSWER  [Applies]      |     |  [ ] All US             (5)  |
| Hotel Nightly Limit          |     |  --------------------------  |
| $X/night | Updated YYYY-MM   |     |  Worker Type                 |
| [Expand details v]           |     |  [x] Full-Time         (11)  |
+------------------------------+     |  [ ] Contractor         (3)  |
| [Expenses][Policy][Applies]  |     |  --------------------------  |
| Travel & Lodging Policy      |     |  > Role Level                |
| Snippet line 1...            |     |  > Doc Type / Status         |
| Snippet line 2...            |     +------------------------------+
| Eff. YYYY-MM-DD              |     |  [Clear]  [Show 14 results]  |
+------------------------------+     +------------------------------+
| [Lock][Expenses][Mgr Only]   |      (Sticky bottom action bar)
| Restricted Policy Match      |
| [Request access]             |
+------------------------------+
|     [ Load more (10/14) ]    |
+------------------------------+
|  Ask HR / Submit a ticket    |
|  [Open HR request]           |
+------------------------------+
| Footer links (stacked)       |
+------------------------------+
```

#### Phone State-by-State Stacking Deltas

- **Pre-Search (Initial):** Compact top bar -> full-width search bar -> tappable scope pill (`US-TX / FTE / Edit v`) -> example query pills (horizontal scroll) -> **2-column compact topic tiles** (Leave, Expenses, Benefits, Equipment, Pay, Conduct) -> stacked `Recent Updates` list -> stacked `Quick Lookups / Ask HR` block.
- **Active Results:** Sticky compact search bar (hides page title on scroll) -> `[Filters (N)]` + `[Sort v]` side-by-side row -> single-line horizontal chip strip (scrolls instead of wrapping across 3–4 rows) -> collapsible Quick-Answer card -> single-column stacked result cards (hide deep breadcrumb paths and jump anchors unless moved into an optional horizontal scroll strip; show Owner/Review details inside the policy view) -> `[Load more]` button instead of dense numbered pagination -> `Ask HR` card below results.
- **Zero Results:** Search bar (query preserved) -> `[Filters (N)]` + active chip strip -> stacked vertical recovery card: (1) diagnosis, (2) **full-width stacked** relaxation buttons with match counts, (3) wrapping typo/synonym pills, (4) stacked core category links, (5) full-width `Ask HR` CTA.
- **Restricted / Role-Gated:** Top bar + live search bar -> `< Back` link -> single vertical card with Lock + Required Role badge + non-leaky explanation -> **full-width stacked buttons** (`Request access`, then `Return to results`) -> optional allowed overview card stacked beneath.
- **Slow Loading:** Sticky search bar + thin progress bar -> `[Filters]`/`[Sort]` remain visible -> optional Tier 3 banner stacks above cards (`Still searching...` + `[Cancel]` + horizontal category links) -> 3–4 full-width simplified skeleton cards.

---

### 8. Full State Coverage Matrix

| State | Trigger | Core Layout Change | Primary User Action |
| :--- | :--- | :--- | :--- |
| **Initial (Pre-Search)** | Page load, empty query | Rail hidden; topic grid + updates + quick lookups | Type query or tap topic tile |
| **Typeahead / Focus** | Input focused / typing | Grouped dropdown anchored under input | Jump to policy or submit query |
| **Active Results** | Query submitted, >=1 allowed hit | Rail visible (sheet on phone); summary, optional quick answer, cards | Scan, refine, open policy |
| **Mixed Results** | Allowed + non-sensitive restricted hits | Inline `[Lock]` cards inside normal list (no snippets) | Open allowed or request access |
| **Superseded / Dual Version** | Policy has upcoming change | Banner/badge inside result + quick answer flags effective date | Toggle current vs. upcoming |
| **Zero Results** | Query/filters yield 0 visible hits | Recovery panel w/ preview-counted relaxations & synonyms | Remove constraint or ask HR |
| **Restricted (Direct / All-Gated)** | Direct gated URL or all hits gated | Blocked card w/ reason, safe alternative, no content leak | Request access or return |
| **Slow Loading (T1–T3)** | Response delayed | Progress line -> skeletons -> delayed banner + static links | Wait, edit query, cancel, browse |
| **Timeout / Search Error (T4)** | API failure / timeout | Error panel preserving query + static handbook links | Retry search or ask HR |
| **Missing Scope / Profile** | Incomplete HRIS metadata | Prompt inside scope row asking for location/worker type | Select scope to apply rules |
| **Session Expired / SSO** | Auth token lapsed | Inline/full SSO prompt **preserving query & filter params** | Re-authenticate and resume |
| **Policy Detail / Preview** | User clicks a result card | Laptop: full doc page or split preview pane; Phone: full pushed view | Read, bookmark, copy link, jump |

---

### 9. Key Structural Decisions to Confirm Next
- **Confidentiality boundary:** Define which gated policies may show a generic title + `[Request access]` versus those that must be silently omitted from counts and results.
- **Quick-Answer scope:** Restrict the pinned summary slot to structured, HR-authored fields (limits, days, effective date, eligibility) rather than unreviewed auto-summaries so dollar/leave errors don't mislead employees.
- **Detail-opening pattern on laptop:** Confirm whether clicking a result opens a dedicated policy page or a right-side quick-preview pane alongside the results list.
- **Filter default policy:** Confirm whether auto-applied employee scope (`Location / Worker Type`) filters strictly by default or shows `Applies to you` first while keeping `All regions` one click away.
