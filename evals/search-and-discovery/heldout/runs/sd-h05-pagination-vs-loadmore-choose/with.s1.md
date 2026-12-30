**Use numbered pagination for the Materials Catalog, and infinite scroll that pauses into a Load more button for the Photo Gallery.** I'm assuming both have filters and a detail view for each item.

## Why they should differ

| | Materials Catalog (~2,200) | Photo Gallery (~9,000) |
|---|---|---|
| User's job | Find, compare, return, decide | Browse for ideas |
| Does position matter? | Yes: "it was on page 3" | Mostly only right after opening a photo |
| Cost of an interruption | Low, a page break is a natural checkpoint | Higher, each click breaks the skim |
| Pattern | Numbered pages, about 48 per page (46 pages unfiltered) | Auto-load 3 batches of about 30, then **Load more** |

- **Infinite scroll everywhere** hurts the catalog. Places are hard to link to or reopen in a new tab, Back can lose the user's position, and the footer keeps moving away.
- **Numbered pagination everywhere** makes gallery visitors stop and click for no benefit. Nobody is looking for "page 212 of kitchen ideas."
- **Load more** is your designer's good middle option, and a reasonable gallery choice on its own if engineering wants less scroll logic. It is weaker for the catalog because a long appended list has no distinct places to jump between.

To address engineering's concern, share the card grid, filter and URL handling, loading and error states, and scroll restoration. Only the control that requests the next set needs to differ.

## Edge cases to get right

**Back button**
- Returning from a detail view should restore the same filters, sort, loaded items and scroll position, with focus on the item that was opened.
- In the catalog, each page change adds a history entry.
- In the gallery, loading a batch *replaces* the current entry, so Back doesn't step through every batch.
- Restoring the gallery needs cached results and scroll position. The URL alone won't do it.

**URL state**
- Catalog: put query, filters, sort and page in the URL, such as `/materials?type=faucet&finish=brass&sort=price-asc&page=3`.
- Gallery: put filters in the URL, plus a cursor or photo ID marking the user's place. A shared link should open there and offer "Load earlier."
- Changing a filter or sort resets to the first page.
- An out-of-range page should lead to the last valid page, not a blank screen.
- Use a stable sort with a unique tie-breaker so items don't repeat or vanish between requests.

**Revisiting later**
- `page=3` will show different products as inventory changes, so it isn't a reliable bookmark.
- Give every product a permanent URL and offer **Save to spec list**.
- Keep discontinued products' pages live and label them as discontinued.
- Make product cards real links, so opening in a new tab works for comparison.

**Progress cues**
- Catalog: "49–96 of [N] faucets," with the current page marked.
- Gallery: "Showing 90 of [N] photos" beside Load more.
- Both: show a loading state, a retry button that keeps what's already loaded, and a clear end-of-results message.

**Footer access**
- The catalog footer is naturally reachable.
- In the gallery, stop auto-loading for good after the third batch, so the footer stays put.
- Keep essential links such as Help and Contact in the header or menu too.

**Accessibility and performance**
- Announce newly loaded results to screen readers without moving focus unexpectedly.
- Lazy-load images and reserve their dimensions, so the layout doesn't shift and break scroll restoration.
- Test long gallery sessions on low-end phones, and add list virtualization if memory or scrolling suffers.

The batch sizes and three-batch limit are starting points to test. The most useful test is to open an item, press Back, and check that you're exactly where you were, on both surfaces and on a real phone.
