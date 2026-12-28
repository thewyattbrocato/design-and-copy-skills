### Executive Summary

The Brookhaven Parking Authority site fails because its **navigation, search, and filtering mirror municipal bureaucracy instead of how residents make parking decisions**. Residents ask *“Can my guest park a van on my block in Zone C this Sunday?”*—the site forces them to guess official ordinance titles, combine blind filter dropdowns, and read an empty table as if no rule exists. Worse, on a parking site, dead ends carry real financial consequences (tickets, tows, and 311 call volume).

Fixing this does **not** require a ground-up platform rewrite before residents see relief. Start with **P0 quick wins** (synonym dictionary, plain-language titles, safe zero-results recovery, and a topic hub), then deliver **P1 structural fixes** (metadata schema, cross-filtered counts with inherited citywide rules, full-content weighted search, and address/block lookup), and sustain it with **P2 ongoing governance and search-log tuning**.

---

### 1. Critique of Findability Failures

Ordered from highest user impact to supporting structural issues:

| Severity | Failure | What Happens & Why It Breaks | Real-World Risk |
|---|---|---|---|
| **Critical** | **Vocabulary mismatch & title-only search** | Searching `"guest pass"` returns zero results because the page is titled `"Temporary Non-Resident Hangtag Issuance."` The search engine relies on literal matching against official titles with no synonym mapping, plain-language aliases, or effective body/metadata retrieval. | Residents assume visitor passes don’t exist, abandon the site, call 311, or park without a permit. Likely repeats across `ticket` vs. `citation`, `fight` vs. `appeal`, `snow route` vs. `snow emergency`, and `delivery truck` vs. `commercial loading`. |
| **Critical** | **Ambiguous, legally risky empty filter state** | Selecting `Zone C` + `Sunday` + `Oversized Van` outputs `"No matching regulations."` This conflates at least four different realities: *(a)* unrestricted parking, *(b)* banned vehicle class, *(c)* rule lives on a citywide/untagged page (e.g., general Sunday or oversized-vehicle policy), or *(d)* an over-constrained filter query. | In parking enforcement, “no matching regulations” reads dangerously close to “no rules apply,” setting residents up for citations or tows. |
| **High** | **Blind `AND` filtering with no option counts** | Dropdowns show no counts and no cross-filtering, so users commit three selections blind and hit a wall. The UI never warns which filter value has `0` entries or which single constraint eliminated the results, and provides no one-click way to relax one facet. | Trial-and-error fatigue; users can’t tell whether `Oversized Van` has zero entries in Zone C, zero entries on Sundays, or zero entries anywhere. |
| **High** | **Flat A–Z list of 180 pages (“Regulations A–Z”)** | A single alphabetical list requires knowing the **first word of the official title** before browsing—`"Temporary Non-Resident Hangtag Issuance"` is buried under **T**, not **G**, **V**, or **P**. It flattens urgency (mixing snow-emergency tow routes with minor ordinances) and forces residents to stitch together 3–4 separate pages manually. | High scanning load, invisible site structure, and poor discovery for urgent or multi-rule questions. |
| **High** | **Missing the block/address mental model & override layers** | Residents fail to find rules **for their block** because every browse path assumes they already know their zone letter (`A–M`), and nothing visibly models rule precedence (citywide baseline → zone rule → meter/loading overlay → temporary overrides like snow emergencies). | Even a perfect Zone C directory fails someone standing on a curb who only knows their street address, vehicle, and day/time. |
| **Medium** | **No plain-language labeling or content consolidation cue** | Exposing only official titles makes even *found* results harder to recognize and trust. At 180 pages for ~6 core domains plus 13 zones, likely duplication or inconsistent tagging makes cross-zone comparison and maintenance brittle. | Residents bounce from the right page because the title sounds unrelated; stale pages contradict each other. |

---

### 2. Prioritized Redesign Plan

#### Roadmap Overview

| Priority | Timeline* | Workstream | Pillar | Key Deliverable |
|---|---|---|---|---|
| **P0** | Weeks 1–2 | Quick-win recovery | Search, Browse, Zero-Results | Synonym list + Best Bets; plain-language display titles on top pages; topic landing hub above A–Z; redesigned zero-results & empty-filter recovery |
| **P1** | Weeks 3–8 | Core architecture | Browse, Search, Block Lookup | 180-page audit & shared metadata schema; faceted Zone Rules directory with live counts + citywide panel; weighted full-body search + typeahead; address/block-to-zone lookup + snow-emergency override banner |
| **P2** | Ongoing | Continuous accuracy | Governance & Scale | Search/filter zero-result feedback loop; content ownership & freshness reviews; optional hybrid semantic retrieval (behind deterministic rules) & QR-linked block URLs |

*\*Directional sequencing assuming a small municipal web team; adjust to GIS/IT availability.*

---

#### A. Search Redesign

1. **Dual-title labeling (keep legal accuracy without burying plain language)** *(P0)*
   - Display resident phrasing as the primary title and keep the official title as a searchable subtitle/citation:
     - **Visitor & Guest Parking Passes**
       *Official policy: Temporary Non-Resident Hangtag Issuance*
   - Index both titles, headings, body copy, plain-language summaries, URL slugs, and curated aliases.

2. **Curated domain synonym & alias dictionary** *(P0)*
   - Maintain a version-controlled, bidirectional synonym map seeded from actual 311 call logs, ticket-appeal inquiries, and site-search logs. Example **starter mappings to validate against Brookhaven logs** (not assumed official terminology):

   | Resident Queries (Aliases) | Canonical Topic / Official Content |
   |---|---|
   | `guest pass`, `visitor pass`, `guest parking`, `visitor permit`, `overnight guest` | Temporary Non-Resident Hangtag Issuance |
   | `ticket`, `fine`, `citation`, `fight ticket`, `contest`, `dispute` | Ticket Appeals & Citation Adjudication |
   | `snow`, `snow route`, `plowing`, `winter ban`, `towed snow` | Snow-Emergency Tow Routes |
   | `meter`, `pay station`, `free on Sunday`, `meter hours`, `rates` | Meter Hours & Enforcement |
   | `loading`, `delivery`, `moving truck`, `move-in`, `drop-off` | Commercial Loading Zones |
   | `permit`, `decal`, `sticker`, `resident pass`, `zone c` | Residential Parking Zones (A–M) |

3. **Ranking, Best Bets, and typeahead** *(P0 → P1)*
   - **Weighting order:** Curated Best Bet / exact alias > plain-language title > section headings & summary > body text > official ordinance number/title (so staff/lawyers can still locate statutes by number without crowding out resident terms).
   - **Best Bet answer cards (P0):** For high-volume intents (`guest pass`, `ticket appeal`, `snow emergency`, `Zone C`), pin a single direct-action card above standard links (1-sentence summary, key action CTA, link to official policy).
   - **Typo tolerance & stemming (P1):** Match plurals/variants (`passes` ↔ `pass`, `zones` ↔ `zone`) and fuzzy typos (`hangtga`, `oversizd`, `appel`).
   - **Entity-aware typeahead (P1):** Group autocomplete suggestions into *Tasks*, *Zones (A–M)*, *Street / Block Lookup*, and *Official Pages*. If a query contains a zone + day/vehicle (e.g., `"zone c sunday van"`), offer a direct link to the pre-filtered Zone Rules view alongside document results.

4. **Trustworthy result cards** *(P1)*
   - Each card shows: plain-language title, highlighted snippet, **“Matched via: guest pass → hangtag”** hint when triggered by a synonym (prevents “why am I seeing this?” confusion), scope badges (`Zone C` or `Citywide`, topic, `Last updated`), and the official title/ordinance ID in muted secondary text.

5. **Safety guardrail on future AI/semantic search** *(P2)*
   - Only add vector/semantic retrieval *on top of* deterministic BM25 + curated synonyms—use it purely to retrieve approved city pages, never to synthesize unverified legal parking answers.

---

#### B. Browsing & Information Architecture Redesign

1. **Replace flat “Regulations A–Z” as the front door with a task-based hub** *(P0)*
   - Demote **Regulations A–Z** to a secondary **“Legal & Ordinance Index (A–Z)”** link for staff, attorneys, and users who know exact ordinance names.
   - Organize the 180 pages under **7 resident-facing categories** (plus a primary hero block lookup):
     1. **Find Rules for My Block** *(Hero entry point)*
     2. **Residential Parking Zones (A–M)** *(13 uniform zone hubs + zone map)*
     3. **Visitor & Guest Passes** *(Temporary Non-Resident Hangtag Issuance, limits, renewals)*
     4. **Meters, Hours & Free Days** *(enforcement windows, Sunday/holiday rules, payment)*
     5. **Snow Emergencies & Tow Routes** *(route list/map + active override status)*
     6. **Commercial Loading & Oversized Vehicles** *(loading zones, vans/trucks/RVs, moving permits)*
     7. **Tickets, Towing & Appeals** *(pay, contest/appeal, locate towed vehicle)*
   - Include a 1-line plain-language description and page/item count on each hub card so users can predict what’s behind the click before committing.

2. **Audit the 180 pages & standardize a controlled metadata schema** *(P1)*
   - Inventory all 180 pages to merge redundant stubs, separate **resident action pages** from archival **ordinance text**, and assign a single required schema to every page/rule record:
     - `plain_title`, `official_title`, `aliases[]`, `summary`
     - `topic` (from the 7 categories), `rule_type` (`permit`, `meter`, `loading`, `vehicle_limit`, `snow_tow`, `appeal`)
     - `zone` (`A`–`M` or `Citywide`), `days_applies[]` (incl. `Sunday`, `Holidays`), `vehicle_class[]` (incl. `Standard`, `Oversized Van`, `Commercial`)
     - `override_priority` (e.g., Snow Emergency > Temporary Posting > Zone/Meter Overlay > Citywide Baseline)
     - `owner`, `last_reviewed`, `effective_date`

3. **Add Block / Address Lookup + Rule Precedence Banner** *(P1)*
   - Because the core pain point is *“residents fail to find rules for their block,”* put a single lookup input above the fold: **“Enter a street address, block, or intersection.”**
   - Output one combined **Block Rules Card** showing:
     - Assigned zone (e.g., `Zone C`) + link to full zone page
     - Applicable overlays (meters, commercial loading)
     - Inherited **citywide rules** (e.g., oversized-vehicle limits, Sunday enforcement policy)
     - **Active override banner** whenever a snow emergency or temporary restriction supersedes normal rules (*“Active Snow Emergency: tow routes override Zone A–M rules”*)
   - *Pragmatic rollout:* If GIS parcel geocoding takes IT lead time, ship a street-segment/block lookup table + interactive **Zones A–M map** first, then wire geocoding.

4. **Rebuild the Zone Rules Directory Filters** *(P1)*
   - **Dynamic cross-filtered counts:** Show live matching counts beside every option, recalculated on every selection—e.g., `Zone C (14)`, `Sunday (4)`, `Oversized Van (2)` *(counts illustrative)*.
   - **Prevent dead-end selections transparently:** Do not silently hide zero-count options (users wonder if the option exists). Keep them visible, mark them `(0)` / visually muted, and distinguish *“0 zone-specific rules”* from *“no rules exist”*—e.g., `Oversized Van (0 in Zone C — see citywide rules)`. For screen readers, expose count and state in the label and announce result-count updates via an `aria-live` region.
   - **Explicit Boolean semantics:** Apply **`OR` within a facet** (if multi-select is supported, e.g., `Saturday` OR `Sunday`) and **`AND` across facets** (e.g., `Zone C` AND `Oversized Van`).
   - **Separate “Zone-Specific” from “Citywide Rules That Also Apply”:** Below any zone-filtered result list, persistently render matching/relevant citywide baseline rules (oversized vehicles, Sunday hours, snow emergencies) so a blank zone list is never misread as unrestricted parking.
   - **Chips, URLs, and mobile ergonomics:**
     - Active filter chips with individual `×` removal, `"Clear all filters"`, and explicit count summary (`"Showing 4 of 42 Zone C rules"` — *illustrative*).
     - Sync filter state into URL query parameters (`?zone=C&day=sun&vehicle=oversized-van`) so residents and 311 agents can bookmark or text direct links.
     - Replace wide tables on mobile with scannable **rule cards** (`Day/Time • Max Stay • Permit? • Vehicle`) and a filter drawer whose submit button displays the live count (`"Show 4 rules"`).

---

#### C. Zero-Results Recovery Redesign

Treat **site search** and **filtered directory** empty states separately—they fail for different reasons and carry different legal risks.

##### 1. Site Search Zero-Results State *(P0)*
Triggered only after synonym expansion, stemming, and typo correction still fail:
1. **Plain acknowledgment:** `No exact matches for "[query]".`
2. **Did-you-mean & partial-match fallback:** Offer typo corrections and automatically run a broadened (`OR`) search on key tokens—clearly labeled (*“No page contains all words. Showing closest matches for ‘pass’:”*).
3. **Top task shortcuts:** 5–6 links covering the core resident intents (Find rules for my block, Residential Zones A–M, Visitor & Guest Passes, Meters & Hours, Snow Tow Routes, Ticket Appeals).
4. **Human escalation & feedback:** Contact link/hours for Brookhaven Parking Authority / 311 plus an optional one-click prompt: *“Tell us what you were looking for”* (pairs with automatic anonymous zero-result logging).

##### 2. Filtered Directory Zero-Results State *(P0; reachable via stale URLs, bookmarks, or direct links even after live counts ship)*
1. **Eliminate the dangerous `"No matching regulations."` wording.** Replace it with a clear, legally safe statement:
   > **No Zone C–specific rule matches `Sunday` + `Oversized Van`.**
   > *This does not mean unrestricted parking. Check citywide rules and posted street signs before parking.*
   *(Only display an exact legal determination—e.g., “Permits are not enforced Sundays” or “Oversized vehicles are prohibited”—when directly backed by verified ordinance data.)*
2. **One-click N−1 constraint relaxation:** Compute and display the result count gained by dropping **each single active filter** (all counts below are illustrative format examples; compute live from real data):
   - `Remove "Oversized Van"` → *View Zone C + Sunday rules (`X results`)*
   - `Remove "Sunday"` → *View Zone C + Oversized Van rules (`X results`)*
   - `Remove "Zone C"` → *View all zones/citywide for Sunday + Oversized Van (`X results`)*
   - `Reset all filters`
3. **Auto-display applicable citywide & override rules directly below:** Render citywide oversized-vehicle policies, Sunday enforcement/meter rules, and current snow-emergency status so the user leaves with an actual answer rather than a blank screen.
4. **Fallback to block lookup or verification:** Direct link to **Check a specific address/block** and Parking Authority contact info, noting posted temporary signs supersede web summaries.

---

### 3. Before → After Walkthroughs (Prompt Scenarios)

| Scenario | Before | After |
|---|---|---|
| **Searching `"guest pass"`** | Zero results page. Resident never sees `"Temporary Non-Resident Hangtag Issuance."` | Top **Best Bet card**: **Visitor & Guest Parking Passes** with direct action link, summary, and caption *“Official policy: Temporary Non-Resident Hangtag Issuance · Matched via ‘guest pass’.”* |
| **Filtering `Zone C` + `Sunday` + `Oversized Van`** | Dropdowns show no counts; table goes blank with `"No matching regulations."` | Before clicking, `Oversized Van` displays `(0 in Zone C — see citywide rules)`. If still opened via a shared/stale link, the empty state warns against assuming free parking, offers 1-click N−1 relaxation chips, and automatically displays relevant **citywide oversized-vehicle, Sunday, and snow-emergency rules** below. |
| **Browsing the 180 pages** | Flat `"Regulations A–Z"` list requiring knowledge of bureaucratic first words. | Hero **Block/Address Lookup** + **7 plain-language topic hubs** with page counts and active override banner. **Legal & Ordinance Index (A–Z)** stays available as a secondary reference link. |

---

### 4. Governance & Success Metrics

**Keep it from regressing:**
- Assign a named content owner per category to review pages on policy changes and an annual freshness cycle (`last_reviewed` date visible to residents).
- Run a **biweekly 15-minute review** of the top 20 zero-result search queries and top zero-result filter combinations; feed real resident phrasing straight back into the synonym map and metadata tags.

**Track these metrics (direction, no fabricated targets):**
- **Zero-result search rate:** Should drop sharply overall and approach zero on the top 50 resident queries (`guest pass`, `ticket`, `snow`, `meter`, etc.).
- **Query reformulation & bounce rate:** Fewer consecutive re-searches within one session signals first-try findability.
- **Zero-result filter rate & relaxation recovery:** Fewer empty-state hits after live counts ship; high click-through on N−1 chips or citywide fallback rules when hit.
- **Usability task success & time-to-rule:** Test P0/P1 changes with 5–8 residents on concrete scenarios (e.g., *“Your friend is parking a cargo van on your block in Zone C this Sunday—what rules apply?”*).
- **311 / call-center deflection:** Track repeat inquiries about visitor passes, zone rules, meter hours, snow tow routes, and ticket appeals against pre-launch baseline.
