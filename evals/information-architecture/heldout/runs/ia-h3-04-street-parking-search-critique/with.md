### What Already Works

- **Separating the Zone Rules directory as a structured tool.** Having structured attributes (`Zone`, `Day`, `Vehicle Type`) gives residents a tabular lookup surface instead of forcing every parking rule into narrative prose.
- **Intersection (`AND`) logic across independent fields.** Combining `Zone`, `Day`, and `Vehicle Type` with `AND` matches the real data model when a resident wants rules that apply to all three constraints at once.
- **Alphabetical and zone-letter naming as secondary indexes.** Keeping `Regulations A–Z` works for repeat visitors and legal or commercial staff who already know an exact ordinance title, and `Zones A–M` (13 zones) gives residents compact shorthand once they know which zone covers their block.

---

### Findability Critique (Worst-First by User Impact)

1. **No block- or address-first lookup forces residents to guess the output they came to find.**
   Residents fail to find rules for *their block*, yet the directory asks them to filter up front by `Zone` (`Zone C`). For someone who does not know their zone letter, `Zone` is the answer they need—not an input they can reliably supply.

2. **Vocabulary mismatch and literal title matching break search on common resident tasks.**
   Searching `"guest pass"` returns zero results because the page is titled `"Temporary Non-Resident Hangtag Issuance"` and search does not map everyday terms to official municipal jargon. Residents cannot predict internal administrative phrasing before searching.

3. **Zero-results states are unsafe dead ends with ambiguous legal meaning.**
   Filtering by `Zone C` + `Sunday` + `Oversized Van` renders only `"No matching regulations."` It echoes neither the active filters nor why nothing matched, offers no one-click relaxation, and gives no browse exit. Worse, in parking enforcement, `"No matching regulations"` is dangerously ambiguous: residents cannot tell whether *no restrictions apply* (open parking), *a citywide prohibition governs oversized vans*, or *no record is tagged with those values*.

4. **Blind filtering without dynamic counts lets residents walk straight into empty tables.**
   Without dynamic option counts in the `Zone`, `Day`, and `Vehicle Type` dropdowns, visitors have no signal before clicking that a combination yields zero matches, nor how many rules live in sibling options.

5. **A flat 180-page `"Regulations A–Z"` list replaces task-based browsing with an exact-name scheme.**
   All 180 pages sit on one level (an even split across 26 letters would be roughly 6.9 pages per letter, though real municipal titles cluster heavily under generic prefixes like *Parking*, *Zone*, *Permit*, and *Temporary*). Alphabetical browsing fails anyone who knows their *problem* (hosting a friend, checking snow-ban towing, fighting a ticket) rather than the exact title. It also puts high-frequency resident tasks alongside specialist/commercial items like `Commercial Loading Zones` with equal visual weight.

6. **Blanket surface treatment mixes narrative guides, lookup answers, and structured regulations.**
   The 180 pages cover distinct jobs (applying for a pass, finding block rules, comparing zone/day/vehicle tables, reading tow routes). Treating them as one flat directory forces unnecessary friction on simple tasks while starving structured rule lookup of proper faceted controls.

---

### Committed Information Architecture & Redesign Plan

#### Target Hierarchy (One Consistent Structure)

Use three right-sized surfaces inside one shallow tree—never a blanket template across all 180 pages:

- **Primary public bar** (short, concrete resident task labels; high-priority barriers stay visible rather than demoted for strict grammar symmetry):
  1. **Block Lookup** *(instant-answer lookup tool—primary entry for residents)*
  2. **Residential Zones** *(hub for Zones A–M and the structured Zone Rules directory)*
  3. **Visitor Passes** *(canonical home for `"Temporary Non-Resident Hangtag Issuance"`)*
  4. **Meters & Rates** *(meter hours, payment, holidays, time limits)*
  5. **Snow Emergencies** *(tow routes, declared bans, alternate-side rules)*
  6. **Ticket Appeals** *(contesting, deadlines, evidence requirements)*
- **Utility links** (separate high-frequency actions): `Pay a Ticket`, `Contact`, `Help`.
- **Demoted secondary / footer hub** (specialist, commercial, and exact-name reference—kept reachable without crowding the resident primary bar):
  - **Commercial Loading Zones** *(B2B/commercial operational rules; cross-linked from the Zone Rules directory where relevant)*
  - **Regulations A–Z** *(repositioned as a secondary exact-name index for legal staff and repeat users)*
  - Formal ordinances, governance documents, and policies *(to be confirmed in the 180-page audit)*

**Branch-density comparison (supplied counts only):**
- **Before:** 180 pages in 1 flat alphabetical list (breadth = 180).
- **After:** 6 primary public sections plus 1 secondary/footer hub. Assuming an illustrative even split (actual counts must come from the full inventory), 180 ÷ 6 = 30 pages per primary section, or 180 ÷ 7 ≈ 26 pages per bucket when counting the footer hub. Inside **Residential Zones**, Zones A–M account for 13 canonical zone pages (leaving 167 other pages across the site to be audited and sub-grouped by task so each hub exposes concise, scannable choices instead of one long list).

**Canonical homes & cross-links:** Every destination gets one canonical parent and URL. When rules overlap (such as a snow-emergency tow route running through Zone C, or commercial loading hours on a metered block), link directly to the matching subsection of the canonical page and visually separate local branch links from cross-links. On action-starting pages (**Visitor Passes**, **Ticket Appeals**), surface prerequisites and next-step links in place (e.g., proof of residency for passes; citation number and deadline for appeals).

---

#### Prioritized Execution Plan

##### Priority 1 — Fix Immediate Search & Dead-End Failures *(highest user impact, lowest structural churn)*

1. **Upgrade site search indexing and resident synonym mapping.**
   - Index page titles, headings, ordinance/code numbers, zone letters, street names, days, vehicle classes, common synonyms, and typo variants—not just exact titles.
   - Normalize zone codes and punctuation consistently across every query and index entry (trim whitespace, lowercase, strip hyphens and extra spaces—so `Zone C`, `zone-c`, and `zonec` all match `Zone C`).
   - Seed a starter synonym dictionary (to be expanded from real search logs):
     - `guest pass`, `visitor permit`, `overnight guest`, `guest hangtag`, `friend parking` → **Visitor Passes** (*Temporary Non-Resident Hangtag Issuance*)
     - `snow route`, `snow ban`, `plow route`, `snow tow` → **Snow Emergencies**
     - `meters`, `meter hours`, `parking fee`, `free Sunday` → **Meters & Rates**
     - `delivery zone`, `unloading`, `box truck`, `commercial parking` → **Commercial Loading Zones**
     - `contest ticket`, `fight ticket`, `dispute citation`, `appeal fine` → **Ticket Appeals**
   - Keep **Visitor Passes** as the heading and link label, while echoing `"Officially listed as Temporary Non-Resident Hangtag Issuance"` naturally in the page intro so anyone arriving with a printed notice or legal reference confirms they are in the right place.

2. **Add grouped autocomplete and explicit search scope.**
   - Default search to the entire parking site. If a visitor searches inside a subsection (such as the Zone Rules directory or Zone C), show a visible removable scope chip (`In: Zone Rules directory ×`) and offer a one-click jump to `Search all parking pages` on zero hits.
   - After two or more typed characters, open a compact floating popover anchored to the search input grouped by type: `Blocks & Streets`, `Tasks & Permits`, `Zones`, and `Regulations & Codes`, with a short differentiating detail per row (e.g., zone letter, official title, or day scope).
   - Support keyboard arrow navigation and `Esc`, and never force `Enter` onto a single suggestion when submitting a typed query. On empty focus, show only privately stored recent searches (with a clear action)—never fabricated trending lists.
   - **Preserve mandatory eligibility constraints in autocomplete and exact lookup:** if a resident has an active vehicle-eligibility or compliance filter (such as `Oversized Van` or a snow-emergency requirement) and searches a rule or street excluded by it, do not silently bypass the filter—explain why it is excluded and require an explicit click to adjust it.

3. **Replace `"No matching regulations."` with safe, unambiguous zero-results recovery.**
   - First, eliminate ambiguous regulatory silence in the dataset by giving every zone/day/vehicle intersection an explicit rule status: `Permitted`, `Restricted`, `Prohibited`, or `No zone-specific exception (citywide rule applies)`.
   - When zero matches occur (for example, via a shared URL, switching filters, or adding a search term on top of active filters), follow this exact recovery layout (bracketed tokens denote dynamic values computed from the live database, never hardcoded estimates):

     ```text
     0 matching regulations for: Zone: Zone C  +  Day: Sunday  +  Vehicle Type: Oversized Van
     Status: No zone-specific Sunday exception is indexed for oversized vans in Zone C.
     Check Brookhaven's citywide oversized-vehicle rules before parking.

     Relax one filter (verified live counts):
     • Remove Day: Sunday — show [N] rules matching Zone C AND Oversized Van
     • Remove Zone: Zone C — show [N] rules matching Sunday AND Oversized Van

     Eligibility filter kept active:
     • Vehicle Type: Oversized Van filters out passenger-car rules.
       [Explicitly view Zone C + Sunday rules for other vehicle types — [N] rules]

     Browse instead: Block Lookup | Residential Zones | Visitor Passes | Meters & Rates | Snow Emergencies | Ticket Appeals
     ```

   - **Strict recovery invariants:**
     - **Verified availability only:** Hide or suppress any `"Remove X"` suggestion whose remaining constraints still return zero (for example, if `Oversized Van` has zero zone-specific rules anywhere on any day in Zone C, do not advertise `Remove Day: Sunday` as returning matches).
     - **Never silently drop mandatory compliance or vehicle-eligibility filters:** `Clear all` should separate optional context filters from eligibility/safety filters like `Oversized Van` or snow-emergency restrictions, requiring explicit user confirmation before removing them so residents are never shown passenger-car rules that could get a van ticketed or towed.
     - **No contradictory states:** Never display a `"0 matching regulations"` notice next to a generic `"Show [N] matches"` button. For typo corrections, either show zero exact matches with explicit relaxation links, or show corrected-term results under a clear banner with a separate `"Search exact: [original term]"` link.
     - **Never blend relaxed items into matches:** If nearby or citywide fallback rules appear below the notice, place them under an unmistakable heading stating which constraint was lifted (e.g., `"Citywide Oversized Van rules (all zones and days)"`), keeping mandatory `AND` constraints intact.

##### Priority 2 — Redesign Browsing & Add Block Lookup *(fixes resident arrival failures)*

1. **Launch `Block Lookup` as an instant-answer tool.**
   - Make a single address, intersection, or block-range input the primary entry point.
   - Return an instant structured answer card showing the **output attributes residents came to discover** as badges and plain-language summaries: `Residential Zone` (e.g., `Zone C`), standard day/evening rules, overnight and visitor-pass eligibility, nearest meter corridor hours, and whether the block sits on a snow-emergency tow route.
   - **Do not ask residents to filter up front by `Zone`** to learn their block's rules, and omit Sort controls on single-address lookup results. Keep **narrative pages** (Visitor Passes, Ticket Appeals, Snow Emergencies) free of multi-facet sidebars—use lightweight forgiving search plus task cross-links there instead.

2. **Reorganize the 180 pages into the task-based hierarchy above.**
   - Strip internal department labels and audit all 167 non-zone pages into the 6 primary sections (and demote `Commercial Loading Zones`, `Regulations A–Z`, and governance/policy documents to the secondary/footer hub).
   - Eliminate catch-all buckets (`Other`, `General`, `Resources`, `Misc`). Give every rule page one canonical parent matching the navigation label and destination heading 1:1.

##### Priority 3 — Harden Structured Filtering in the Zone Rules Directory *(prevents empty tables)*

1. **Apply Boolean logic explicitly from the data model:**
   - **Within one single-valued facet → `OR` (union):** Selecting `Zone C` + `Zone D` returns rules in Zone C **or** Zone D; selecting multiple days (`Saturday` + `Sunday`) or vehicle types returns rules covering either selected value (requiring `AND` on mutually exclusive single-valued fields would always yield zero).
   - **Across different facets → `AND` (intersection):** `Zone: Zone C` **AND** `Day: Sunday` **AND** `Vehicle Type: Oversized Van` requires a regulation to satisfy all three independent fields.
   - **Multi-valued required traits → `AND` (intersection):** If the directory adds a compliance/eligibility group where a single record can carry multiple traits simultaneously and every checked trait is required (e.g., `Snow-emergency compliant` + `Overnight permitted`), combine selections inside that group with `AND`, keep it visually separated from optional attributes, and never silently drop it during search or recovery.
   - **Time/duration ranges:** Model meter hours or stay limits as a single inclusive range (or `OR` preset buckets) with explicit min/max bounds.

2. **Replace static dropdowns with dynamic multi-select facet counts.**
   - Never display static directory-wide totals next to options. Recompute counts dynamically against the active query and filters.
   - **Keep sibling `OR` options visible and accurate:** When `Zone C` is selected, calculate counts for `Zone A`–`Zone M` using all *other* active facets (`Day`, `Vehicle Type`, search query) while excluding `Zone`'s own selection, so residents see how many rules checking an adjacent zone would add.
   - **Prevent dead-end clicks across facets:** Calculate cross-facet counts against the full active set. If `Oversized Van` has `0` records under `Zone C` + `Sunday`, keep the option visible in place for list stability as `Oversized Van (0)`, disabled in muted text **plus a non-color cue** (e.g., disabled control state and `"no matches"` cue).
   - **Order facets by task usefulness, not alphabetically:** `Zone` → `Day / Time` → `Rule type` (residential, meter, snow route, loading) → `Vehicle type`, starting with compact visible lists (roughly five to eight options before `Show more`, collapsing low-frequency facets).

3. **Add a persistent active-filter summary bar and neutral Sort control.**
   - Display an always-visible strip above results (never hidden inside closed dropdowns or mobile drawers) containing:
     1. Live total match count plus active query and plain-language active logic (`Zone C AND Sunday AND Oversized Van`).
     2. Removable chips naming **both facet and value** (`Zone: Zone C ×`, `Day: Sunday ×`, `Vehicle Type: Oversized Van ×`—never bare `C ×` or `Sunday ×`).
     3. A `Clear all` control once two or more filters are active (plus optional per-facet `Clear`).
     4. A clearly separated **Sort** control defaulting neutrally to **`Relevance`** when searching, or **`Rule title (A–Z)`** / **`Zone (A–M)`** when browsing (never `"Most popular"` without real usage data).
   - Update results live when fast while preserving focus and scroll; on mobile filter drawers, let visitors select multiple options and confirm with a sticky `Show [N] rules` button. Persist query, active filters, and sort in the page URL so links can be bookmarked and shared cleanly.

---

### Ambiguities & Lightweight Validation Handoff

Because no Brookhaven search logs, page inventory, or enforcement-rule breakdown were supplied, the hierarchy and synonym list above are reasoned IA judgment rather than validated user behavior. Validate before finalizing the 180-page move:

1. **Inspect existing evidence first:** pull top internal search queries, top zero-result queries (beyond `"guest pass"`), back-and-forth exit paths out of `Regulations A–Z`, and recurring parking-desk or 311 support calls to seed the synonym map and confirm which tasks drive the most failures.
2. **Test contested placements and labels separately:**
   - **Grouping ambiguities to test:** whether residents look for *Commercial Loading Zones* inside `Residential Zones` / `Meters & Rates` vs. the footer hub; whether *overnight guest parking during snow bans* is expected under `Visitor Passes` or `Snow Emergencies`; and how the unitemized 167 non-zone pages naturally cluster.
   - **Open card sort:** run on representative leaf tasks from the 167 non-zone pages (task/item cards only, not mixed with category names) to see natural resident groupings.
   - **Closed or hybrid card sort:** run on borderline items using the proposed buckets; **never reuse a contested item's exact name as a top-level bucket label** (avoid priming), and inspect roughly even splits where two buckets collide.
   - **Tree test:** run on a plain-text clickable tree with realistic scenarios that **never repeat the target label** (e.g., *"A friend is visiting this weekend and needs to leave their car on your street overnight"*—never mentioning `"visitor pass"` or `"hangtag"`). Measure task success, directness (no backtracking), and first-click distribution when comparing competing placements.
   - **First-click test:** check on the entry page whether residents distinguish `Block Lookup` from `Residential Zones` on step one.
3. **Decision rule & reporting:** set a clear practical threshold up front for keeping a placement versus moving it (treated as a practical decision rule on small samples, not statistical proof). Report small think-aloud checks strictly as `n of N` rather than percentages; use larger quantitative runs for reliable comparison rates, and hand off recruiting, screener writing, consent, and full study design to a dedicated user-research effort.
