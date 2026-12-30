**Use numbered pagination for the Materials Catalog and infinite scroll with a Load more checkpoint for the Photo Gallery.** For the gallery, auto-load about three batches, then show a button.

## Why they should differ

| | Materials Catalog | Photo Gallery |
|---|---|---|
| User's task | Find, compare, return | Browse for ideas |
| Does position matter? | Yes: "that brass pull was on page 3" | Rarely |
| What hurts most | Losing your place | Interruptions |
| Pattern | Numbered pages | Auto-load, then Load more |

Infinite scroll in the catalog would make items hard to relocate and links hard to share, and it gives little sense of how much is left. Strict pagination in the gallery would interrupt skimming, and at 30 photos a page you'd have 300 pages that nobody navigates by number.

Your designer's Load more would also work in the catalog if it's URL-backed, but numbered pages suit returning and comparing better.

**For engineering:** standardize the layers underneath instead. Both surfaces can share the card grid, fetch logic, filter and URL handling, and loading, empty and error states. Only the control that requests the next batch differs.

## Edge cases to get right

**URL state**
- Catalog: put query, filters, sort, page and page size in the URL, such as `/materials?type=faucet&finish=brass&sort=price&page=3`.
- Changing a filter or sort resets to page 1.
- Push a history entry for page changes and filter applications. Replace it for keystrokes and slider drags.
- Gallery: keep filters in the URL, and update a cursor or anchor with `replaceState` as people scroll, so Back doesn't step through every batch.
- Keep compare selections and spec lists in saved storage that stays in sync across tabs, not only in one tab's memory.

**Back button**
- Returning from a detail view must restore the loaded items, filters and scroll position. This is the most likely thing to break in the gallery.
- Cache loaded batches and restore them before restoring scroll. Reserve image dimensions so the layout doesn't shift.
- Test refresh, a closed and reopened tab, and a shared link, where no cache exists. Load around the anchor and offer "Load previous."

**Stable ordering**
- Add a unique tie-breaker to every sort, so equal prices don't reshuffle between pages.
- Use cursor pagination or a snapshot in the gallery, so new uploads don't cause duplicates or skips. A randomized or personalized order needs a stored seed.
- A catalog page number isn't a permanent address, because inventory changes. Give every product its own URL and a save action.
- Handle an out-of-range `page=99` by going to the last valid page or explaining why it's empty.

**Progress cues**
- Catalog: "Showing 97–144 of 312 faucets," with the current page marked.
- Gallery: "90 of 1,240 photos," a loading placeholder, a clear end-of-results message and a Retry button when a fetch fails.

**Footer access**
- The checkpoint only helps after the automatic batches, so the footer can still jump away during them. Put essential links (help, contact, legal) in a header menu or side rail too.
- After someone clicks Load more, decide whether auto-loading resumes. I'd keep it manual from then on, so the footer stays reachable.

**Accessibility and performance**
- Keep keyboard focus in place when items are appended, and announce "30 more photos loaded."
- After a catalog page change, move focus to the results heading.
- Use real links for page numbers, so opening in a new tab works.
- Lazy-load images, and virtualize the gallery if long sessions get sluggish on phones. Test this together with Back restoration, since virtualization complicates it.

## What to check after launch
The three-batch threshold is a starting guess, not an established number. Track Back-then-abandon on both surfaces, how often people click Load more, and whether catalog users find previously viewed items again.
