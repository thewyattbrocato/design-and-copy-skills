### What already works

- **Structured Zone Rules attributes:** Modeling rules by `Zone`, `Day`, and `Vehicle Type` in a dedicated directory fits a domain where rules genuinely vary across those dimensions—better than leaving every rule buried in prose.
- **Exact-title index (`Regulations A–Z`):** Worth keeping *as a secondary reference* for attorneys, enforcement staff, or repeat visitors who already know an official title (just not as the front door).
- **Legal precision on the official title:** Keeping `"Temporary Non-Resident Hangtag Issuance"` as the ordinance/reference phrase helps match printed hangtags, signs, and citations—once paired with everyday resident language and synonym indexing.

---

### Findability critique (ranked worst-first by user impact)

1. **Critical — Flat 180-page alphabetical browse (`Regulations A–Z`) hides rules behind unknown titles and forces residents to guess a zone before starting.**
   - Alphabetical order is an *exact* scheme that works only when visitors know the exact starting letter. With 180 pages in one list (roughly 7 pages per letter under an even A–Z split, and likely clustered more heavily in practice), a resident looking for a guest pass has no reason to scan under `T` for `"Temporary Non-Resident Hangtag Issuance"`.
   - The core resident job (*"what rules apply to my block?"*) is a **location/block lookup**, not an encyclopedia browse. Making every visitor translate their street into a Zone letter (`A–M`) and an ordinance title creates an immediate barrier.

2. **Critical — Dead-end, ambiguous zero-results message (`"No matching regulations."`).**
   - Selecting `Zone C` AND `Sunday` AND `Oversized Van` wipes the table and gives no echo of active filters, no explanation of which constraint produced zero rows, no way to lift one filter in a click, and no browse exit.
   - Worse, in parking enforcement, `"No matching regulations."` is dangerously ambiguous: a resident cannot tell whether **no restriction applies (parking is allowed)**, **that vehicle is prohibited (ticket/tow risk)**, or **no record is entered for that combination**.

3. **High — No dynamic option counts in filter dropdowns.**
   - Without live counts next to `Zone`, `Day`, and `Vehicle Type` options, residents have zero scent of where rules exist and can click straight into empty cross-filter combinations. Static total counts would not fix this; counts must update against the other active filters.

4. **High — Literal-title search with no synonym mapping (`"guest pass"` → 0 results).**
   - Search appears to match only exact official titles or strings, failing on everyday resident vocabulary. `"guest pass"` misses `"Temporary Non-Resident Hangtag Issuance"` completely—no synonym expansion, no alternate-term match, no suggested correction.

5. **Medium — Unseparated surfaces and mixed audiences.**
   - All 180 pages—block/meter lookup rules, resident tasks (`visitor passes`, `ticket appeals`), time-sensitive enforcement (`snow-emergency tow routes`), and commercial/specialist rules (`commercial loading zones`)—sit side by side in a single flat list. Narrative guides need forgiving search and task grouping, not multi-facet filters; structured zone/rule lookups need facets and instant answers.

---

### Prioritized redesign plan

Every decision below targets one consistent architecture and assumes the actual 180-page inventory, zone data model, and search/support logs will be inspected before build (no usage counts are assumed here).

#### Phase 1 (P0) — Stop dead ends and high-risk misreads

1. **Redesign zero-results recovery and eliminate ambiguous `"No matching regulations."` text**
   - **Disambiguate regulatory silence in the data model first:** map every `Zone × Day × Vehicle Type` combination to one of three explicit states instead of returning an empty rowset: *(a) Restricted / prohibited*, *(b) No zone restriction applies (with citywide rule reminder)*, or *(c) Rule record unavailable (contact info)*.
   - **On true zero matches (search or directory), apply all five recovery rules:**
     1. **Echo context in one line:** repeat the exact query and every active filter.
     2. **Pinpoint blocking constraints using checked availability:** test lifting each single removable filter and display *only* changes that genuinely return matches, with verified live counts (ensure counts never contradict `(0)` labels in the dropdowns).
     3. **Offer safe one-click relaxation:** removable chips per filter, a `Clear all` control, spelling/synonym suggestions for text queries, and `Search all parking rules` when scoped to a subsection. **Never silently drop a mandatory safety or compliance restriction** (such as an active snow-emergency tow ban or an explicit vehicle prohibition) in an automatic fallback or `"Remove all"` action without clear labeling and explicit user confirmation.
     4. **Avoid contradictory states:** never place a `"0 exact matches"` banner beside a `"Show <N> matches"` button. Either show zero matches with relaxation buttons, or show synonym-/typo-corrected results clearly labeled (with a link to run the literal query).
     5. **Separate relaxed results and keep a browse exit:** if nearby rows appear (e.g., `Zone C` + `Oversized Van` on *other days*), put them under a heading naming the lifted constraint (`Showing rules with "Day: Sunday" removed`) and include links to the main task sections and block lookup.

   **Illustrative zero-results template (tokens represent live query output):**
   ```text
   No Zone C rules match:  [Zone: Zone C ×]  [Day: Sunday ×]  [Vehicle Type: Oversized Van ×]
   Note: A blank result does not confirm parking is allowed—check citywide rules for oversized vehicles.

   Adjust one filter to see matching records:
   • Remove Day: Sunday (<N₁> matching rules)
   • Remove Vehicle Type: Oversized Van (<N₂> matching rules)
   • Remove Zone: Zone C (<N₃> matching rules)
   [Clear all filters]

   Browse instead: Residential zones · Visitor passes · Meters & hours · Snow-emergency routes · Ticket appeals
   ```
   *(Only show a `"Remove <filter>"` line when checked availability confirms `<N>` > 0; never auto-remove mandatory prohibitions or emergency-tow restrictions.)*

2. **Fix search indexing, vocabulary, and synonyms (covering `"guest pass"` immediately)**
   - **Default scope:** search all 180 pages *and* structured zone records together. When searching inside a section (e.g., inside `Zone C`), show a removable scope chip (`In: Zone C ×`) with a one-click `Search all parking rules` action.
   - **Index more than official titles:** index plain-language titles, official ordinance titles, headings, body text, street/block ranges, zone labels, days, vehicle types, and common misspellings.
   - **Normalize consistently:** case-insensitive matching, stripping hyphens and extra spaces in zone/code queries (e.g., `zonec`, `zone-c`, and `Zone C` all resolve to `Zone C`).
   - **Build a starter synonym table (validate and expand from real logs):**
     - `guest pass`, `guest permit`, `visitor hangtag`, `overnight guest` → `Visitor & guest parking passes` *(official title: Temporary Non-Resident Hangtag Issuance)*
     - `snow route`, `tow route`, `snow ban`, `winter parking` → `Snow-emergency routes`
     - `loading zone`, `delivery parking`, `double parking` → `Commercial loading zones`
     - `contest ticket`, `fight ticket`, `parking ticket appeal` → `Ticket appeals`
   - **Keep plain-language labels paired with official titles:** retitle `"Temporary Non-Resident Hangtag Issuance"` to **`Visitor & guest parking passes`**, and echo *"Official ordinance title: Temporary Non-Resident Hangtag Issuance"* in the page intro so printed hangtags and citations still match.

3. **Check existing logs before full taxonomy changes**
   - Pull real internal site-search top queries, top zero-result queries, exit/backtrack paths from `Regulations A–Z` and Zone Rules, and recurring phone/email/ticket-appeal questions to prioritize synonyms and verify which tasks dominate.

---

#### Phase 2 (P1) — Replace flat browse with one task-based hierarchy and working facets

4. **Reorganize the 180 pages into one canonical task-based tree (one organizing axis per level)**
   - Splitting 180 pages across the domain areas named in the brief drops scanning load sharply (even an illustrative flat split across 6 areas averages ~30 pages per area instead of 180 in one list—real counts will come from the audit, and the 13 zones `A–M` belong in a structured directory rather than scattered prose rows).
   - **Committed launch structure:**
     - **Global utility / primary task entry:** Search & `Find rules for my block` lookup (prominent in header/homepage, separate from nav links).
     - **Primary navigation (5 high-frequency resident tasks):**
       1. `Residential zones` — Zones A–M overview, permit eligibility, and the faceted **Zone Rules directory**.
       2. `Visitor passes` — Canonical home for guest/non-resident hangtags, rules, and issuance steps (relabeled from `"Temporary Non-Resident Hangtag Issuance"`).
       3. `Meters & hours` — Enforcement schedules, meter rules, and holiday exceptions.
       4. `Snow-emergency routes` — Active/declared tow-route rules, affected corridors, and emergency guidance.
       5. `Ticket appeals` — Eligibility, deadlines, evidence requirements, and appeal submission steps.
     - **Secondary / footer layer (specialist, B2B, and exact-title lookups):**
       - `Commercial loading zones` — Demoted out of the primary resident bar as a commercial/B2B rule set, **cross-linked in context** directly from any Block Lookup card or meter/zone page where a loading zone exists.
       - `Regulations A–Z` — Preserved solely as a secondary exact-title index for enforcement, legal, or repeat lookups.
   - **One canonical home + deep cross-links:** each page gets a single parent (no duplicated copies across zones or topics). When linking from a zone page to visitor-pass limits, deep-link directly to the matching subsection and visually separate local branch links from cross-links.
   - **Right-size per surface:** keep narrative guides (`Visitor passes`, `Ticket appeals`, `Meters & hours` overview) free of multi-facet sidebars—use forgiving search and clear section links there. Apply full faceted filtering *only* to the structured **Zone Rules directory**.

5. **Rebuild the Zone Rules directory with exact Boolean logic and dynamic counts**
   - **Boolean logic from the data model:**
     - **Within one single-valued facet** (`Zone`, `Day`, `Vehicle Type`): combine multiple selections with **`OR` (union)**, because one rule record's day or zone field holds alternatives rather than contradictory single values simultaneously (requiring `AND` on a single-valued field returns zero).
     - **Across different facets** (`Zone` × `Day` × `Vehicle Type`): combine with **`AND` (intersection)** so every selected attribute constrains the result set.
     - **Multi-valued required traits/compliance restrictions (exception):** if a record carries simultaneous mandatory conditions (for example, an active snow-emergency tow restriction combined with a vehicle-type permit requirement), combine checked items in that group with **`AND`**, display them separately from optional filters, and never silently bypass them.
   - **Dynamic multi-select counts (never static totals):**
     - Inside a facet (e.g., `Zone`), compute sibling `OR` option counts using all *other* active facets (`Day`, `Vehicle Type`) while **excluding `Zone`'s own selection**—so selecting `Zone C` keeps `Zone D` accurate and shows how many records adding `Zone D` brings in.
     - Across facets (and inside `AND` groups), compute counts against the full active set. When an option drops to `(0)`, keep it visible in place (list stability), muted with a non-color cue, and disabled so residents cannot click into an empty table.
   - **Persistent active-filter summary bar (always visible above results, never inside a closed drawer):**
     - Total live match count plus a plain-language summary of active `OR`/`AND` logic when multiple groups are active.
     - Removable chips naming **both facet and value** (`Zone: Zone C ×`, `Day: Sunday ×`, `Vehicle Type: Oversized Van ×`).
     - `Clear all` control once two or more filters are active (plus optional per-facet `Clear`).
     - Separate **Sort** control with a **neutral default** (`Zone A–M` or `Name A–Z` when browsing; `Relevance` when searching—never `"Most popular"` without usage data).
   - **Keep state shareable:** store active filters, query, and sort in the URL query string so links residents share or bookmark reopen the exact filtered view. Order facets by resident task priority (`Zone`, `Day`, `Vehicle Type`, then rule type if modeled), showing compact lists first rather than collapsing key filters out of sight.

---

#### Phase 3 (P2) — Instant block lookup, grouped autocomplete, and validation

6. **Build a dedicated Block / Street Lookup (instant-answer tool)**
   - Make address, street + block number, or cross-street search the primary entry point for *"rules for my block."*
   - **Do not ask residents to filter by the answer they came to discover:** Zone (`A–M`), meter status, snow-emergency tow-route status, visitor-pass applicability, and loading/oversized-vehicle rules are **output badges/cards**, not required up-front filters. Adapt displayed rules by user context (e.g., day/time or vehicle toggle) without hiding applicable restrictions.
   - **Omit sort controls** on single-block instant answers.

7. **Add grouped autocomplete popover**
   - Trigger after a couple of typed characters in a compact floating popover grouped by type: `Blocks & streets`, `Zones`, `Guides & rules` (showing official title hints beneath plain-language titles when they differ, e.g., `"Temporary Non-Resident Hangtag Issuance"`), and `Services` (if direct transactional pages exist).
   - Support keyboard arrow navigation and `Esc`, and never force `Enter` onto the first item when the resident is submitting their typed query.
   - **Preserve mandatory constraints:** if an active mandatory restriction excludes a matching rule in autocomplete or exact lookup, state why it is excluded rather than silently bypassing the filter.
   - **Zero-query focus:** show recent searches only if stored privately for that visitor (with a clear button), never fabricated trending queries.

8. **Flag ambiguities and run lightweight validation**
   - **Known ambiguities to test (do not assume):**
     - `Commercial loading zones`: secondary/footer B2B layer + cross-links (committed above) vs. top-level nav if logs show heavy residential lookup traffic.
     - `Oversized-vehicle restrictions` and `visitor-pass limits per zone`: confirm whether residents expect them under `Residential zones` or `Visitor passes` (or as facets/sections).
     - `Holiday & snow-emergency meter exceptions`: confirm whether residents look under `Meters & hours` or `Snow-emergency routes`.
   - **Recommended minimal checks:**
     - **Card sort (conceptual grouping):** run an open or hybrid card sort on a representative sample of the 180 leaf pages stripped of internal titles (do not mix items with broad category names; if using a closed sort for contested pages, never reuse a contested page's exact name as a bucket label). Watch for near-even splits between two buckets.
     - **Tree test (actual findability):** test the proposed plain-text hierarchy using realistic task scenarios that **never repeat the target nav label** (e.g., *"Your overnight guest needs to park on your street Saturday—find out what they need to avoid a ticket"*). Compare competing placements (such as `Commercial loading zones` in footer/cross-link vs. primary bar) using task success, directness (no backtracking), and first-click distribution.
     - **Decision rule:** commit ahead of time to keeping a placement only when residents converge clearly on the first click without backtracking; otherwise move the page or strengthen contextual cross-links. Report small qualitative think-aloud checks as raw counts (`n of N`), not percentages, and hand off recruiting and full study design separately if a larger quantitative study is needed.
