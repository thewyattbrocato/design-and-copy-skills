*Fidelity boundary: Structure, task order, copy slots, and state behavior only. Colors, typography, spacing tokens, borders, and visual styling belong to the downstream design system.*

---

## 1. User Flow & Branch Map

**Entry points:** Intranet nav link, bookmarked policy URL (may carry `?q=` and filters), Slack/email link to a specific policy, or phone shortcut.  
**Completion:** Employee finds the applicable current policy rule (reads summary/detail or opens PDF) **or** escalates a verified gap to HR with their search context intact.

```text
[Entry: HR Policy Search]
   |-- direct policy link (unauthorized) ------------> [3D. Restricted / Blocked View]
   |-- bookmarked ?q=... or submit query ------------> [3E. Loading (Active Region Only)]
   |-- no query yet ---------------------------------> [3A. Initial State]
         |-- click quick category / suggested query -> [3E. Loading]
         |-- click recently updated / bookmarked ----> [Policy Detail Page]

[3E. Loading]
   |-- matches returned (all accessible or mixed) ---> [3B. Active Results]
   |-- matches exist, all restricted ----------------> [3C-Alt. Restricted-Only Results]
   |-- 0 matching policies --------------------------> [3C. Zero-Results Recovery]
   |-- > 2s elapsed ---------------------------------> [3E-Slow: Progress + Cancel]
   |     |-- click "Cancel" -------------------------> [Prior State (query & filters kept)]
   |-- timeout / search error / offline -------------> [Error Banner + Retry (query kept)]
   |-- SSO session expired --------------------------> [Sign-in Prompt -> resumes same ?q=]

[3B. Active Results]
   |-- change facet / sort / page -------------------> [3E. Loading (URL updated)]
   |-- click open policy (authorized) ---------------> [Policy Detail Page] <--(Back preserves scroll & query)--+
   |-- click restricted row (unauthorized) ----------> [3D. Restricted / Blocked View]                           |
   |-- click superseded policy banner ---------------> [Current Replacement Policy]                              |
   |-- click "Ask HR" -------------------------------> [HR Ticket Intake (pre-filled with query & filters)]      |

[3C. Zero-Results Recovery]
   |-- remove filter chip / "Search all locations" --> [3E. Loading]
   |-- click suggested query ------------------------> [3E. Loading]
   |-- click "Clear search & browse topics" ---------> [3A. Initial State]
   |-- click "Ask HR about this query" --------------> [HR Ticket Intake (pre-filled)]

[3D. Restricted / Blocked View]
   |-- click "Request access" -----------------------> [Pending Request Hold (status + SLA shown)]
   |-- click "Return to search results" -------------> [3B. Active Results (query & filters kept)]
```

---

## 2. Page Regions & Hierarchy

Maximum three hierarchy levels (Level 1: single primary focus; Level 2: section heads, active filters, secondary actions; Level 3: metadata, helper lines, timestamps).

| Region | Job | Hierarchy | Laptop | Narrow Phone |
| --- | --- | --- | --- | --- |
| **A. Utility Header** | Identify internal tool, switch to Home/HR Help, show signed-in profile context (e.g., detected location & role scope) | Level 3 (nav/context) | Single top bar | Compact top bar; secondary links inside menu |
| **B. Sticky Search Band** | Accept query, clear/submit input, trigger instant suggestions, show scope indicator ("Searching policies for `[Location]`") | **Level 1** (dominant control) | Full-width bar below header; stays sticky on scroll | Top sticky bar right under compact header |
| **C. Context / Filter Rail** | Narrow corpus by Topic, Region/Location, Employee Type, and Policy Status | Level 2 (heads) / 3 (counts) | Persistent left rail (active states only) | Collapsed behind `Filters (N)` button -> bottom sheet |
| **D. Active Controls Strip** | Show result count, applied filter chips with individual `x`, `Clear all`, sort order, and active announcements | Level 2 (chips) / 3 (count/sort) | Single row above results list | Horizontal-scroll chip strip + count/sort row |
| **E. Primary Workspace** | Display starting hubs (Initial), matching policy rows (Active), recovery paths (Zero), skeletons (Loading), or blocked card (Restricted) | **Level 1** (active state heading/action) & Level 2 (titles) | Main column right of filter rail | Full-width single column |
| **F. Support / Escalation Footer Strip** | Escape hatch when policy is missing, unclear, or stale ("Ask HR", index freshness timestamp, handbook version) | Level 3 (muted link + timestamp) | Below results list (always reachable) | Stacked after results / pagination |

---

## 3. Laptop Wireframes by State

### 3A. Initial State (Before Searching)

Goal: Never present a blank void; route common laptop/phone lookups (leave, expenses, benefits) in one click while keeping search dominant.

```text
+------------------------------------------------------------------------------+
| [A] People Handbook   | Policy Search   Benefits Portal   Ask HR   [US-TX v] |
+------------------------------------------------------------------------------+
|                                                                              |
|  [B]  HR Policy Search                                                       |
|       +-------------------------------------------------+  +--------------+  |
|       | Search leave rules, expense limits, benefits... |  |    Search    |  |
|       +-------------------------------------------------+  +--------------+  |
|       Showing defaults for: US - Full-Time Salaried  [Change scope]     [1]  |
|       Popular: [PTO carryover] [Meal per diem] [Parental leave] [401(k)]     |
|                                                                              |
+------------------------------------------------------------------------------+
|  [E] Browse by topic                                                         |
|  +-----------------------+ +-----------------------+ +---------------------+ |
|  | Leave & Time Off      | | Expenses & Travel     | | Benefits & Pay      | |
|  | PTO, parental, sick,  | | Per diem, client      | | Medical, dental,    | |
|  | bereavement, holidays | | meals, home office    | | 401(k), enrollment  | |
|  | 14 policies           | | 9 policies            | | 18 policies         | |
|  +-----------------------+ +-----------------------+ +---------------------+ |
|  +-----------------------+ +-----------------------+ +---------------------+ |
|  | Equipment & Remote    | | Onboarding & Roles    | | Manager Policies    | |
|  | Laptops, stipends,    | | Transfers, probation, | | [Restricted role]   | |
|  | work-from-anywhere    | | referral bonuses      | | 6 policies [Locked] | |
|  +-----------------------+ +-----------------------+ +---------------------+ |
|                                                                              |
|  Recently updated                         Your recently viewed          [2]  |
|  --------------------------------------   --------------------------------   |
|  [UPDATED · Eff. Jan 1, 2027]             • US Dental & Vision Summary       |
|  Client Meals & Ground Transport            Viewed 2 days ago                |
|  Expense Policy (updated meal cap)        • PTO Request & Approval Guide     |
|  Expenses · Global · Oct 18, 2026           Viewed last week                 |
|  --------------------------------------   --------------------------------   |
|  [OPEN ENROLLMENT]                        [No more recent views]             |
|  2027 Medical, Dental & Vision                                               |
|  Eligibility Guide                                                           |
|  Benefits · US · Nov 3, 2026                                                 |
+------------------------------------------------------------------------------+
| [F] Policy index last synced: [timestamp] · Can't find a policy? [Ask HR]    |
+------------------------------------------------------------------------------+
```

---

### 3B. Active Results (Mixed: Standard, Flagged, Worst-Case Wrap, Missing Optional Field, Restricted Inline)

Uses constrained facets (4 groups max, not 12 expanded groups above results) and inline chip clearing.

```text
+------------------------------------------------------------------------------+
| [A] People Handbook   | Policy Search   Benefits Portal   Ask HR   [US-TX v] |
+------------------------------------------------------------------------------+
| [B] +-----------------------------------------------+ [x] +----------------+ |
|     | parental leave return                         |     |     Search     | |
|     +-----------------------------------------------+     +----------------+ |
+-------------------+----------------------------------------------------------+
| [C] FILTERS       | [D] 7 results for "parental leave return"                |
|                   |     Active: [Location: US x] [Status: Current x]         |
| Topic             |     [Clear all filters]          Sort: [Relevance v] [3] |
|  [x] Leave (4)    +----------------------------------------------------------+
|  [ ] Benefits (2) | [E]                                                      |
|  [ ] Payroll (1)  |  +----------------------------------------------------+  |
|                   |  | [CURRENT] [UPDATED · Eff. Jan 1, 2027]             |  |
| Location          |  | Parental Leave, Bonding Time, and Phased Return-   |  |
|  [x] US (5)       |  | to-Work Policy — US Full-Time & Part-Time Eligible |  |
|  [ ] Canada (2)   |  | Employees                                      [4] |  |
|  [ ] UK (1)       |  | ...full-time employees may phase back at 60% hours |  |
|  [ ] Global (2)   |  | during weeks 13–16 with **parental leave return**  |  |
|                   |  | pay continuation and manager sign-off...           |  |
| Employee type     |  | Leave · US · Effective Jan 1, 2027 · Owner: HR Ops |  |
|  (•) All          |  | [Open policy]   [Download PDF (420 KB)]            |  |
|  ( ) Full-time    |  +----------------------------------------------------+  |
|  ( ) Part-time    |                                                          |
|  ( ) Contractor   |  +----------------------------------------------------+  |
|                   |  | [CURRENT]                                          |  |
| Status            |  | Short-Term Disability & FMLA Coordination Guide    |  |
|  [x] Current (7)  |  | ...explains how unpaid job-protected leave runs    |  |
|  [ ] Archived (2) |  | alongside paid bonding leave and benefit premiums. |  |
|      [5]          |  | Benefits · US · Updated May 2026                   |  |
|                   |  | (no PDF attachment; web policy only)           [6] |  |
|                   |  | [Open policy]                                      |  |
|                   |  +----------------------------------------------------+  |
|                   |                                                          |
|                   |  +----------------------------------------------------+  |
|                   |  | [SUPERSEDED — replaced by 2027 policy]         [7] |  |
|                   |  | 2025 US Parental Leave FAQ (Archive)               |  |
|                   |  | Legacy bonding-leave timeline. View current policy |  |
|                   |  | before submitting a leave request.                 |  |
|                   |  | [View current replacement ->]                      |  |
|                   |  +----------------------------------------------------+  |
|                   |                                                          |
|                   |  +----------------------------------------------------+  |
|                   |  | [LOCKED · RESTRICTED]  People Managers & HR Only   |  |
|                   |  | Manager Guide: Backfill & Parental Leave Handover  |  |
|                   |  | Summary hidden — your role does not grant access.  |  |
|                   |  | [Request access]   [View access rules]         [8] |  |
|                   |  +----------------------------------------------------+  |
|                   |                                                          |
|                   |  Showing 1–7 of 7   [Previous]  [1]  [Next]              |
+-------------------+----------------------------------------------------------+
| [F] Policy index last synced: [timestamp] · Outdated rule? [Flag / Ask HR]   |
+------------------------------------------------------------------------------+
```

---

### 3C. Zero-Results Recovery (Plus All-Matches-Restricted Variant)

Shows the exact query and active filters so the employee immediately sees **why** nothing matched, with one-click broadening before escalating to HR.

```text
+------------------------------------------------------------------------------+
| [A] People Handbook   | Policy Search   Benefits Portal   Ask HR   [US-TX v] |
+------------------------------------------------------------------------------+
| [B] +-----------------------------------------------+ [x] +----------------+ |
|     | gym reimbursement contractor uk               |     |     Search     | |
|     +-----------------------------------------------+     +----------------+ |
+-------------------+----------------------------------------------------------+
| [C] FILTERS       | [D] 0 results for "gym reimbursement contractor uk"      |
| (same 4 groups;   |     Active: [Location: US x] [Type: Full-Time x]         |
|  0 counts muted,  +----------------------------------------------------------+
|  NOT cleared)     | [E]                                                      |
|                   |  +----------------------------------------------------+  |
|                   |  | No current US Full-Time policies matched all       |  |
|                   |  | words in your search.                              |  |
|                   |  |                                                    |  |
|                   |  | Try broadening your filters:                   [9] |  |
|                   |  |  • 2 policies mention "gym reimbursement" under    |  |
|                   |  |    [Location: UK] and [Employee type: All]         |  |
|                   |  |    [Switch to UK & All employee types]             |  |
|                   |  |  • Remove Location filter: [Location: US x]        |  |
|                   |  |  • [Clear all filters] (keeps your search text)    |  |
|                   |  |                                                    |  |
|                   |  | Similar searches:                                  |  |
|                   |  |  [Wellness stipend]  [Contractor expenses]         |  |
|                   |  |  [Global perks eligibility]                        |  |
|                   |  |                                                    |  |
|                   |  | Still not finding it?                              |  |
|                   |  | [Ask HR about "gym reimbursement contractor uk"]   |  |
|                   |  | Opens an HR ticket with your query pre-filled.     |  |
|                   |  | Or [Browse all policy topics]                      |  |
|                   |  +----------------------------------------------------+  |
+-------------------+----------------------------------------------------------+
| [F] Policy index last synced: [timestamp]                                    |
+------------------------------------------------------------------------------+
```

**Variant 3C-Alt — Zero accessible results (matches exist but are role-gated):**  
Do **not** say "0 results found." Replace the empty block with:  
`2 policies matched "executive severance" — none are visible to your current role.`  
Include: plain explanation of role scope, `[Request access]` / `[Contact HR]`, and `[Clear search & return to topics]`.

---

### 3D. Restricted / Role-Gated Policy State (Direct Link or Clicking a Locked Row)

Preserves search context, explains the block without blaming the user, leaks **zero** restricted body text or confidential numeric thresholds, and provides a real next step instead of a dead end.

```text
+------------------------------------------------------------------------------+
| [A] People Handbook   | Policy Search   Benefits Portal   Ask HR   [US-TX v] |
+------------------------------------------------------------------------------+
| [B] +-----------------------------------------------+     +----------------+ |
|     | executive severance                           |     |     Search     | |
|     +-----------------------------------------------+     +----------------+ |
+------------------------------------------------------------------------------+
| [E]  <- Return to search results ("executive severance", 3 results)    [10]  |
|                                                                              |
|      +--------------------------------------------------------------------+  |
|      | [LOCKED · ACCESS RESTRICTED]                                       |  |
|      |                                                                    |  |
|      | You don't have permission to view this policy                      |  |
|      |                                                                    |  |
|      | Policy:       Executive Severance & Change-in-Control Terms   [11] |  |
|      | Category:     Compensation & Exit · US                             |  |
|      | Allowed role: VP+ People Leaders, Legal, and HR Partners           |  |
|      | Your role:    Individual Contributor (US - Full-Time)              |  |
|      |                                                                    |  |
|      | If you need this policy for your current assignment, request       |  |
|      | access below or contact your HR Business Partner.                  |  |
|      |                                                                    |  |
|      | Reason for access (optional, max 300 chars)                        |  |
|      | +----------------------------------------------------------------+ |  |
|      | | Explain why you need access to this policy...                  | |  |
|      | +----------------------------------------------------------------+ |  |
|      |                                                                    |  |
|      | [Request access]   [Contact HR Partner]   [Back to search]         |  |
|      +--------------------------------------------------------------------+  |
|                                                                              |
|      Related policies you can view                                           |
|      • Employee Separation & Final Pay Policy — US (All employees)           |
|      • Benefits Continuation / COBRA Eligibility (All US Full-Time)          |
+------------------------------------------------------------------------------+
| [F] Wrong role shown? Check your profile in [Employee Directory]             |
+------------------------------------------------------------------------------+
```

**Variant 3D-Pending — After clicking `Request access`:**  
Replace the form box inline with a status panel:  
- Status tag: `[PENDING REVIEW]`  
- `Request #HR-4821 submitted [timestamp] · Reviewer: HR Compliance Team · Typical response: 2 business days`  
- Actions: `[Withdraw request]` · `[Return to search results]` (query preserved)

---

### 3E. Slow Search Loading (Active Region Skeleton, Slow-Wait Escape, and Timeout)

Keeps shell, search input, typed query, and filter rail anchored so nothing jumps. Only the primary results region transitions.

```text
+------------------------------------------------------------------------------+
| [A] People Handbook   | Policy Search   Benefits Portal   Ask HR   [US-TX v] |
+------------------------------------------------------------------------------+
| [B] +-----------------------------------------------+ [x] +----------------+ |
|     | international travel per diem                 |     |  Searching...  | |
|     +-----------------------------------------------+     |   (disabled)   | |
|                                                           +----------------+ |
+-------------------+----------------------------------------------------------+
| [C] FILTERS       | [D] Searching policies...  [Cancel search]          [12] |
| (controls locked  |     Active: [Location: US x] [Status: Current x]         |
|  at last state    +----------------------------------------------------------+
|  or dimmed;       | [E]  (Stage 1: 0.3–2s — skeleton only)                   |
|  values preserved)|      (Stage 2: >2s — inline status banner shown below)   |
|                   |  +----------------------------------------------------+  |
|  Topic            |  | Taking longer than usual to search the policy      |  |
|   [ ] Leave       |  | index. You can keep waiting or cancel to edit your |  |
|   [x] Expenses    |  | search.                           [Cancel search]  |  |
|   [ ] Benefits    |  +----------------------------------------------------+  |
|                   |                                                          |
|  Location         |  +----------------------------------------------------+  |
|   [x] US          |  | [==== status bar ====]                             |  |
|                   |  | [==================== title line =================]|  |
|  Employee type    |  | [=============== snippet line 1 ==================]|  |
|   (•) All         |  | [========= snippet line 2 =====]                   |  |
|                   |  | [==== metadata ====]                               |  |
|  Status           |  +----------------------------------------------------+  |
|   [x] Current     |  +----------------------------------------------------+  |
|                   |  | [==== status bar ====]                             |  |
|                   |  | [================= title line ====================]|  |
|                   |  | [=============== snippet line 1 ==================]|  |
|                   |  | [==== metadata ====]                               |  |
|                   |  +----------------------------------------------------+  |
+-------------------+----------------------------------------------------------+
| [F] Policy index last synced: [timestamp]                                    |
+------------------------------------------------------------------------------+
```

**Stage 3 (> 10s timeout or backend failure):**  
Replace skeletons with an inline error panel keeping the query and filter selections intact:  
`Search is temporarily unavailable. Your query ("international travel per diem") and filters are saved.`  
Actions: `[Retry search]` (primary) · `[Browse Expenses & Travel directly]` · `[Ask HR]`

---

## 4. Narrow Phone Stacking Layout

**Collapse order (top to bottom):** Utility header (condensed) -> Sticky search input -> Active filter trigger + horizontal chip strip -> Result count & sort -> Single-column result cards -> Pagination -> Support/footer strip.  
The laptop left filter rail **never** stacks expanded above results (would push results below the fold).

```text
+-----------------------------------+     +-----------------------------------+
| [A] HR Policies       [Menu] [US] |     | FILTER DRAWER (bottom sheet) [14] |
+-----------------------------------+     | Filters                  [Close x]|
| [B] +-------------------------+   |     |-----------------------------------|
|     | parental leave     [x]  |   |     | Topic                             |
|     +-------------------------+   |     |  [x] Leave (4)                    |
|     (keyboard "Search" submits)   |     |  [ ] Benefits (2)                 |
|-----------------------------------|     |  [ ] Payroll (1)                  |
| [C/D] [Filters (2)]  [Sort: Rel v]|     | Location                          |
|  Chips -> [US x] [Current x]  [13]|     |  [x] US (5)  [ ] Canada (2)       |
|  7 results                        |     |  [ ] UK (1)  [ ] Global (2)       |
|-----------------------------------|     | Employee type                     |
| [E]                               |     |  (•) All  ( ) Full-time           |
| +-------------------------------+ |     |  ( ) Part-time  ( ) Contractor    |
| | [UPDATED · Jan 1, 2027]       | |     | Status                            |
| | Parental Leave, Bonding Time, | |     |  [x] Current (7)  [ ] Archived (2)|
| | and Phased Return-to-Work...  | |     |-----------------------------------|
| | (title capped at 2–3 lines)   | |     | [Clear all]   [Show 7 results]    |
| | ...phase back at 60% hours... | |     +-----------------------------------+
| | Leave · US · Jan 1, 2027      | |
| | [Open policy]  [PDF 420 KB]   | |     Mobile state adaptations:
| +-------------------------------+ |     • Initial: 2-col topic tiles stack
|                                   |       1-col (or 2x3 compact grid);
| +-------------------------------+ |       "Recently viewed" follows topics.
| | [LOCKED · RESTRICTED]         | |     • Zero results: recovery suggestions
| | Manager Guide: Backfill &     | |       stack full-width above "Ask HR".
| | Parental Leave Handover       | |     • Restricted: full-width single card;
| | Managers & HR Only            | |       "Request access" & "Back" stacked
| | [Request access]              | |       full-width; related links below.
| +-------------------------------+ |     • Loading: 3 compact skeleton cards;
|                                   |       "Cancel search" pinned in count row.
| [Load more (2 of 7 shown)]   [15] |     • Drawer dismiss ("Close x") reverts
+-----------------------------------+       unapplied changes; "Show N results"
| [F] Synced [timestamp] · [Ask HR] |       commits and closes drawer.
+-----------------------------------+
```

---

## 5. Additional Edge-State Coverage Matrix

| Edge State | Trigger | What the Wireframe Shows | Recovery / Exit Path |
| --- | --- | --- | --- |
| **Inline validation** | Blank/whitespace submit, `< 2` chars, or `> 200` chars pasted | Inline message directly under `[B]` search box (no modal/toast); previous results remain visible below | Edit query in place; message clears on valid input |
| **Empty topic / corpus** | Selecting a topic or region with 0 published policies (e.g., newly acquired entity) | Distinct from zero-search-results: `"No localized policies are published yet for [Region]. Global baseline policies apply."` | `[View global baseline policies]` or `[Ask HR]` |
| **Superseded / archived** | User searches an old policy name or toggles `Archived` filter | Prominent inline banner inside card/page: `[ARCHIVED — replaced Jan 1, 2027]` + one-click link to successor | `[View current replacement]` |
| **Partial failure** | Core policy index responds, but Benefits portal or PDF preview/size metadata fails | Policy list still renders normally; inline muted warning inside `[D]` or affected row (`"Attachment unavailable right now"`) | `[Open web policy]` + `[Retry attachment]` |
| **SSO session expired** | Corporate auth token lapses mid-session | Blocking notice inside `[E]` keeping `?q=` and filters encoded in URL; no silent redirect to blank home | `[Sign in to continue]` returns directly to same search |
| **Offline / network drop** | Phone loses connectivity on transit/VPN drop | Inline banner under `[B]`; if results were already loaded, keep them visible with `"Offline — showing last loaded results"` | `[Retry]` once reconnected; editing stays enabled |

---

## 6. Behavior & Developer Handoff Annotations

1. **`[1]` Default scope auto-fill:** Pre-select the employee's profile location and employment type (if available from HRIS/SSO) as editable visible chips, **never** silently hidden—employees frequently check rules for a team member in another state/country or before relocating.
2. **`[2]` Initial state data bounds:** Cap `Recently updated` at 3 items and `Your recently viewed` at 3–5 items (device/user scoped); hide the `Recently viewed` column cleanly for first-time employees rather than showing an empty box.
3. **`[3]` URL sync & sorting:** Write query, active filter params, sort, and page to the URL query string so bookmarked links, Slack shares, and browser Back all restore exact state. Default sort is `Relevance`; secondary options: `Recently updated`, `Title (A–Z)`.
4. **`[4]` Title truncation & wrapping:** Allow policy titles to wrap up to 2 lines on laptop (3 lines max on narrow phone) before truncating; never hide qualifying suffixes like `— US` or `— Part-Time` when avoidable `[confirm full-title vs short-title field with HR CMS]`.
5. **`[5]` Filter behavior:** Multi-select within a facet (OR logic); across facets (AND logic). Show facet counts dynamically; disable or mute zero-count options without deleting active chips so zero-results states remain explainable.
6. **`[6]` Optional fields:** When a policy lacks a PDF download, review date, or department scope, omit the missing item cleanly (or show `"web policy only"` for clarity)—never render `N/A`, `null`, or blank spacer pills.
7. **`[7]` Archived visibility:** Exclude `Archived / Superseded` policies by default, *except* when a user's exact query matches a retired title or they explicitly check `Archived`—then show the replacement link first.
8. **`[8]` & `[11]` Security / role-gating boundary:** Server-side authorization **must** filter policy bodies, snippets, and download URLs before response. **Do not** return snippet text to unauthorized clients and hide it in the UI. Whether restricted titles/categories are visible or redacted (`"Restricted policy — title hidden"`) depends on HR/Legal classification `[confirm per sensitivity tier with HR & Legal]`.
9. **`[9]` Smart zero-results recovery:** Before rendering zero results, run one lightweight facet-relaxation check (drop Location and Employee Type) to surface exact match counts (`"2 policies mention this under UK"`) rather than generic advice.
10. **`[10]` Back-navigation persistence:** `Return to search results` restores the prior query, active filters, sort order, and scroll position. Pre-populate `Ask HR` tickets with query string, active filters, and detected profile scope.
11. **`[12]` Loading, debounce & stale requests:** Trigger spinner/skeleton only after ~250–300 ms to avoid flicker on fast queries. Show the `"Taking longer than usual"` banner + `Cancel search` after ~2 s; time out with retry at ~10 s `[confirm timeout with search backend]`. Abort in-flight requests whenever a newer query or filter is submitted so slow older responses never overwrite newer results.
12. **`[13]` Phone chip strip:** Keep `Filters (N)` pinned left of the sort button; active filter chips scroll horizontally directly beneath (each removable without opening the drawer).
13. **`[14]` Phone filter drawer:** Stage changes inside the drawer with a live result preview count on the primary button (`Show 7 results`). Tapping `Close x` or backdrop discards unapplied edits; `Clear all` resets staged selections without closing. Trap keyboard/screen-reader focus inside the drawer and return focus to `Filters (N)` on close.
14. **`[15]` Pagination & limits:** Laptop uses numbered pagination (10 or 20 results/page `[confirm page size with backend]`). Narrow phone may use `Load more` appending in place to avoid tiny page targets; preserve loaded list position on Back from a policy.
15. **Accessibility / live announcements:** Announce state transitions via a polite live region (`"Searching policies"`, `"7 results found"`, `"0 results found"`, `"Search timed out"`). Disable duplicate submit while in flight without trapping focus away from the input.

---

## 7. Open Structural Questions for Review

1. **Restricted metadata tier:** For sensitive policies (e.g., executive severance, PIP/termination guides), should unauthorized employees see the policy title + role requirement, or only `"1 restricted policy hidden"` (preventing title inference)?
2. **Default location scoping:** Should search pre-filter to the employee's HRIS location by default (risking false zero-results when checking global/remote policies), or search **All Locations** with the employee's location boosted to the top?
3. **Direct answer vs. policy link:** For quick numeric lookups (e.g., `"meal per diem"`, `"PTO carryover"`), do reviewers want a short key-fact summary strip above the first result later, or strictly link-to-policy to prevent employees reading numbers without full policy conditions?
4. **Access request ownership:** Does clicking `Request access` route to a single HR ticket queue, or directly to the policy's owning group/manager (which affects the pending-state copy and SLA)?
