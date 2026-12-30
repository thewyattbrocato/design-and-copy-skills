The core change is to **move filters out of the page flow** into a full-screen sheet, so results never get pushed down.

## Results screen

```
┌──────────────────────────────────────┐
│ ‹  [⌕ North Lakes · Jun 12–14     ]  │  search summary, 56px
├──────────────────────────────────────┤
│ [Filters 3] [Type] [Price] [Pets ✓]→ │  chip row, sticky, 52px
├──────────────────────────────────────┤
│ Cabin ✕   Yurt ✕   Under $90 ✕     → │  active filters, only if any
│ 42 stays                Recommended ▾│  count and sort
├──────────────────────────────────────┤
│ [              photo               ] │
│ Loon Point Cabins              ♡     │
│ Cabin · North Lakes                  │
│ Lakefront · Pets OK · Electric       │
│ $84/night               $168 · 2 nts │
├──────────────────────────────────────┤
│ [          next photo…             ] │
```

## Search: where and when

Tapping the summary bar opens a full-screen panel with **Region** and **Dates**, then a Search button.

- Keep dates and region here, not in Filters. They define the search, and dates determine availability and price.
- Allow "Any dates" for people who are browsing.
- The region field should also accept a campground name.

## Filtering

"Filters" opens a full-screen sheet:

```
│ ✕            Filters       Clear all │
│ Lodging type    [Tent][Cabin][Yurt][RV]
│ Nightly price   [$ min] – [$ max]    │
│ Water access    (chips)              │
│ Hookups         [Electric][Water][Sewer]
│ Pet-friendly                   ( ●)  │
├──────────────────────────────────────┤
│ [          Show 42 stays           ] │  pinned
```

- **No page reloads.** Each tap updates the count on the button. The list updates when the sheet closes.
- **Matching logic:** lodging types widen results (cabin *or* yurt). Hookups narrow them (electric *and* water).
- **Dead ends:** show a count beside each option and dim those that would return zero. Selected options stay tappable.
- **Closing:** ✕ discards changes, and so does browser Back. "Show stays" applies them.
- **Shortcut chips:** Type and Price open small bottom sheets with the same apply button. Pets toggles immediately.

## Active filters

- Show each value as a removable chip in one horizontally scrolling row. Removing one updates results immediately.
- The number on "Filters" counts applied filter values, excluding region and dates.
- With zero results, say which filter to drop: "No stays match. Remove *Under $90* to see 11."

## Sorting

Use a bottom sheet with single selection that applies on tap: Recommended, Price low to high, Price high to low, and Top rated if you have enough reviews. Add Distance only when the search has a point to measure from.

## Result cards

- Use one column with a 16:9 photo, so about one and a half cards show on first view. The cut-off card signals there's more.
- Show name, type and region, up to three attributes, and price. Put attributes that match active filters first.
- Without dates, show "From $84/night". With dates, show the total too, including mandatory fees.
- Make the whole card one link, with save as a separate button.

## Behavior throughout

- On scroll down, hide the search bar and keep the chip row. Bring the search bar back on scroll up.
- While updating, keep old results dimmed with a spinner, to avoid a blank flash.
- Store search, filters and sort in the URL, so sharing and Back work. Returning from a listing should restore scroll position.
- Load about 20 at a time with a "Show more" button.
- Make tap targets at least 44px, announce the new result count to screen readers, and keep focus inside open sheets.

## Check your data first

- **Water access:** decide what it means (waterfront, swimming, boat launch, drinking water). Those are very different needs.
- **Missing values:** if many listings lack hookup or pet information, filtering will silently hide them.
- **Availability:** if you don't have live availability for every property, label those "Check availability" instead of implying they're open.

A map view would be a natural next addition, as a floating "Map" button, but I'd ship the list and filters first.
