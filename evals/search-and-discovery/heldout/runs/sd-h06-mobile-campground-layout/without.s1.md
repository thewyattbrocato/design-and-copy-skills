# Pinecrest Stays: mobile search results (390px)

The core change is to **take filters out of the page flow**. They open in a sheet over the results, so they never push listings down.

## Results screen

```
┌──────────────────────────────────────┐
│ 🔍 North Lakes · Jun 12–14         ✎ │  sticky, 56px
├──────────────────────────────────────┤
│ [≡ Filters 3] [Tent ✕] [Pets ✕] [Wat→│  sticky, 52px, scrolls sideways
├──────────────────────────────────────┤
│ 84 stays              Recommended ▾  │  scrolls away
├──────────────────────────────────────┤
│ ┌───────┐ Loon Point Campground      │
│ │ photo │ Tent · North Lakes         │
│ │112×112│ Lakefront · Dogs OK        │
│ └───────┘ $28/night · $56 total    ♡ │
├──────────────────────────────────────┤
│ (next card)                          │
```

## Search: where and when

Region and dates define the trip, so they live in the top bar rather than among the filters.

- Tapping the bar opens a full-screen panel with **Region** (list with counts, plus "Anywhere") and **Dates** (calendar, plus "I'm flexible").
- One **Search** button applies both.
- Don't require dates. Many people browse before committing.

## Filter sheet

It's nearly full height, with a fixed header and footer and a scrolling middle.

```
│ ✕            Filters       Clear all │
│ Lodging type   [Tent][Cabin][Yurt][RV]
│ Price per night   [$ min] – [$ max]  │
│ Pet-friendly                    ( ○) │
│ Water access   [Lakefront][River]…   │
│ Hookups        [Electric][Water][Sewer]
├──────────────────────────────────────┤
│          [ Show 84 stays ]           │
```

- **No page reloads.** Each tap updates the count on the button right away. The list changes when the sheet is applied.
- **✕ discards** unapplied changes. The phone's Back button closes the sheet instead of leaving the page.
- **Matching logic:** choices within lodging type or water access widen results (tent *or* yurt). Hookups narrow them (electric *and* water). Different groups always narrow.
- **Counts:** show them beside each option and dim the zeros, keeping selected options tappable so they can be undone.
- **Hookups:** keep the group visible, with a hint such as "Mostly RV sites." Check your data before hiding it for other lodging types.

## Active filters

- The chip row shows **Filters (count)**, then removable chips for what's applied, then unused shortcuts such as Pet-friendly and Water access.
- Removing a chip or tapping a shortcut updates results immediately.
- Combine related values ("Tent, Yurt ✕", "$20–60 ✕").
- "Clear all" removes filters but keeps region and dates.

## Sorting

Sort opens a short sheet and applies on tap:

- Recommended (default)
- Price: low to high
- Price: high to low
- Distance (only if there's a location to measure from)
- Rating (only if you have enough reviews for it to mean something)

## Result cards

- The whole card opens the listing. The save heart is a separate 44px target.
- Show name, type and region, up to two distinguishing features, and price.
- Put features that match active filters first.
- With dates, show nightly and total price, including mandatory fees. Without dates, show "From $28/night".
- A compact row fits about four cards on screen. Large photos would look better but fit only about two.

## Behavior

- **Loading:** keep the old cards dimmed until new ones arrive, then start at the top of the list.
- **URL state:** store search, filters and sort in the URL, so sharing and Back work. Returning from a listing should restore scroll position.
- **Paging:** load 20 at a time with a "Show more" button.
- **No results:** name the fix, for example "Remove Lakefront to see 12 stays."
- **Failed update:** keep the previous results and their chips, and offer Retry.
- **Accessibility:** use 44px touch targets, announce the new result count to screen readers, and trap focus in open sheets.

## Check before building

The design assumes you have **live availability for your listings**. A directory often doesn't for every property. If that's true for you, don't silently hide those listings on a date search. Show them in a separate "Check availability with host" group and leave them out of the "available" count.
