## Faceted search behavior

**Assumption:** each sellable SKU has one capacity and one material. All numbers below are made-up examples.

### 1. Combining selections

**Use OR within a facet and AND across facets.**

`(Capacity = 250 mL OR 500 mL) AND (Material = Borosilicate)`

A buyer who checks two sizes will accept either one, but still wants borosilicate. ANDing the two sizes would return nothing. A keyword query or category is ANDed with all of this.

If results group several SKUs into one product card, **a single SKU must satisfy all the filters**. A product with a 250 mL soda-lime variant and a 500 mL borosilicate variant must not match "250 mL + Borosilicate".

### 2. Options whose count drops to 0

**Keep them visible but disabled, showing (0).**

- This tells the buyer the option exists but isn't available with their current filters. Hiding it makes the list shift and look incomplete, and leaving it clickable leads to an empty results page.
- **A checked option is never disabled or hidden**, even at (0), so the buyer can always uncheck it.
- Hide values that don't occur anywhere in the current category or search, before any filters are applied.
- In long, sparse facets with dozens of values, zero-count options may be moved behind "Show more".
- Disabled options should remain readable by screen readers, with the reason available ("No matches with current filters").

### 3. Default sort: search vs. browse

**No, they should differ.**

| Context | Default sort | Reason |
|---|---|---|
| Keyword search ("beaker") | Relevance, with exact SKU or part-number matches first | The query says what the buyer is looking for |
| Category browse (Labware > Beakers) | Most popular (e.g. by order frequency) or a merchandised order | There is no query to measure relevance against |

- Always show the active sort by name.
- A sort the buyer chooses stays in place while they change filters.
- A new keyword search resets to Relevance. Clearing the query returns to the browse default.
- Break ties consistently (e.g. by SKU) so items don't move between page loads.

### 4. Counts inside a facet that already has a selection

**Show the number of borosilicate 500 mL items, not zero.**

**Rule:** each option's count applies the query, category and all **other** facets' selections, but **ignores selections in its own facet**.

With Borosilicate checked:

| Capacity option | Before checking 250 mL | After checking 250 mL |
|---|---|---|
| 250 mL | (40) | ☑ (40) |
| 500 mL | (55) | (55) |
| 1000 mL | (0), disabled | (0), disabled |
| **Total results** | all borosilicate items | **40** |

Checking 500 mL as well brings the total to **95**. Showing zero next to 500 mL would wrongly tell the buyer that adding it gets them nothing.

The Material counts *do* reflect the capacity selection, because Capacity is a different facet.

### Acceptance checks
- [ ] 250 mL + 500 mL + Borosilicate returns only borosilicate items in either size.
- [ ] Checking 250 mL leaves the other Capacity counts unchanged.
- [ ] Checking 250 mL updates the Material counts.
- [ ] A checked option can always be unchecked.
- [ ] "beaker" defaults to Relevance, and Labware > Beakers defaults to the browse sort.

---

**To confirm before sign-off:** whether counts and result totals refer to SKUs or grouped product cards (they must use the same unit), and whether any items, such as assorted-size packs, have more than one capacity.
