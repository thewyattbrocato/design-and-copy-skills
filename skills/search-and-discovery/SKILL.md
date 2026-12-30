---
name: search-and-discovery
description: >-
  Use when designing, building, reviewing or fixing search, autocomplete, faceted filtering, sorting, result lists or zero-results recovery across a catalog, marketplace, directory or documentation hub, in any words - "design a search and filter page", "autocomplete dropdown", "faceted sidebar", "zero results screen", "filters return nothing", "mobile filter sheet", "pagination or infinite scroll", "people can't find products or docs". Covers whether a small set needs search, query entry and scope chips, zero-state and grouped autocomplete, OR-within-facet vs AND-across-facet logic, live counts, removable applied filter chips, mobile filter sheets, sort defaults, what each result card or row shows, paging and zero-results recovery. Not for site navigation, category trees or which facets a catalog should have (information-architecture), numeric data grids (data-tables), form validation (form-design), general app undo or settings (interface-behavior), or conversational AI Q&A (ai-interaction-design).
---

# Search and discovery

People search or filter when they want to narrow a large set without memorizing how the owner organized it. The default draft builds a bare text box with no submit button or suggestions, hides active filters inside collapsed accordions, intersects values inside the same facet into zero matches, dumps uncounted checkboxes above mobile results, and ends on a blank "No results found" screen.

## Do not produce

- Search bars, facet sidebars or sort dropdowns bolted onto a tiny list (roughly 12–15 items or fewer) where a clean grouped list is faster to scan.
- A search bar with no visible submit control on mobile, an unlabeled scope, or a blank autocomplete dropdown that helps only after typing.
- Checkboxes inside the same facet combined with AND (picking two brands yields 0 matches) instead of OR within a facet and AND across facets.
- Uncounted facet options that let people click straight into zero-result traps, or long alphabetical facet lists burying the top choices.
- Active filters hidden inside closed sidebar groups instead of shown as individually removable chips with a total count and Clear all above the results.
- A multi-facet desktop sidebar stacked on top of mobile results instead of a compact Filter + Sort bar opening a sheet with a live-count Apply button.
- Infinite scroll on comparison catalogs or reference directories where users lose their place on Back and can never reach the footer.
- A dead-end "No results found" screen that fails to name the active filters or show which single filter drop restores matches.

## When to use

- Designing, building, critiquing or fixing search entry, instant/grouped autocomplete, scoped search, faceted filtering, sort controls, result item cards/rows, pagination or zero-results screens.
- Catalogs, e-commerce collections, job or rental directories, asset libraries, knowledge bases and documentation search.

## When not to use

- Site-wide navigation, category trees, URLs, and which attributes should become facets: `information-architecture`, if installed. This skill starts once those are settled and designs the search and results screen itself.
- Numeric or financial tables with aligned columns, summaries and sticky headers: `data-tables`, if installed.
- Individual input validation, error summaries, radios/switches or settings forms: `form-design`, if installed.
- App-wide undo, autosave, modes, bulk selection or general settings architecture: `interface-behavior`, if installed.
- Conversational RAG Q&A, streaming AI replies and source citations: `ai-interaction-design`, if installed.
- Page-wide grid systems or responsive CSS mechanics alone: `layout-structure` or `responsive-layout`, if installed.
- Explicit user instructions, an existing design system or platform conventions win over defaults. If an existing search and filter experience already has clear counts, removable active chips, sound facet logic and working zero-results recovery, say so and change at most one thing.

## When facts are missing

Infer the collection size, item attributes and primary browsing mode (visual comparison vs spec lookup) from the brief and state your assumptions in one line. Never invent real inventory counts, conversion lifts or user stats beyond clearly sample mockup data or bracketed placeholders.

## Decisions, in order

Start at the decision the task touches.

1. **Check whether the collection even needs search or facets.** Default: skip search boxes, filters and sort menus for small fixed sets (roughly 12–15 items or fewer) and show a clean, scannable grouped list instead. Add search and filtering once scanning takes more effort than narrowing.
2. **Design query entry, scope and grouped autocomplete.** Default: name what is searched in the input label/placeholder, include a visible submit button (especially on phones) and clear button once text is entered, show active scope as a removable chip with a one-tap "Search everywhere" escape, and display helpful zero-state focus content (recent searches with clear + 3–5 concrete popular queries or top categories). Group autocomplete into at most 2–3 labeled sections (suggested queries, scoped categories, top direct items with one key attribute), capped around 6–8 rows, tolerant of typos, plurals and synonyms. See [query and autocomplete](references/query-and-autocomplete.md).
3. **Set facet logic, live counts and applied-filter visibility.** Default: combine multiple selections **within the same facet with OR** and **across different facets with AND**. Show live match counts beside every option before selection, order facet groups by real narrowing utility (most-used first, not alphabetical), and collapse long value lists after roughly 5–7 options with "+ N more" or an inline filter-within-facet box. Surface every active filter directly above the results as an individually removable chip beside the live result count and a one-click **Clear all**. See [facets, sorting and mobile](references/facets-sorting-and-mobile.md).
4. **Adapt narrowing cleanly for narrow screens.** Default: replace the left sidebar on phones with a compact top row (`Filter (N)` + `Sort`) that opens a full-height filter sheet with a sticky bottom CTA showing the live count (**"Show 42 items"**) plus Clear all. Include a **"View all"** entry inside every mobile category menu so users are not trapped in sub-categories.
5. **Choose sort defaults and result-item anatomy.** Default: sort keyword searches by **Relevance** and category browsing by curated/popular (or newest when recency governs), always displaying the active sort in plain words ("Price: low to high"). Put only the 2–4 comparison attributes people decide on (plus matched-term highlight snippets for text/doc search) on each result item; save secondary specs for the detail view. Use a card grid for visual browsing and horizontal rows for spec-heavy or text-heavy comparison. See [results and zero state](references/results-and-zero-state.md).
6. **Pick Load More, numbered pagination or infinite scroll.** Default: **Load More** (showing "Showing 24 of 186" and preserving scroll/URL state on Back) for catalogs and marketplaces; **numbered pagination** when people jump to specific pages, compare across pages or share page links (docs, directories, search results). Use infinite scroll only for aimless entertainment feeds where footer reach and returning to an exact position do not matter.
7. **Turn zero results into a recovery step.** Default: state plainly what was searched and how many filters are active, list **one-click filter removals with the count each restores** ("Remove 'Under $50' → 14 matches"), offer **Clear all filters**, and when the query itself missed, show spelling/synonym corrections or broader scope links.

## Judgment calls

- **Live update vs explicit Apply.** Default: update results immediately on desktop when filter clicks are fast; use an explicit live-counted **"Show N items"** Apply button inside a mobile filter sheet (and on slow multi-facet desktop queries) so users can toggle several filters before the page jumps.
- **Showing `(0)` facet options.** Default: keep zero-count options disabled/dimmed when seeing what is unavailable explains why a filter combination narrowed sharply; hide them only when a facet has dozens of sparse options that drown out valid choices.
- **List vs grid density.** Default: single form matched to item type (grid for visual items, rows for text/spec items). Change to a grid/list toggle only when the same catalog serves both visual browsing and spec-sheet comparison.
- **Already sound search screen.** Default: if an existing catalog search already shows live counts, removable filter chips, sound OR/AND logic, clear sort and real zero-results recovery, confirm it works and suggest at most one focused tweak.

## Output

- Deliver what was asked first: a self-contained light-theme HTML screen for a build (unless dark is explicitly requested, with realistic sample data clearly visible in 1280×800), ranked findings with concrete fixes for a critique, or a clear recommendation and rationale for a choice/layout question.
- In a critique, name what already works first, then rank defects by findability impact, and advise skipping search/filter chrome when the list is too small to warrant it.
- Keep closing notes to at most two one-line items.

## Quick checks

- Does the item count actually justify search and facets, or would a plain grouped list be faster?
- Does the search input name its scope, keep a visible submit control, and help on focus and typo/synonym entry?
- Are multiple picks within one facet OR-ed and picks across facets AND-ed, with live counts visible before clicking?
- Are active filters surfaced above the results as removable chips with a total count and Clear all?
- On mobile, do filters sit in a sheet with a live-count Apply CTA rather than stacked above the first result?
- Do result items show only the 2–4 decision attributes (with match highlights for text/docs) in the right form (grid vs rows)?
- Does pagination/Load More match the task instead of defaulting to infinite scroll?
- Does a zero-results state show which filter to drop (with restored counts) rather than a dead end?

## References

- [query-and-autocomplete.md](references/query-and-autocomplete.md): load for search bar anatomy, scoped search chips, zero-state focus menus, grouped autocomplete and typo/synonym tolerance.
- [facets-sorting-and-mobile.md](references/facets-sorting-and-mobile.md): load for OR/AND facet semantics, counts, facet ordering and truncation, applied filter chips, mobile filter sheets and sort defaults.
- [results-and-zero-state.md](references/results-and-zero-state.md): load for grid vs row result anatomy, match snippets, Load More vs pagination vs infinite scroll, and diagnostic zero-results recovery.
