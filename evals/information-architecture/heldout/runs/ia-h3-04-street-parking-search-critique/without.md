# Brookhaven Parking Authority: Findability Critique & Redesign Plan

The core problem is not that Brookhaven lacks information—it is that the site organizes its 180 pages around **how the city writes regulations** (official titles, flat alphabetical filing, isolated zone records) rather than **how residents make parking decisions** (plain language, street/block context, overlapping rules, and urgent conditions).

---

## 1. Critique of the Findability Failures

| Observed Behavior | Root Failure | Resident Impact & Civic Risk |
|---|---|---|
| Searching **"guest pass"** returns 0 results (official page: *"Temporary Non-Resident Hangtag Issuance"*) | **Vocabulary gap & brittle title matching.** Search appears to match literal/official title strings with no synonym expansion, plain-language aliases, or body-text weighting. Official phrasing also buries the core noun behind bureaucratic modifiers. | Residents conclude no program exists, call 311/City Hall, or park illegally without a pass. Likely repeats across other tasks (e.g., *"fight a ticket"* vs. *"Citation Adjudication"*, *"snow ban"* vs. *"Winter Weather Emergency"*, *"moving truck"* vs. *"Staging Permit"*). |
| Filtering **Zone C + Sunday + Oversized Van** shows an empty table reading only **"No matching regulations."** | **Strict conjunctive (`AND`) filtering + missing rule inheritance + dangerous empty-state ambiguity.** The directory treats each rule as a self-contained cell (`Zone × Day × Vehicle`). In reality, parking rules layer (zone rule + citywide vehicle-size limit + default Sunday policy + seasonal snow override). | **Safety/compliance hazard:** *"No matching regulations"* looks identical to *"no restriction applies (safe to park)"*, *"oversized vans are banned"*, and *"the filter failed."* Residents risk tickets or towing from a false negative. |
| All 180 pages in one flat **"Regulations A–Z"** list | **Wrong primary organizing axis & excessive scan load.** Alphabetical indexes only work when the user knows the exact first word of the official title (searching **G** or **V** never finds a **T** page). At 180 items, flat browsing collapses urgent seasonal rules (snow tow routes), high-frequency tasks (visitor passes, appeals), and niche rules (loading-zone variances) into equal weight. | Forces residents to scan 180 unfamiliar titles and mentally join multiple separate pages to answer one question (*"What are the rules for my block tonight?"*). Mobile and non-native-English/curbside users are hit hardest. |
| **No option counts** in filter dropdowns | **Zero information scent.** Users cannot see which zones, days, or vehicle types actually have rules before submitting a combination. | Turns browsing into blind trial-and-error across dead-end combinations, eroding trust in whether the directory is complete or accurate. |

**Cross-cutting gap:** Even when a resident finds *one* page, the site assumes a 1-question-to-1-page model. A real parking decision stacks **location + day/time + vehicle type + temporary override** (e.g., an active snow emergency or street sweeping). Without a way to surface overlapping citywide defaults and overrides, "successful" individual lookups can still lead to tickets.

---

## 2. Concrete Redesign Plan

The plan is organized into **Search**, **Browsing**, and **Zero-Results Recovery**, then sequenced into three delivery phases.

### A. Search Redesign

1. **Bidirectional synonym & task-intent dictionary**
   - Map everyday resident phrasing (including multi-word phrases and plurals) to official titles and concepts. Illustrative starter mappings:
     - `guest pass`, `visitor pass`, `visitor permit`, `overnight guest` → *Temporary Non-Resident Hangtag Issuance*
     - `fight a ticket`, `contest ticket`, `dispute fine`, `appeal citation` → *Ticket Appeals*
     - `snow ban`, `snow route`, `plowing tow`, `winter parking` → *Snow-Emergency Tow Routes*
     - `free meters`, `meter times`, `sunday meters`, `holiday parking` → *Meter Hours*
     - `delivery zone`, `unloading`, `moving truck` → *Commercial Loading Zones*
     - `RV`, `camper`, `box truck`, `big van`, `oversized` → *Oversized Vehicle Rules*
   - Seed from **311 call logs, ticket-appeal narratives, and search logs**—not just staff assumptions.

2. **Dual-label page titles (fix the source, not just the index)**
   - Put the plain-language name first and keep the official name visible as a subtitle or metadata line (preserving legal clarity and compliance sign-off):
     - **Visitor & Guest Parking Passes**
     - *Official program: Temporary Non-Resident Hangtag Issuance*
   - Require every active rule page to carry structured metadata: `plain_summary` (1 sentence), `aliases`, `scope` (`Zone C`, `All Zones / Citywide`), `days`, `vehicle_types`, `status` (`Active` / `Archived`), and `last_updated`.

3. **Full-text indexing, tolerance, and field-weighted ranking**
   - Index titles, aliases, summaries, body text, FAQs, **and extracted text from any PDFs** (converting core rule PDFs to HTML over time).
   - Enable stemming and typo tolerance (e.g., `"hang tag"` ↔ `"hangtag"`), and weight relevance by field:
     1. Exact / alias match on plain-language title + curated **Best Bet** quick answers
     2. Summary, topic, and structured tag matches (`Zone C`, `Sunday`, etc.)
     3. Active body copy
     4. Ordinances, historical notices, and PDFs (demoted so policy archives never outrank active rules)

4. **Typeahead suggestions & transparent match context**
   - As users type `"guest"`, show grouped suggestions (`Quick Answer`, `Rule`, `Form/Permit`, `Map`)—e.g., *Visitor & Guest Parking Passes — Apply online; 1–7 day permits*.
   - When a query hits via synonym, tell the user why it matched:
     > Showing **Visitor & Guest Parking Passes** *(also called "Temporary Non-Resident Hangtag Issuance")*
   - Display applicability chips on every result card (`Zones A–M` · `Updated Oct 2026` · `Citywide default`).

5. **Time-sensitive override banner**
   - When a snow emergency or meter holiday is active, show a persistent banner above search results regardless of what the resident typed.

---

### B. Browsing Redesign

1. **Replace flat "Regulations A–Z" with a task- and topic-first hub**
   - Organize the 180 pages into **6 clear, resident-facing hubs** aligned to actual intent and urgency:
     1. **Rules by Address or Zone** *(Zones A–M, interactive map & directory)*
     2. **Visitor & Guest Passes** *(eligibility, temporary hangtags, overnight rules)*
     3. **Meters & Street Parking** *(hours, time limits, Sundays & holidays)*
     4. **Tickets, Towing & Appeals** *(pay, contest/appeal, tow recovery, deadlines)*
     5. **Snow Emergencies & Street Sweeping** *(tow routes, active alerts, seasonal rules)*
     6. **Commercial, Loading & Oversized Vehicles** *(loading zones, oversized vans/RVs, moving permits)*
   - Add a compact **"Top Tasks & Active Status"** strip above the hubs (e.g., snow-emergency status, get a guest pass, contest a ticket, check meter hours).
   - **Demote "All Regulations (A–Z)"** to a secondary tab/link for attorneys, landlords, and staff who know formal names—and include dual titles plus `See:` cross-references (`Guest pass — see Visitor & Guest Parking Passes`).

2. **Audit and structure the 180 pages (content hygiene)**
   - Classify each page as **Active Rule**, **Permit/Form**, **FAQ/Guide**, or **Administrative/Archived Ordinance**; default browse views to active resident rules only.
   - Standardize each rule page with an **At-a-Glance** box: *Applies to · Zones/Streets · Days & hours · Vehicle limits · Seasonal overrides · Related citywide rules · Official ordinance reference*.
   - Consolidate redundant/micro-pages where multiple PDFs or notices describe one rule.

3. **Rebuild the Zone Rules directory with rule inheritance & smart facets**
   - **Model rule scope explicitly** in the dataset so every record has:
     - `scope`: `Specific Zone (A–M)`, `Multi-Zone`, or `Citywide / Default`
     - `rule_state`: `Restricted`, `Permit Required`, `Unrestricted / Allowed` *(explicitly authored—never inferred from missing data)*
   - **Compact, decision-relevant facets:** `Zone` (`A–M`, `Citywide`), `Day / Time` (`Weekday`, `Saturday`, `Sunday`, `Overnight`, `Holiday`), `Vehicle Type` (`Passenger Car`, `Oversized Van / Commercial`, `Motorcycle`, `EV`), and `Rule Type` (`Permit`, `Meter`, `Loading`, `Snow Route`, `Tow`).
   - **Dynamic, self-excluding (disjunctive) option counts:**
     - Display live counts on every dropdown option (e.g., `Zone C (14)`, `Sunday (3)`).
     - Calculate counts within each dropdown *excluding that dropdown's own selection*, so a user filtering `Zone C + Oversized Van` can immediately see `Weekday (2) · Saturday (1) · Sunday (0)` and pivot in one click instead of clearing all filters.
     - Visually mute zero-count options (e.g., `Sunday (0 zone-specific — see Citywide)`) rather than silently hiding them (which makes users wonder if the dropdown is broken) or letting users blindly hit a blank page.
   - **Include Citywide defaults by default:** Toggle `"Include citywide rules"` **ON** by default, rendered in a clearly separated secondary section beneath zone-specific results.
   - **Removable active chips + URL-synced state:** Show `[Zone C ×] [Sunday ×] [Oversized Van ×] [Clear all]` and persist filters in the URL (e.g., `?zone=C&day=sun&vehicle=oversized-van`) so residents and support staff can share direct links. On mobile, put filters in a drawer whose primary button previews the live count (`Show 4 rules`).

4. **Add street-address / block lookup (the real resident mental model)**
   - Let residents enter a street address or intersection to resolve directly into a **single stacked Block Summary Card**: assigned residential zone, snow-emergency tow route status, meter/loading segments, active overrides, and direct links to visitor pass eligibility.
   - Always ship an accessible **street-to-zone text table** alongside any interactive map for keyboard, screen-reader, and low-bandwidth mobile users.

---

### C. Zero-Results Recovery Redesign

Treat zero results as a **tiered decision-support flow**, never a dead end.

#### 1. Filtered Browse Zero Results (e.g., `Zone C + Sunday + Oversized Van`)

Replace `"No matching regulations."` with a structured recovery panel:

> **No Zone C-specific rules match all 3 filters:** `Zone C` · `Sunday` · `Oversized Van`
>
> **What this means:** There is no separate Zone C exception on file for oversized vans on Sundays. **Do not assume parking is unrestricted**—citywide rules, posted street signs, and active snow/sweeping alerts still apply.
>
> **Citywide rules that may still apply**
> - *Oversized & Commercial Vehicle Parking Limits* — Citywide · All days · [View rule]
> - *Sunday Meter & Time-Limit Policy* — Citywide · Sundays · [View rule]
>
> **Relax one filter to see matching rules**
> - `[Remove "Oversized Van" → 3 rules for Zone C on Sunday]`
> - `[Remove "Sunday" → 2 rules for Oversized Vans in Zone C]`
> - `[Remove "Zone C" → 5 Citywide rules for Oversized Vans on Sunday]`
>
> **Need to be sure for your block?** `[Look up by street address]` · `[View all Zone C rules]` · `[Ask Parking Authority]`

*Critical civic safeguard:* Only ever render an **"Unrestricted / Free to park"** badge when the database holds an **explicitly verified** `Unrestricted` record for that condition (plus the posted-signage override note). Never equate "0 rows returned" with "legal to park."

#### 2. Search Zero Results (for future unmapped phrasing)

When prevention (synonyms + fuzzy matching + typeahead) still yields zero exact hits:
1. **Echo & softly relax:** Show the searched phrase, suggest spelling/alternate phrasing (`Did you mean…`), and offer partial/OR-matched results clearly labeled as partial matches.
2. **Offer top task doors:** Link directly to the 6 browse hubs plus the top ~5 frequent resident searches (visitor passes, ticket appeals, meter hours, snow routes, Zone A–M).
3. **Pivot to location:** Inline prompt: *"Looking for rules on your street? Enter your block address."*
4. **Capture the gap + escalate:** Include a 1-field `"What were you trying to find?"` prompt and a contact/311 link carrying the query text.

#### 3. Closed Telemetry Feedback Loop

Log every normalized **zero-result search query** and **zero-result filter tuple** (plus whether the user recovered via a suggestion or exited). Review monthly:
- Top zero-result **queries** → new synonym entries, title edits, or plain-language explainer pages.
- Top zero-result **filter tuples** → missing metadata tags, missing citywide inheritance rules, or confusing facet labels.

---

## 3. Prioritized Roadmap

| Priority | Timeline (est.) | Effort | Deliverables | Why Here |
|---|---|---|---|---|
| **P0 — Immediate Relief** | Weeks 1–2 | Low | • Curated synonym table + Best Bets for top ~25–30 resident terms (fixes `"guest pass"` immediately)<br>• Dual-label title rewrites on top ~25–30 highest-traffic pages<br>• Replace `"No matching regulations."` with explicit ambiguity-safe copy, Citywide-rules link, posted-sign disclaimer, and topic links<br>• Persistent active-alert banner (snow emergencies / holidays)<br>• Enable zero-result query & filter-tuple logging | Removes the highest-severity pain and ticket/tow risk fast using existing CMS/search tools, while starting real data collection for P1. |
| **P1 — Core Search, Browse & Facets** | Weeks 3–8 | Medium | • Audit & tag all 180 pages (`scope`, `rule_state`, `days`, `vehicle_types`, `aliases`, `plain_summary`, `status`)<br>• Launch 6-hub task-first navigation; demote dual-labeled A–Z index<br>• Full-text search (incl. PDFs), typo tolerance, field-weighted ranking, match-reason labels, typeahead<br>• Rebuild Zone Rules directory with disjunctive live facet counts, muted `(0)` labels, `"Include Citywide rules"` ON by default, removable chips, URL-synced state, and one-click drop-one-filter recovery | Eliminates blind dead ends, makes all 180 pages discoverable by task rather than bureaucratic title, and creates a structured data backbone. |
| **P2 — Block-Level Lookup & Governance** | Months 2–4+ | Higher | • Address/intersection lookup rendering a single stacked Block Summary Card (zone + snow route + meter/loading + active overrides) + accessible text table fallback<br>• Convert priority rule PDFs to structured mobile-friendly HTML<br>• CMS publishing gate (required plain-language title, aliases, summary, scope) + monthly zero-result log review | Directly answers *"rules for my block"* without forcing residents to translate addresses into Zone letters or stitch pages together, and stops regression. |

---

## 4. Success Metrics

Track against a pre-launch baseline captured during P0:
- **Zero-result search rate:** Target `<5%` overall; `"guest pass"` and top 25 aliases hit `0%` zero-results with high click-through to the intended rule.
- **Zero-result filter rate & recovery rate:** Fewer blind dead-end submissions; high share of zero-result users clicking a drop-one-filter button or Citywide rule instead of exiting.
- **Task success & time-to-rule:** Validate with a quick 5–8 resident usability test across 5 scenarios (*guest pass, Zone C Sunday oversized van, active snow-emergency check, meter hours, ticket appeal*).
- **Support & appeal impact:** Fewer 311/Parking Authority calls for basic rule lookups and fewer `"couldn't find the rule"` appeal disputes.
- **Reformulation rate:** Drop in back-to-back search rewrites within a single session.

---

### Suggested First Decision Before Starting P0

The single highest-leverage prerequisite for **P1** is confirming how your source data tracks **"explicitly unrestricted"** vs. **"no specific override"**—since getting that distinction right is what makes Brookhaven's zero-results messaging legally safe for residents to act on. If you share what CMS or search engine the site runs on, I can tailor the synonym schema, facet count logic, and P0/P1 implementation specs to match it.
