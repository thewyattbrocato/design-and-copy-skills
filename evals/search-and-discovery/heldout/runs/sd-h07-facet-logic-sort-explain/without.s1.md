## Faceted search behavior

### 1. Combining selections: OR within a facet, AND across facets

Capacity (250 mL, 500 mL) + Material (Borosilicate) means:

`(Capacity = 250 mL OR 500 mL) AND Material = Borosilicate`

A buyer checking two capacities is saying either is acceptable. An item usually has only one capacity, so AND would return nothing. Checking a material is a further requirement, so it narrows the results.

**Exception:** for attributes where one item can have several values (e.g. Features: graduated, autoclavable), buyers may expect AND. Use OR by default, and list any AND facets explicitly in the facet configuration.

### 2. Zero-count options: visible but disabled

- Show the option greyed out with "(0)", and make it non-clickable.
- **A checked option is never disabled or hidden**, even at 0, so the buyer can always uncheck it.
- Keep options in a stable order, so they don't jump around as filters change.
- The disabled state must be conveyed to screen readers, not by color alone.

Hiding makes buyers wonder whether we carry that option at all. Leaving it clickable leads to an empty results page.

### 3. Default sort: different for search and browse

| Context | Default sort |
|---|---|
| Keyword search ("beaker") | Relevance, with exact SKU or part-number matches first |
| Category browse (Labware > Beakers) | Popularity (e.g. units ordered over the last 90 days), with optional merchandiser pins |

A search has a query to rank against; a category page doesn't. Both need a stable tie-breaker (such as SKU) so pagination doesn't shuffle. If the buyer picks a sort, such as price, keep it when they change filters.

### 4. Sibling counts: show the borosilicate 500 mL count, not zero

**Rule:** count each facet's options using the search query, category and all *other* facets' selections, but **ignoring that facet's own selections**.

Example with Borosilicate and 250 mL checked, using made-up numbers:

| Capacity option | Count shown | Results if checked or kept |
|---|---|---|
| ☑ 250 mL | (40) | 40 |
| ☐ 500 mL | (25) | checking it gives 40 + 25 = 65 |

Showing 0 would tell the buyer that adding 500 mL gets them nothing, which is false under rule 1. Combined with rule 2, it would also disable the option and make multi-select impossible.

For OR facets, the count means "matching items with this value", not the new result total. For any AND facet from rule 1, apply that facet's own selections when counting.

---

### One decision still needed: what is a "result"?

This isn't one of your four questions, but it affects all the counts. Is each of the ~18,000 SKUs its own result, or are sizes grouped under a parent product ("Griffin Beaker, 6 sizes")?

I recommend settling this before build. If results are grouped, counts should be of parent products, and a single variant must satisfy all the filters together. Otherwise a product could match "500 mL + Borosilicate" using a 500 mL plastic variant and a 250 mL borosilicate one.
