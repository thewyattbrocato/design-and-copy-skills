The AND logic is an outright bug. The other four problems make buyers work too hard to find a bike that fits.

## Fix order

| # | Fix | Why here | Rough size |
|---|---|---|---|
| 1 | Filter logic | Valid searches return nothing | Small |
| 2 | Listing cards | Every visitor sees them, and they can't judge fit | Medium, depends on data |
| 3 | Active-filter bar | Cheap, and makes filtering recoverable | Small |
| 4 | Sidebar | Larger redesign that builds on 1 and 3 | Medium to large |
| 5 | Infinite scroll | Real, but hurts mostly engaged browsers | Small to medium |

This order is judgment, not measurement. If "bounce" means leaving without interacting, the AND bug probably isn't driving much of it, and the cards are the likelier cause. Fix it first anyway, because it's broken and cheap.

## How each should work

**1. Filter logic.** Use OR within a group and AND across groups: (Surly OR All-City) AND (54cm OR 56cm). The exception is feature checklists such as "rack mounts" and "fender mounts", where buyers usually want both. Never leave a blank results page; say which filter to remove and how many bikes that would restore.

**2. Listing cards.**

```
[ photo ]
2021 Surly Cross-Check                $950
56 cm · 700c · Gravel/CX
Very good · Portland, OR
```

- Build the title from structured year, brand and model, not the seller's headline.
- Make the whole card a link and move "Message seller" to the listing page.
- **Check field coverage first.** If size or condition is often missing or free text, require it for new listings and backfill old ones. Show "Size not listed" rather than hiding the gap.
- Normalize sizing so that cm and S/M/L listings both match a size filter.

**3. Active-filter bar.** Put it above the results: `312 bikes · [Surly ×] [All-City ×] [56 cm ×] Clear all`. Keep it visible on scroll, and store filter state in the URL so that Back, refresh and sharing work.

**4. Sidebar.**
- Open about five groups by default: Size, Category, Price, Brand, and Condition or Location. Check this list against your filter usage logs.
- Collapse the rest under "More filters", and show component filters only where they're relevant.
- Add counts beside options. Calculate each group's counts with the *other* groups applied but not its own, so checking Surly doesn't zero out All-City.
- Grey out zero-count options rather than removing them, so the list doesn't jump around.
- Add a rider-height helper for buyers who don't know their frame size.

**5. Browsing.** Replace infinite scroll with 48 listings and a "Load more" button, labeled "Showing 48 of 312". Keep the loaded position in the URL and restore scroll when someone returns from a listing. This makes the footer reachable, but also put a short buyer-protection line near the top of results, since trust information shouldn't live only in a footer.

## Measuring it

Before shipping, record a baseline for:
- bounce rate
- zero-result rate
- click-through from results to a listing
- messages sent per search session

Watch the last one closely when you remove the card button. Messages may drop in raw clicks but improve in quality, and you want to be able to tell.

With about 3,400 listings, narrow combinations will run out of stock quickly even with correct logic. A "save this search and get alerts" option on sparse results is a worthwhile follow-up.
