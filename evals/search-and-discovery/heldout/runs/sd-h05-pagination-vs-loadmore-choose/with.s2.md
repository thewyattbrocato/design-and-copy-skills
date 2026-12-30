**Use numbered pagination for the Materials Catalog and Load more for the Remodel Photo Gallery.** Your designer is right that one pattern shouldn't cover both. I'm assuming people open items or photos from the grid and then come back.

| | Materials Catalog (~2,200) | Photo Gallery (~9,000) |
|---|---|---|
| User's job | Find, compare, return | Skim for ideas |
| Pattern | Numbered pages, about 48 per page | Load more, about 36 per batch |
| Position | A page you can link to and reopen | How far you've browsed |
| Progress cue | "49–96 of 2,200 · Page 2 of 46" | "Showing 72 of 9,000" |

**Why they differ**
- **Catalog:** "It was on page 3 of the matte black pulls" is useful memory. Numbered pages give each tab its own position.
- **Gallery:** nobody cares that a kitchen was on page 14, and a button keeps browsing light.
- **Why not infinite scroll:** it suits the gallery's skimming better than the catalog, but it pushes the footer out of reach and makes returning to a spot harder. I'd revisit it only if testing shows the button stops people browsing.

**Keeping it simple for engineering:** share one query API, URL schema, card grid and set of loading and error states. Only the control below the grid differs.

## Edge cases to get right

**Back button**
- Returning from a detail view restores the same filters, sort, loaded items and scroll position.
- In the catalog, each page change adds a history entry.
- In the gallery, Load more *replaces* the current entry, so Back doesn't step through every batch.
- Open photos in an overlay with its own URL. Back closes it, and opening that URL directly shows a full photo page.
- Cache loaded gallery batches so Back doesn't rebuild from the first one. Test this on mobile, where the browser may discard the page.

**URL state**
- Put search, filters, sort and page or cursor in the URL.
- Changing a filter or sort resets to the first page.
- Don't add a history entry for every keystroke.
- Make page numbers and cards real links, so open-in-new-tab works.
- A shared gallery link deep in the results should load from that point, with "Load previous", rather than fetch everything before it.
- An out-of-range page should lead somewhere useful, not to a blank grid.

**Revisiting**
- A page URL is **not a permanent bookmark**, because new or discontinued products shift items between pages.
- Give every product a stable URL, and offer a saved spec list for finalizing choices. Pagination alone won't solve "revisit later".
- Keep the saved and compare lists in sync across tabs, while each tab keeps its own filters and position.
- Sort with a unique tie-breaker so items don't repeat or vanish between pages.

**Progress and feedback**
- Show the filtered total, not the catalog total.
- While loading, keep existing items in place and disable the button.
- On failure, offer Retry without losing what's loaded.
- At the end, say so and remove the button.

**Footer and accessibility**
- Both patterns keep the footer reachable, as long as Load more never fires automatically on scroll.
- After a page change, move focus to the results heading.
- After Load more, keep the reader's place, announce how many items were added, and let keyboard users reach the first new one.

**Test before shipping:** filter, go to page 3 (or load three batches), open an item, press Back, refresh, then open the copied URL in a new tab. Do it on both desktop and a phone.
