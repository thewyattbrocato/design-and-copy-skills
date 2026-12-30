Most of this is broken. The AND logic is an outright bug, and the rest makes buyers work too hard to find a bike that fits. I'm assuming used bikes are mostly one-of-a-kind, buyers compare visually, and sellers fill in at least some structured fields. I haven't seen your analytics or code, so the order below rests on judgment about severity and likely effort.

## Fix order

| # | Fix | Why here | Likely effort |
|---|---|---|---|
| 1 | Filter logic | Valid choices return nothing | Small |
| 2 | Listing cards | Buyers can't judge fit while browsing | Small to medium, depending on data |
| 3 | Applied filters and counts | Makes filtering visible and safe | Medium |
| 4 | Sidebar structure | Cuts 19 groups down to what matters | Medium |
| 5 | Paging and footer | Real problem, but hits people already browsing | Small to medium |

## 1. Filter logic
- **Use OR within a group and AND across groups.** (Surly OR All-City) AND (56 cm OR 58 cm).
- **Exception:** for feature checklists such as "rack mounts" and "disc brakes", buyers usually mean both, so keep AND there and label it "Has all of".
- **Zero results:** show which removal brings bikes back ("Remove '58 cm' → [N] bikes"), plus Clear all.

## 2. Listing cards

```
[photo]
$850
Surly Cross-Check · 2021
56 cm · 700c · Gravel
Good condition · Portland, OR · Ships
```

- **Build the title from structured fields**, not the seller's headline. Move the headline to the detail page.
- **Make the whole card a link** and move "Message seller" to the detail page. A save button is a better card action.
- **Define the condition grades**, so "Good" means the same thing across sellers.
- **Check field coverage first.** If size or condition is often blank, require it for new listings and backfill old ones. Show "Size not listed" rather than hiding the gap.

## 3. Applied filters and counts
- **Put a bar above the results:** `37 bikes · [Surly ×] [All-City ×] [56 cm ×] · Clear all`. Keep it visible while scrolling.
- **Show a count beside every option.** Calculate each group's counts with all *other* groups applied, so checking Surly doesn't zero out All-City.
- **Dim zero-count options** instead of letting people click into them.
- **Store filters and sort in the URL**, so Back and shared links work.
- **Show the sort in plain words.** Default to newest for browsing and relevance for keyword searches.

## 4. Sidebar
- **Open five or so groups:** Frame size, Category, Price, Location/shipping, Brand. Confirm the order against filter usage.
- **Collapse the rest under "More filters".** Show Valve Type, Pedal Threading and the like only where usage justifies them.
- **Truncate long lists** to 5–7 options, with search inside Brand.
- **Normalize frame size.** Map "M", "54cm" and "21in" into consistent ranges, keeping the seller's original value on the listing. Without this, the most important filter will silently miss bikes.

## 5. Paging
- **Replace infinite scroll with "Load more"**, showing "48 of 3,400".
- **Restore loaded items and scroll position on Back.**
- **Keep crawlable page URLs** behind the button if search traffic matters to you.
- This makes the footer reachable. Also put a short shipping and buyer protection link near the results header.

## Before you ship
- **Check what "bounce" records.** If filter clicks and scroll loads aren't tracked as engagement, some "bounces" may be people using the page.
- **Take a baseline** of zero-result rate, search-to-listing clicks and listing-to-message rate. The last one matters because moving the button off the card could change it.

I wouldn't hold fix 1 for the baseline if your logs can reconstruct past zero-result searches.
