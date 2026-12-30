**The spec is solid and the fundamentals are right, so keep the structure.** OR/AND logic, disjunctive counts, URL state, numbered pagination and zero-results recovery are all sound. The gaps are mostly rules engineering would otherwise have to guess.

## Gaps that matter most

1. **Editions of the same work will look identical.** Rows need editor or publisher, catalogue number and arrangement.
2. **Format and price can cross-match.** "Print + Free" must not match an edition with a free PDF and a paid print copy.
3. **Instrumentation is ambiguous.** "Violin" could mean solo violin or any ensemble containing one.
4. **A checked option can reach a zero count.** If it's then disabled, the user can't uncheck it.
5. **Removing one value from an OR group never restores results.** Zero-results recovery has to remove the whole group.

## Polished spec

† marks a default I chose that you should confirm.

**Search and autocomplete**
- Persistent top search bar, labeled "Search works, composers, instrumentation", with submit and clear (×) buttons. Clear empties the box only; results change on the next submit†.
- Suggestions start at 2 characters†, grouped as Works, Composers and Instrumentation, about 8 rows in total, then "See all results for [query]".
- A Work opens its edition, or a results list if it has several. A Composer or Instrumentation suggestion opens results for it. Enter with nothing highlighted submits the typed text.
- Matching handles spelling variants (Tchaikovsky/Chaikovsky), diacritics (Dvořák/Dvorak), catalogue numbers (K. 581/K581, BWV, Op.), nicknames ("Moonlight") and minor typos.
- Highlight the typed substring. For a variant match, highlight the matched name.
- Suggestions work by keyboard (arrows, Enter, Esc) and follow the ARIA combobox pattern.
- The submitted query stays editable. A new search clears filters and resets sort†.

**Facets and logic**
- Fixed left sidebar on desktop: Instrumentation, Difficulty (Grades 1–8, Ungraded†), Era, Format (PDF/Print) and Price. Changes apply immediately.
- OR within a group, AND across groups. Format and Price must match on the same purchasable version.
- Instrumentation means the edition's full scoring†: "Violin" is solo violin, while "Violin and piano" and "String quartet" are separate values. Long lists get a search-within box.
- An edition spanning several grades matches each of them†.
- Price values: Free and [price bands to be defined].
- Each option's count reflects the query and all *other* groups' selections. Unselected zero-count options are muted and disabled. Selected options always stay enabled.
- Removable pills and "Clear all" sit above the results, next to the total ("N scores").

**Sorting and pagination**
- Default to Relevance with a query and Most Popular without one. Other options: Difficulty (easiest first), Title (A–Z) and Price (low to high).
- Difficulty sorts by lowest grade, with Ungraded last. Title ignores leading articles and sorts numbers naturally (Op. 2 before Op. 10). Price uses the lowest price among versions matching the filters.
- Every sort has a stable tie-breaker, so items don't repeat or vanish between pages.
- 24 per page, numbered. Query, filters, sort and page are all in the URL.
- Changing query, filters or sort returns to page 1. Back restores the previous view and scroll position. An out-of-range page goes to the last valid page.

**Result items**
- One result per edition†, in rows.
- Each shows title, catalogue number, composer, instrumentation/arrangement, editor or publisher, grade, format badges, price and the preview-pages line.
- If formats differ in price, show "From [price]", or "Free PDF · Print [price]".

**Mobile (below 768px)**
- Top bar: search with a visible submit button, "Filters (N)" (N = selected values) and Sort.
- Filters opens a full-height sheet. Counts update as options are toggled, and results update on "Show N scores".
- Closing the sheet or pressing Back discards unapplied changes†. "Reset" clears the sheet's selections and takes effect on apply.
- Active pills sit in a horizontally scrollable strip.

**Zero results**
- Repeat the query and active filters, and offer spelling and composer suggestions.
- Offer removal of each active filter *group*, with the resulting count. Show only removals that return results, and always offer "Clear all".
- Below that, show popular editions under a heading that says they don't match the search. Use the closest instrumentation, or overall popular if none can be inferred†.

**Loading and errors**
- While updating, keep the current results visible with a loading indicator, and ignore out-of-order responses.
- On failure, keep the query and filters and offer Retry. Never show the zero-results screen for an error.
- Announce result-count changes to screen readers.

Before handoff, check that your catalog data has structured scoring, grade, catalogue number, editor and per-format price. Missing fields would affect the schedule more than anything in the UI.
