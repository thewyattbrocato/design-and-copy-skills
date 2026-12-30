Put **where and dates** at the top as search, move **everything else** into a full-screen filter sheet, and update results without reloading the page. I've assumed you have date-based availability and prices for most listings. Numbers below are made up.

## Results screen (390px)

```
┌──────────────────────────────────────┐
│ Pinecrest Stays                    ☰ │
│ ┌──────────────────────────────────┐ │
│ │ ⌕ North Lakes                    │ │  where
│ │ ▦ Jun 12–14 · 2 nights  [Search] │ │  when
│ └──────────────────────────────────┘ │
├──────────────────────────────────────┤
│ [ Filters (3) ]  [ Sort: Recommended]│  sticky
├──────────────────────────────────────┤
│ 42 stays                   Clear all │
│ [Cabin ×] [Yurt ×] [Pets OK ×]       │
│ ┌──────────────────────────────────┐ │
│ │             photo                │ │
│ └──────────────────────────────────┘ │
│ Loon Point Cabins               $95  │
│ Cabin · Town, North Lakes     /night │
│ Lakefront · Pets OK      $190 total  │
└──────────────────────────────────────┘
```

## Search: where and when
- **Where:** label it "Region or campground name". Tapping it opens a full-screen panel with recent searches and the region list (multi-select, with counts). Typing suggests matching regions and listings, about 6–8 rows.
- **Dates:** a calendar sheet with "I'm flexible". Without dates, show "from $X/night" and don't imply availability.
- Region and dates live only here, not again in Filters.
- On scroll, the search box scrolls away and the Filters/Sort bar sticks.

## Filter sheet

| Order | Group | Control | Logic |
|---|---|---|---|
| 1 | Lodging type | Tent, Cabin, Yurt, RV tiles | Any selected (OR) |
| 2 | Nightly price | Min and max fields, optional slider | Range |
| 3 | Pet-friendly | Single switch | On/off |
| 4 | On the water | Lake, River, Ocean (use your real values) | OR |
| 5 | Hookups | Electric, Water, Sewer | **All selected (AND)** |

- **Hookups need AND**, because someone choosing electric and water needs both. Label it "Must have all".
- Show Hookups when RV or Tent is selected, or no type is. Apply it only to RV and tent sites, so it doesn't wipe out selected cabins.
- Call group 4 "On the water" so it isn't confused with a water hookup.
- Every option shows a live count. Counts reflect the other groups' selections, and zero-count options are dimmed.
- A sticky footer has **Clear** and **Show 42 stays**.
- **Show** applies the changes. **×** or Back discards them.

## Active filters
- Each chip removes one filter and updates results immediately.
- Let chips wrap to two lines, then show "+2 more", which opens the sheet. A sideways-scrolling row hides filters.
- **Clear all** removes filters but keeps where and dates.

## Sort
A small bottom sheet that applies on tap: **Recommended** (default), price low to high, price high to low, and name A–Z. Add distance only when there's a place or location to measure from. Define what "Recommended" ranks by. If the search is a listing name, put the name match first.

## Result cards
- Use one card per row with a photo about 160px tall, so the next card peeks into view.
- Show name, type and location, price, and up to three decision facts: water, pets, hookups.
- With dates selected, show the stay total and say whether fees are included.
- The whole card is one link.
- Load 20, then **Load more** ("Showing 20 of 42").

## Behavior
- **No reloads:** at about 1,100 listings, you can likely send a compact index to the browser and filter there. Availability can be fetched once per date change.
- **State:** keep search, filters and sort in the URL. Returning from a listing should restore scroll position and loaded cards.
- **Loading or failure:** keep the old results visible while updating. If it fails, say so and offer Retry.
- **Zero results:** offer specific fixes with counts, such as "Remove Pets OK → 6 stays", "Try nearby dates → 11 stays" or "Add another region".
- **Accessibility:** use 44px touch targets, announce the new result count, and return focus to the Filters button when the sheet closes.

**Check first:** if availability is missing or stale for many listings, label those "Check availability with host" instead of silently excluding them.
