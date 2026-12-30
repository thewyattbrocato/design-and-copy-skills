## Faceted search behavior

**Definition used below:** a *facet* is a filter group (Capacity, Material), and an *option* is a value within it (250 mL, Borosilicate).

### 1. Combining selections

**Use OR within a facet and AND across facets.**

`(Capacity = 250 mL OR 500 mL) AND (Material = Borosilicate)`

- A facet with nothing checked applies no restriction.
- A keyword query or category is combined with the filters using AND.

*Why:* checking two sizes means "either is acceptable". Checking a material adds a requirement. With AND inside Capacity, a single-capacity beaker could never match both sizes.

### 2. Options with a count of 0

**Keep them visible but disabled, showing `(0)`.**

- A checked option always stays enabled so the buyer can uncheck it, even if its count becomes 0.
- Disabled options should be exposed as disabled to screen readers, not indicated by color alone.
- **Exception:** in long, sparse facets, hide unchecked zero-count options if they crowd out the available ones.

*Why:* a disabled option tells the buyer the value exists but doesn't fit the current selection. Hiding it can look like Alderbrook doesn't carry it, and leaving it clickable leads to an empty result page.

### 3. Default sort

**No. The default depends on whether there is a keyword query.**

| Context | Default sort |
|---|---|
| Keyword search ("beaker") | Relevance |
| Keyword search within a category | Relevance |
| Category browse, no query | Most popular |

- Always show the active sort by name.
- If the buyer chooses a sort, keep it while they add or remove filters.
- An exact SKU or part-number match ranks first under Relevance.

*Why:* a query gives the system something to rank against, while browsing a category does not. "Most popular" is our proposed browse default; the spec still needs to define it (for example, order lines over the past 90 days).

### 4. Count beside a sibling option

**Show the number of borosilicate 500 mL items, not zero.**

**Rule:** an option's count is the number of items matching that option, the query or category, and the selections in **all other facets**. Selections in its own facet are ignored.

Example with made-up numbers, with Borosilicate checked:

| State | 250 mL count | 500 mL count | Results |
|---|---|---|---|
| No capacity checked | 40 | 30 | All borosilicate items, all capacities |
| 250 mL checked | 40 | **30** | 40 |
| Both checked | 40 | 30 | 70 |

*Why:* because options in a facet are combined with OR, checking 500 mL adds items. A zero would wrongly disable it under rule 2.

The same rule applies to Material: with 250 mL checked, each material's count reflects 250 mL items, whether or not Borosilicate is already checked.

### Acceptance checks

- Checking a second option in the same facet never reduces the result total.
- Checking an option in a previously unused facet never increases it.
- Checking or unchecking an option does not change the counts of its siblings.

---

**One thing to confirm against your catalog:** the example assumes each SKU has one capacity. For kits or assortments with several, one SKU can count under several options, so sibling counts won't add up to the result total.
