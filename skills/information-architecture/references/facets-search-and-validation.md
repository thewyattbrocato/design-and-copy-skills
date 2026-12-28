# Facets, search, and validation

Load only when specifying or building faceted browse, filter Boolean logic (`OR` vs `AND`), dynamic facet counts, active-filter summaries, search autocomplete, zero-results recovery, or card-sorting and tree-testing checks. Examples below are invented illustrations.

## Hierarchy versus facets

- **Check scale and task *per surface* first.** Do not apply a blanket rule to an entire site:
  - On a **mid-size informational site's narrative pages** (dozens of service/guide pages without dense shared attributes), use lightweight forgiving search (titles, headings, synonyms) rather than a multi-facet sidebar—*while* still giving any genuinely structured **sub-tool** inside that site (such as a location/date/type finder) the exact structured filters it needs.
  - On a **lookup or instant-answer tool** (where visitors search for an item to learn *what rule or answer applies to it*), make search the primary entry point with instant answers. **Never ask visitors to filter up front by the output attribute they came to discover**—turn that answer attribute into an output badge (or optional post-search filter), and adapt rules by user context (such as address, location, or zone) instead of hiding items. Omit sort controls unless visitors are browsing and comparing a multi-item list.
  - On a **large multi-attribute catalog, directory, or archive**, use the full faceted-browse pattern below.
- Use the **hierarchy** (one primary category tree) to pick *what kind of thing* the visitor wants (`Tents`, `Sleeping bags`, `Stoves`).
- Use **facets** to narrow *within* that set by independent, shared attributes that people combine in any order (`Capacity`, `Season rating`, `Weight`, `Price`, `Brand`, `In stock`).
- Only introduce facets when scanning a collection breaks down and records actually share consistent structured attributes. Never turn sparse, messy free-text tags into an overwhelming sidebar of empty filters.
- Order facets by usefulness to the visitor's primary task, not alphabetically. Keep visible lists compact (roughly five to eight options as a starting point, with `Show more` for long lists like brands), and collapse low-frequency facets cleanly rather than burying the results in scroll.

## Boolean facet logic

State the exact rule from the underlying **data model**—do not label standard `OR` facets as "optional filters," and when asked strictly about logic, answer strictly about logic without appending unsolicited UI-labeling tips.

| Selection | Default rule & data-model reason | Example | Expected behavior |
| --- | --- | --- | --- |
| Multiple values **inside one facet** | **`OR` (union)** — values are mutually exclusive alternatives for a single field (one record cannot be two materials at once), so checking more broadens results | Material: `Cast iron` + `Carbon steel` | Returns items that are cast iron **or** carbon steel (requiring `AND` on a single-valued field always yields zero) |
| Values **across different facets** | **`AND` (intersection)** — each facet constrains a different independent field, so combining them narrows results | Material: `Cast iron` + Size: `10-inch` + `In stock` | Returns items that match **all three** facet groups |
| **Exception:** multi-valued required traits inside one facet | **`AND` (intersection)** — one record can hold several of these independent traits simultaneously, and every checked trait is required | Safety/compliance or features: `Induction-ready` + `Oven-safe` (or two required certifications) | Returns items with **every** checked trait; in UI specs (when asked), label the facet plainly and keep it separate from optional features or availability toggles |
| Numeric or date ranges | Single inclusive range (or `OR` of preset buckets) | Price: `$40–$90` or `Updated in last 30 days` | Show min/max bounds and let users type exact values when precision matters |

## Dynamic counts and avoiding zero-count dead ends

- **Never show static warehouse-wide totals** next to facet options; compute counts dynamically against the current query and active filters.
- **Keep sibling `OR` options accurate and selectable (multi-select faceting).** When a visitor checks `Cast iron` inside `Material`, compute counts for every option inside `Material` using all *other* active facets (`Size`, `In stock`) while *excluding* `Material`'s own selection—so `Carbon steel (11)` and `Stainless (7)` remain visible and show how many items would be added (and if `Cast iron` is `7` and `Carbon steel` is `5` with disjoint items, checking both yields `12`).
- **Keep cross-facet and `AND`-within counts reflective of the full active set.** For options whose count becomes `0` under the active constraints, disable them with `(0)` in muted text plus a non-color cue (preserving list stability) rather than letting a visitor click a live checkbox straight into an empty screen.
- **Active-filter summary bar:** place a persistent, always-visible strip above the results (never trapped inside a closed drawer) showing:
  1. Total live match count (plus the active query if searching, and a concise plain-language summary of the active `OR`/`AND` logic when multiple groups are active).
  2. One removable chip per active filter naming **both facet and value** (`Material: Cast iron ×`, `In stock ×`—not a bare `Yes ×`).
  3. A `Clear all` control once two or more filters are active (plus an optional per-facet `Clear` for multi-select groups).
  4. The **Sort** control clearly separated from filters, since sorting reorders without removing items.
- **Neutral default sort:** in specs or prototypes with no supplied usage data, **never default Sort to "Most popular" or "Best selling"** (that implies unsupported customer behavior). Use `Relevance` (when searching), `Name (A–Z)`, or a factual domain attribute (such as `Price: Low to high`).
- **Live updates vs Apply:** update results immediately when queries are fast and focus/scroll stay steady. On mobile drawers or slow queries, let users check multiple options and tap one clear sticky `Show N results` button. Persist active filters, query, and sort in the URL query string.

## Search entry, scope, and autocomplete

Search and browse reinforce each other on large collections.

- **Keep scope explicit.** Default to searching the whole catalog or site. When searching inside a subsection (such as one product manual), show a visible, removable scope chip (`In: Model B4 manual ×`)—and on zero hits, offer a one-click jump to `Search all manuals`.
- **Match what people remember and normalize consistently.** Index titles, supplier/product codes (SKUs), key attribute values, and common synonyms/misspellings—not just prefix-only title matches. If you document code normalization (for example, stripping hyphens and spaces and ignoring case), make sure every example in your spec obeys that exact rule.
- **Grouped autocomplete:** after a couple of typed characters, show a compact dropdown grouped clearly by type (such as `Categories`, `Matching items`, `Brands`, `Guides`) with a short differentiating detail per row. Support keyboard arrows and `Esc`, and never force `Enter` onto a single item if the user is submitting their typed query.
- **Honor mandatory safety/dietary `AND` filters in autocomplete and exact-code lookup.** Never silently bypass or clear an active mandatory filter (such as an allergy, dietary, or safety requirement) to show a match. If an exact code or query matches an item excluded by an active mandatory filter, tell the user clearly why it is excluded and require an explicit click to adjust that filter. (Avoid inferring unsupported safety claims about an item—state only what the catalog record carries.)
- **Zero-query focus:** show recent searches only when stored privately for that visitor (with clear), never fabricated trending lists.

## Zero-results recovery

An empty results page is a wayfinding failure, not a dead end. When `0` matches come back:

1. **Preserve context and say why nothing matched** in one line, echoing the exact query and active filters (never a bare "No products found").
2. **Pinpoint the blocking constraint(s) using checked availability.** Show which single removable filter or term produces matches when lifted, along with the verified count that returns—and **double-check that your example's numbers and rules do not contradict each other** (for instance, do not list a filter as `(0)` in one line and claim removing an unrelated filter returns matches if another constraint still blocks it).
3. **Offer one-click relaxation—safely.** Provide one-click removal chips for each active single-valued/non-mandatory filter, a clear-all action, and (for scoped searches) `Search all sections`. Suggest spelling corrections, matched synonyms, or the nearest parent category when the typed term is misspelled or too narrow. **Never silently drop a mandatory safety/dietary/compliance filter**, and never auto-relax it in a "Remove all and show results" fallback without an explicit label and confirmation from the user.
4. **Never show contradictory states simultaneously.** Do not display a "0 exact matches" banner directly beside a "Show N matches" button; keep the headline state unambiguous (either clearly stating zero matches with explicit relaxation actions, or clearly showing typo-corrected matches for the corrected term with a separate "Search exact" link).
5. **Never blend relaxed items into matches.** If you show relaxed or nearby items below the notice, place them under an unmistakable heading stating *which* optional constraint was lifted, keeping mandatory `AND` filters intact.
6. **Keep a browse exit.** Offer a few concrete top-level category links so the visitor is never stranded.

## Self-consistent arithmetic in examples and builds

Before finishing any HTML prototype or written search/filter example, verify all four checks:

1. Every displayed item satisfies **every** active `AND` constraint and at least one selected value of every active `OR` group.
2. The headline result total equals the count of matching items (or, if paginated, explicitly states `Showing X of Y`).
3. Within each active `OR` facet, the sum of selected disjoint counts equals the total; sibling unselected counts reflect the other active `AND` facets.
4. Every zero-results "Remove X → N results" example obeys the exact same dataset and logic (and never violates a mandatory `AND` constraint).

## Lightweight validation handoff

Only include this when the user asks how to validate or faces a genuinely contested split. Never treat an internal debate or guess as proof.

1. **Inspect existing evidence first** (when available): top internal searches, top zero-result queries, back-and-forth navigation paths, and recurring support questions. Never invent numbers; distinguish design judgment from validated behavior.
2. **Separate conceptual grouping from findability—and do not prime participants:**

| Question | Check | Key discipline |
| --- | --- | --- |
| How do visitors naturally group and name items? | **Open card sort** (representative item cards; participants make and name their own groups) | Keep cards at the task/item level rather than mixing items with broad category names |
| Can visitors place items into proposed buckets? | **Closed card sort** (fixed proposed category labels) | **Never reuse a contested item's exact name as a top-level bucket label** (that trivially primes the placement); look for 50/50 splits where two buckets collide |
| Mostly settled categories, with a few awkward items? | **Hybrid card sort** (proposed buckets plus option to add/rename) | Confirms settled buckets while surfacing missing ones |
| Can visitors actually *find* items in a finished hierarchy? | **Tree test** (plain-text clickable tree, zero visual styling) | Write realistic task scenarios that **never repeat the target label**; test competing placements (A vs B) directly using task success, directness (no backtracking), and first-click distribution |
| Does an entry page send visitors down the right first path? | **First-click test** (single layout + realistic task prompt) | Checks whether the top-level scent works on step one |

3. **State a decision rule and hand off full studies.** Define up front what outcome keeps an item in place versus moves it (labeled as a practical decision rule rather than statistical proof on small samples). Small qualitative think-aloud checks (reported strictly as `n of N`, never percentages) catch obvious confusion quickly; larger quantitative runs are needed for reliable comparison rates. Hand off recruiting, screener writing, consent, moderation, and full study design to `user-research-basics` if installed.
