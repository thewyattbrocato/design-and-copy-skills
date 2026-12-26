On a phone, replace the table with a **search box and a list of cards**, and keep the table as it is on big screens. A rep on a call needs to find one order and answer "where is it?", not compare columns.

**The list**

A search box stays pinned at the top, labeled "Name or order number". Matches filter as the rep types, newest first.

```
┌──────────────────────────────────┐
│ 🔍 Name or order number          │
├──────────────────────────────────┤
│ Dana Whitfield         [Shipped] │
│ #48213 · Dec 18 · $142.50        │
│ 2 × filter kit, 1 × hose         │
├──────────────────────────────────┤
│ Dana Whitfield      [Processing] │
│ #48377 · Dec 23 · $38.00         │
│ Replacement gasket set           │
└──────────────────────────────────┘
```

- **Line 1:** customer name in bold, with status at the right as a labeled badge (the word, not just a color).
- **Line 2:** order number, date placed and total.
- **Line 3:** items, cut off at one line with "…". This helps when the caller says "the one with the hose".

Ship method and tracking number are left off the list.

**Tapping a card**

This opens a full-screen detail view, in this order:

1. Status, large, with the customer name and order number
2. Tracking number in full, with a **Copy** button and a **Track package** link if the carrier has a tracking page
3. Ship method
4. Items, full text, wrapped
5. Date placed and total

If there's no tracking number yet, say "No tracking yet" instead of leaving a blank. A Back button returns to the list with the search and scroll position intact.

**Details that matter**

- Nothing scrolls sideways. Long names and tracking numbers wrap.
- Search should ignore case and a leading "#", and match partial names and the last few digits of an order number.
- Search all orders, not just the ones already loaded on the page.
- With no matches, show "No orders match 'whitfeld'" and a button to clear the search.
- Switch layouts by screen width (below about 700px is a reasonable start), so dispatchers see no change.

One assumption to check with a couple of reps: how callers identify themselves. If they often give a phone number, email or tracking number, search should accept those too.
