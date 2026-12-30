**The spec is solid, so keep the structure.** The OR/AND logic, disjunctive counts, removable pills, sort defaults, numbered pagination and zero-results recovery are all sound. The gaps are mostly undefined edge cases and sheet-music data rules that engineering would otherwise have to guess.

The most important fixes:

1. **URL state:** it lists page and filters, but not query or sort, so shared links would lose them.
2. **Price by format:** PDF and print may be priced differently, which affects filtering, sorting and display.
3. **Edition identity:** two editions of the same work could look identical without editor, arranger or publisher.
4. **Disabled zero-count options:** a selected option must never be disabled, or it can't be unchecked.

## Revised spec

Items marked † are my proposed defaults, so confirm them before handoff.

**Search & autocomplete**
- Persistent top search bar, labeled "Search works, composers, instrumentation", with submit and clear (×) buttons. Clear empties the query and keeps filters.†
- Grouped suggestions (Works, Composers, Instrumentation), at most 8 in total†, with the matched text highlighted and a "See all results for [query]" row.
- Choosing a Work opens its detail page. Choosing a Composer or Instrumentation shows results filtered to it, as a removable pill.†
- Suggestions **and results** tolerate transliterations (Tchaikovsky/Chaikovsky), diacritics (Dvořák/Dvorak), typos and catalog-number formats (K. 545/K545, BWV, Op.).
- Arrow keys, Enter and Escape work. The submitted query stays editable.

**Facets & logic**
- Fixed, independently scrolling desktop sidebar: Instrumentation, Difficulty (Grades 1–8), Era, Format (PDF/Print), Price.
- OR within a group, AND across groups. Each option's count applies the query and all *other* groups' filters.
- Unselected zero-count options are visible but disabled. Selected options always stay enabled.
- Instrumentation matches the exact scoring†, so "Violin" does not include violin and piano. Long lists show the top 7, then "+ N more" with find-within.†
- An edition spanning grades (such as 3–4) matches either grade. Ungraded editions show "Ungraded" and are excluded when a grade filter is on.†
- Price options are Free and defined paid ranges. With a Format filter, price filtering, sorting and display use that format's price; otherwise they use the lowest price.†
- Above results: total result count, removable pills and "Clear all" (clears filters, not the query).

**Sorting & pagination**
- Defaults: Relevance with a query, Most Popular without. Other options: Difficulty (easiest first), Title (A–Z), Price (low to high).
- A sort the user picks persists across filter changes. If the query is removed while sorting by Relevance, switch to Most Popular.
- Ties break consistently (for example, by edition ID), so items don't repeat or vanish between pages. Ungraded editions sort last by difficulty.
- 24 per page, numbered. Query, filters, sort and page are all in the URL.
- Changing query, filters or sort returns to page 1. An out-of-range page goes to the last valid page.
- Back restores the previous view and scroll position.

**Result items**
- Title, composer, instrumentation, **editor/arranger and publisher**, grade, format badges, price or Free ("From $X" if prices differ), and a one-line preview-pages indicator.

**Mobile (below 768px)**
- Search input with submit, "Filters (N)" and a compact Sort menu. Active pills scroll horizontally, with the result count shown.
- Filters opens a full-height sheet. Counts and the sticky "Show N scores" button update as options change, but results change only on tapping it.
- Closing the sheet discards changes. "Reset" clears the sheet's selections, not the query.†

**Zero results**
- Repeats the query and filters, and offers spelling and composer suggestions.
- Offers one-click filter removals with restored counts, omitting any that would restore nothing. "Clear all" is always available.
- Then shows popular editions in the selected instrumentation or a defined related one†, or popular overall if none is selected. These are clearly labeled as not matching the search.

**Loading and errors**
- Keep previous results visible while updating, and announce the new count to screen readers.
- If a request fails, show a retry option and keep the query and filters. Never show it as zero results.

## To settle before handoff
- **Data:** does the catalog have clean values for grade, era, instrumentation and editor for all ~4,800 editions? Also list the Era values and price ranges.
- **Instrumentation:** exact scoring suits chamber players. If people more often mean "anything with violin", you need an "includes instrument" filter instead, or as well.
