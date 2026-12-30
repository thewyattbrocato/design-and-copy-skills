**It's solid, and the fundamentals are right.** OR within facets and AND across them, disjunctive counts, URL-synced state and recoverable zero results can all stay. The gaps are mostly places where engineering would have to guess. The additions below are ready to paste; the specific values are my proposed defaults, so change any that don't match your catalog.

**Resolve these first, since they can affect the data model**
- **Instrumentation matching:** Filters match the scoring of the whole edition, so "Violin" means solo violin, and "Violin + Piano" is a separate option. An edition with alternative scorings (e.g. violin or flute) matches each.
- **Work vs. edition:** Each result is one edition and shows an edition/editor/arranger label, so two editions of one work are distinguishable. A Work suggestion opens results listing all its editions.
- **Price:** PDF and Print may be priced differently. Rows show "From $X" when they differ. Price filtering and sorting use the lowest price among the selected formats, or among all formats if none is selected. Price options are Free plus defined, non-overlapping ranges (*you need to set these*).

**Search & autocomplete**
- Matching ignores case and diacritics, and covers catalog numbers (Op., BWV, K., with or without spaces and periods), nicknames ("Moonlight") and alternate-language titles.
- Suggestions start at 2 characters and are fully keyboard-operable (arrows, Enter, Esc). Stale responses are discarded.
- Enter with nothing highlighted submits the typed text. A new query keeps active filters and returns to page 1. The × clears the query only.

**Facets**
- Each option's count applies the query and all *other* facet groups, ignoring selections within its own group.
- A selected option is never disabled, even at 0, so it can always be unchecked.
- Ungraded or unknown-era editions appear in unfiltered results but match no option in that facet.
- The sidebar scrolls independently; long Instrumentation lists get "Show more".

**Sorting & pagination**
- Most Popular is selectable with or without a query (*define it, e.g. downloads plus sales over 90 days*). Relevance appears only with a query.
- All sorts have a stable tie-breaker (title, then ID). Title sort ignores leading articles. Ungraded editions sort last under Difficulty.
- Changing query, filters or sort resets to page 1 and adds a history entry. Back restores scroll position. An out-of-range page goes to the last valid page.

**Result items**
- "Preview-pages indicator" means "Preview: N pages" or "No preview" (*confirm this is what you meant*).

**Mobile**
- Changes in the sheet update the count but apply only on "Show N scores". Closing or device Back discards them.
- "Reset" clears filters, not the query or sort. At N = 0 the button is disabled and reads "No matching scores".

**Zero results**
- Show only removals that restore at least one score. If no single removal does, offer "Clear all".
- If the query matches nothing even without filters, lead with spelling suggestions.
- "Closest instrumentation" means exact scoring, then same instrument family, then overall popular.

**Add a short section: states and accessibility**
- Show loading and error states (with retry), keeping the query and filters intact.
- Announce result-count changes to screen readers. The filter sheet traps focus and returns it on close.
- Set a response-time target (e.g. suggestions under 200 ms and results under 1 s, at the 95th percentile).

With the price ranges and popularity definition filled in, I'd be comfortable handing this to engineering.
