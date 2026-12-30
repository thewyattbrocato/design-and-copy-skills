**It's solid, and the fundamentals don't need rework.** The OR/AND logic, disjunctive counts, URL state and zero-result recovery are the right calls. The gaps are mostly specific to sheet music: edition identity, instrumentation matching, per-format pricing and grading limits.

Here is a tightened version. **◆ marks a default I proposed**, so confirm those against your data before handoff.

---

### Fermata Archive: Catalog Search & Filtering

**Search & autocomplete**
- Persistent top search bar. The clear (×) button clears the query and keeps filters ◆.
- Grouped suggestions (Works, Composers, Instrumentation) with the matched substring highlighted, plus "See all results for [query]". Start at 2 characters, up to 5 per group ◆.
- Selecting a Work opens it (or its edition list). Selecting a Composer applies a removable composer pill. Selecting an Instrumentation applies that facet ◆.
- Matching handles composer spelling variants (Tchaikovsky/Chaikovsky), diacritics (Dvořák/Dvorak), catalogue numbers (BWV, K., Op., with flexible spacing and punctuation) and alternate titles ("Moonlight Sonata").
- The submitted query stays editable.

**Facets & logic**
- Fixed left sidebar on desktop: Instrumentation, Difficulty, Era, Format, Price.
- OR within a facet, AND across facets.
- Each option's count reflects the query and all *other* facets, ignoring selections in its own.
- Zero-count options stay visible, muted and disabled. **Selected options always stay enabled**, even at zero.
- **Instrumentation** matches the full scoring, so "Violin" means solo violin, not violin and piano ◆.
- **Difficulty:** Grades 1–8, plus "Advanced (above 8)" and "Ungraded" ◆.
- **Price:** Free, under $10, $10–20, over $20 ◆. When formats are priced differently, filtering, sorting and display use the lowest price among the selected formats, or among all formats if none is selected ◆.
- Active filters show as removable pills with "Clear all", which keeps the query.

**Sorting & pagination**
- Keyword searches default to Relevance. Browsing defaults to Most Popular (trailing 90 days of downloads and purchases ◆). Relevance is hidden when there's no query.
- Other options: Difficulty (easiest first, Ungraded last), Title (A–Z, ignoring leading articles), Price (low to high, Free first).
- All sorts use a stable tie-breaker (title, then edition ID) so items don't repeat or vanish between pages.
- 24 per page, numbered. Query, filters, sort and page sync to the URL.
- Changing query, filters or sort returns to page 1. An out-of-range page shows the last valid page.
- Back restores the previous view and scroll position.

**Result items**
- One result per edition ◆: work title, composer, **editor/publisher or arranger**, instrumentation, grade, format badges, price (or Free), and preview availability ("Preview: 3 of 24 pages").

**Mobile (below 768px)**
- Top bar: search input, "Filters (N)", compact Sort menu.
- Filters opens a full-height sheet with sticky "Show N scores" and "Reset". N and facet counts update live, but results change only on "Show". Closing the sheet discards changes ◆.
- Reset clears filters in the sheet and keeps the query.
- Active pills sit in a horizontally scrollable strip.

**Zero results**
- Repeat the query and filters, and suggest spellings or composers.
- Offer one-click removal of each filter with the number of scores it restores. Hide removals that restore nothing. If none helps, offer "Clear all".
- Show popular editions in the closest instrumentation (same instrument family ◆, otherwise overall popular), clearly labeled as not matching the search.

**States & accessibility**
- Define loading and error states. Errors keep the query and filters and offer Retry.
- Autocomplete and filter sheet are fully keyboard and screen-reader operable. Result-count changes are announced.

---

**Check these first, since they can affect the data model:**
1. Do your records distinguish a *work* from its *editions*? If popular works have many editions, you may want results grouped by work.
2. Is instrumentation structured data or free text?
3. Is price stored per format, and are grades filled in consistently?
