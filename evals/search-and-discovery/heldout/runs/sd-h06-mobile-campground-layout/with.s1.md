Take filters out of the page flow: **put dates in the search header, everything else in a full-screen sheet, and show what's applied as chips above the results.** I've assumed you have live availability and nightly rates per listing.

## Results screen

```
┌──────────────────────────────────────┐
│ [⌕ Campground, town, or lake  ][Go]  │  search
│ [📅 Jun 12–14 · 2 nights          ▾] │  dates
├──────────────────────────────────────┤
│ [Filters (3)]   [Sort: Recommended ▾]│  sticks on scroll
│ ‹ North Shore ✕ ‹ Cabin ✕ ‹ Pets ✕ › │  chips, scroll sideways
│ [N] stays                  Clear all │
├──────────────────────────────────────┤
│ ┌──────────── photo 16:9 ──────────┐ │
│ └──────────────────────────────────┘ │
│ Loon Point Cabins            $95/nt  │
│ Cabin · North Shore    $190 2 nights │
│ Lakefront · Pets OK · Electric       │
└──────────────────────────────────────┘
```

When people scroll, only the Filters/Sort row stays stuck, so results keep most of the screen.

## Search and dates

- **Search** covers names, towns and lakes. Suggestions are grouped as Places and Stays, about 6 rows in all. Before typing, show recent searches and popular areas.
- **Dates** open a full-screen calendar with check-in, check-out and "Show [N] stays". They aren't a removable chip, because the field already shows them.
- **Without dates**, don't block browsing. Show "from $X/nt" and "Add dates to check availability".

## Filter sheet

Full height, with its own scroll and a fixed header and footer:

| Order | Group | Control | Logic within group |
|---|---|---|---|
| 1 | Lodging type | Tent, Cabin, Yurt, RV tiles | OR |
| 2 | Region | Checkboxes, top 6 then "+ more" | OR |
| 3 | Nightly price | Min and max fields, optional slider | Range |
| 4 | Pet-friendly | One switch | On/off |
| 5 | Water access | Checkboxes by type (lakefront, river, etc.) | OR |
| 6 | Hookups | Electric, Water, Sewer | **AND** |

Groups combine with AND. Hookups also use AND inside the group, since someone choosing electric and water needs both; label it "Must have all".

- **Counts** appear beside every option and update as selections change. Dim zero-count options rather than hiding them.
- **Footer:** "Clear all" and "Show [N] stays". Results change when that button is tapped.
- **Close (✕) or browser Back** closes the sheet and discards unapplied changes.
- **Hookups** stay visible for all lodging types, with counts showing where they apply.

## Active filters and sorting

- Each selected value gets its own chip. Tapping ✕ applies immediately.
- **Sort** opens a short bottom sheet and applies on tap: Recommended, Price low to high, Price high to low, and Name. With a place searched, add Distance.
- With a text query, the default is Relevance.

## Result cards

- Use one column. Show name, type and region, price, and up to three attributes.
- Put attributes that match active filters first, so people can see why a result is there.
- With dates set, show the stay total under the nightly rate, and say whether fees are included.
- The whole card is one link.

## Behavior

- **No page reloads.** Keep old results dimmed while new ones load. If the request fails, keep the selections and offer Retry.
- **State lives in the URL:** query, dates, filters and sort. Returning from a listing restores scroll position and loaded cards.
- **Load More**, 20 at a time: "Showing 20 of [N]".
- **Zero results** names what's blocking and what removing it restores: "Remove Yurt → [N] stays", "Remove pet-friendly → [N] stays", or "Change dates".
- **Accessibility:** tap targets at least 44px, the new result count announced to screen readers, and focus returned to the Filters button when the sheet closes.

Check your data before building: if many listings have blank pet, hookup or water fields, filtering will silently hide places that qualify.
