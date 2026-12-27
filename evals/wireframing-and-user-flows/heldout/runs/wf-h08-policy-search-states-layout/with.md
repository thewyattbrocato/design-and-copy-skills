> **Fidelity contract:** Low-fidelity structural wireframe only (unstyled text boxes, no visual design, colors, typography scale, spacing tokens, or CSS breakpoints). Feedback should focus on region order, state coverage, role-gating behavior, and recovery paths.

---

## 1. Wireflow & State Transitions

Entry points: HR portal home, intranet header search, or a direct policy link pasted in Slack/email.  
Exit / completion: Employee opens a readable policy, requests access to a restricted one, or submits an HR question pre-filled with their search.

```text
[Entry: HR Portal / Intranet]
   |
   +--> (no query yet) ----------> [1. Initial State]
   |                                  |-- click category / sample query --+
   |                                  |-- click recently updated policy --+--> [Policy Detail]
   |                                  +-- type query + submit / debounce -+
   |                                                                      v
   |                                                             [5. Loading / Slow]
   |                                                                |-- results > 0 (<= 300ms skips skeleton)
   |                                                                |      v
   |                                                                |  [2. Active Results]
   |                                                                |     |-- change filter / sort / page --> [5. Loading] (keeps query)
   |                                                                |     |-- click public policy ----------> [Policy Detail] --(Back)--> [2. Active Results, scroll & filters kept]
   |                                                                |     |-- click locked policy ----------> [4B. Restricted View]
   |                                                                |     +-- clear query ------------------> [1. Initial State]
   |                                                                |
   |                                                                |-- results == 0 --> [3. Zero-Results Recovery]
   |                                                                |                       |-- remove filter / widen location --> [5. Loading] (keeps query)
   |                                                                |                       |-- click suggested term ------------> [5. Loading]
   |                                                                |                       +-- click "Ask HR" ------------------> [HR Ticket Form, query pre-filled]
   |                                                                |
   |                                                                |-- >4s delay -----> [5B. Slow-Search Notice] --(Cancel)--> [Previous state / query kept]
   |                                                                +-- timeout / 5xx -> [Error Banner + Retry] --(Retry)--> [5. Loading, query & filters kept]

[Entry: Direct link to restricted policy]
   +-- role/location denied --> [4B. Restricted View]
                                   |-- "Request access" --> [Pending Access Request]
                                   |-- "View general version" (if exists) --> [Policy Detail]
                                   +-- "Back to HR search" --> [1. Initial State]
```

**Preserved state rule:** `Back`, `Retry`, `Cancel`, and `Clear filters` never wipe the employee's typed query unless they explicitly click `Clear query` (`×`).

---

## 2. Page Regions & Hierarchy (Laptop)

Hierarchy budget (3 levels max): **P** = Primary (1 per screen), **S** = Secondary (2–4 per screen), **T** = Tertiary.

| Marker | Region | Job | Level | Persistence |
| --- | --- | --- | --- | --- |
| `[1]` | Global Utility Bar | Company HR link, employee location/type context pill (e.g., `US-TX · Full-time`), Help / Ask HR | T | Top bar |
| `[2]` | Search Header | Page title (initial only or compact), single-line search input, Clear (`×`), Search submit | **P** | Sticky on scroll |
| `[3]` | Active Filter & Count Strip | Result count, active filter chips with inline `×`, `Clear all`, sort selector | S | Above results |
| `[4]` | Left Filter Rail | 4 constrained facets: Category, Location/Jurisdiction, Employee Type, Policy Status | S | Sticky side rail on laptop |
| `[5]` | Main Content / Results Area | Initial discovery blocks, policy result rows, zero-results recovery, skeletons, or gated panel | S (titles) / T (meta) | Scrollable primary column |
| `[6]` | Status / Alert Banner (conditional) | Slow-search notice, search outage, partial facet failure, or role-context warning | S | Inline top of `[5]` |
| `[7]` | Result Footer / Escalation | Pagination (`Load more` or numbered pages), "Still can't find it? Ask HR" | T | Bottom of `[5]` |
| `[8]` | Right / Inline Detail Slot (optional) | Not used in default layout — opening a policy navigates to Policy Detail with `Back to results` | — | Confirm in review (see §6) |

---

## 3. Structural Wireframes (Laptop)

### State 1: Initial State (Before Searching)

```text
+---------------------------------------------------------------------------+
| [1] HR Portal   |  Context: US-TX · Full-time [Change]   |  Ask HR        |
+---------------------------------------------------------------------------+
|                                                                           |
| [2] Search HR policies                                                    |
|     +--------------------------------------------------------+----------+ |
|     | Try "parental leave", "meal limit", or "401(k) match"  | [Search] | |
|     +--------------------------------------------------------+----------+ |
|     Popular: [Parental leave] [Expense limits] [PTO accrual] [Sick days]  |
|                                                                           |
+---------------------------------------------------------------------------+
| [5] Browse by topic                                                       |
| +----------------------+ +----------------------+ +---------------------+ |
| | Leave & Time Off     | | Expenses & Travel    | | Benefits & Pay      | |
| | PTO, parental, sick, | | Per diems, meals,    | | Medical, 401(k),    | |
| | bereavement, jury    | | mileage, home office | | HSA/FSA, enrollment | |
| +----------------------+ +----------------------+ +---------------------+ |
| +----------------------+ +----------------------+ +---------------------+ |
| | Conduct & Workplace  | | Manager Policies     | | All Policies (A-Z)  | |
| | Hybrid rules, safety | | [Restricted: Mgr/HR] | | Full index          | |
| +----------------------+ +----------------------+ +---------------------+ |
|                                                                           |
| Recently updated for US-TX · Full-time                  [See all updates] |
| ------------------------------------------------------------------------- |
| Ergonomic Home-Office Stipend — Eligibility After 90 Days    [UPDATED]    |
|   Expenses & Travel · Effective Nov 1, 2026                               |
| ------------------------------------------------------------------------- |
| Bereavement and Compassionate Leave — Immediate vs. Extended Family       |
|   Leave & Time Off · Effective Jan 1, 2026                                |
+---------------------------------------------------------------------------+
| [7] Can't find a policy? [Ask HR a question]   ·   [Emergency HR line]    |
+---------------------------------------------------------------------------+
```

*Structural notes:* Left filter rail `[4]` is hidden before a search or topic click so the employee isn't staring at empty facet counts. `Manager Policies` shows its lock cue early only if the policy model allows discovery.

---

### State 2: Active Results

Tests worst-case content: a **two-line wrapped title**, an **updated flag**, a **missing optional field** (no summary snippet on row 3), and an **inline role-gated result** (row 4).

```text
+---------------------------------------------------------------------------+
| [1] HR Portal   |  Context: US-TX · Full-time [Change]   |  Ask HR        |
+---------------------------------------------------------------------------+
| [2] [leave and expense limits                         (x)] [Search]       |
+----------------------+----------------------------------------------------+
| [4] Filters          | [3] 18 results for "leave and expense limits"      |
|                      |     Active: [US-TX (x)] [Active only (x)]          |
| Category             |     Clear all             Sort: [Relevance v]      |
|  [ ] Leave (7)       +----------------------------------------------------+
|  [ ] Expenses (6)    | [5]                                                |
|  [ ] Benefits (3)    | Parental Leave Eligibility and Paid Time-Off       |
|  [ ] Workplace (2)   | Accrual Rules (Full-Time, US Employees)  [UPDATED] |
|                      | Leave & Time Off · US-All · Eff. Oct 15, 2026      |
| Location             | ...up to 12 weeks paid parental leave; PTO does    |
|  [x] US-TX (12)      | not pause during the first 6 weeks...              |
|  [ ] US-All (6)      | -------------------------------------------------- |
|  [ ] EU / UK (4)     | Client Meal and Travel Expense Reimbursement       |
|  + Show 5 more       | Limits (2026)                                      |
|                      | Expenses & Travel · US-All · Eff. Jan 1, 2026      |
| Employee Type        | ...daily meal cap of $75 domestic, receipts        |
|  [x] Full-time       | required for any single item over $25...           |
|  [ ] Part-time       | -------------------------------------------------- |
|  [ ] Contractor      | Domestic Travel Per Diem — Non-Overnight Trips     |
|                      | Expenses & Travel · All locations                  |
| Policy Status        | [No summary excerpt available — open policy]       |
|  [x] Active only     | -------------------------------------------------- |
|  [ ] Archived        | [LOCKED] Executive Severance & Retention Bonuses   |
|                      | Benefits & Pay · Requires: HRBP or Director+       |
| [Reset filters]      | Body hidden for your role. [Request access]        |
|                      | -------------------------------------------------- |
|                      | 401(k) Employer Match and Vesting Schedule         |
|                      | Benefits & Pay · US-All · Eff. Jan 1, 2026         |
|                      | ...100% match on first 4% after 90-day wait...     |
|                      +----------------------------------------------------+
|                      | [7] Showing 1-5 of 18    [Load more]  Page 1 of 4  |
|                      |     Wrong policy? [Ask HR]                         |
+----------------------+----------------------------------------------------+
```

*Note:* Row 3 demonstrates graceful degradation when `excerpt` or `effective_date` is missing (`All locations`, no empty blank gap). `[x] US-TX` matches both `US-TX`-specific and `US-All` policies so employees don't accidentally hide company-wide rules.

---

### State 3: Zero-Results Recovery

```text
+---------------------------------------------------------------------------+
| [1] HR Portal   |  Context: US-TX · Full-time [Change]   |  Ask HR        |
+---------------------------------------------------------------------------+
| [2] [sabbatical reimbursement                         (x)] [Search]       |
+----------------------+----------------------------------------------------+
| [4] Filters          | [3] 0 results for "sabbatical reimbursement"       |
|                      |     Active: [Expenses (x)] [US-TX (x)]             |
| Category             |     Clear all                                      |
|  [x] Expenses (0)    +----------------------------------------------------+
|  [ ] Leave (2)       | [5] No active policies matched this combination.   |
|  [ ] Benefits (0)    |                                                    |
|                      |     Your "Expenses" filter hid 2 matches in        |
| Location             |     Leave & Time Off.                              |
|  [x] US-TX (0)       |                                                    |
|  [ ] All locs (3)    |     Try one of these instead:                      |
|                      |     * [Remove "Expenses" filter -> 2 results]      |
| Employee Type        |     * [Search all locations -> 3 results]          |
|  [x] Full-time       |     * [Include archived policies]                  |
|                      |     * Similar terms: [extended leave] [tuition]    |
| Policy Status        |                                                    |
|  [x] Active only     |     ---------------------------------------------- |
|  [ ] Archived (1)    |     Still need an answer?                          |
|                      |     [Ask HR about "sabbatical reimbursement"]      |
| [Reset filters]      |     (Opens HR ticket with query & location filled) |
+----------------------+----------------------------------------------------+
```

*Structural notes:* Facet counts **stay populated** (`Leave (2)`, `All locs (3)`, `Archived (1)`) instead of hiding or zeroing everything out, so the user immediately sees *which* filter blocked results.

---

### State 4: Restricted / Role-Gated Policy State

#### 4A. Inline inside search results (summary)
Already shown in State 2 row 4. Rules: never render body snippets, dollar amounts, or restricted attachments in the hit payload; show `[LOCKED]`, category, required role/location label, and `[Request access]` (or hide the row entirely if Legal marks the title itself confidential — see §6).

#### 4B. Full gated-policy screen (opened from result click or direct Slack/email link)

```text
+---------------------------------------------------------------------------+
| [1] HR Portal   |  Context: US-TX · Full-time [Change]   |  Ask HR        |
+---------------------------------------------------------------------------+
| [2] <- Back to search results  (preserves query & filters if from search) |
+---------------------------------------------------------------------------+
| [5]                                                                       |
|  +---------------------------------------------------------------------+  |
|  | [LOCKED] Access restricted                                          |  |
|  |                                                                     |  |
|  | Manager Guide: Conducting Involuntary Termination Reviews           |  |
|  | Conduct & Workplace · Policy ID: HR-MGR-014 · Owner: People Ops     |  |
|  |                                                                     |  |
|  | Why you can't view this policy                                      |  |
|  | Your account (US-TX · Individual Contributor) does not have the     |  |
|  | People Manager or HRBP role required to read this document.         |  |
|  |                                                                     |  |
|  | What you can do                                                     |  |
|  |  [Request one-time access]   (opens reason field; routed to owner)  |  |
|  |  [View employee-facing version: Offboarding & Separation FAQ]       |  |
|  |  [Message People Ops]        (if you believe your role is wrong)    |  |
|  +---------------------------------------------------------------------+  |
|                                                                           |
|  Related policies you can access                                          |
|  * Voluntary Resignation and Notice Period Guidelines                     |
|  * Final Paycheck Timing by State — US Summary                            |
+---------------------------------------------------------------------------+
```

*Post-click transition for `[Request one-time access]`:* Expands inline reason box + `[Submit request]` (disabled while empty) -> switches to **Pending Access Request** banner showing `Status: Pending People Ops review · Ticket #HR-4821 · Typical reply: 2 business days`.

*Location mismatch variant:* Uses the exact same container, substituting the reason line (`This policy applies only to EU/UK employees; your profile is set to US-TX`) and offering `[View US-TX equivalent]` when mapped.

---

### State 5: Slow Search Loading

Two progressive thresholds inside `[5]` while keeping `[1]` and `[2]` visible and usable:

```text
Phase 5A: 300ms to 4s (skeleton inside results; prior query stays in [2])
+---------------------------------------------------------------------------+
| [1] HR Portal   |  Context: US-TX · Full-time [Change]   |  Ask HR        |
+---------------------------------------------------------------------------+
| [2] [benefits eligibility 2026                        (x)] [Searching...] |
+----------------------+----------------------------------------------------+
| [4] Filters          | [3] Searching policies...             [Cancel]     |
|  (previous options   +----------------------------------------------------+
|   locked or dimmed   | [5] [====== title placeholder ================]    |
|   until load ends)   |     [=== metadata ==]                              |
|  [======]            |     [========== snippet line 1 ===============]    |
|  [========]          |     [====== snippet line 2 =====]                  |
|  [=====]             |     ---------------------------------------------- |
|                      |     [========= title placeholder ========]         |
|                      |     [==== metadata ===]                            |
|                      |     [=========== snippet line 1 =============]     |
|                      |     ---------------------------------------------- |
|                      |     [===== title placeholder ============]         |
|                      |     [=== metadata ==]                              |
+----------------------+----------------------------------------------------+

Phase 5B: >4s slow warning banner inserted at [6] (replaces top of [5])
+---------------------------------------------------------------------------+
| [6] Taking longer than usual to search. Keep waiting, or:                 |
|     [Cancel search]   [Retry]   or browse [Leave] [Expenses] [Benefits]   |
+---------------------------------------------------------------------------+

Phase 5C: Timeout (>10s) or 5xx failure (query & filters strictly preserved)
+---------------------------------------------------------------------------+
| [6] Search couldn't finish. Your query ("benefits eligibility 2026") and  |
|     filters are saved.                                                    |
|     [Retry search]   [Browse full A-Z index]   [Ask HR]                   |
+---------------------------------------------------------------------------+
```

*Structural notes:*
- Queries finishing in `<300ms` skip Phase 5A to avoid flicker.
- Submit button is disabled (`[Searching...]`) while in flight to prevent duplicate requests, but typing a new query or clicking `[Cancel]` aborts the pending request cleanly.
- If the user clicks `[Cancel]`, return to the previous completed results (if any) or Initial State — keep the typed text in `[2]`.

---

### State 6: Narrow Phone Screen Stacking Order

Single-column stack. Top-to-bottom source reading order moves the **search bar first**, collapses `[4]` left rail into a **sheet/drawer**, and places utility/escalation **below results**.

```text
+-----------------------------------+
| [1] HR Portal      US-TX [v]  [?] |  Compact header + role/loc trigger
+-----------------------------------+
| [2] [leave & expense limits  (x)] |  Sticky search bar (primary action)
| [Filters (2)]   [Sort: Relev. v]  |  Filter trigger + sort control
| [US-TX (x)] [Active only (x)] >   |  Single horizontal chip row (scroll)
+-----------------------------------+
| [3] 18 results                    |
+-----------------------------------+
| [5] Parental Leave Eligibility    |
|     and Paid Time-Off Accrual     |  Wraps cleanly; no side columns
|     Rules (Full-Time)   [UPDATED] |
|     Leave · US-All · Oct 15, 2026 |
|     ...up to 12 weeks paid...     |
| --------------------------------- |
|     Client Meal and Travel        |
|     Expense Reimbursement (2026)  |
|     Expenses · US-All · Jan 2026  |
|     ...daily meal cap $75...      |
| --------------------------------- |
|     [LOCKED] Executive Severance  |
|     & Retention Bonuses           |
|     Requires: HRBP / Director+    |
|     [Request access]              |
+-----------------------------------+
| [7] [Load more (5 of 18)]         |
|     Can't find it? [Ask HR]       |
+-----------------------------------+

Opened [Filters (2)] -> Full-height sheet/drawer:
+-----------------------------------+
| Filters                    [Close]|
| --------------------------------- |
| Category               [Expand v] |
| Location (1 selected)  [Expand v] |
| Employee Type          [Expand v] |
| Policy Status          [Expand v] |
| --------------------------------- |
| [Reset all]   [Show 18 results]   |  Live count before applying
+-----------------------------------+
```

**How the other states stack on phone:**
- **Initial:** `[1]` -> `[2]` search + horizontal popular query chips -> 2-column or 1-column topic list -> Recently updated stack -> `[7]` Ask HR.
- **Zero-results:** `[1]` -> `[2]` sticky search + chip row (shows offending chips immediately) -> `[5]` plain message + vertical recovery buttons (`Remove "Expenses"`, `Search all locations`, `Ask HR`).
- **Restricted (4B):** `[1]` -> `<- Back` -> single-column locked box (reason, owner, full-width stacked CTAs: `Request one-time access` on top, employee-facing alternative below) -> related accessible list.
- **Slow loading:** `[1]` -> `[2]` stays sticky with `[Cancel]` replacing `[Filters]` count -> `[6]` banner (when `>4s` or timeout) directly above 3 stacked single-column skeleton cards.

---

## 4. Full Edge-State Matrix

| State | Trigger | What appears | Recovery path |
| --- | --- | --- | --- |
| **Initial / before input** | First load, or user clicks `×` clear | Topic grid, popular queries, recently updated for user context (State 1) | Click topic/chip or type query |
| **Active results** | Query or topic returns `>= 1` hit | Left rail (laptop) / sheet (phone), chips, mixed hits, count, pagination (State 2) | Filter, sort, open policy, load more |
| **Zero results** | `0` hits for query + active filters | Kept facet counts showing hidden matches, exact active filters, alternate terms (State 3) | One-click filter drop, widen location, archived toggle, Ask HR |
| **Restricted / role-gated** | Role or jurisdiction denies full doc | `[LOCKED]` row (no leaked body) and/or gated detail view (State 4A/4B) | Request access, public alternative, contact owner |
| **Slow loading / timeout** | Request `>300ms` / `>4s` / `>10s` | Skeleton -> delay banner -> timeout notice; query & filters preserved (State 5) | Cancel, Retry, browse A–Z |
| **Inline query validation** | Empty submit, symbols-only input, or exceeds max query length | Inline message directly under `[2]` (e.g., `Enter at least 2 characters` or `Shorten search to 120 characters`); no blank results screen | Edit query in place; error clears on valid edit |
| **Search API / system error** | HTTP 5xx or offline | Banner `[6]` stating search is unavailable (not user's fault); keeps query & filters | `Retry search`, browse cached topic index, Ask HR |
| **Partial failure (facets fail)** | Hits return, facet counts error out | Results render normally in `[5]`; `[4]` rail shows `Filters temporarily unavailable [Retry filters]` instead of blocking reading | User still reads policies; retry facets independently |
| **Session / SSO expired** | Auth token lapses mid-session | Inline prompt preserving typed query: `Sign in again to check role-specific policies` | Re-auth returns directly to same query & filters |
| **Archived / superseded policy** | Employee views archived item or toggles `Archived` | Persistent top notice on result row & detail: `Superseded — replaced by [Current Policy]` | One-click jump to current effective policy |

---

## 5. Handoff & Behavior Annotations

1. **`[1]` Context switcher (`US-TX · Full-time`):** Defaults from HRIS/SSO profile. Changing it acts as a preview filter (does **not** grant restricted access to another role/country's confidential docs); show a subtle indicator when previewing a different location than the employee's profile.
2. **`[2]` Search input & submit:** Runs on `Enter`, `Search` button click, or optional debounced input `[confirm live-type vs explicit submit with engineering]`. Pressing `×` clears query and returns to State 1 while keeping the user's HRIS context. Max length `[confirm limit with backend; e.g., 120 chars]`.
3. **`[3]` Active chips & sort:** Default sort is `Relevance` when a query is present, `Recently updated` when browsing a topic with no query. Tie-breaker: newer `effective_date`, then alphabetical title. Removing the last filter chip updates results without clearing the query.
4. **`[4]` Facet rail bounds:** Show top 5 options per facet before `+ Show N more` (Location, Category). Multi-select within a facet uses OR; across facets uses AND. When `Location = US-TX` is active, backend must union `US-TX` + `US-All` / `All locations` so global rules are never hidden. Keep facet counts accurate even on zero-result queries.
5. **`[5]` Result row bounds & truncation:** Title wraps up to 2 lines (never truncate mid-policy-year or jurisdiction tag if avoidable); snippet max ~2 lines with query term emphasis; omit blank rows when optional fields (`excerpt`, `effective_date`, `policy_id`) are absent. Batch size: 20 results per page `[confirm with backend]`; `Load more` keeps scroll position and preserves loaded items when returning via `Back`.
6. **`[6]` Timing & cancellation:** `<300ms` skips skeleton; `300ms–4s` shows skeletons; `>4s` shows slow banner; `>10s` triggers timeout error. Abort in-flight request if a new query is submitted or `[Cancel]` is clicked so stale responses never overwrite newer results.
7. **`[7]` Ask HR escalation:** Always carries forward `{ query, active_filters, profile_location, last_viewed_policy_id }` to the HR ticket form so employees never retype context.
8. **Role-gating security boundary:** Never send restricted policy body text, excerpt matches, or attachment URLs in the client payload for unauthorized users. Enforce gating server-side for both search results and direct URLs.
9. **Responsive stacking boundary:** Mobile sheet replaces `[4]` rail below the narrow-viewport breakpoint chosen by the design system. On mobile, `[Filters (N)]` updates its live result count inside the sheet before `Show N results` closes it and commits the query.
10. **Out-of-scope boundary:** Visual palette, typography, spacing scale, iconography, motion timing, and exact CSS breakpoints belong to the downstream design system / UI pass.

---

## 6. Structural Decisions to Confirm in Review

1. **Title visibility for restricted policies:** Should unauthorized employees see `[LOCKED]` titles in search results (faster access requests, confirms a policy exists), or should high-sensitivity policies (e.g., Executive Severance) be completely hidden from search while still showing State 4B on direct links?
2. **List-to-detail vs. split-pane on laptop:** Is full navigation to Policy Detail (with `Back` preserving scroll/filters) sufficient, or do employees frequently compare two leave/expense policies side by side and need a split preview pane `[8]`?
3. **Default filter scope:** Should the search auto-apply the employee's HRIS location (`US-TX` + `US-All`) on every initial search, or default to `All locations` and let employees narrow down?
