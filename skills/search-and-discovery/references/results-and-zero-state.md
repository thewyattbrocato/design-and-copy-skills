# Result anatomy, pagination and zero-results recovery

Load when deciding what information belongs on each result card or row, choosing between a grid and a list, picking Load More vs numbered pagination vs infinite scroll, or designing zero-results recovery.

## Result item anatomy: grid vs rows

Each result item exists to help the person decide whether to open it—not to reproduce the entire detail page.

| Browsing mode | Prefer | Show on each item (roughly 2–4 decision attributes) | Leave for the detail page |
| --- | --- | --- | --- |
| Visual / browsable (apparel, furniture, templates, photos) | Card grid (2–4 columns on desktop, 1–2 on phone) | Clear image, concise title, price or primary metric, 1–2 key qualifiers (color swatches, stock status, rating with count) | Full descriptions, long spec sheets, shipping policies |
| Spec-heavy or text-heavy (parts, docs, jobs, rentals, directories) | Horizontal rows / list | Title (plus section breadcrumb for docs), 2–4 aligned decision specs (price, size/location, date/status), concise matched-text snippet with query terms highlighted | Full prose body, secondary metadata, related items |

Key rules:
- **Keep attributes consistent across items** so the eye can compare down a column or across cards without hunting.
- **Highlight matched terms** inside text and documentation snippets so the reader can see *why* a page matched before clicking.
- **Keep card actions restrained.** One primary click target (opening the item) plus at most one high-frequency secondary action (such as Save/Compare or quick Add when appropriate)—never four competing buttons per card.

## Load More vs numbered pagination vs infinite scroll

Pick the loading pattern from how people navigate and return to results:

- **Load More (default for catalogs & marketplaces):** show an initial batch (roughly 20–36 items as a starting point), a clear progress indicator (**"Showing 24 of 186 items"**), and a single **Load more** button. Update the URL/history state so pressing Back from a detail page returns the person to the exact item they clicked—not item 1. Keeps the footer reachable and lets users pace loading.
- **Numbered pagination (default for docs, reference directories & search engines):** show Previous / Next plus nearby page numbers and total count. Best when people jump back to "page 3", cite a page, compare items across pages, or want a clear sense of depth.
- **Infinite scroll (strictly narrow use):** appropriate only for aimless discovery or entertainment feeds where people rarely open detail pages, compare systematically, or need the footer. Avoid for shopping, rentals, job boards, and documentation.

## Diagnostic zero-results recovery

A bare "No results found" screen leaves the user guessing whether their spelling failed, the catalog does not carry the item, or one overly strict filter wiped everything out.

Design zero-results recovery in three layers:

1. **Explain the exact state in one plain line.** Echo the query and the count of active filters ("0 matches for **'bench vise'** with **3 filters** active").
2. **Offer quantified, one-click filter relaxation (when filters are active).** Compute which single filter removal restores matches and show the count directly on the action:
   - `Remove "Under $75" → 14 matches`
   - `Remove "In stock today" → 6 matches`
   - Plus a clear **Clear all filters** button showing the unfiltered total (`Show all 22 matches for "bench vise"`).
3. **Offer query or scope recovery (when no filters are active, or query itself missed).**
   - Suggest spelling or synonym alternatives ("Did you mean **bench vice**?").
   - If the search was scoped to a sub-category or single version, offer a one-click jump to **Search all categories / all docs** with the count if known.
   - Show 2–3 relevant parent categories or a clear path to browse when the term truly has no matches—never pad the screen with unrelated trending promos disguised as matches.
