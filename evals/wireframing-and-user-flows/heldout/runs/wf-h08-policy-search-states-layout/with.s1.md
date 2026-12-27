**Fidelity note:** Low-fidelity structural wireframe only (grayscale/un-styled text layout). No colors, type tokens, spacing scales, or pixel specs are defined here; visual styling belongs to downstream design/CSS.

---

## 1. Page Regions Map (Laptop / Desktop Baseline)

```text
+------------------------------------------------------------------------------+
| [R1] UTILITY & CONTEXT BAR (Slim, persistent)                                |
| Intranet Home > HR Policies        [Employee Context: Texas, FT]  [Ask HR]   |
+------------------------------------------------------------------------------+
| [R2] STICKY SEARCH HEADER (Persists across scroll & all search states)       |
| HR Policy Search                                                             |
| [ Search leave, expenses, benefits, or policy ID...         ] [ Search ]     |
| (inline validation / active-scope helper line lives directly under input)    |
+--------------------+---------------------------------------------------------+
| [R3] FILTER RAIL   | [R4] MAIN STATE & RESULTS WORKSPACE                     |
| (Constrained       |                                                         |
|  facets, <= 4      |  [R4a] Status / Active-Filter Bar                       |
|  compact groups,   |        (Result count, active chips + inline clear,      |
|  collapsed by      |         sort control, or state banner)                  |
|  default on mobile)|                                                         |
|                    |  [R4b] Primary Content Area                             |
|  - Category        |        (Changes per state: starter hubs, policy list,   |
|  - Applies to      |         zero-results recovery, gated notice, or         |
|    (Location /     |         loading skeleton)                               |
|     Worker Type)   |                                                         |
|  - Effective /     |  [R4c] Secondary / Pagination / Fallback Bar            |
|    Status          |        (Load more / page nav, "Still can't find it?")   |
|  - Document Type   |                                                         |
+--------------------+---------------------------------------------------------+
| [R5] COMPACT POLICY FOOTER (Trust & escalation boundary)                     |
| Index last synced: [timestamp] | Policy owners & exceptions | Ask HR Ticket  |
+------------------------------------------------------------------------------+
```

| Region | Job | Hierarchy Level (max 3) | Persistence |
| --- | --- | --- | --- |
| **R1** Utility & Context Bar | Wayfinding, employee scope indicator (location, employment type), escape hatch to Ask HR | Tertiary (links/metadata) | Sticky or top-anchored |
| **R2** Search Header | Primary task entry point, live/submitted query, clear (`X`), inline input errors | **Primary** (input + `Search` button) | Sticky across search states |
| **R3** Filter Rail | Narrow scope using 4 constrained facets (avoids bloated filter walls above results) | Secondary (group labels) / Tertiary (counts) | Hidden in Initial state or shown collapsed; visible in Results/Zero-Results/Loading; drawer on phone |
| **R4** Main Workspace | Displays the active state (`Initial`, `Results`, `Zero-results`, `Restricted`, `Loading`, `Error`) | Secondary (headings, policy titles, recovery CTA) / Tertiary (meta, dates) | Swaps content per state; R1–R2 stay anchored |
| **R5** Policy Footer | Freshness signal (last synced), ownership disclaimer, escalation route | Tertiary | Bottom of scroll |

*(Optional note on reading a policy: clicking an open result navigates to the Policy Detail view with a persistent `Back to search results` link that restores query, filters, and scroll position.)*

---

## 2. Flow & State Transition Map

```text
Entry: [Intranet Nav] / [Home Shortcut] / [Direct Policy URL from Slack or Email]
                |
                v (no query param)                     v (direct policy URL)
        +---------------+                      (check user role/group)
        | A. INITIAL    |                       |-- authorized --> [Policy Detail View]
        | (Pre-search)  |                       |-- unauthorized -> [D2. RESTRICTED PAGE]
        +---------------+                                            |  |-- "Request access" -> [Pending Confirmation]
          |          |                                               |  |-- "Browse open policies" -> [A. INITIAL]
   (click |          | (submit query)
  topic / |          +---------------+
  quick   |                          |
  query)  |            (blank/invalid/too long) --> [Inline Validation under R2]
          |                                          (current state & inputs kept)
          |
          v            (response > ~300ms)
     [Query Dispatch] --------------------> [E. SLOW SEARCH LOADING]
          |                                   |-- (resolves >= 1) ----+
          |-- (API error / timeout)           |-- (resolves 0) -------|--+
          |     -> [Error Banner in R4]       |-- (> ~3s) -> [Slow Notice + Cancel]
          |        ("Retry" keeps query       |-- (user edits query) -> cancels prior request
          |         & filters)                v
          |                          +------------------+
          +--(>= 1 match)----------->| B. ACTIVE        |
          |                          |    RESULTS       |
          |                          +------------------+
          |                           |       |        |
          |         (change filter /  |       |        +--(click restricted row)--> [D1/D2. Restricted]
          |          sort / query)    |       |        +--(click open row)--------> [Policy Detail]
          |                           v       |                                      (Back preserves
          +--(0 matches)-----------> [C. ZERO-RESULTS]                                query + filters)
                                      |-- "Clear [filter]" / "Search all locations" -> [Query Dispatch]
                                      |-- "Did you mean...?" -----------------------> [Query Dispatch]
                                      |-- "Ask HR with this question" --------------> [HR Ticket Prefilled]
                                      +-- "Reset to policy home" -------------------> [A. INITIAL]
```

**State preservation rule:** Any edit, filter toggle, `Back`, `Cancel`, `Retry`, or `Request access` transition keeps the user's current query and active filters unless they explicitly click `Clear all` or `Reset`.

---

## 3. Low-Fidelity State Wireframes (Desktop)

### A. Initial State (Before Searching)
No blank void and no pre-dumped giant list. Guides common tasks immediately and reflects the employee's profile scope by default.

```text
+------------------------------------------------------------------------------+
| Intranet > HR Policies       Scope: Full-time · Texas (Change)   [ Ask HR ]  |
+------------------------------------------------------------------------------+
| HR Policy Search                                                             |
| [ Search leave, expenses, benefits, or policy ID...         ] [ Search ]     |
| Try: "parental leave"   "meal per diem"   "401(k) vesting"   "sick time"     |
+------------------------------------------------------------------------------+
|                                                                              |
| Browse by Topic                                                              |
| +-------------------------+ +-------------------------+ +------------------+ |
| | Leave & Time Off        | | Expenses & Travel       | | Benefits & Pay   | |
| | PTO, parental, sick,    | | Meals, hotels, mileage, | | Medical, dental, | |
| | bereavement, jury duty  | | home office stipend     | | 401(k), HSA/FSA  | |
| | (18 policies)           | | (14 policies)           | | (21 policies)    | |
| +-------------------------+ +-------------------------+ +------------------+ |
| +-------------------------+ +-------------------------+ +------------------+ |
| | Remote & Workplace      | | Performance & Conduct   | | Manager Guides   | |
| | Hybrid rules, equipment,| | Code of conduct, review | | [LOCKED] Some    | |
| | safety, relocation      | | cycle, escalations      | | guides gated     | |
| | (11 policies)           | | (9 policies)            | | (Role-restricted)| |
| +-------------------------+ +-------------------------+ +------------------+ |
|                                                                              |
| Frequently Opened & Recently Updated                                         |
| - [UPDATED Jan 1, 2027] Bereavement and Family Crisis Leave       Leave      |
| - Domestic Business Travel Meal Per Diem and Alcohol Exclusion    Expenses   |
| - Medical, Dental, and Vision Coverage Eligibility (FT / PT)      Benefits   |
| - Home Office Equipment Stipend (Remote Employees)                Expenses   |
|                                                                              |
| Your recent lookups:  [Parental Leave...] (3d ago)   [Hotel caps] (2w ago)   |
+------------------------------------------------------------------------------+
| Index synced: [timestamp] | Looking for forms? Go to [HR Forms Library]      |
+------------------------------------------------------------------------------+
```

---

### B. Active Results State
Tests worst-case title wrapping (2 lines), a missing optional quick summary, an urgent/updated badge, an inline role-gated result, and explicit inline filter clearing.

```text
+------------------------------------------------------------------------------+
| Intranet > HR Policies       Scope: Full-time · Texas (Change)   [ Ask HR ]  |
+------------------------------------------------------------------------------+
| HR Policy Search                                                             |
| [ leave and eligibility                                  [X] ] [ Search ]    |
+--------------------+---------------------------------------------------------+
| Filters            | 14 results for "leave and eligibility"                  |
| [Reset all]        | Sort: [ Relevance v ]                                   |
|                    | Active: [ Texas x ] [ Full-time x ] [ Clear all ]       |
| Category           |---------------------------------------------------------|
| [ ] Leave (6)      | [UPDATED — Effective Jan 1, 2027]            POL-1042   |
| [ ] Benefits (5)   | Parental Leave and Return-to-Work Phasing Policy        |
| [ ] Expenses (1)   | (wraps cleanly to two lines if longer than container    |
| [ ] Workplace (2)  |  width without truncating key eligibility terms)        |
|                    | Paid leave up to 16 weeks for eligible full-time...     |
| Applies to         | Leave · Applies to: US (All states) · Owner: People Ops |
| [x] Texas (14)     | Quick actions: [Open policy]   [Jump to Eligibility]    |
| [ ] California (9) |---------------------------------------------------------|
| [ ] All US (14)    |                                              POL-2108   |
|                    | Medical, Dental, and Vision Coverage Eligibility —      |
| Worker type        | Full-Time, Part-Time, and Variable-Hour Employees       |
| [x] Full-time (14) | Coverage begins on date of hire for regular full-time   |
| [ ] Part-time (4)  | staff; variable-hour staff measured over 12 months...   |
| [ ] Contractor (1) | Benefits · Applies to: US · Next review: Mar 2027       |
|                    |---------------------------------------------------------|
| Status             | [PDF ONLY — No web summary]                  POL-1089   |
| [x] Current (13)   | Home Office Equipment Stipend (Remote Employees)        |
| [ ] Archived (1)   | — (Optional snippet unavailable; open doc to view text) |
|                    | Expenses · Applies to: Remote US · Updated: Aug 2026    |
|                    |---------------------------------------------------------|
|                    | [RESTRICTED · People Manager / HRBP]         POL-4010   |
|                    | Performance Improvement & Involuntary Separation        |
|                    | Playbook                                                |
|                    | Summary hidden based on your role.                      |
|                    | [ View access requirements ]  [ Request access ]        |
|                    |---------------------------------------------------------|
|                    | Showing 1–10 of 14        [ < Prev ]  1  2  [ Next > ]  |
|                    | Not finding what you need? [ Ask HR about this search ] |
+--------------------+---------------------------------------------------------+
| Index synced: [timestamp] | Policy exceptions require VP + HRBP approval     |
+------------------------------------------------------------------------------+
```

---

### C. Zero-Results Recovery State
Shows both the exact query AND active filters so the employee immediately sees *why* nothing matched, and offers ranked recovery paths before escalating to HR.

```text
+------------------------------------------------------------------------------+
| Intranet > HR Policies       Scope: Full-time · Texas (Change)   [ Ask HR ]  |
+------------------------------------------------------------------------------+
| HR Policy Search                                                             |
| [ california meal break stipened                         [X] ] [ Search ]    |
+--------------------+---------------------------------------------------------+
| Filters            | 0 results for "california meal break stipened"          |
| [Reset all]        | Active filters: [ Texas x ] [ Full-time x ]             |
|                    |---------------------------------------------------------|
| Category           | Why you may be seeing 0 results                         |
| [ ] Leave (0)      | - 2 profile filters are narrowing results ("Texas"      |
| [ ] Benefits (0)   |   excludes state-specific policies outside Texas).      |
| [ ] Expenses (0)   | - Possible typo: "stipened" -> "stipend"                |
|                    |                                                         |
| Applies to         | Try one of these next steps                             |
| [x] Texas (0)      | [ Search "stipend" instead ]  (primary recovery action) |
| [ ] California (3) | [ Remove "Texas" filter (3 matches) ]                   |
| [ ] All US (1)     | [ Include archived policies (0 matches) ]               |
|                    |                                                         |
| Worker type        | Still can't find the policy?                            |
| [x] Full-time (0)  | [ Ask HR — attach this search ]   [ Reset to home ]     |
|                    | (Prefills HR ticket with query + active filters.)       |
| Status             |                                                         |
| [x] Current (0)    | Related open topics you can browse                      |
| [ ] Archived (0)   | - Domestic Business Travel Meal Per Diem...             |
|                    | - Leave & Time Off (18 policies)                        |
+--------------------+---------------------------------------------------------+
| Index synced: [timestamp]                                                    |
+------------------------------------------------------------------------------+
```

*(Note: when counts for unselected filter values are returned by the search backend — e.g., `California (3)` — display them so recovery is informed. If the backend cannot return facet counts on zero-result queries, omit counts rather than displaying zeros everywhere — see Annotation #3.)*

---

### D. Restricted / Role-Gated Policy State
Two touchpoints must be designed so nothing dead-ends or leaks confidential text:

**D1. Mixed-results inline row (shown in State B above):**
- Displays only approved metadata (Policy ID, Title, Role Requirement tag). Body snippet and quick-jump anchors are suppressed.
- Clicking opens **D2** (or expands requirements inline).

**D2. Standalone Restricted Policy View (clicking a gated row OR opening a direct Slack/email URL):**

```text
+------------------------------------------------------------------------------+
| Intranet > HR Policies > Restricted Policy                       [ Ask HR ]  |
+------------------------------------------------------------------------------+
| [ < Back to results for "leave and eligibility" ]   (hidden if direct link)  |
|------------------------------------------------------------------------------+
|                                                                              |
| [LOCK ICON]  You don't have access to this policy                            |
|                                                                              |
| Policy:     Performance Improvement & Involuntary Separation Playbook        |
| Policy ID:  POL-4010                                                         |
| Required:   People Manager, HR Business Partner, or Legal                    |
| Your role:  Individual Contributor · Full-time · Texas                       |
|                                                                              |
| Why it's restricted                                                          |
| This guide contains manager-only escalation procedures. Policy contents and  |
| attachments are hidden until your role or access request is approved.        |
|                                                                              |
| [ Request access ]     [ Return to search results ]                          |
| (Opens short reason field -> Pending HRBP review status; no dead end)        |
|                                                                              |
| Need a quick answer instead?                                                 |
| Contact your HR Business Partner: [hr-partner-placeholder]                   |
|                                                                              |
| Open policies related to this topic                                          |
| - Employee Grievance and Escalation Process (All employees)                  |
| - Annual Performance Review Timeline (All employees)                         |
+------------------------------------------------------------------------------+
| Signed in as: [employee email] | Wrong account/role? [Report profile issue]  |
+------------------------------------------------------------------------------+
```

**D3. Pending access variant (after submitting `Request access`):**
- Replaces `[ Request access ]` button with status banner: `Access request submitted — Pending HRBP review (est. 1–2 business days). Request ID: [REQ-ID].`
- Offers `[ Back to results ]` and `[ Cancel request ]` if policy owner allows withdrawal.

---

### E. Slow Search Loading & Failure Recovery State
Search bar and current filters stay anchored so users are never frozen out of correcting a typo, while results show skeleton geometry matching State B to prevent layout jumps.

**E1. Initial wait (~300ms–3s) & Slow threshold (>3s):**

```text
+------------------------------------------------------------------------------+
| Intranet > HR Policies       Scope: Full-time · Texas (Change)   [ Ask HR ]  |
+------------------------------------------------------------------------------+
| HR Policy Search                                                             |
| [ leave and eligibility                                  [X] ] [ Searching ] |
| (Submit button disabled during active submit; editing input cancels prior    |
|  request and re-enables Submit.)                                             |
+--------------------+---------------------------------------------------------+
| Filters            | [SPINNER] Searching policies...                         |
| (Locked briefly    | (After >3s, inline notice appears:)                     |
|  OR clickable to   | +-----------------------------------------------------+ |
|  cancel & re-run)  | | Taking longer than usual to reach policy search.    | |
|                    | | [ Cancel search ]   [ Keep waiting ]                | |
| [ ] Leave      --  | +-----------------------------------------------------+ |
| [ ] Benefits   --  |---------------------------------------------------------|
| [ ] Expenses   --  | [===]                                            [==]   |
|                    | [====================================]                  |
| Applies to         | [=============================]                         |
| [x] Texas      --  | [===========================================]           |
|                    | [==============]   [==========]                         |
|                    |---------------------------------------------------------|
|                    | [===]                                            [==]   |
|                    | [=======================================]               |
|                    | [=====================================]                 |
|                    | [==============]   [==========]                         |
|                    |---------------------------------------------------------|
|                    | [===]                                            [==]   |
|                    | [==================================]                    |
|                    | [===========================================]           |
|                    | [==============]   [==========]                         |
+--------------------+---------------------------------------------------------+
| Index synced: [timestamp]                                                    |
+------------------------------------------------------------------------------+
```

**E2. Timeout / Service Error / Inline Validation (replaces workspace region R4 without clearing R2 query):**

```text
+------------------------------------------------------------------------------+
| Inline Validation (under R2 — does NOT replace R4):                          |
| [                                                            ] [ Search ]    |
| ! Enter a keyword or policy ID (for example, "parental leave" or "POL-1042").|
+------------------------------------------------------------------------------+
| Search Service Timeout / Outage (inside R4b, query + filters preserved):     |
| ! Search couldn't finish because the policy service didn't respond.          |
| Your search ("leave and eligibility") and filters (Texas, Full-time) are     |
| still saved.                                                                 |
|                                                                              |
| [ Retry search ]   [ Browse core topics offline/cached ]   [ Ask HR ]        |
+------------------------------------------------------------------------------+
```

**Partial failure case:** If facet counts fail to load while policy results succeed, render results normally and show a quiet inline note in R3: `Filter counts unavailable right now.` Do not block readable results.

---

## 4. Narrow Phone Screen Stacking Order

Single-column stack preserving primary task reachability near the top. Left filter rail collapses into a modal/bottom sheet triggered by a button directly below the search bar.

```text
Active Results (Phone)                 Filter Sheet (Opened on tap)
+----------------------------------+   +----------------------------------+
| [<] HR Policies       [Ask HR]   |   | Filters             [Clear all]  |
+----------------------------------+   +----------------------------------+
| [ leave and eligibility  [X] ]   |   | Category                         |
| [ Search ]  (or keyboard submit) |   | [ ] Leave (6)                    |
+----------------------------------+   | [ ] Benefits (5)                 |
| [ Filters (2) ] [ Sort: Rel. v ] |   | [ ] Expenses (1)                 |
+----------------------------------+   |----------------------------------|
| Active chips (wrap/scroll H):    |   | Applies to                       |
| [ Texas x ] [ Full-time x ]      |   | [x] Texas (14)   [ ] CA (9)      |
+----------------------------------+   |----------------------------------|
| 14 results                       |   | Worker type                      |
|----------------------------------|   | [x] Full-time (14) [ ] PT (4)    |
| [UPDATED Jan 1, 2027]  POL-1042  |   |----------------------------------|
| Parental Leave and Return-to-    |   | Status                           |
| Work Phasing Policy              |   | [x] Current (13) [ ] Arch. (1)   |
| Paid leave up to 16 weeks...     |   |----------------------------------|
| Leave · US · People Ops          |   | [ Cancel ]  [ Show 14 results ]  |
| [ Open policy ]                  |   +----------------------------------+
|----------------------------------|
|                        POL-2108  |
| Medical, Dental, and Vision      |
| Coverage Eligibility — Full-     |
| Time, Part-Time, and Variable-   |
| Hour Employees                   |
| Benefits · US · Review Mar 2027  |
|----------------------------------|
| [RESTRICTED · Mgr / HRBP]        |
| Performance Improvement &        |
| Involuntary Separation Playbook  |
| [ Request access ]               |
|----------------------------------|
| Showing 1–10 of 14               |
| [ Load more (4 remaining) ]      |
|----------------------------------|
| Still stuck? [ Ask HR ]          |
+----------------------------------+
| Index synced: [timestamp]        |
+----------------------------------+
```

**Mobile stacking order across all states:**
1. **R1** Slim bar (Back/Home + Ask HR) — employee scope moves inside `Filters (n)` chip summary to save vertical height.
2. **R2** Search input + submit button (stays sticky on scroll; collapses helper examples once user scrolls or starts typing).
3. **R3 Trigger** `Filters (n)` + `Sort` row (hidden in Initial state; shown in Results, Zero-results, and Loading).
4. **R4a** Active filter chips + result count (chips wrap or scroll horizontally with clear `x` targets).
5. **R4b** State content:
   - *Initial:* Category grid stacks into a single column (or 2-up compact tiles), followed by Recently Updated, then Recent Lookups.
   - *Active results:* Single-column cards; `Quick actions` collapse to 1 primary tap (`Open policy` on whole row; optional secondary `Request access` on restricted rows).
   - *Zero results:* Query + active chips stay above the fold -> `Why` bullets -> stacked full-width recovery buttons (primary fix first, `Ask HR` last).
   - *Restricted:* Back link -> Lock heading -> Policy title & required role -> Reason -> stacked `[ Request access ]` then `[ Return to results ]`.
   - *Slow loading:* Search bar stays top-anchored -> inline status / slow-threshold banner -> 3 single-column skeleton blocks.
6. **R4c / R5** `Load more` (replaces wide pagination row) -> `Ask HR` escalation -> `Index synced` footer.

---

## 5. Behavior & Handoff Annotations

1. **Triggers & query lifecycle:**
   - Submitting from R2 (button click or Enter key) trims leading/trailing whitespace and dispatches search. Empty/whitespace queries trigger inline validation without wiping R4.
   - Clicking a suggested query or topic tile in Initial state populates R2 and runs the search directly.
   - Clicking `X` inside R2 clears the query text. On Initial/Results, decide whether clearing immediately resets to Initial state or waits for re-submit (recommended: focus input, revert to Initial only if no filters are active).
   - Toggling a desktop filter checkbox updates results immediately (or on explicit `Apply` inside the phone Filter Sheet so phone users can change multiple facets before waiting on one slow request).
   - Rapid new searches cancel any in-flight previous request so stale responses cannot overwrite newer results (ignore superseded responses).

2. **State matrix (complete coverage):**
   - *Initial:* No search run; displays profile scope, category hubs, recently updated, and recent lookups (omit Recent Lookups section gracefully for brand-new hires with zero history).
   - *Active results:* Shows matched policies sorted by Relevance by default (alternate sorts: `Recently updated`, `Title A–Z`).
   - *Zero results:* Lists exact query + active filters, explains narrowing causes, provides 1-click corrective actions, preserves query when opening Ask HR ticket.
   - *Restricted / role-gated:* Never returns restricted body text, summary snippets, or download URLs in client payloads. Shows either title + gate (if policy catalog permits discoverability) or a generic unavailable message (see open review question #1).
   - *Loading / slow / timeout:* Suppresses skeleton flash under ~300ms; displays skeleton matching result rows up to ~3s; adds `Slow` banner with `Cancel` after ~3s; transitions to timeout recovery after backend timeout (`[confirm timeout threshold with backend]`).
   - *Validation:* Empty/whitespace, single-character noise (if disallowed), or max-length exceeded (`[confirm max query length with backend]`).
   - *System & partial failure:* Full search failure preserves query/filters with `Retry` and cached topic directory; facet-count failure hides counts quietly without hiding results.

3. **Data bounds & truncation:**
   - Policy titles wrap up to 2–3 lines without cutting off eligibility qualifiers (`FT`, `PT`, state name); avoid single-line ellipsis on titles.
   - Result summaries cap at ~2 lines; if missing (e.g., scanned PDF), show explicit `No web summary` state rather than blank whitespace.
   - Page size: 10 results per page (desktop pagination or `Load more`; phone uses `Load more`) `[confirm backend page limit]`.
   - Active filter chips show every applied filter; never hide an active profile filter invisibly, because hidden defaults cause mystery zero-result outcomes.
   - Recent lookups cap at 3–5 entries stored per user.

4. **Responsive collapse rules:**
   - Desktop sidebar (`R3`) converts into a bottom sheet / modal (`Filters (n)`) on narrow screens.
   - Desktop inline filter application becomes explicit `Show [N] results` inside the mobile sheet so slow networks aren't hammered per tap.
   - Desktop scope indicator in R1 moves inside active filter chips + filter sheet on phone so R2 remains high in the viewport.

5. **Design boundary:** Visual styling (brand colors, icon set, border radii, spacing scale, type sizes, animation timings, and sheet/modal visual skins) is owned by the downstream design system / UI pass.

---

## 6. Open Structural Questions for Review

1. **Discoverability of restricted policies:** Should restricted manager/HRBP policies appear in employee search results as locked metadata rows (as drawn in B/D1), or be completely hidden from search results and only reachable via direct links (D2)? *(Security/privacy trade-off vs. preventing employees from thinking a policy doesn't exist.)*
2. **Default employee-scope filters:** Should location (`Texas`) and worker type (`Full-time`) start pre-checked on every search (risking surprise zero results for cross-state managers/admins), or start unfiltered with a `Boost my location` sort?
3. **Zero-results facet counts & typo correction:** Can the search backend return alternate-filter match counts (e.g., `California (3)`) and spelling suggestions on zero-result responses, or should C omit match counts and rely on plain `Remove [filter]` links?
4. **Access-request workflow:** Is `Request access` a self-service HRBP ticket in this portal, or should D2 hand off directly to an external ticketing/IAM tool?
