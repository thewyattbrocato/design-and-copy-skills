**Use numbered pagination for the Materials Catalog and a Load more button for the Photo Gallery.** Your designer is right that one pattern shouldn't serve both.

## Why they differ

| | Materials Catalog | Photo Gallery |
|---|---|---|
| User intent | Find a specific item, compare, decide | Browse for ideas |
| Position matters? | Yes ("that brass pull was on page 3") | Rarely |
| Pattern | **Numbered pages**, about 48 per page (about 46 pages unfiltered) | **Load more**, about 30 per batch |

- **Infinite scroll everywhere** hurts the catalog. People lose their place, can't return to a spot reliably, and struggle to judge how much is left.
- **Pagination everywhere** interrupts casual skimming every few dozen photos.
- **Load more** keeps the gallery flowing while leaving the footer reachable and giving a natural pause. Infinite scroll is a reasonable alternative there, so A/B test it if engagement is a key goal.

Load more can also work well for product lists, so the case for numbered pages rests on your users revisiting items and comparing across tabs.

**On engineering's concern:** standardize the layer underneath instead. Share the card grid, filter components, URL-state handling and response shape, and vary only the control at the bottom.

## Edge cases to get right

**URL state**
- Catalog: put query, filters, sort, page and page size in the URL, such as `/materials?type=faucet&finish=brass&sort=price&page=3`. Each tab then holds its own state, so don't let shared local storage override it.
- Gallery: put filters and loaded depth (a cursor or item anchor) in the URL.
- Changing a filter or sort resets to page 1.
- An out-of-range page, such as `page=40` after filtering, should redirect to a valid page or explain why it's empty.
- Page contents drift as inventory changes. Give every item a permanent URL, and save spec lists by item ID, never by page position.

**Back button**
- Catalog: page changes and discrete filter changes create history entries (`pushState`). Search-as-you-type uses `replaceState`.
- Gallery: Load more uses `replaceState`, so Back leaves the gallery instead of unwinding batch by batch.
- Returning from a detail view must restore both the loaded items and the scroll position. Cache them for the session, and test on mobile Safari and Chrome. This is the most likely thing to break.
- If the cache is gone, load a window around the anchor item rather than dumping the user at the top, and offer "Load previous."

**Progress cues**
- Catalog: "Showing 97–144 of 612 faucets," the current page highlighted, plus first, previous, next and last.
- Gallery: "Viewing 90 of 1,240 bathroom photos" beside the button.
- Show a loading state, a retry on failure that keeps existing content, and a clear end state.

**Footer access**
- Both recommended patterns preserve it, as long as Load more never fires automatically.
- If you later test infinite scroll, stop auto-loading after two or three batches and switch to the button.

**Accessibility and performance**
- After a page change, move focus to the results heading.
- After Load more, keep the user's position, announce "30 more photos loaded" in a live region, and make the new items next in tab order.
- Use real links for page numbers so they open in new tabs.
- Reserve image dimensions to prevent layout shift, which also disrupts scroll restoration.
- Use a stable sort with a unique tie-breaker so items don't repeat or vanish between pages or batches.
- Watch memory in long gallery sessions, and virtualize only if measurements call for it.

## What to test before shipping
1. Filter the catalog, go to page 3, open an item, press Back.
2. Load five gallery batches, open a photo, press Back.
3. Open three catalog items in new tabs, change filters in one tab, and confirm the others are unaffected.
4. Reload and share a URL from each surface.
