# Pinecrest Stays: mobile search results (390px)

The core change is to take filters **out of the page flow**. Results stay put, filters open in a full-screen sheet, and nothing reloads the page.

## Results screen

```
┌──────────────────────────────────────┐
│ 🔍 North Lakes · Jun 12–14         ✎ │  search bar, 56px
├──────────────────────────────────────┤
│ [⚙ Filters 3] [Type ▾] [Price ▾] [Pe→│  chip row, 48px, sticky
├──────────────────────────────────────┤
│ [Cabin ✕] [Pet-friendly ✕] [Lake ✕] →│  active filters, only if any
│ 42 stays              Sort: Featured▾│
├──────────────────────────────────────┤
│ ┌──────────── photo 16:9 ──────────┐ │
│ └──────────────────────────────────┘ │
│ Loon Point Cabins                    │
│ Cabin · Harbor Falls, North Lakes    │
│ Lakefront · Pets OK · Electric       │
│ $95 / night          $190 · 2 nights │
├──────────────────────────────────────┤
│ (next card peeks into view)          │
```

## Search (where and when)

Region and dates define the search, so they live in the top bar rather than among the filters. Tapping it opens a full-screen panel with a region list, a date range calendar and a "Search" button. Allow "Any region" and "Any dates" so people can browse.

## Filtering

**Chip row:** "Filters" comes first, followed by shortcuts for Type, Price and Pet-friendly. Type and Price open short bottom sheets; Pet-friendly toggles directly.

**Filter sheet:** full screen with its own scroll, in this order:

1. **Lodging type:** large multi-select tiles (tent, cabin, yurt, RV)
2. **Nightly price:** min and max fields, plus a slider if you like
3. **Pet-friendly:** a single switch
4. **Water access:** lakefront, river, swimming and so on, as your data supports
5. **Hookups:** electric, water, sewer

A sticky footer holds **Clear all** and **Show 42 stays**.

- **Live count:** the button updates as options change, but the list behind applies only on tap.
- **Matching logic:** options within type or water access widen results (cabin *or* yurt). Hookups narrow them (electric *and* water). Different groups always combine with "and".
- **Labels:** say "Water hookup" and "On the water" so the two kinds of water aren't confused.
- **Hookups and type:** if only cabins or yurts are selected, collapse Hookups but keep it openable. Never silently drop a selection.
- **Closing:** ✕ discards unapplied changes. The phone's back button closes the sheet instead of leaving the results.

## Active filters

- Each selection gets a removable chip that applies immediately on ✕.
- The row scrolls sideways and ends with "Clear all".
- The badge on "Filters" counts selections, excluding region and dates.
- The active row scrolls away with the page; the main chip row stays sticky.

## Sorting

Keep it separate from filtering, in a small bottom sheet: Featured, Price low to high, Price high to low, Name. Add "Distance" only once there's a location to measure from. Choosing an option applies it and closes the sheet.

## Result cards

- The whole card is one link to the listing.
- Show three attributes at most, putting the ones matching the user's filters first.
- With dates chosen, show the stay total next to the nightly rate, and say whether fees are included.
- Load 20 at a time with a "Show more" button.
- Coming back from a listing restores filters, sort and scroll position.

## Behavior details

- **No reloads:** update results in place and keep filters and sort in the URL, so searches can be shared and survive a refresh. At about 1,100 listings, you can probably filter in the browser from a compact index, with availability fetched by date.
- **Loading:** keep the old results dimmed until the new ones arrive. On failure, keep the selections and offer "Retry".
- **Zero results:** offer specific fixes, such as "Remove Lakefront (12 stays)".
- **Accessibility:** use touch targets of at least 44px, trap focus in open sheets and return it on close, and announce the result count to screen readers.

## Check before building

**Do you have reliable availability by date?** Directories often don't. If you don't, avoid implying that listed stays are open: label them "Check availability" and leave out stay totals. If only some listings have it, mark the confirmed ones and don't hide the rest without saying so.
