## Faceted search behavior

### 1. Combining selections: OR within a facet, AND across facets

Capacity 250 mL + 500 mL and Material Borosilicate returns:

> (250 mL **OR** 500 mL) **AND** Borosilicate

A second option in the same facet broadens the results, and a selection in another facet narrows them. A keyword query or category is ANDed with all facet selections.

*Exception:* for attributes where one product can have several values and buyers need all of them (e.g., certifications or compatible features), AND within the facet may be right. Mark any such facet explicitly in the facet configuration. OR is the default.

### 2. Zero-count options: visible but disabled

- If selected filters reduce an option to 0, **keep it in place, greyed out, showing (0), and not clickable**. Buyers can see that the option exists but doesn't fit their current selections, and the list doesn't jump around.
- If an option has no products at all in the current category or keyword result set, before any facet filters, **hide it**. This keeps irrelevant values out of the list.
- **A checked option is never disabled or hidden**, even if it shows 0. The buyer must always be able to uncheck it.
- Disabled state must be conveyed to screen readers, not by color alone.

### 3. Default sort: different for search and browse

| Context | Default sort |
|---|---|
| Keyword search ("beaker") | **Relevance**, with exact SKU or part-number matches first |
| Category browse (Labware > Beakers) | **Popularity** (e.g., trailing 90-day orders), with any merchandiser pins first |

Without a query there is nothing to measure relevance against, so browse needs its own ordering. If the buyer chooses a sort such as price or capacity, keep it while they change filters. Use a stable tie-breaker such as SKU so items don't shuffle between pages.

### 4. Sibling counts: show the real count, not zero

With 250 mL checked, the number beside 500 mL is **the count of 500 mL borosilicate items**, assuming Borosilicate is also selected.

**Rule:** each facet's counts apply the query, category and all *other* facets' selections, but **ignore that facet's own selections**.

For example, with illustrative numbers, Borosilicate checked, 40 items at 250 mL and 25 at 500 mL:

| State | Results | 250 mL shows | 500 mL shows |
|---|---|---|---|
| 250 mL checked | 40 | 40 | 25 |
| Both checked | 65 | 40 | 25 |

Showing 0 would wrongly suggest that checking 500 mL adds nothing, and under rule 2 it would disable the option, making multi-select impossible.

Material counts follow the same rule: they apply the Capacity selections and ignore the Material selection.

For facets using the AND exception in rule 1, counts *do* include that facet's own selections.

### Acceptance checks
1. Checking a second Capacity value never reduces the number of results.
2. Checking a Capacity value doesn't change the counts of other Capacity values.
3. An unchecked option showing (0) can't be clicked.
4. A checked option can always be unchecked.
5. Clearing the keyword while staying in a category switches the default sort to popularity, unless the buyer has chosen a sort.
