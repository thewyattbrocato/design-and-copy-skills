# Faceted filtering, sorting and mobile narrowing

Load when designing sidebar or top-bar facets, choosing OR vs AND filter semantics, displaying live counts and active filter chips, choosing sort defaults, or translating desktop filters onto phones.

## Facet logic: OR within, AND across

The single most common faceted-search defect is intersecting selections inside the same attribute:

- **Within one facet → OR.** Selecting `Brand: Cedar` and `Brand: Northstar` means "show items from Cedar **or** Northstar", widening the results inside that facet.
- **Across different facets → AND.** Selecting `Brand: Cedar` plus `Availability: In stock` means "show items that are Cedar **and** in stock", narrowing the results.
- **Exception (explicit multi-tag requirements):** only use AND inside one facet when items carry multiple co-occurring attributes the user must combine (for example, apartment amenities: `In-unit laundry` AND `Pets allowed`). Label such groups clearly ("Must include all selected") so the behavior never surprises anyone.

## Live counts, ordering and truncation

- **Show counts before the click.** Display the matching count beside each option (`Cordless (28)`, `Corded (14)`) and update counts dynamically as other facets change, so users can judge whether narrowing is worth a click before hitting a wall.
- **Zero-count options:** keep `(0)` options dimmed/disabled when seeing what was excluded helps users understand why a combination narrowed out; hide them only when a huge sparse list (e.g., 80 brands) would bury the few matching options.
- **Order facet groups by decision importance**, not alphabetically: put the 2–4 filters most users narrow by first (category, price, availability, primary spec) expanded by default, and keep secondary or niche facets collapsed below.
- **Truncate long option lists** at roughly **5 to 7 visible values** (starting range) with a clear **"+ 12 more"** toggle—or a small filter-within-facet search input once a facet exceeds ~15 options.
- **Range filters (price, distance, date):** pair any slider with editable min/max numeric inputs (or sensible preset buckets with counts) so keyboard and mobile users do not fight twitchy thumbs.

## Applied filter summary above the results

Never make users scan down a tall sidebar or reopen collapsed accordions to remember why only 6 items are showing.

- Place a compact summary bar directly above the result list showing:
  1. The live total (**"18 results for 'sander'"**).
  2. One removable chip per active filter (**`Under $90 ×`**, **`In stock ×`**).
  3. A clear **Clear all** link whenever two or more filters are active.
- Removing a chip updates both the result list and the corresponding checkbox in the sidebar immediately.

## Mobile filter sheets and category "View All"

Stacking a desktop filter sidebar on top of mobile results pushes the first item two screens down and drives abandonment.

- **Top utility bar:** show a compact two-control bar above the results—**`Filter (3)`** (showing active count) and **`Sort: Relevance`**, followed by a horizontal strip of removable active filter chips when any are applied.
- **Full-height filter sheet:** tapping `Filter` opens a full-screen or tall sheet with expandable facet groups, clear counts, a top **Clear all**, and a sticky bottom primary button showing the live result count (**"Show 42 items"**) before applying. Using an explicit Apply button on mobile prevents the list from flickering and reloading behind the sheet after every tap.
- **Always provide "View all" in mobile category menus.** When a parent category opens sub-categories, include a clear top entry ("View all Power Tools") so shoppers browsing broadly are never forced into one narrow sub-category.

## Sorting defaults

- **Keyword search → Relevance** by default.
- **Category browse → Featured / Most popular** (or **Newest** for news, jobs, tickets or logs where recency is primary).
- Use plain, unambiguous sort labels ("Price: low to high", "Highest rated", "Newest first") rather than cryptic toggle icons. Keep the active sort visible at the top of the list and preserve active filters whenever the sort changes.
