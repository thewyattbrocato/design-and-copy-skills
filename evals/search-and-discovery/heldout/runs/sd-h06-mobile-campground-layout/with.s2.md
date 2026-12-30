Take the filters out of the page flow. Keep dates and region visible, put everything else in a full-height sheet, and update results without reloading the page. I've assumed you can check live availability by date and that travelers compare several places before picking one. All names and numbers below are samples.

## Results screen (390px)

```
┌──────────────────────────────────────┐
│ Pinecrest Stays                   ☰  │
│ [ Campground, town or lake     ][Go] │
│ [Jun 12–14 ×]      [North Lakes ×]   │
├──────────────────────────────────────┤
│ [ Filters (2) ]  [ Sort: Recommended]│
│ [Cabin ×] [Pets OK ×]  Clear filters │
├──────────────────────────────────────┤
│ 38 stays available                   │
│ ┌──────┐ Loon Point Cabins         ♡ │
│ │photo │ Cabin · North Lakes         │
│ │      │ Lakefront · Pets OK         │
│ └──────┘ $95/night · $190 total      │
│ ──────────────────────────────────── │
│ ┌──────┐ Birch Hollow              ♡ │
```

- **Search:** label it "Campground, town or lake". Suggestions show recent searches on focus, then up to 6 matches grouped into places and listings once the user types.
- **Dates and region:** these get their own buttons because they frame every other choice. Each opens its own sheet. Unset, they read "Add dates" and "Any region".
- **Sticky bar:** on scroll, only the Filters and Sort row stays pinned.
- **Active filters:** show one removable chip per value in a single horizontally scrolling row, with "Clear filters" fixed at the right. The row disappears when nothing is applied. "Clear filters" keeps dates and region.

## Filter sheet

```
┌──────────────────────────────────────┐
│ ✕           Filters        Clear all │
│ Lodging type                         │
│  ☐ Tent (21)       ☑ Cabin (38)      │
│  ☐ Yurt (9)        ☐ RV (14)         │
│ Nightly price                        │
│  Min [$    ]       Max [$    ]       │
│ Pet-friendly                  [ on ] │
│ Water access                         │
│  ☐ Lakefront (17)  ☐ Riverside (8)   │
│ Hookups (must have all selected)     │
│  ☐ Electric (26)  ☐ Water  ☐ Sewer   │
├──────────────────────────────────────┤
│         [   Show 38 stays   ]        │
└──────────────────────────────────────┘
```

| Filter | How choices combine |
|---|---|
| Lodging type, region, water access | Any selected value matches (Cabin **or** Yurt) |
| Hookups | All selected values required (electric **and** water) |
| Different filters | All must match (Cabin **and** pet-friendly) |

- Tapping a box updates the counts and the button, but not the list behind it. The list changes on "Show N stays".
- ✕ or the phone's Back button closes the sheet and discards unapplied changes.
- Dim options with zero matches instead of hiding them.
- Collapse Hookups when only Cabin or Yurt is selected, unless a hookup is already applied.
- Label water hookups and water access distinctly so "Water" isn't ambiguous.

## Sorting

Sort opens a short bottom sheet and applies on tap: **Recommended** (default), **Price: low to high**, **Price: high to low**, and **Highest rated** if you have ratings. A text search defaults to **Best match**. Add **Distance** only when there's a searched place or shared location to measure from.

## Result cards

Use horizontal rows with a 112px photo, so several stays can be compared at once. Show name, type and region, up to two distinguishing features, and price. The whole row opens the listing; the heart is the only other action.

- For RV and tent sites, show hookups as one of the features.
- Without dates, show "From $95/night" and don't imply availability.
- With dates, show the stay total too, and say whether it includes fees.

## Loading and empty states

- **Paging:** show 20 results, then "Load more" with "Showing 20 of 38".
- **State:** store dates, filters, sort and loaded position in the URL or history, so Back from a listing returns to the same spot.
- **Updating:** keep the old results visible but dimmed while new ones load. If the request fails, keep the selections and offer Retry.
- **No matches:** name what's applied and offer fixes with real counts, such as "Remove Pets OK → 6 stays" or "Try nearby dates → 11 stays".

The first thing I'd test with travelers is whether they find Dates and Region before opening Filters. I can also turn this into a clickable HTML mockup.
