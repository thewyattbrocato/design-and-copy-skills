**Use numbered pagination for the Materials Catalog and Load more for the Photo Gallery.** I'm assuming catalog users open product pages and compare them, and gallery users skim, occasionally opening or saving a photo.

| Surface | Pattern | Why |
|---|---|---|
| Catalog (~2,200) | Numbered pages, about 48 per page | People need to return to a spot, share a link and keep several views open in tabs. "Page 3 of the matte black pulls" is something they can find again. |
| Gallery (~9,000) | Load more, about 36 per batch | Skimming benefits from one continuous grid, and a button keeps the footer reachable and gives a natural pause. |

**Why not one pattern for both:** the tasks differ. The catalog is about locating and comparing, so position matters. The gallery is about momentum, so page breaks interrupt it. Infinite scroll everywhere would hurt the catalog most, and it isn't necessarily simpler once you handle scroll restoration and memory. Numbered pages everywhere would work, but make casual browsing choppier.

**What engineering can still standardize:** one results API, one URL scheme for filters and sort, one card grid and one scroll-restoration utility. Only the control at the bottom differs.

## Edge cases to get right

**URL state**
- Put query, filters, sort and page in the URL, such as `/materials?type=pull&finish=matte-black&sort=price-asc&page=3`.
- Changing a filter or sort resets to page 1.
- An out-of-range page goes to the last valid page or explains why it's empty.
- Page links and cards are real `<a href>` links, so open-in-new-tab works.
- Each tab keeps its own filters and page. Don't sync those through `localStorage`. The compare or spec list is the opposite: it should persist and update across tabs.

**Back button**
- **Catalog:** Back from a product restores the same page, filters and scroll position. Each page change creates a history entry.
- **Gallery:** Back restores all loaded batches and the exact scroll position. Update the current history entry on each Load more (`replaceState`), so Back doesn't step through batches one at a time. Cache the loaded results, because restoring scroll before the content exists fails.
- **Photo viewer:** Back closes it and leaves the grid where it was. Each photo also has its own shareable URL.

**Stable ordering**
- Sort with a unique tie-breaker so items don't repeat or vanish between pages or batches.
- If the gallery order is shuffled or ranked per visit, keep the seed or snapshot so Back shows the same photos.
- A page number isn't a permanent bookmark, since inventory changes move items. Spec lists should save product IDs, and discontinued products should still resolve with a notice.

**Progress cues**
- **Catalog:** show "Showing 97–144 of 612", mark the current page, and offer Previous, Next, first and last.
- **Gallery:** show "Showing 72 of 1,240" beside the button, with loading, retry and end-of-results states. A failed load keeps what's already on screen.

**Footer and accessibility**
- Don't auto-load on scroll in the gallery, or the footer keeps moving away.
- After Load more, keep the reading position, announce "36 more photos loaded", and keep keyboard order sensible.
- After a catalog page change, move focus to the results heading.
- Reserve image dimensions so the grid doesn't jump. Lazy-load images, and test long gallery sessions on a mid-range phone.

**One thing to test:** open a product from page 3 of a filtered catalog and a photo from the fourth gallery batch, then press Back. Do this on a real phone, including after a refresh.
