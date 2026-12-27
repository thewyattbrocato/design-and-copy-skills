---
name: information-architecture
description: >-
  Use when organizing, restructuring, or reviewing how pages, screens, categories, and collections are grouped, named, linked, and found across a site or product, in any words or language - "our nav is a mess", "people can't find anything", "our menu matches our org chart", "where should this page live", "flatten our sitemap or settings tree", "how should our URLs and breadcrumbs work", "design catalog filters and facets", "AND vs OR filter logic", "too many zero-results searches", "restructure our help center". Covers user-task taxonomy, labeling, hierarchy depth, navigation layers, polyhierarchy, breadcrumbs, URLs and redirects, faceted filtering, search recovery, and validation handoffs. Not for single-page grids (layout-structure), CSS responsiveness (responsive-layout), content ownership or calendars (content-strategy), single-screen mechanics like undo or bulk select (interface-behavior), or running user studies (user-research-basics).
---

# Information architecture

People should predict where something lives before clicking, know where they are on arrival, and narrow or look up items without hitting a dead end. The default failures are org-chart menus, specialist or operational links crowding the primary public bar, catch-all buckets (`Resources`, `Other`, `Misc`), duplicated pages instead of canonical cross-links, broken URLs after a redesign, blanket filter templates mismatched to the task, and heavy machinery bolted onto tiny or already-clean sites.

## Scope lock

- **Answer only the layers and jobs asked.** Do not bolt redirects, filtering, or search specs onto a pure navigation outline, and do not append UI-labeling or layout tips when asked strictly about filter logic.
- **Honor counts atomically—never bundle.** When asked for "at most N changes," make each item one distinct change; never pack multiple edits into one bullet or hide extras under "optional."
- **Commit to one consistent hierarchy.** Every label, URL, breadcrumb, and redirect must agree with one recommended tree—never offer two competing launch structures.
- **No arbitrary cutoffs; do use supplied math.** Never invent arbitrary page- or item-count thresholds (like "once you hit 25 pages") as rules. *Do* show concrete branch-density math derived from page counts the user gives you (such as pages per section in a flat vs. deep tree).
- **Match technical depth to the reader.** Skip raw HTML, ARIA, `<title>`, `rel="canonical"`, and HTTP-status details in conceptual outlines or forwardable notes unless asked for an engineering spec, HTML build, or URL migration.
- **Judgment beats rigid templates.** Every default below bends to the actual domain, task, and user priority. Never invent traffic, search-log counts, percentages, quotes, or unsupported behavioral cues (such as defaulting a prototype sort to "Most popular" with no usage data).

## When not to use

- Single-page visual grids, reading measure, or pacing: `layout-structure`. CSS breakpoints or reflow: `responsive-layout`. Editorial ownership, calendars, or staleness: `content-strategy`. Single-screen mechanics (undo, autosave, modes, bulk select, drag reorder): `interface-behavior`. Form fields or validation: `form-design`. Recruiting or running full studies: `user-research-basics`. Visual emphasis, spacing, palette, or type alone: their focused skills. All if installed.
- Explicit user constraints, legal/regulatory rules, or platform conventions win over defaults.

## When facts are missing

Infer the primary audience and arrival mode from the brief and deliver on stated assumptions in plain sentences (avoid bracketed `[placeholder]` tokens in running prose; use them only in literal templates or tables). Distinguish reasoned judgment from validated user behavior, and name the exact real logs to check when relevant.

## Core decisions

Start at—and stop after—the decision the request touches.

1. **Right-size per surface, not as a blanket rule.** Match navigation and findability to each surface's own content and task:
   - **Genuinely tiny site** (a handful of flat pages in total): one visible top bar and a compact footer (carrying key practical details such as hours, address, or phone when relevant)—no dropdowns, breadcrumbs, search, or filters.
   - **Mid-size informational site** (dozens of narrative pages, services, or guides): a shallow hierarchy and lightweight forgiving search (titles, headings, synonyms), **without** multi-facet sidebars on narrative pages. If that same site includes a genuinely structured **sub-tool** (such as a location/date/type finder), give *that sub-tool* its exact structured filters instead of restricting it.
   - **Large multi-attribute collection** (catalog, directory, archive): hierarchy for the broad category, plus facets for independent shared attributes.
   When a prompt names only representative URLs of a larger site, size to the full site rather than hedging with a flat option.
2. **Group by user task and demote specialist links.** Pick one clear organizing axis per level (task or concrete object—or exact alphabetical, chronological, or geographical order when visitors know the exact name, date, or place). Break up catch-alls (`Other`, `Misc`, `General`, `More`, `Resources`). Reserve the **primary bar** for the primary audience's high-frequency tasks and top-priority barriers; **demote specialist, operational, institutional, governance, and B2B pages** (alongside policies, press, and legal) into a structured footer or secondary hub so they stay reachable without crowding top-level navigation.
3. **Separate layers and prioritize clarity over grammar symmetry.** Split primary/global nav, secondary/local nav, utility links (high-frequency actions like `Hours`, `Tickets`, `Sign in`, `Account`, `Cart`, `Contact`, `Help`), footer, and contextual links. Use concrete visitor words, match destination headings to link labels, and prefer parallel phrasing when natural—but **never bury or demote a top-priority user item just to force strict verb/noun parallelism**.
4. **Keep one canonical home and context-matched cross-links.** Prefer a shallow, unmistakable tree where every click carries strong information scent over deep trees padded with abstract filler folders. When one item serves multiple contexts, keep **one canonical parent and URL** and link to it from elsewhere—deep-linking straight to the matching subsection when context narrows the need, and clearly separating local branch links from cross-links. When distinct groups share core pages yet have genuinely separate starting journeys, use concise **audience entry hubs** pointing to those shared canonical pages (never duplicate copies). On destination pages that start a multi-step action, surface key prerequisites and next-step links in place.
5. **Wayfinding, breadcrumbs, and URLs (when asked).** Show active location in navigation. On multi-level hierarchies, use **location breadcrumbs** tied to the single canonical path (aligned 1:1 with canonical URL segments when both appear); they stay stable across bookmarks and shares and let visitors climb to broader parent topics. Keep any internal search-return link (`Back to search results`) separate so it disappears cleanly on direct entry; never mix search terms, filters, or browsing history into the canonical trail. Use **attribute breadcrumbs** only in flat catalogs with no canonical tree, and skip history/path breadcrumbs. Make URLs lowercase, hyphen-separated, readable, and free of team prefixes or file extensions; put filter/sort/page state in query parameters. For live path changes, map every old URL individually via a single-hop permanent redirect (`301`) to its closest live destination—never bulk-redirect to the homepage—and keep redirects indefinitely when printed materials still reference them.
6. **Match search and filtering to lookup vs. browse (when asked).**
   - **Lookup / instant-answer tool** (visitors search for an item to learn *what rule or answer applies*): make search primary with instant answers. **Never ask visitors to filter up front by the output attribute they came to discover**—display it as an output badge instead, and adapt rules by user context (such as location or zone) rather than hiding items. Skip sort controls unless visitors compare a multi-item list.
   - **Multi-attribute catalog or archive** (visitors browse and narrow many structured items): explain and apply Boolean logic from the **data model**—within one facet, **mutually exclusive values of a single field** combine with **`OR`** (union); across facets, **independent fields** combine with **`AND`** (intersection); **multi-valued attributes where one record can hold several simultaneously** and every checked trait is required (such as safety, allergy, or compliance) use **`AND` within the facet**. Keep mandatory safety/compliance `AND` groups separate from optional features or availability toggles, and **never silently bypass or drop them** during autocomplete, exact-code lookup, or zero-results recovery. Use dynamic counts (keeping sibling `OR` options visible and disabling/marking zero-count cross-facet dead ends), an always-visible strip of removable active-filter chips, a clear-all control, and a separate neutral **Sort** control.
7. **Autocomplete and zero-results recovery (when asked).** Show scope explicitly when searching a subsection with one-click expansion to all content. Index titles, codes/SKUs, key attributes, synonyms, and typos; group autocomplete suggestions by type. On zero results, echo the active query and filters, identify the blocking constraint(s) using checked availability, and offer one-click individual relaxation (never silently dropping mandatory safety/compliance filters).
8. **Flag ambiguities and recommend lightweight validation (when reorganizing or asked).** Whenever auditing or restructuring a messy or ambiguous hierarchy, surface genuine grouping ambiguities and recommend the smallest check—checking existing logs first (top searches, zero-result queries, exit paths, support questions), then separating **card sorting** (conceptual grouping; never reuse a contested item's exact name as a closed-sort bucket) from **tree testing** (actual findability with neutral task prompts comparing competing placements and a stated decision rule). Skip testing recommendations on tiny flat sites or already-clean, ready-to-ship polishes. Hand off recruiting and full study design to `user-research-basics` if installed.

## Output discipline

- **Deliver what was asked first**—no filler preamble.
- **Already-working structures and tiny sites:** on a clean, task-based navigation, give a clear "ready to ship" verdict first, name what works, and suggest zero or at most the requested number of atomic tweaks. On a tiny site, defend the flat layout concisely.
- **Tight length or count caps:** count words, sentences, or items against your finished text before returning. On a tight word cap, omit preamble, headings, and optional notes.
- **Critiques:** name what works first, then rank findings worst-first by user-finding impact, tied directly to the supplied menu, URLs, or spec.
- **Built HTML pages:** return one clean, self-contained HTML file (inline CSS, inline SVG if needed, system fonts only, no external assets). Fit all requested elements—navigation tiers, core content, and any requested compact footer—cleanly inside `1280×800` with no bottom clipping or horizontal overflow. Keep any open autocomplete as a **compact floating popover anchored directly to the search input** (never an oversized in-flow band that shoves the page down), keeping primary navigation and key headings unobstructed. Never display contradictory states simultaneously (such as a zero-match banner beside a "Show N matches" button), and omit decorative browser chrome, viewport-size pills, or meta labels like "sample dataset." Use natural domain copy, a neutral default sort (`Relevance`, `Name (A–Z)`, or a factual attribute—never `Most popular` without usage data), concise cross-links, and verify every card, chip, total, and facet count matches the active filter logic mathematically.

## Quick checks

Check **only** the items that apply to the requested task:

- Does the answer stay strictly inside the asked scope, commit to one consistent tree, and honor every word/item count atomically?
- Are scale and filtering matched **per surface** (no blanket site-level cap on a structured sub-tool, no multi-facet sidebar on a narrative-only page, no catalog sort on a single-answer lookup)?
- Are specialist/operational/B2B pages demoted out of the primary public bar, all supplied destinations accounted for, and top-priority items kept visible rather than buried for grammar symmetry?
- Does every shared page keep one canonical home/URL with context-matched cross-links (and 1-to-1 permanent redirects for any moved live URLs)?
- Are facets framed by the data model (`OR` within single-valued fields, `AND` across fields, `AND` within required multi-valued traits), with mandatory constraints preserved and counts mathematically consistent?
- Are built HTML prototypes cleanly framed inside `1280×800` with a floating (non-pushing) autocomplete popover and zero contradictory states or meta labels?
- Are there zero invented metrics, quotes, arbitrary cutoffs, or unrequested technical markup?

## References

Load **only** the reference(s) directly matching the request—typically one, or two when a prompt spans two areas (such as a taxonomy audit plus validation)—and skip the rest. For tiny sites, ready-to-ship polishes, or narrow single-question asks, load none.

- [references/taxonomy-and-labeling.md](references/taxonomy-and-labeling.md): load when reorganizing categories, choosing an organizing scheme, demoting specialist/operational pages, resolving audience hubs and cross-links, or refining labels.
- [references/navigation-wayfinding-and-urls.md](references/navigation-wayfinding-and-urls.md): load when designing navigation layers, dropdowns/mega-menus, deep cross-links, breadcrumbs, search-return links, URL conventions, or redirect migrations.
- [references/facets-search-and-validation.md](references/facets-search-and-validation.md): load for lookup tools, faceted filtering, `OR`/`AND` data-model logic, dynamic counts, autocomplete, zero-results recovery, or card-sorting and tree-testing checks.
