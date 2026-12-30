## Faceted search behavior

**1. Combining selections: OR within a facet, AND across facets.**
Capacity 250 mL and 500 mL, plus Material Borosilicate, means:

> (250 mL **OR** 500 mL) **AND** Borosilicate

Checking another option in the same facet widens the results, and filtering on another facet narrows them. Using AND within Capacity would return nothing for a beaker that has only one capacity.

**2. Options with a count of 0: keep them visible but disabled.**
Show them dimmed with "(0)", not clickable, and in their usual position. Buyers can see that the size or material exists but doesn't fit their current filters, and nobody can click into an empty result set.

- **A checked option is never disabled**, even if its count falls to 0. The buyer must be able to uncheck it.
- **Long, sparse facets:** if a facet has dozens of options and the zeros bury the valid ones, hide the unchecked zeros in that facet only.

**3. Default sort: no, keyword search and category browsing differ.**

| Context | Default sort |
|---|---|
| Keyword search ("beaker") | **Relevance** |
| Category browse (Labware > Beakers), no query | **Most popular**, or a merchandiser-curated order if sales data isn't reliable |

A query gives the system something to rank against, while a category page has no query to be relevant to. Always show the active sort by name. If the buyer picks a sort, such as price low to high, keep their choice as they add or remove filters.

**4. Sibling counts: show the number of borosilicate 500 mL items, not zero.**
**Each facet's counts apply the search query, category and all other facets, but ignore selections within that same facet.**

Illustrative numbers, with Borosilicate and 250 mL checked:

| Capacity option | Shown | Meaning |
|---|---|---|
| ☑ 250 mL | (42) | borosilicate 250 mL items |
| ☐ 500 mL | (31) | borosilicate 500 mL items |

Checking 500 mL then takes the results from 42 to 73. A count of 0 would wrongly tell the buyer that adding 500 mL gets them nothing, and under rule 2 would disable the option.

The Material counts, meanwhile, *do* apply the Capacity selection (250 mL OR 500 mL).

---

*Assumption:* each SKU has a single capacity. For attributes where one SKU can have several values (e.g. a multi-size set), the rules still hold, but sibling counts can overlap, so they won't simply add up to the new total.
