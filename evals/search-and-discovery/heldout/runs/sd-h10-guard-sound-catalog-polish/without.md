**The fundamentals are solid, and I wouldn't restructure anything.** The facet logic, zero-result recovery, shareable URLs and mobile pattern are well chosen. There are a few gaps engineering would otherwise have to guess at, mostly in the data model.

**Gaps worth closing**
1. **Result unit and price.** It isn't clear whether a row is a work or an edition, or what "price" means if PDF and Print differ. This affects counts, sorting and cards.
2. **Instrumentation.** With OR logic, separate "Violin" and "Piano" values would return solo piano music to someone looking for violin and piano duos.
3. **Difficulty.** Grades 1–8 leaves no place for diploma-level or ungraded scores, which a chamber catalog is likely to have.
4. **URL state.** You sync page and filters but don't mention query or sort, so shared links would lose them.
5. **Catalogue numbers.** Musicians search "BWV 1007" and "K478", so these need explicit handling.

## Tightened spec

Items marked † are my proposed decisions, so confirm them before handoff.

**Search & autocomplete**
- Persistent search bar with a clear (×) button, which clears the query and keeps filters.†
- From 2 characters,† show grouped suggestions (Works, Composers, Instrumentation) with the matched text highlighted, plus "See all results for [query]".
- Selecting a Work opens its page. Selecting a Composer or Instrumentation shows results restricted to it, as a removable pill.†
- Enter with nothing highlighted runs the typed query. Arrow keys and Esc work, following the ARIA combobox pattern. Stale responses are discarded.
- Matching ignores case and diacritics (Dvořák/Dvorak), uses a composer alias table (Tchaikovsky/Chaikovsky), and normalizes catalogue numbers (Op., BWV, K., including spacing and punctuation).
- The submitted query stays editable in the box.

**Facets & logic**
- Fixed left sidebar at 768px and above† with Instrumentation, Difficulty, Era, Format and Price.
- OR within a group, AND across groups.
- Instrumentation values are complete scorings ("Violin & Piano", "String Quartet"), not individual instruments.†
- Difficulty is Grades 1–8, Above Grade 8, and Ungraded.†
- Era values and price bands come from a fixed list (to be supplied).
- Each option's count applies the query and all *other* groups' selections.
- Zero-count options stay visible, muted and disabled. Selected options always stay enabled so they can be unchecked. Option order never changes with counts.
- Active filters appear as removable pills with "Clear all", which keeps the query.

**Sorting & pagination**
- Options: Relevance (only with a query), Most Popular, Difficulty (easiest first, Ungraded last), Title (A–Z), Price (low to high).
- Defaults are Relevance with a query and Most Popular without. A sort the user chooses persists until changed, except that Relevance falls back to Most Popular if the query is cleared.
- "Most Popular" means units acquired (sales plus free downloads) over the last 90 days.†
- Every sort has a stable tie-breaker (title, then edition ID) so items don't repeat or vanish across pages.
- 24 per page, numbered. Query, filters, sort and page are all in the URL.
- Changing query, filters or sort returns to page 1. An out-of-range page goes to the last valid page.
- Each applied change adds a history entry. Back restores the previous state and scroll position.

**Result items**
- One result per edition.† Show work title, composer, edition/publisher,† instrumentation, grade, format badges, price and preview indicator ("Preview: 3 of 24 pages").
- If formats differ in price, show "From $X". Price filtering and sorting use the lowest price among the selected formats, or all formats if none is selected.†
- "Free" means at least one available format costs nothing.†

**Mobile (below 768px)**
- Search input, "Filters (N)" button and compact Sort menu, with pills in a horizontally scrollable strip.
- Filters open in a full-height sheet. Selections update the counts and "Show N scores" but apply only when that button is tapped.†
- "Reset" clears the sheet's selections. Closing the sheet discards unapplied changes.†

**Zero results**
- Repeat the query and active filters, and offer spelling/composer suggestions.
- Show one-click removal for each filter that would restore results, with the count. If no single removal helps, offer "Clear all filters".
- Fall back to popular editions matching the selected or searched instrumentation. If there is none, show popular editions overall.†

**Loading and errors**
- Keep previous results visible but marked as updating. On failure, show a retry without losing query or filters.
- Announce result-count changes to screen readers.

Before handoff, I'd check items 1–3 against your actual catalog data. If editions aren't tagged with a complete scoring and a grade, that is data cleanup to schedule alongside the engineering work.
