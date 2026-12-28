## 1. Critique of the Findability Failures

The core problem isn’t missing information—it’s a **mental-model mismatch**. Residents come to answer a concrete, situational question (*“Can I park my vehicle on my block right now?”*, *“How do I get a guest pass?”*), while the site is built around internal legal taxonomy, page titles, and database filters.

### A. Vocabulary mismatch and literal search (`"guest pass"` → 0 results)
- **Exact-title / bureaucratic-keyword dependency:** Failing to match `"guest pass"` to `"Temporary Non-Resident Hangtag Issuance"` shows the search index lacks plain-language synonyms, aliases, and likely weighted summary/body-text matching. Residents do not guess words like *"Temporary," "Non-Resident,"* or *"Issuance."*
- **Compound risk across other topics:** The same failure almost certainly hits `"ticket"` vs. `"citation"`, `"tow"` / `"snow ban"` vs. `"snow-emergency tow route"`, `"delivery"` / `"moving truck"` vs. `"commercial loading zone"`, `"large truck"` / `"RV"` vs. `"oversized vehicle"`, and `"free Sunday"` vs. `"meter enforcement hours."`
- **No query recovery:** A literal zero-result response gives residents no hint that the rule actually exists under a different name, causing them to leave convinced the program doesn’t exist—or call 311 / the Parking Authority.

### B. Blind, conjunctive filtering and dead ends (`Zone C` AND `Sunday` AND `Oversized Van`)
- **Zero information scent before clicking:** Dropdowns with no option counts force blind trial-and-error. Residents can’t see how many rules exist for `Zone C`, which vehicle types have zone-specific exceptions, or whether combining three filters will collapse results to zero.
- **Wrong data/filter model for parking laws:** Parking rules are **layered**, not mutually exclusive. Combining `Zone C AND Sunday AND Oversized Van` with strict exact-match `AND` logic hides citywide oversized-vehicle bans, general Zone C rules, and Sunday meter exemptions unless a single row happens to tag all three fields simultaneously.
- **No safe way back:** When the filter returns zero rows, there is no indication of *which* filter caused the empty result, no way to relax one constraint in a click, and no partial matches.

### C. Legally ambiguous zero-results copy (`"No matching regulations."`)
- **High-stakes misinterpretation:** On an e-commerce site, “No matching products” is merely annoying. On a parking site, **`"No matching regulations"` reads like `"No restrictions apply—safe to park here."`** A resident parking an oversized van in Zone C on Sunday risks a ticket or tow if a citywide ban, permit requirement, or snow-emergency rule applies outside that exact filter intersection.
- **Zero escalation path:** There is no link to general/citywide rules, adjacent zones, a map, a phone number, or a way to report a missing answer.

### D. Flat, ungrouped browsing (180 pages in `"Regulations A–Z"`)
- **Exceeds scannable limits:** An unstructured 180-item alphabetical list forces residents to know the first letter of the *official legal title*—the exact thing they don’t know (`T` for *"Temporary Non-Resident Hangtag Issuance"*, not `G` or `V`).
- **No hierarchy, task scent, or urgency:** Routine administrative policies sit alongside urgent, high-traffic tasks (active snow-emergency tow routes, meter hours, ticket appeals). Nothing distinguishes the top 10 resident needs from the other 170 pages.
- **No bridge from street/block to Zone A–M:** The prompt notes residents fail to find rules *for their block*, yet browsing starts at abstract zone letters (`Zones A–M`) with no stated street-to-zone lookup.

---

## 2. Prioritized Redesign Plan

Prioritized by resident risk reduction, findability impact, and implementation effort.

### Priority Matrix

| Priority | Change | Failures Fixed | Relative Effort | Primary Metric |
| :--- | :--- | :--- | :--- | :--- |
| **P0** | Plain-language titles + synonym dictionary | `"guest pass"` → 0 results; jargon barrier | Low | Zero-result search rate |
| **P0** | Safe, recoverable zero-results state (search + directory) | Ambiguous `"No matching regulations"`; dead ends | Low | Zero-result exit rate |
| **P0** | Live option counts & non-hidden zero-count labels in filters | Blind dropdowns; surprise empty tables | Low–Med | Empty-filter rate |
| **P1** | 3-layer IA replacing flat 180-item A–Z as primary browse | Flat list overload; hidden high-urgency tasks | Medium | Task success / click depth |
| **P1** | Intent-aware, full-text search with autocomplete & Best Bets | Exact-title matching; poor ranking | Medium | Top-3 result CTR |
| **P1** | Layered directory filter logic (`Exact` + `Still Applies`) | Missing citywide/override rules; rigid `AND` | Medium | Filter abandonment rate |
| **P2** | Address/block-to-zone lookup + live alert/time context | Residents not knowing their Zone A–M | Med–High | Block-rule lookup success |
| **P2** | Metadata governance, search-log loop, & mobile/a11y polish | Drift & synonym rot across 180+ pages | Ongoing | Repeat zero-result queries |

---

### P0: Stop the Bleeding (Quick Wins, Immediate Impact)

1. **Display plain-language titles and ship a curated synonym map**
   - Give every high-traffic rule a resident-facing **display title** while keeping the official legal title directly underneath as a citation:
     - **Visitor & Guest Parking Passes** — *Official rule: Temporary Non-Resident Hangtag Issuance*
   - Build an initial synonym/alias table (starting from ticket-appeal reasons, phone-desk FAQs, and existing search logs) mapping everyday phrasing to official terms:
     - `guest pass`, `visitor pass`, `visitor permit`, `overnight guest` → Temporary Non-Resident Hangtag Issuance
     - `ticket`, `fine`, `citation`, `contest`, `dispute` → Ticket Appeals
     - `snow ban`, `snow route`, `plowing`, `emergency parking` → Snow-Emergency Tow Routes
     - `delivery`, `moving truck`, `drop-off`, `box truck` → Commercial Loading Zones
     - `big truck`, `RV`, `van`, `oversized` → Oversized Vehicle Restrictions
     - `free parking`, `Sunday meters`, `holiday hours` → Meter Hours & Enforcement Schedule
   - Add immediate alphabetical **cross-reference entries** (`"Guest pass — see Visitor & Guest Parking Passes"`) inside the existing A–Z list until the new IA launches.

2. **Replace `"No matching regulations."` with a safe zero-results recovery module**
   - **Never imply “no match = legal to park.”** Replace the bare empty string with an explicit warning and structured next steps:
     - *Clear explanation:* Which exact combination returned zero zone-specific rules.
     - *Safety disclaimer:* Explicit notice that citywide, permit, and emergency rules may still apply.
     - *One-click filter relaxation:* Active filters displayed as removable chips (`[Zone C ×]`, `[Sunday ×]`, `[Oversized Van ×]`) alongside links showing the hit count if one filter is dropped (e.g., *"View all Zone C Sunday rules"*, *"View all Oversized Van rules citywide"*—populated with live counts).
     - *Fallback rules block:* Links to citywide vehicle restrictions, Sunday enforcement policy, and any active snow-emergency order.
     - *Search recovery (when keyword search fails):* Typo correction (*"Did you mean…"*), option to search full legal text instead of titles only, 4–5 top-task shortcuts, a phone/help link for immediate parking confirmation, and a `"We couldn't find this—flag this term"` action that logs failed queries for staff.

3. **Add live dynamic counts to every filter dropdown**
   - Update option counts dynamically based on the *other* currently selected filters, and display the overall count above the table (`"Showing X of 180 rules"`), plus a single **`Reset all filters`** link.
   - **Critical domain rule for `0`-count options:** Do **not** hide `Oversized Van` when it has zero Zone C/Sunday-specific entries—hiding it makes residents assume oversized vans have no special rules. Keep it selectable and label it clearly, e.g. `Oversized Van (0 zone-specific — check citywide)`.

---

### P1: Redesign Browse, Search, and Faceted Filtering

1. **Replace the flat `"Regulations A–Z"` landing with a 3-layer Information Architecture**
   - **Layer 1 — Task-based top hubs (6 primary entry points)** matching the authority’s actual content and resident jobs-to-be-done:
     1. **Find Rules for Your Block** *(street/zone lookup, Zones A–M)*
     2. **Visitor & Residential Permits** *(guest passes, resident permits, renewals)*
     3. **Meters, Hours & Holidays** *(rates, time limits, Sunday/holiday rules)*
     4. **Snow Emergencies & Tow Routes** *(elevated to a site-wide alert banner whenever active)*
     5. **Commercial, Loading & Oversized Vehicles** *(loading zones, moving permits, oversized-van limits)*
     6. **Tickets, Fines & Appeals** *(pay, appeal deadlines, towed-vehicle recovery)*
   - **Demote `"Regulations A–Z"` to a secondary reference tool** (useful for attorneys, landlords, and staff who know exact titles/codes), upgraded with letter-jump anchors, category tags, plain-language cross-references, and a filter-as-you-type input.
   - **Layer 2 — Hub landing pages** grouped into scannable clusters (5–10 links per group rather than 180 flat rows), with 3–4 `"Most Asked"` links pinned at the top of each hub.
   - **Layer 3 — Standardized rule-page template** with a **Plain-Language Summary Box** above the legal text:
     - *Applies to (vehicles/users)* · *Zones / Scope* · *Days & Hours* · *Exceptions (e.g., Sunday, holidays, snow emergency)* · *Fee or Penalty* · *Official Code Reference & Last Updated Date*.

2. **Upgrade search to intent-aware, full-text ranking**
   - **Weighted index fields:** (1) Curated plain-language titles & synonyms, (2) 1–2 sentence resident summaries & FAQs, (3) Zone/street names, (4) section headings, (5) full legal body text & code citations.
   - **Fuzzy matching & stemming:** Handle typos (`"hanngtag"`, `"apeal"`) and word variants (`appeal`/`appeals`/`appealing`, `meter`/`metered`, `zone c`/`zone-c`/`c`).
   - **Grouped autocomplete:** Typing `"guest"` surfaces a direct suggestion immediately (`Visitor & Guest Parking Passes — Temporary Non-Resident Hangtag Issuance`), separated into *Quick Answers*, *Zones & Streets*, and *Regulations*.
   - **Pinned “Best Bet” cards:** Hand-curated top cards for the ~20 highest-volume queries (snow-emergency status, guest pass, appeal a ticket, Sunday meter hours, tow release).
   - **Transparent result snippets:** Show plain-language title, official subtitle, category + scope badges (`Zone C` / `Citywide`), matched-synonym note (*"Matched your term 'guest pass'"*), summary excerpt, and `Last updated` date.
   - **Integrated search facets:** Reuse the same counted filters (Category, Zone A–M / Citywide, Day, Vehicle Type) directly on search results pages so residents can switch seamlessly between searching and browsing.

3. **Refactor the Zone Rules directory to reflect layered parking rules**
   - **Model rule scope explicitly:** Tag every regulation with `scope` (`Zone A–M` vs. `Citywide`), `override_priority` (`Snow Emergency` > `Temporary/Event` > `Zone-Specific` > `Citywide Baseline`), `days[]`, and `vehicle_types[]`.
   - **Split results into two transparent sections** instead of one brittle `AND` table:
     1. **Rules matching all selected filters** (exact zone/day/vehicle matches)
     2. **Rules that still apply** (applicable citywide vehicle rules, general Zone C rules across all days, and Sunday/holiday baseline rules)
   - **Support `OR` within a facet, `AND` across facets** (e.g., `Saturday OR Sunday` within Day, combined with `Zone C`).
   - **Add an optional guided flow** for non-expert residents: *Step 1: Zone/Street → Step 2: When (Right now / Weekday / Sunday / Snow Emergency) → Step 3: Vehicle (Car / Oversized Van / Commercial)*.

---

### P2: Solve Block-Level Lookup, Mobile Context & Ongoing Quality

1. **Build an address / street-to-zone lookup (*“Check my block”*)**
   - Make a single address/intersection lookup prominent on the homepage (*“Enter your street address or cross streets”*).
   - Return: the block’s assigned **Zone (A–M)**, active override status (e.g., snow emergency), and a plain-language summary of applicable rules for that side of the street—**even before** showing the full 180-page repository.
   - Pair any interactive map with an accessible **searchable Street-to-Zone table** so keyboard, screen-reader, and low-bandwidth mobile users standing at a curb aren’t blocked by a map widget.

2. **Mobile-first & curb-side accessibility**
   - Residents frequently look up parking rules outdoors on a phone in a hurry. Use large tap targets, collapsible filter drawers (with an applied-count badge like `Filters (3)`), stacked rule cards instead of wide horizontal tables on small screens, non-color-only restriction indicators (icons + text), and `aria-live` announcements when live facet counts or result totals change.

3. **Closed-loop governance & search analytics**
   - **Structured metadata gate:** Require every new/updated page among the 180+ documents to carry `plain_language_title`, `aliases[]`, `category`, `scope`/`zones[]`, `days[]`, `vehicle_types[]`, `override_priority`, `plain_summary`, and `last_reviewed`.
   - **Monthly query-health review:** Monitor and feed real resident wording back into the synonym map and Best Bets ahead of seasonal peaks (winter snow rules, spring/summer moving & loading permits, holiday meter schedules).

---

## 3. Concrete Before → After Walkthrough

*(Counts below are illustrative UI examples, not actual Brookhaven totals.)*

### Scenario 1: Resident searches `"guest pass"`
- **Before:** Empty page — *0 results for “guest pass”*.
- **After:**
  - Autocomplete immediately suggests **Visitor & Guest Parking Passes** (*Temporary Non-Resident Hangtag Issuance*).
  - Submitting `"guest pass"` displays a top **Best Bet** card: plain-language title, *"Matched: guest pass → hangtag"* note, 3-line summary (*Who qualifies · How to apply · Fee/duration limit*), primary CTA to the application page, and official legal title citation below.
  - Related links appear underneath (*Overnight Parking Rules*, *Zone A–M Resident Permits*), plus a fallback prompt to browse Permits.

### Scenario 2: Resident filters `Zone C` + `Sunday` + `Oversized Van`
- **Before:** Empty table — *“No matching regulations.”*
- **After:**
  - Before clicking `Oversized Van`, the dropdown already reads `Oversized Van (0 zone-specific — check citywide)`.
  - If selected anyway, the page renders:
    - **Active filter chips:** `[Zone C ×]` `[Sunday ×]` `[Oversized Van ×]` + `Reset all`
    - **Notice (no ambiguity):** *"No Zone C regulation is tagged specifically for Oversized Vans on Sundays. Do not assume parking is unrestricted—check the general rules below."*
    - **One-click broaden links:** *"Drop 'Oversized Van' — view Zone C Sunday rules (e.g., 4)"* · *"Drop 'Zone C' — view citywide Oversized Van rules (e.g., 3)"* · *"Drop 'Sunday' — view all Zone C rules (e.g., 11)"*
    - **Rules That Still Apply:** Automatically lists applicable citywide oversized-vehicle rules, Zone C general parking limits, Sunday meter enforcement policy, and any active snow-emergency tow alert.

---

## 4. Recommended Success Metrics to Track

Establish baselines from the first 30 days of instrumentation, then track monthly:
- **Zero-result search rate** (target: under 5% of queries after P0/P1)
- **Top-3 search click-through rate** and **search-refinement rate** (fewer residents retyping queries in the same session)
- **Empty-filter session rate** on the Zone Rules directory (and percentage of zero-result visitors who click a relaxation chip or fallback rule instead of bouncing)
- **Time-to-answer / task completion** on usability tests for core tasks (e.g., finding rules for a Zone C block, finding guest pass rules, starting a ticket appeal)
- **Inbound 311 / Parking Authority call volume** and **contested-ticket explanations** citing confusing rules or site dead ends
