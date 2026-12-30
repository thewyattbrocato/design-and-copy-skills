The core problem is that **buyers can't narrow 3,400 bikes down to ones that might fit them, or judge results without clicking into each one.** One item is an outright bug, and the rest are design gaps.

## Fix order

| Order | Fix | Why here |
|---|---|---|
| 1 | Filter logic | It returns wrong answers |
| 2 | Listing cards | Affects every visitor, including those who never filter |
| 3 | Active-filter bar | Cheap, and can ship with #1 |
| 4 | Sidebar and counts | Counts are only correct once #1 is done |
| 5 | Infinite scroll | Real, but hurts buyers later in the visit |

Before starting #2, check how many listings have size, wheel size, category, condition and location as structured fields. If they're buried in free text, start backfilling and making them required for new listings now, because #2 and #4 depend on it.

## How each should work

**1. Filter logic:** OR within a group, AND across groups. "Surly or All-City" AND "56 cm" is what a buyer means. The exception is any group listing features a bike can have several of (rack mounts, fender mounts), where AND is reasonable.

**2. Cards:**
- **Title:** year, brand and model from structured fields, replacing the seller headline
- **Price**
- **Fit:** frame size and wheel size
- **Type:** category and condition
- **Logistics:** location, and whether it ships or is pickup only

Make the whole card open the listing. Replace "Message seller" with a small "Save" and move messaging to the listing page, where buyers have enough information to ask.

**3. Active-filter bar:** Put it above the results and keep it visible on scroll. Show one removable chip per value, a "Clear all", and the result count. Store filters in the URL so Back and shared links work. If a combination returns nothing, say which filter to remove to get results.

**4. Sidebar:**
- **Open by default:** category, frame size, price, location/shipping, brand (with type-ahead) and condition.
- **Collapsed:** wheel size and the rest, with component filters grouped under "Components". Use filter analytics to decide which to delete.
- **Counts:** calculate each group's counts with all *other* groups applied, but not its own. Otherwise, checking Surly makes All-City show 0.
- **Empty options:** grey them out, but always let a checked option be unchecked.
- **Frame size:** normalize it. Road bikes in cm, mountain bikes in inches and S/M/L make a raw list unusable. A "rider height" filter would help buyers who don't know their size.

**5. Browsing:** Use numbered pages of about 48, with "49–96 of 312". This restores a sense of position and makes the footer reachable. Back from a listing should return to the same spot. Also show buyer protection and shipping information near the top of results or on listing pages, since trust matters for used bikes and shouldn't depend on reaching the footer.

## Check the diagnosis

This order comes from your description, not from behavioral data, so I can't say how much of the bounce each issue causes. The AND bug only hits people who check two options in one group. Before shipping, record a baseline for:

- the share of searches returning zero results
- filter use, by group
- click-through from results to listing
- how often people go into a listing and come straight back
- messages sent per search session

Expect card-level "Message seller" clicks to disappear, so judge messaging across the whole visit. Also check how bounce is defined in your analytics, because filtering or scrolling without a page load may be counted as a bounce.
