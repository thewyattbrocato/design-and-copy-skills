All five are real problems, but they differ in kind. The brand filter is **returning wrong answers**, the cards **withhold the information people choose a bike by**, and the other three add friction.

## Fix order

| # | Fix | Why here | Likely effort |
|---|---|---|---|
| 1 | AND/OR filter logic | Correctness bug that tells buyers you have no inventory | Small |
| 2 | Listing cards | Every visitor sees them, including those who never filter | Medium, larger if data is missing |
| 3 | Active-filter bar | Cheap, and makes filtering recoverable | Small |
| 4 | Match counts | Prevents dead ends | Medium |
| 5 | Sidebar restructure | Counts and chips should exist first | Medium |
| 6 | Infinite scroll | Real, but hurts people who are already browsing | Small to medium |

## How each should work

**1. Filter logic.** Use OR within a group and AND across groups: (Surly OR All-City) AND (54cm OR 56cm). Check every group, not just Brand. The exception is any group listing must-have features (say, rack mounts and disc brakes), where AND is reasonable if the label says so.

**2. Cards.**
- **Title:** generate it from structured data (year, brand, model). Drop the seller headline or make it secondary.
- **Details:** show price, frame size, category, condition and location, plus whether it ships or is pickup only. Wheel size can be in a smaller line.
- **Action:** make the whole card open the listing, and move "Message seller" to the detail page. Few buyers should be messaging before they know the size. Check the button's current usage first.

Before designing this, **check how often those fields are filled in**. If many listings lack frame size or model, you also need required fields in the sell form and a backfill for existing listings.

**3. Active-filter bar.** Put it above the results and keep it visible on scroll: result count, one removable chip per selection, and "Clear all". Store filter state in the URL so Back, refresh and sharing work. If a combination returns nothing, say which filter to remove to get results.

**4. Match counts.** Calculate each group's counts with all *other* groups applied, but not its own. Otherwise checking Surly makes All-City show 0. Grey out zero-match options rather than hiding them, so the list doesn't jump around, and keep checked ones removable.

**5. Sidebar.**
- Expand only about five or six groups: category, frame size, price, brand, condition and location/shipping.
- Collapse the rest, showing a selected count on any with active choices.
- Show component filters such as valve type, bar tape color and pedal threading only under "More filters", or drop those that logs show are rarely used.
- Add search within Brand.
- Handle frame size by category, since road bikes in cm and mountain bikes in S–XL don't mix well. A rider-height helper would be useful.

**6. Scrolling.** Replace infinite scroll with a "Load more" button, 24–48 listings at a time, labeled "Showing 48 of 312". This makes the footer reachable. Returning from a listing must restore both the loaded batches and the scroll position. Also surface buyer protection and shipping in a short line near the results, since trust matters for used bikes and it shouldn't live only in the footer.

## Check that it's working

The ordering rests on your description, not on data showing why people bounce. Before shipping, record a baseline for:
- bounce rate, split by landing page and traffic source
- share of searches returning zero results
- click-through from results to listings
- messages sent per search session

Ship the logic fix right away without an A/B test. For cards, test if you have the traffic, and judge by messages sent as well as clicks: richer cards may *reduce* clicks because buyers can rule out wrong sizes without opening them.
