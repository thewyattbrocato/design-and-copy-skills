All five are real problems, but they aren't equal. The AND logic is an outright bug. The rest make it harder to compare bikes or keep your place. I'm assuming buyers mostly browse and compare, and that size, category, condition and location are stored as structured fields.

## Fix order

| # | Problem | Why here |
|---|---|---|
| 1 | AND within a filter group | Valid choices return nothing |
| 2 | Cards missing key facts | Buyers can't judge a bike without clicking in |
| 3 | No active-filter bar | Cheap to fix, and makes filtering reversible |
| 4 | 19 open groups, no counts | Correct counts depend on fix 1 |
| 5 | Infinite scroll | Real, but it hurts later in a session |

## How each should work

**1. Filter logic.** Use OR within a group and AND across groups: `(Surly OR All-City) AND 54cm`. The exception is any "must have all of these" group, such as rack mounts plus fender mounts.

Add a zero-results state at the same time: "Remove '54cm' → 12 bikes", plus **Clear all**.

**2. Cards.** Lead with structured facts instead of the seller's headline:

```
[photo]
$850
Surly Cross-Check · 2021
54cm · 700c · Gravel
Good condition · Portland, OR
```

Make the whole card open the listing, and move **Message seller** to the listing page, where the buyer has the details. If year or model exist only in free text, make them structured fields in the listing form. Check how often each field is blank among your ~3,400 listings before relying on it.

**3. Active filters.** Put this above the results:

`42 bikes · [Surly ×] [All-City ×] [54cm ×] · Clear all   Sort: Newest`

Keep filter and scroll state in the URL so Back restores it.

**4. Sidebar.**
- **Open by default:** category, frame size, price, brand, condition and location. Confirm that order against your filter-usage data.
- **Collapsed under "More filters":** everything else. Show parts filters such as valve type only if people use them and sellers fill them in.
- **Counts:** calculate each group's counts with the *other* groups' filters applied, but not its own. Otherwise, checking Surly shows All-City as 0.
- **Long lists:** show the top 5–7 values, then "+ N more" with a search box for brands.
- **Frame size:** don't mix 54cm and "M" in one flat list. Group by category, and consider a rider-height filter if you can map sizes reliably.

**5. Paging.** Replace infinite scroll with **Load more** and "Showing 24 of 186". The footer becomes reachable, and Back should return buyers to the same card. Also put a short buyer-protection and shipping line near the top of results and on listing pages, since it shouldn't depend on reaching the footer.

## Before you ship

I can't tell from this description that these cause the bounce rate. Record the current numbers first:
- bounce rate on search and browse
- share of filter combinations returning zero
- click-through to listings
- messages sent per search session

Watch messages in particular. Better cards may reduce listing clicks by screening out wrong sizes, and removing the card button changes where messages start.
