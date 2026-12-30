The biggest defect is the filter logic, which gives wrong answers. The likeliest source of bounce is the cards, which don't tell a buyer whether a bike fits. That link is my inference from your description, not from analytics. I'm also assuming size, wheel size, category, condition and location are stored as structured fields, since they appear on the listing page.

## Fix order

| # | Fix | Why here |
|---|---|---|
| 1 | OR/AND filter logic | Choosing two brands returns nothing, so the site looks empty |
| 2 | Card content | Every visitor sees it, including those who never filter |
| 3 | Applied-filter bar and zero-results recovery | Cheap, and lets people back out of a narrow search |
| 4 | Counts and sidebar restructure | Prevents dead ends, but needs more backend and design work |
| 5 | Replace infinite scroll | Real, but probably matters least for bounce |

## 1. Filter logic

Use **OR within a group and AND across groups**: `(Surly OR All-City) AND (54 cm OR 56 cm)`.

The exception is requirement-style options. Someone checking "rack mounts" and "fender mounts" probably wants both, so keep those as AND.

Normalize frame size too. If sellers enter "54cm", "21in" and "M" for comparable bikes, correct OR logic will still miss listings.

## 2. Listing cards

```
[ photo ]
$850
2021 Surly Cross-Check
56 cm · 700c
Gravel · Good condition
Portland, OR
```

- **Title:** build it from year, brand and model, if you have those fields. The seller's headline moves to the listing page.
- **Click target:** make the whole card open the listing. Move "Message seller" there, where the buyer has enough information to use it.
- **Missing data:** show "Size not listed" instead of hiding the line, and require size on new listings.

## 3. Applied filters and zero results

Above the grid:

```
42 bikes   [Surly ×] [All-City ×] [56 cm ×]  Clear all      Sort: Newest
```

When nothing matches, say which removal helps: "Remove '56 cm' to see 14 bikes." Default to newest for browsing and relevance for keyword searches.

## 4. Sidebar

- **Open by default:** Category, Frame size, Price, Brand, Condition, Location/distance and Wheel size.
- **Everything else:** put it under "More filters". Show component filters such as valve type only if people use them, or where the category makes them relevant.
- **Long lists:** show the top 5–7 options, then "+ N more" with a search box for brands.
- **Counts:** show one beside every option. Calculate each group's counts using all *other* groups' filters, not its own. Otherwise, checking Surly makes All-City read 0.
- **Zero-count options:** dim and disable them.

## 5. Paging

Use a **Load more** button with "Showing 48 of 312". Keep filters, sort and loaded position in the URL or history state, so Back from a listing returns to the same spot. This also makes the footer reachable. Put a short shipping and buyer protection line on listing pages as well, since buyers shouldn't have to find the footer for that.

## Measuring it

Before shipping, record bounce rate, the share of filtered searches returning zero, and clicks from results to listings. Release the logic fix and the card change separately if you can, so you can tell which one moved the numbers. Check your filter logs too: they should decide which groups stay open, in place of my list above.
