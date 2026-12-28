### What Works Today

- **A structured Zone Rules directory already exists.** Separating zone, day, and vehicle-type rules into filterable fields is the right foundation for a multi-attribute collection—far better than trapping every rule inside prose pages.
- **Cross-facet `AND` filtering matches the underlying data model.** Intersecting independent fields (`Zone` **AND** `Day` **AND** `Vehicle Type`) is logically sound; the failure is blind interaction and dead-end recovery, not the `AND` operator across separate fields.
- **Zones A–M provide an explicit geographical identifier.** Residents who already know their zone letter have a stable reference key to build lookup and directory features around.
- **`Regulations A–Z` has legitimate secondary value.** An alphabetical index is genuinely useful when someone already knows an official ordinance name—just not as the sole way to browse 180 pages.

---

### Findability Critique (Ranked Worst-First by Impact)

1. **Vocabulary mismatch and title-only search create total lookup failures (`"guest pass"` → 0 results).**
   Brookhaven indexes internal municipal titles (*"Temporary Non-Resident Hangtag Issuance"*) without plain-language synonyms, body-text/attribute matching, or typo tolerance. Residents rarely know the legal name of the rule they need, so search fails at the highest-intent task.

2. **One flat alphabetical list forces title-guessing across 180 pages.**
   Alphabetical sorting is an *exact* scheme that only works when visitors already know the name of what they want—which the `"guest pass"` failure disproves. Putting all 180 pages under `Regulations A–Z` hides the six distinct domains residents actually care about (residential zones A–M, visitor passes, snow-emergency tow routes, meter hours, commercial loading zones, and ticket appeals) and forces residents to scan 180 undifferentiated links instead of narrowing by task or place.

3. **Dead-end zero-results messaging creates both confusion and tow/ticket risk (`"No matching regulations."`).**
   When a filter or search hits zero rows, the site drops the active query and filter context, never identifies which constraint emptied the table, offers no one-click relaxation, and gives no browse exit. Worse, in parking enforcement, a bare `"No matching regulations."` message is dangerously ambiguous: a resident can reasonably read it as *"oversized vans can park freely in Zone C on Sundays,"* when in reality a **citywide** vehicle-size cap, meter rule, or snow-emergency tow restriction may still apply—or citywide rules simply were not tagged with individual zone letters.

4. **Blind filter dropdowns omit dynamic counts and allow guaranteed dead-end clicks.**
   Without live option counts inside `Zone`, `Day`, and `Vehicle Type`, residents have no scent before clicking and routinely assemble impossible combinations (`Zone C` + `Sunday` + `Oversized Van`) only to hit an empty table after submission.

5. **The primary arrival task ("rules for my block") is mismatched to the site's browse model.**
   Residents are doing a **single-block lookup**, not browsing a regulation archive. Asking them to navigate an alphabetical ordinance list—or choose a `Zone` filter before they even know their zone—forces them to supply an output attribute they came to discover and splits rules for a single curb across separate residential, meter, snow-emergency, and loading-zone pages.

---

### Committed Redesign Plan (Prioritized)

This plan assumes the primary audience is Brookhaven residents checking street-level parking rules before parking, hosting guests, moving a vehicle during snow emergencies, or contesting a ticket. Because the current page breakdown across the six domains and the underlying address-to-zone dataset are not supplied, page-split figures below represent even-split math and dataset gaps are flagged at the end.

#### Match the Pattern to Each Surface (No Blanket Template)

| Surface | Job | Primary Pattern | What to Avoid |
| --- | --- | --- | --- |
| **Block & Rule Lookup** | *"What rules apply to my block right now / on Sunday?"* | Address, street, or zone search returning an instant summary card with `Zone` shown as an **output badge** plus linked rules (meters, visitor passes, snow tow status, loading curb notes). | Asking residents to filter up front by `Zone`, or showing catalog sort controls on a single-block answer. |
| **Guides & Service Pages** | Applying for passes, appealing tickets, holiday meter schedules, snow-ban instructions | Shallow task-based hierarchy + lightweight forgiving search (titles, headings, body text, synonyms). | Multi-facet sidebars on narrative guide pages. |
| **Zone Rules Directory** | Comparing structured rules across zones, days, and vehicle types | Full faceted browse with explicit `OR`/`AND` logic, dynamic counts, active-filter strip, clear-all, and neutral sort (`Zone (A–M)` or `Rule title (A–Z)`). | Static counts, bare zero-match tables, or `"Most popular"` sorts without real usage data. |

---

#### Priority 1 — Stop Dead Ends in Search and Zero-Results (Immediate)

**Search fixes**
- **Build a plain-language synonym and concept index.** Map resident terms directly to canonical pages and rules—for example:
  - `guest pass`, `visitor permit`, `overnight guest`, `temporary pass` → **Visitor Passes** (*Temporary Non-Resident Hangtag Issuance*)
  - `plow route`, `snow ban`, `tow route`, `winter parking` → **Snow Emergencies**
  - `ticket`, `citation`, `fine`, `contest`, `dispute` → **Ticket Appeals**
  - `box truck`, `sprinter`, `RV`, `camper`, `commercial van` → **Oversized Van**
  - `street meter`, `paid parking`, `free Sunday` → **Meters & Hours**
- **Index beyond titles.** Index headings, body text, zone letters, street/block names, meter/zone codes, and ordinance numbers. Add stemming and typo tolerance.
- **Normalize codes consistently everywhere.** Ignore case and strip hyphens and spaces for zone, meter, or ticket codes (`zone-c`, `ZoneC`, and `zone c` all normalize to `Zone C`), applying the same rule across search and autocomplete.
- **Use plain visitor labels while preserving legal names.** Name the page and nav item `Visitor Passes`, and echo the official phrase (*"Official name: Temporary Non-Resident Hangtag Issuance"*) in the page intro so anyone holding a printed notice or citation immediately confirms they landed in the right place.

**Zero-results recovery (Search + Directory)**
- **Never show a bare empty message.** On zero hits, echo the exact query and every active filter in one unambiguous headline (e.g., `No zone-specific rules match Zone C, Sunday, and Oversized Van.`).
- **Separate citywide/baseline rules from the zero-match count.** Never imply that zero zone-specific matches mean unrestricted parking. Below the zero-results notice, display a distinctly labeled band—*“Citywide rules that may still apply (not filtered by zone)”*—covering baseline oversized-vehicle limits, general ordinances, and active snow-emergency tow bans. Never blend those items into the `0` match count.
- **Pinpoint the blocking constraint with checked, one-click relaxation.** Show removal buttons naming both facet and value plus the verified count that lifting that single constraint returns, alongside `Clear all filters`. (See Priority 3 for the exact illustrative arithmetic.)
- **Keep states unambiguous.** Never display a `"0 exact matches"` banner beside a `"Show N matches"` button. For a typo or unmapped term in search (e.g., `overnght permit`), either state zero exact matches with a click-to-run `"Search for overnight permit"` suggestion, or clearly display corrected results with a separate `"Search exact 'overnght permit'"` link.
- **Always offer scope expansion and browse exits.** For scoped searches (e.g., inside the Zone Rules directory), offer a one-click `Search all parking pages` link, plus links to the top-level parking categories so residents are never stranded.

---

#### Priority 2 — Replace Flat `Regulations A–Z` With One Task-Based Hierarchy & Block Lookup

Move from **180 undifferentiated links at depth 1** to a single, shallow hierarchy built on one consistent axis (concrete resident parking topics/tasks, parallel noun phrases, matching destination headings verbatim):

- **Primary Resident Navigation**
  1. `Parking Zones` — Canonical home for Residential Zones A–M (13 zone pages nested cleanly here rather than as 13 top-level items), plus permit eligibility and overnight rules.
  2. `Visitor Passes` — Guest passes, temporary hangtags, overnight visitor rules, and application steps.
  3. `Meters & Hours` — Meter rates, enforcement hours, time limits, and holiday schedules.
  4. `Snow Emergencies` — Snow-emergency tow routes, ban rules, and tow-recovery links (also elevate as a contextual alert banner whenever a snow emergency is active).
  5. `Ticket Appeals` — Contesting a ticket, required evidence, deadlines, and payment/status links.
- **Primary Homepage Entry Action (separate from the nav tree):** A prominent **Block & Rule Lookup** search box (*"Enter a street address, intersection, or zone"*) returning the resident's `Zone` as an output badge alongside applicable curb rules—without asking them to know their zone first.
- **Demoted Secondary Utility / Footer Hub** (keeps specialist and exact-title lookups one click away without crowding the resident bar)
  - `Commercial Loading` — Delivery permits, loading-zone hours, and commercial curb regulations. Keep one canonical home here, and **deep-link contextually** to the matching subsection from Block Lookup results and affected Zone pages whenever a block includes a loading zone.
  - `Regulations A–Z` — Preserved strictly as a secondary exact-title index for legal references, staff, or residents reading an ordinance name off a citation.

**Branch-density check (supplied math):** Splitting the **180 pages** across the **6 domain buckets** (5 primary + `Commercial Loading`) yields an average of **30 pages per bucket** (`180 ÷ 6 = 30`) instead of a 180-item wall—and nesting Zones A–M inside `Parking Zones` organizes those **13 zone entries** as one structured sub-group rather than 13 competing top-level tabs.

**Canonical homes, no duplication:** Give every page one canonical parent and URL. When a rule serves two contexts (for example, how visitor passes work inside Zone C), link from Zone C directly to the matching Zone C subsection on the canonical `Visitor Passes` page and visually separate local rules from cross-links.

---

#### Priority 3 — Fix the Structured Zone Rules Directory (Logic, Counts, and Active State)

**Explicit Boolean logic tied to the data model**

| Filter Selection | Rule | Reason |
| --- | --- | --- |
| Multiple values **within one single-valued facet** (`Zone C` + `Zone D`, or `Saturday` + `Sunday`) | **`OR` (union)** | Alternatives broaden the set of applicable rules a resident wants to check. |
| Values **across different facets** (`Zone` + `Day` + `Vehicle Type`) | **`AND` (intersection)** | Independent attributes narrow results to rules matching every active constraint. |
| **Multi-valued required compliance/safety traits** (e.g., if a `Restrictions / Tow risk` facet allows checking `Snow emergency active` + `Active street sweeping`) | **`AND` (intersection)** within the facet | Keep mandatory safety/compliance groups separate from optional attributes, and **never silently bypass or drop them** during autocomplete, exact lookup, or zero-results recovery. |

**Data hygiene fix:** Ensure citywide and all-day regulations inherit cleanly into `Zone` and `Day` filters—or render permanently in a separate *Citywide baseline* band—so selecting `Zone C` never hides an ordinance tagged only as `"Citywide."`

**Dynamic counts and dead-end prevention**
- Never show static catalog-wide totals beside dropdown options.
- **Sibling `OR` options (multi-select faceting):** Compute every option's count using all *other* active facets while **excluding that facet's own selection**, so residents see how many additional rules checking another sibling would add.
- **Cross-facet and `AND`-within dead ends:** Compute counts against the **full** active filter set. When an option drops to `(0)`, keep it visible for list stability but disable it in muted text with an explicit non-color cue (e.g., `(0 — no matching rules)`) so residents cannot click straight into an empty table.
- **Persistent active-filter summary strip** (always visible above results, never trapped inside a closed dropdown):
  1. Live match count plus active query and a brief plain-language summary of active `OR`/`AND` logic when multiple groups are active.
  2. One removable chip per active filter naming **both facet and value** (`Zone: Zone C ×`, `Day: Sunday ×`, `Vehicle Type: Oversized Van ×`).
  3. `Clear all` once two or more filters are active (plus optional per-facet `Clear`).
  4. Neutral **Sort** control separated clearly from filters (`Zone (A–M)` or `Rule title (A–Z)`).
  5. Persist query, filters, and sort in the URL query string so residents can bookmark or share block rules.

**Illustrative dynamic-count & zero-results math** *(invented 5-rule dataset to illustrate exact consistency—not Brookhaven's actual rules)*:
- Rule 1: `Zone C` · `Sunday` · `Standard passenger vehicle`
- Rule 2: `Zone C` · `Sunday` · `Motorcycle`
- Rule 3: `Zone C` · `Monday–Friday` · `Oversized Van`
- Rule 4: `Zone A` · `Sunday` · `Oversized Van`
- Rule 5: `Zone B` · `Sunday` · `Oversized Van`

With **`Zone: Zone C` AND `Day: Sunday` AND `Vehicle Type: Oversized Van`** active:
- **Headline:** `0 zone-specific rules match Zone C, Sunday, and Oversized Van.`
- **Dropdown dynamic counts (sibling `OR` counts exclude self):**
  - Inside `Zone` (holding `Sunday` + `Oversized Van`): `Zone A (1)`, `Zone B (1)`, `Zone C (0 — active)` → selecting `Zone A` + `Zone B` yields `1 + 1 = 2`.
  - Inside `Day` (holding `Zone C` + `Oversized Van`): `Monday–Friday (1)`, `Sunday (0 — active)`.
  - Inside `Vehicle Type` (holding `Zone C` + `Sunday`): `Standard passenger vehicle (1)`, `Motorcycle (1)`, `Oversized Van (0 — active)` → selecting both passenger and motorcycle yields `1 + 1 = 2`.
- **One-click relaxation chips (each verified against the same 5 rows):**
  - `Remove Vehicle Type: Oversized Van` → **2 zone-specific rules** (Rules 1, 2)
  - `Remove Day: Sunday` → **1 zone-specific rule** (Rule 3)
  - `Remove Zone: Zone C` → **2 zone-specific rules** (Rules 4, 5)
  - `Clear all filters` → **5 zone-specific rules**
- **Separate band below (never added to the `0` above):** *“Citywide rules that may still apply (not filtered by zone)”* listing baseline height/length limits or active snow-emergency bans.

---

#### Priority 4 — Grouped Autocomplete, Scoped Search, and Ongoing Checks

- **Explicit search scope:** Default to searching the entire parking site. Inside a subsection (such as the Zone Rules directory), display a visible, removable scope chip (`In: Zone Rules ×`) with one-click expansion to `Search all parking pages` on zero hits.
- **Grouped autocomplete popover:** After two typed characters, show a compact floating popover anchored directly to the search input (never pushing page content down), grouped by type—`Pages & Guides`, `Zones & Streets`, `Directory Rules` (with Zone/Day/Vehicle context), and `Actions` (`Apply for a visitor pass`, `Appeal a ticket`). Support keyboard arrows and `Esc`, and never force `Enter` onto a single suggestion if the resident is submitting their typed query.
- **Zero-query safety:** Show recent searches only if stored privately for that visitor (with a clear control)—never fabricated trending lists.
- **Respect mandatory constraints in autocomplete:** If an active mandatory compliance or snow-emergency filter excludes an exact-match item, explain plainly why it is excluded and require an explicit click to adjust that filter rather than silently dropping it.

---

### Gaps to Confirm & Lightweight Validation

Before locking the final rollout, check these real evidence sources and resolve three open assumptions:

1. **Inspect existing logs first (no guesswork):** Pull top internal search queries, top zero-result queries (to expand the synonym list beyond `"guest pass"`), exit/bounce paths from `Regulations A–Z` and the Zone Rules directory, and recurring 311/support or ticket-appeal phrasing.
2. **Confirm three missing facts:**
   - The true page count inside each of the six domains (to verify whether any bucket splits into deeper sub-groups during inventory).
   - Whether street-to-zone parcel data exists to power instant Block & Rule Lookup (if not, ship an interactive zone map + street index into each Zone page as the bridge).
   - Why `Zone C + Sunday + Oversized Van` is empty today (true absence of a zone rule vs. untagged citywide rule).
3. **Run targeted validation for the contested splits:**
   - **Hybrid card sort** across a representative sample of the 180 pages to verify the six proposed buckets without priming participants with contested regulation names—specifically checking borderline items like curb-loading rules and snow-emergency exceptions.
   - **Tree test** (plain-text tree, neutral task prompts that never repeat target titles—e.g., *"Your sister is staying overnight this weekend and needs to park on your street"* rather than *"Find Visitor Passes"*) comparing **`Commercial Loading` in primary navigation vs. the secondary utility/footer hub with contextual block cross-links**. Set a clear decision rule up front for keeping versus promoting it (for example, keeping it secondary if residents succeed directly from Block Lookup and Zone cross-links without backtracking, and promoting it if residents stall looking for loading-zone curb rules in the top bar). On small qualitative runs, report results strictly as counts (`n of N`), not percentages.
