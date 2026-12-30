**The spec is solid, and I wouldn't restructure it.** OR/AND logic, disjunctive counts, removable pills, numbered pagination with URL state, the mobile sheet and zero-results recovery are all the right calls. The gaps are mostly rules engineering would otherwise have to guess, especially ones specific to sheet music.

## Settle before handoff

The wording below is my proposed default, ready to paste in. Check it against your data model.

1. **Instrumentation matching:** "Instrumentation means the edition's full scoring, not any instrument it contains. 'Violin' means solo violin; 'Violin + Piano' is its own value."
2. **Price with two formats:** "Price filtering and sorting use the lowest price among the selected formats, or among all formats if none is selected. Cards show 'From $X' when prices differ. 'Free' means at least one eligible format costs nothing." Also list the actual price options, such as Free or price bands.
3. **Telling editions apart:** add editor or arranger and publisher to each result. Otherwise, several editions of the same work can look identical.
4. **Ungraded or multi-movement works:** "Ungraded editions show 'Not graded', are excluded when a Difficulty filter is active, and sort last by difficulty. Editions spanning several grades match each of them and sort by the lowest."
5. **Catalog numbers and diacritics:** "Search matches opus and catalog numbers regardless of punctuation or spacing (Op. 64, op64, BWV 1007, K. 545), and ignores diacritics (Dvorak finds Dvořák). Spelling variants apply to results as well as suggestions."

## Tighten

- **Search entry:** "Enter or a visible search button submits. Choosing a Work opens its results or detail page; choosing a Composer or Instrumentation applies it as a removable filter. Show at most 8 suggestions plus 'See all'. Suggestions are fully keyboard-operable. On empty focus, show recent and popular searches."
- **Zero counts:** "A selected option is never disabled, even at 0, so it can always be removed."
- **State changes:** "Changing the query, filters or sort returns to page 1. Each applied change adds one history entry. Back restores scroll position. An out-of-range page goes to the last valid page."
- **Sort:** "A sort the user picks persists across filter changes. Relevance is offered only with a query. All sorts use a stable tie-breaker so items don't repeat or vanish between pages."
- **Mobile sheet:** "Selections are staged until 'Show N scores'; closing the sheet discards them. 'Reset' clears staged filters but keeps the query." I'd also rename it "Clear all" to match desktop.
- **Zero results:** "If removing any single filter still gives 0, offer 'Clear all filters'. Label fallback editions as not matching the search. If no instrumentation can be inferred, show popular editions overall."
- **Preview indicator:** define the exact text, such as "3 preview pages" or "No preview".
- **Loading and errors:** "Keep current results visible while updating. On failure, keep the query and filters and offer Retry. Announce result-count changes to screen readers."

Item 1 is the one I'd confirm first, because it affects how editions are tagged as well as how search works. If musicians expect "Violin" to include duets and quartets, you need a separate "includes instrument" rule.
