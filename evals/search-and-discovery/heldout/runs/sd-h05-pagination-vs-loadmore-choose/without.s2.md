**Use numbered pagination for the Materials Catalog. For the Photo Gallery, use infinite scroll that switches to a Load more button** after two or three automatic batches.

| | Materials Catalog | Photo Gallery |
|---|---|---|
| User's task | Find, compare and return to a specific item | Skim for ideas |
| Position matters? | Yes, "page 3 of these brass pulls" is useful | Rarely |
| Pattern | Numbered pages, about 48 per page | 2–3 auto-loaded batches, then Load more |
| Main risk | Too much clicking if filters are weak | Losing your place, unreachable footer |

## Why not one pattern

- **Infinite scroll everywhere** hurts the catalog. Contractors can't bookmark or share a position, have no sense of how much is left, and can easily lose their place when they open an item and come back.
- **Pagination everywhere** hurts the gallery. It interrupts casual skimming to ask for a decision that means little, since nobody cares that a kitchen was on page 14.
- **Load more everywhere** is a reasonable compromise, so your designer's idea has merit. It still gives the catalog no way to jump to a position, and adds taps to the gallery.

Engineering can still simplify by sharing the card grid, filter controls, URL-state handling, image loading and empty and error states. Only the control that advances the results needs to differ.

## Edge cases to get right

**URL state**
- Catalog: put query, filters, sort and page in the URL, such as `/materials?type=pull&finish=brass&sort=price&page=3`. This keeps separate tabs independent.
- Changing a filter or sort resets to page 1.
- Page changes and committed filter changes add a history entry. Keystrokes in search replace the current one.
- Gallery: keep filters and a position marker (cursor) in the URL. Replace the history entry as batches load, so Back doesn't step through every batch.
- A shared or reloaded gallery URL should open at that point, with a way to load earlier photos.

**Back button**
- Returning from a detail view must restore the loaded items, scroll position and filters.
- Cache loaded gallery results and restore them before restoring scroll. Reserve image dimensions so the layout doesn't shift.
- If a photo opens in an overlay, give it its own URL, and have Back close the overlay.
- Test real mobile browsers, including return after the tab has been discarded.

**Revisiting later**
- A saved page 3 won't hold the same products after inventory or prices change. Let users save items to a spec list, and give every product a permanent URL.
- Handle discontinued items with a notice instead of a 404.
- Use a stable sort with a unique tie-breaker so items don't repeat or vanish between pages.
- If you add an in-app compare tray, sync it across tabs.

**Progress cues**
- Catalog: show "49–96 of 312 results", the current page, and first and last page links.
- Gallery: show "72 of 1,240 photos", a loading indicator, a retry button on failure and a clear end state.

**Footer access**
- Catalog pagination handles this naturally.
- In the gallery, stop auto-loading after the set number of batches. Don't restart it after each Load more click, or the footer keeps running away.

**Accessibility and search**
- Make page links and item cards real links, so open-in-new-tab works.
- After a catalog page change, move focus to the results heading. After Load more, keep the user's place and announce how many items were added.
- If gallery photos should be found through search engines, provide crawlable paginated links behind the scrolling.

## What to validate

The batch count and page size are starting guesses. Test them on phones, and check whether people can open an item, go back and find their place on both surfaces. For the gallery, also compare the hybrid against plain Load more on photos saved and projects started, not just scroll depth. If the results are about equal, ship plain Load more because it's simpler.
