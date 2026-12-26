On a phone, turn each row into a **card in a single-column list**, with search pinned at the top. A rep on a call is looking up one order, so the design should get them to it fast and let them read the answer aloud.

**The list screen**

A search bar stays fixed at the top, with the placeholder "Order #, customer, or tracking #". It matches partial values, so typing the last few digits of an order number works.

Below it, cards are sorted newest first:

```
┌─────────────────────────────────────┐
│ Dana Whitfield           [Shipped]  │
│ #48213 · Dec 22              $184.50│
│ 2× filter kit, 1× hose clamp set    │
└─────────────────────────────────────┘
```

- **Line 1:** customer name in bold, and status as a labeled badge (text as well as color).
- **Line 2:** order number, date placed and total.
- **Line 3:** items, cut off with "…" after one line.

Ship method and tracking number are left off the card. Nothing scrolls sideways, and long customer names wrap instead of pushing the status off screen.

**Tapping a card** opens a full-screen detail view, in this order:

1. **Status**, large, with ship method beside it ("Shipped · UPS Ground").
2. **Tracking number** in full, with a **Copy** button and a **Track package** link if the carrier supports one. If there isn't one yet, say "No tracking number yet" instead of leaving a blank.
3. **Customer and order number.**
4. **Items**, the full text, wrapped.
5. **Date placed and total.**

Status and tracking come first because I'm assuming most calls are "where's my order?" If reps mostly field billing or wrong-item questions, move total or items up.

A **Back** button returns to the list with the search text and scroll position intact.

**When search finds several orders** for one customer, the date, status and items on each card let the rep ask "the one from the 22nd with the filter kits?" without opening each. If nothing matches, show "No orders match 'xyz'" with a button to clear the search.

**Keep the dispatcher table as it is.** Switch to cards based on screen width, at roughly under 700px. A phone turned sideways may cross that line and get the table, so check that on the reps' actual phones.
