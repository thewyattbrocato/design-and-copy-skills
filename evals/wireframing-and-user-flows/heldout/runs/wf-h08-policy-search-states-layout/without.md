Below is the low-fidelity wireframe structure and full state coverage for an internal HR policy search page supporting laptop and mobile lookups across leave rules, expense limits, and benefits eligibility. All layouts stay at structural/wireframe level using placeholder slots (`[ ]`) rather than visual styling or real policy figures.

---

## 1. Page Regions (Master Blueprint)

Every state uses the same outer frame so employees never lose orientation or the search input.

| Region | Purpose | Key Structural Slots | Laptop | Narrow Phone |
|---|---|---|---|---|
| **R1. Global Bar** | Intranet navigation and user context | Intranet home link, app label, employee context/profile menu, HR help link | Top single row (persistent) | Compact single row (menu icon, label, profile icon) |
| **R2. Search Command Band** | Primary query entry and scope control | Page title (initial only / compact after search), search input, clear (`x`), submit, active scope chip (`[Location] · [Worker Type]`) | Full-width within container; prominent on initial, compacted on results | Full-width input; sticky-on-scroll option on results |
| **R3. Query & Filter Meta Bar** *(post-search)* | Summarize query, active filters, and sort | Result count, query echo, removable active-filter chips, `Clear all`, sort selector | Horizontal strip directly under R2 | Two compact rows: `[Filters (N)]` + `[Sort v]` over scrollable chip strip |
| **R4. Filter / Facet Rail** *(post-search)* | Narrow results by HR dimensions | Category, Location/Jurisdiction, Employee Type, Access Tier, Last Updated, `Reset` | Left sidebar (`~25%` width) | Hidden behind bottom-sheet / full-screen drawer triggered from R3 |
| **R5. Primary Content Region** | Renders the active state | Discovery grid, optional Quick-Answer fact card, policy result rows, zero-results recovery, restricted gate, or loading skeletons | Right main column (`~75%`, capped to readable measure) | Full-width single column |
| **R6. Escalation / Support Band** | Off-ramp when self-serve fails | `Ask HR` trigger (passes query/context), HR SLA note, feedback link | Below R5 | Full-width stacked block below R5 |
| **R7. Governance Footer** | Trust and freshness baseline | Policy index last-sync timestamp, ownership/feedback link, intranet links | Compact single row | Stacked links |

**Key HR-Specific Scope Controls:** Because leave rules, expense limits, and benefits eligibility depend on where and how an employee works, R2 always displays an editable **Policy Scope** chip (pre-populated from the signed-in profile, e.g., `[US · Full-Time]`) so employees know *which* policy version is being searched without guessing.

---

## 2. Structural Wireframes (Laptop / Desktop, `>= 1024px`)

### A. Initial State (Before Searching)

Establishes scope immediately, puts the search box above the fold, and provides direct browse entry points so employees who do not know exact policy terms can start in one click.

```text
+--------------------------------------------------------------------------+
| R1: [Intranet]  HR Policy Hub                [Profile/Role]  [HR Help]   |
+--------------------------------------------------------------------------+
| R2:  HR Policy Search                                                    |
|      [ Search leave, expenses, benefits, or policy titles... ] [Search]  |
|      Scope: [Location: X] [Worker Type: Y] [Change]                      |
|      Try:   [parental leave]  [meal limit]  [benefits eligibility]       |
+--------------------------------------------------------------------------+
| R5:  BROWSE BY TOPIC                                                     |
|      +---------------------+ +---------------------+ +-----------------+ |
|      | Leave & Time Off    | | Expenses & Travel   | | Benefits        | |
|      | [PTO, parental...]  | | [Limits, receipts]  | | [Health, 401k]  | |
|      | [N] policies        | | [N] policies        | | [N] policies    | |
|      +---------------------+ +---------------------+ +-----------------+ |
|      +---------------------+ +---------------------+ +-----------------+ |
|      | Pay & Timekeeping   | | Life & Work Changes | | Manager Guides  | |
|      | [Cycles, overtime]  | | [Relocation,LOA...] | | [Lock: Role]    | |
|      | [N] policies        | | [N] policies        | | [N] policies    | |
|      +---------------------+ +---------------------+ +-----------------+ |
|                                                                          |
|      +--------------------------------+ +------------------------------+ |
|      | MOST LOOKED UP                 | | RECENTLY UPDATED             | |
|      | - [Policy / Quick Answer Link] | | - [Title]      [Cat]  [Date] | |
|      | - [Policy / Quick Answer Link] | | - [Title]      [Cat]  [Date] | |
|      | - [Policy / Quick Answer Link] | | - [Title]      [Cat]  [Date] | |
|      | - [Policy / Quick Answer Link] | | - [Title]      [Cat]  [Date] | |
|      +--------------------------------+ +------------------------------+ |
+--------------------------------------------------------------------------+
| R6:  Can't find what you need?  [Ask HR]   [Response SLA placeholder]    |
+--------------------------------------------------------------------------+
| R7:  Policies synced: [Date/Time]   |   [Policy Feedback]   [Intranet]   |
+--------------------------------------------------------------------------+
```

**Structural Notes:**
- R3 (filter bar) and R4 (facet rail) stay hidden until a query is entered or a topic card is chosen.
- If the employee belongs to a restricted group (e.g., Manager/HR), role-gated cards show an access marker; otherwise, only eligible or explicitly requestable cards appear.
- Optional slot above `Browse by Topic`: `Your Recent Lookups` (max 3 links, only rendered after repeat visits).

---

### B. Active Results State

Compacts R2 to free vertical space, brings in R3 + R4, and pairs an optional structured **Quick Answer** slot with repeating policy result rows.

```text
+--------------------------------------------------------------------------+
| R1: [Intranet]  HR Policy Hub                [Profile/Role]  [HR Help]   |
+--------------------------------------------------------------------------+
| R2: [ meal limit                                ] [x] [Search]           |
|     Scope: [Location: X] [Worker Type: Y] [Change]                       |
+--------------------------------------------------------------------------+
| R3: [N] results for "meal limit"    [Clear all]       Sort: [Relevance v]|
|     Active: [Expenses x]  [Location: X x]                                |
+--------------------------------------------------------------------------+
| R4: FILTERS        | R5:                                                 |
|                    | +-------------------------------------------------+ |
| Category           | | QUICK ANSWER (conditional: structured rule only)| |
| [x] Expenses  (N)  | | [Rule topic] -> [Value / Threshold placeholder] | |
| [ ] Leave     (N)  | | Applies to: [Scope]   | Effective: [Date]       | |
| [ ] Benefits  (N)  | | Source: [Policy Title - Sec. X]  [Open policy]  | |
|                    | +-------------------------------------------------+ |
| Location           |                                                     |
| [x] [Loc X]   (N)  | [Category]  [Effective: Date]   [Current / Active]  |
| [ ] Global    (N)  | [Policy Title Link]                                 |
| [ ] [Loc Y]   (N)  | [...matched snippet with highlighted terms...]      |
|                    | Applies to: [Worker Type]  |  Owner: [Team]         |
| Worker Type        | Jump to: [Limits]  [Exceptions]  [How to submit]    |
| [ ] Full-time (N)  | --------------------------------------------------- |
| [ ] Part-time (N)  | [Category]  [Effective: Date]   [Superseded?]       |
| [ ] Contractor(N)  | [Policy Title Link]                                 |
|                    | [...matched snippet with highlighted terms...]      |
| Access Tier        | Notice (if old): Newer version -> [Link]            |
| [ ] All staff (N)  | --------------------------------------------------- |
| [ ] Role-gated(N)  | [Category]  [Lock: Manager+]                        |
|                    | [Non-sensitive Policy Title]   (No snippet leaked)  |
| Updated            | Restricted to [Role group].   [Request access]      |
| [ ] Last 90d  (N)  |                                                     |
|                    | +-------------------------------------------------+ |
| [Reset filters]    | | Showing 1-10 of [N]   [< Prev] 1  2  3 [Next >] | |
|                    | +-------------------------------------------------+ |
+--------------------+-----------------------------------------------------+
| R6:  Still have a question about this policy?   [Ask HR (with query)]    |
+--------------------------------------------------------------------------+
| R7:  Policies synced: [Date/Time]   |   [Policy Feedback]   [Intranet]   |
+--------------------------------------------------------------------------+
```

**Structural Notes:**
- **Quick Answer Slot** renders *only* when an authoritative, structured rule matches the query + scope (leave duration, expense cap, benefits waiting period); it never pushes the first organic result off screen on laptop.
- **Mixed-Access Row**: Accessible and role-gated rows can appear in the same list when metadata is safe to reveal (see Section 2D for rules).
- **Superseded / Archived Policy Flag**: Results should prefer current versions; if an archived doc appears, it carries an inline banner pointing to the replacement so employees do not act on outdated limits.
- **Scope-Mismatch Banner** *(conditional slot above Quick Answer)*: If no policies exist for the employee's exact location/worker type, show an inline notice: `No [Location X] match — showing [Global] policies.`

---

### C. Zero-Results Recovery State

Retains the entered query and keeps the user moving through a recovery ladder ordered from fastest fix (active filter removal) to human escalation.

```text
+--------------------------------------------------------------------------+
| R1: [Intranet]  HR Policy Hub                [Profile/Role]  [HR Help]   |
+--------------------------------------------------------------------------+
| R2: [ sabbatical carryovr                       ] [x] [Search]           |
|     Scope: [Location: X] [Worker Type: Y] [Change]                       |
+--------------------------------------------------------------------------+
| R3: 0 results for "sabbatical carryovr"               [Clear all filters]|
|     Active: [Benefits x]  [Location: X x]                                |
+--------------------------------------------------------------------------+
| R4: FILTERS        | R5:                                                 |
|                    | +-------------------------------------------------+ |
| Category           | | NO POLICIES MATCH "sabbatical carryovr"         | |
| [ ] Leave     (0)  | |                                                 | |
| [x] Benefits  (0)  | | [Filter/Scope Blocker - conditional]            | |
|                    | | [N] matches exist outside current filters.      | |
| Location           | | [Remove "Benefits"]   [Search all locations]    | |
| [x] [Loc X]   (0)  | +-------------------------------------------------+ |
| [ ] Global   (+N)  |                                                     |
|                    | DID YOU MEAN / QUERY SUGGESTIONS                    |
| Worker Type        | - [sabbatical carryover]   - [PTO rollover]         |
| [x] Full-time (0)  | - Check spelling, use fewer words, or remove quotes |
|                    |                                                     |
| (Show +N available | BROWSE RELATED CATEGORIES                           |
|  if filter cleared)| +--------------+ +--------------+ +---------------+ |
|                    | | Leave        | | Expenses     | | Benefits      | |
| [Reset filters]    | | [N] policies | | [N] policies | | [N] policies  | |
|                    | +--------------+ +--------------+ +---------------+ |
|                    |                                                     |
|                    | +-------------------------------------------------+ |
|                    | | STILL CAN'T FIND THIS POLICY?                   | |
|                    | | Send your search to HR so nothing gets missed.  | |
|                    | | [Ask HR about "sabbatical carryovr"]            | |
|                    | | Typical reply: [SLA placeholder]                | |
|                    | +-------------------------------------------------+ |
+--------------------+-----------------------------------------------------+
| R7:  Policies synced: [Date/Time]   |   [Policy Feedback]   [Intranet]   |
+--------------------------------------------------------------------------+
```

**Structural Notes:**
- **Never clear the search input** on zero results; users need to edit the typo or term directly.
- **Filter-caused vs. query-caused:** When matches exist under broader scope or different filters, the blocker callout takes top priority inside R5 and R4 annotates unlocked options (`+N`). If truly zero exist across the entire accessible index, omit the blocker callout and lead with spelling/synonym suggestions.
- **Confidentiality guard:** Zero-result counts and `(+N)` hints must *never* include restricted/hidden policies the user cannot even request.

---

### D. Restricted / Role-Gated Policy State

Restricted policies require two distinct structural layouts plus an explicit visibility rule so HR does not leak confidential information or leave employees confused.

#### D1. Inline Masked Result Row (Inside Active Results)
Used when it is safe for employees to know the policy exists (e.g., manager-only approval rules, executive travel caps).

```text
+--------------------------------------------------------------------------+
| [Expenses]   [Lock: Role-gated — Manager & HR]                           |
| [Policy Title (generic label if title is sensitive)]                     |
| Summary hidden. You can view eligibility or request access below.        |
| Access requirement: [Role / Group / Region]     [Request access]         |
+--------------------------------------------------------------------------+
```

#### D2. Full-Page Policy Gate (Clicking a Restricted Row or Opening a Direct Link)

```text
+--------------------------------------------------------------------------+
| R1: [Intranet]  HR Policy Hub                [Profile/Role]  [HR Help]   |
+--------------------------------------------------------------------------+
| R2: [ Search another policy...                  ] [Search]               |
+--------------------------------------------------------------------------+
| R5:  [<- Back to search results]   (preserves prior query & filters)     |
|                                                                          |
|      +------------------------------------------------------------+      |
|      | [Lock Marker]   [Access Tier: Manager / HR Only]           |      |
|      |                                                            |      |
|      | [Policy Title  OR  "Restricted HR Policy"]                 |      |
|      | You don't currently have access to view this document.     |      |
|      |                                                            |      |
|      | ACCESS DETAILS                                             |      |
|      | - Required group:   [Role / Region / Department]           |      |
|      | - Your current role:[Employee role / location]             |      |
|      | - Policy owner:     [HR team / role owner]                 |      |
|      |                                                            |      |
|      | NEXT STEPS                                                 |      |
|      | [Request access]  -> expands inline reason field + submit  |      |
|      | [View general-access version]  (only if equivalent exists) |      |
|      | [Ask HR for guidance]  (prefills policy ref ID)            |      |
|      +------------------------------------------------------------+      |
+--------------------------------------------------------------------------+
| R7:  Policies synced: [Date/Time]   |   [Policy Feedback]   [Intranet]   |
+--------------------------------------------------------------------------+
```

#### D3. Gating Sub-Case Rules

| Sub-Case | Shows in Results / Autocomplete? | Title & Snippet | Primary Action |
|---|---|---|---|
| **Discoverable / Role-gated** (e.g., manager guides) | Yes, with lock badge | Safe title only; snippet, limits, and dates withheld | `Request access` or `Ask HR` |
| **Confidential / Silently hidden** (e.g., exec comp, draft M&A/reorg policies) | No — omitted from results, counts, autocomplete, and zero-result hints | Treated identically to non-existent doc on direct URL (`Policy unavailable or restricted`) | `Back to search` / `Ask HR` |
| **Session expired / Re-auth required** | N/A (intercepts load) | Preserves URL/query; explains session timed out | `Sign in again` (returns to exact query/doc) |

---

### E. Slow Search Loading State

Uses a progressive sequence that prevents flicker on fast queries, preserves layout geometry during waits, and gives slow mobile users an escape hatch.

#### E1. Standard Skeleton Layout (`~300ms – 3s` Wait, Cold Query)

```text
+--------------------------------------------------------------------------+
| R1: [Intranet]  HR Policy Hub                [Profile/Role]  [HR Help]   |
+--------------------------------------------------------------------------+
| R2: [ benefits eligibility                      ] [x] [Searching...]     |
|     Scope: [Location: X] [Worker Type: Y]  (controls disabled on submit) |
+--------------------------------------------------------------------------+
| R3: [######## result count skeleton]            Sort: [Relevance v]      |
|     (screen-reader live region: "Searching policies...")                 |
+--------------------------------------------------------------------------+
| R4: FILTERS        | R5:                                                 |
| (prior facets kept | +-------------------------------------------------+ |
|  dimmed/inactive;  | | [Conditional >3s Slow Banner]                   | |
|  or bar skeletons  | | Taking longer than usual to search...           | |
|  if cold load)     | | [Cancel search]    [Browse categories instead]  | |
|                    | +-------------------------------------------------+ |
| [#######]    [##]  |                                                     |
| [#########]  [##]  | [#####]  [#########]                                |
| [######]     [##]  | [#########################]  (title placeholder)    |
|                    | [####################################]  (snippet 1) |
| [#######]    [##]  | [##########################]            (snippet 2) |
| [########]   [##]  | --------------------------------------------------- |
|                    | [#####]  [#########]                                |
|                    | [######################]                            |
|                    | [####################################]              |
|                    | [########################]                          |
|                    | --------------------------------------------------- |
|                    | (Repeat 4-5 row skeletons matching live row height) |
+--------------------+-----------------------------------------------------+
| R6:  (Unchanged — remains interactive if user abandons search)           |
+--------------------------------------------------------------------------+
```

#### E2. Progressive Wait & Failure Handling

| Stage | Timing | Structural Behavior |
|---|---|---|
| **1. Quiet** | `0 – 300ms` | No skeleton swap; show subtle busy indicator in R2; debounce typing; prevent duplicate submits. |
| **2. Wait (Cold Search)** | `300ms – 3s` | Replace R5 with height-matched skeletons (prevents layout jump). Keep R1, R2, and R6 live. |
| **2b. Wait (Re-query / Filter)** | `300ms – 3s` | Prefer **stale-while-loading**: keep previous results visible but dimmed with a slim `Updating results...` strip in R3 so context is not wiped. |
| **3. Extended Slow** | `> 3 – 5s` | Surface the inline delay banner at top of R5 with `[Cancel search]` (restores prior state/input) and `[Browse categories]`. |
| **4. Timeout / Error** | Request fails | Retain query & filters; render plain error block in R5 with `[Retry search]`, category links, and `[Ask HR]`. |

---

## 3. Narrow Phone Screen Stacking (`~360 – 430px`)

No persistent left sidebar. Every region collapses to one vertical flow, keeping the search input reachable and filtering one tap away inside a bottom sheet.

```text
MOBILE: INITIAL STATE                MOBILE: ACTIVE RESULTS
+----------------------------------+ +----------------------------------+
| [=] HR Policy Hub         [User] | | [=] HR Policy Hub         [User] |
+----------------------------------+ +----------------------------------+
| HR Policy Search                 | | [ meal limit          ] [x] [Go] |
| [ Search policies...   ] [Go]    | | Scope: [Loc X · FTE] [Change]    |
| Scope: [Loc X · FTE] [Change]    | +----------------------------------+
| Try: [parental] [meals] [401k]   | | [Filters (2)]        [Sort v]    |
+----------------------------------+ | [Expenses x] [Loc X x] [>>]      |
| BROWSE BY TOPIC                  | | [N] results                      |
| +------------------------------+ | +----------------------------------+
| | Leave & Time Off   [N]    >  | | | QUICK ANSWER (collapsible)       |
| +------------------------------+ | | [Topic]: [Value placeholder]     |
| | Expenses & Travel  [N]    >  | | | Effective: [Date]    [Open >]    |
| +------------------------------+ | +----------------------------------+
| | Benefits & Elig.   [N]    >  | | [Expenses] [Effective: Date]       |
| +------------------------------+ | | [Policy Title — wraps freely]    |
| | More topics (3)           v  | | | [...2-3 line snippet cap...]     |
| +------------------------------+ | | Applies to: [FTE] | [Team]       |
|                                  | | [Limits] [Submit]  (wrap ok)     |
| MOST LOOKED UP                   | +----------------------------------+
| - [Policy link]               >  | | [Expenses] [Lock: Manager+]      |
| - [Policy link]               >  | | [Non-sensitive Title]            |
| - [Policy link]               >  | | Restricted. [Request access]     |
|                                  | +----------------------------------+
| RECENTLY UPDATED                 | | Showing 1-10 of [N]              |
| - [Title]  [Cat] [Date]       >  | | [         Load more          ]   |
+----------------------------------+ +----------------------------------+
| Can't find it?                   | | Still stuck?                     |
| [          Ask HR            ]   | | [          Ask HR            ]   |
+----------------------------------+ +----------------------------------+
| Synced [Date] | [Feedback]       | | Synced [Date] | [Feedback]       |
+----------------------------------+ +----------------------------------+
```

```text
MOBILE: FILTER SHEET (OVERLAY)       MOBILE: ZERO / GATE / SLOW STACK
+----------------------------------+ +----------------------------------+
| Filters                [Reset]   | | [=] HR Policy Hub         [User] |
+----------------------------------+ +----------------------------------+
| v Category                       | | [ query retained      ] [x] [Go] |
|   [x] Expenses            (N)    | +----------------------------------+
|   [ ] Leave               (N)    | | [Zero-Results order]             |
|   [ ] Benefits            (N)    | | 1. No matches statement          |
|                                  | | 2. Active-filter blocker card +  |
| > Location: [Loc X]              | |    stacked [Remove filter] btns  |
| > Worker Type: [All]             | | 3. "Did you mean" link list      |
| > Access Tier: [All]             | | 4. Stacked category rows         |
| > Updated: [Any time]            | | 5. Full-width [Ask HR]           |
|                                  | | -------------------------------- |
| (Scrollable accordion body)      | | [Restricted Gate order]          |
|                                  | | [<- Back] -> Lock badge -> Title |
+----------------------------------+ | -> Reason -> Access details ->   |
| [     Show [N] results       ]   | | Full-width stacked actions       |
| (Sticky footer, safe-area inset) | | (Request / Alt / Ask HR)         |
+----------------------------------+ | -------------------------------- |
                                     | [Slow Loading order]             |
                                     | Busy icon in input -> 3 skeleton |
                                     | cards (not 5) -> >3s banner with |
                                     | [Cancel] & [Browse topics]       |
                                     +----------------------------------+
```

**Mobile Stacking Rules:**
- **Tap & input discipline:** Do not auto-focus the search input on phone load (avoids hiding Browse topics behind the on-screen keyboard).
- **Chip overflow:** Active-filter chips sit in a single horizontally scrollable row (`[>>]` peeks the next chip) rather than wrapping into 3–4 tall rows above the first result.
- **Filter bottom sheet:** Uses collapsible accordions and a **staged Apply button** (`Show [N] results`) so employees on slow connections do not fire a network search per checkbox tap.
- **Pagination:** Prefer a single full-width `[Load more]` control over tiny numbered page links.
- **Intermediate breakpoint (`~768 – 1023px`, narrow laptop / tablet):** Keep R4 collapsible via a `[Filters]` toggle or slide-over drawer if R5 drops below a comfortable reading width; keep category grid at 2 columns instead of 3.

---

## 4. Complete State Coverage Matrix

| State | Entry Trigger | Persistent Shell | Primary Region (R5) | Recovery / Next Action |
|---|---|---|---|---|
| **Initial (empty query)** | Page load, `Clear` to blank | R1, R2 (expanded), R6, R7 | Category grid, Most Looked Up, Recently Updated, optional Recent Lookups | Search, pick scope, tap category or popular link |
| **Typing / Autocomplete** | Keystrokes before submit | R1, R2 (dropdown anchored below input) | Direct title matches, query suggestions, recent searches *(no hidden policies)* | Select suggestion, submit full search, `Esc` dismiss |
| **Active Results** | Submit query or pick category | R1–R4, R6, R7 | Optional Quick Answer + repeating policy rows + pagination | Open policy, jump to section, filter, sort |
| **Filtered / Refined** | Facet toggle or scope change | R1–R4, R6, R7 | Updated count, removable chips, zero-hit facets visibly disabled or `(+N)` | Remove individual chip, `Clear all`, switch scope |
| **Scope Fallback** | Query matches Global/other loc, not user's | R1–R4, R6, R7 | Scope-mismatch notice above results + matched fallback rows | `Change scope` or inspect fallback doc |
| **Zero Results (Filter-caused)** | `0` hits with active filters/scope | R1–R4, R6, R7 | Statement + **Blocker Callout** showing hits outside filters | Remove blocker filter, `Search all locations` |
| **Zero Results (Query-caused)** | `0` hits across accessible index | R1–R4, R6, R7 | Statement + spelling/synonym suggestions + related categories + `Ask HR` | Edit retained query, browse category, ask HR |
| **Restricted (Inline Row)** | Query hits discoverable gated policy | R1–R4, R6, R7 | Masked row: lock badge, safe title, no snippet/numbers | `Request access` or inspect access details |
| **Restricted (Full Gate)** | Click masked row or direct URL | R1, R2 (compact), R7 | Gate panel: lock badge, reason, role details, action stack | `Request access`, alt public policy, `Ask HR`, `Back` |
| **Hidden / Confidential** | Query hits silently gated doc | Same as Zero/Active | Omitted completely from counts, snippets, autocomplete; generic gate on direct URL | Same as Zero Results / generic `Ask HR` |
| **Slow Loading (`0–300ms`)** | Search submitted | R1–R4 unchanged | Subtle bar spinner; prior UI steady (no flicker) | Continue typing or wait |
| **Slow Loading (`300ms–3s`)** | Still pending | R1, R2 (busy), R4 dimmed, R6 | Height-matched skeletons (cold) or dimmed prior rows + `Updating...` (refinement) | Wait |
| **Slow Loading (`> 3–5s`)** | High latency / weak mobile | Same as above | Delay banner inside R5 above skeletons | `Cancel search` (restores prior state), browse topics |
| **Timeout / Network Error** | Search fails or offline | R1, R2 (query kept), R6, R7 | Plain error panel with reason placeholder | `Retry search`, browse category links, `Ask HR` |
| **Session Expired** | Auth invalid during search/open | R1 (sign-out state) | Re-auth notice preserving pending URL/query | `Sign in` -> returns directly to original state |
| **Archived / Superseded Doc** | Query hits older policy version | Same as Active Results | Inline outdated flag on row + pointer to current policy | Jump straight to replacement policy |
| **End of Results** | Last page / all loaded | R1–R4, R6, R7 | End marker (`All [N] policies shown`) + `Ask HR` reminder | Refine query or escalate |

---

## 5. Cross-Cutting Structural Rules

- **URL & Back-Button Preservation:** Query text, active scope, applied filters, and sort order live in the URL so pressing Back from a policy page or Restricted Gate restores the exact results state and scroll position.
- **Layout Stability:** Skeleton rows, Quick Answer cards, and delay banners reserve clean, predictable blocks so content never shifts beneath the employee's tap target while loading.
- **Accessibility Landmarks:** Separate structural landmarks for global nav (`header`), search form (`search`), filter sidebar (`aside` or labeled drawer with focus trap + return on close), results (`main`), and a polite live region announcing result counts, loading transitions, and zero-result outcomes.
- **Leakage Boundary:** Autocomplete, facet counts, `(+N)` zero-result hints, and error messages enforce the exact same permission filter as search results—no confidential policy title, count, or dollar limit ever surfaces pre-gate.
