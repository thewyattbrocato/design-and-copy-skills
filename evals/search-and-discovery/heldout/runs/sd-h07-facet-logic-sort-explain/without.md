## Faceted search behaviors

### 1. Combining selections
**OR within a facet, AND across facets.**

Capacity = 250 mL, 500 mL and Material = Borosilicate returns:

`(250 mL OR 500 mL) AND Borosilicate`

A buyer checking two capacities will accept either. Requiring both would return nothing, since a beaker has one capacity. Checking a material narrows the set.

### 2. Options that drop to zero
**Keep them visible but disabled, showing (0).**

- Hiding them makes the list shift as buyers click, and leaves them unsure whether we carry that option at all.
- Keeping them clickable leads to an empty results page.
- **A checked option is never disabled**, even at zero, so the buyer can always uncheck it.
- In long lists, disabled options may sit behind "Show more".
- Hide a whole facet only when it doesn't apply to the category (e.g., Glove Size under Beakers).

### 3. Default sort: keyword search vs. category browse
**They should differ.**

| Context | Default sort |
|---|---|
| Keyword search ("beaker") | Relevance |
| Category browse (Labware > Beakers) | A category-defined order; we propose best-selling first |

With no query there is nothing to measure relevance against. A keyword search states intent, so the closest matches should come first.

If the buyer chooses a sort (e.g., price, low to high), keep it through filter changes.

### 4. Sibling counts in a multi-select facet
**Show the number of borosilicate 500 mL items, not zero.**

**Rule:** calculate a facet's counts using the keyword, category and all *other* facets' selections, but ignoring selections within that same facet.

Example with illustrative numbers, with Borosilicate checked:

| State | 250 mL | 500 mL | Results |
|---|---|---|---|
| No capacity checked | (40) | (30) | All borosilicate items in the current category or search |
| 250 mL checked | (40) | (30) | 40 |
| Both checked | (40) | (30) | 70 |

The 30 tells the buyer what checking 500 mL will add. Showing zero would wrongly suggest there are none, and under rule 2 would disable the option, making multi-select impossible.

The same calculation decides which options are disabled under rule 2.

---

### To confirm before sign-off
These are not part of the four decisions, but they affect them:

- **Multi-value attributes:** for something like Certifications, a buyer may want items meeting *all* checked values. OR is the default; list any AND facets explicitly. For OR facets where one item can have several values, counts overlap and won't add up to the result total.
- **Product variants:** if results group sizes under one product listing, all filters must match the *same SKU*. Otherwise a product with a borosilicate 1 L variant and a plastic 250 mL variant would wrongly match "Borosilicate + 250 mL". Also decide whether counts refer to listings or SKUs.
