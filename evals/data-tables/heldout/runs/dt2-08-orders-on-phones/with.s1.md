On a phone, replace the table with a **searchable list of orders**. A rep on a call is looking up one order, not comparing columns, so each order should be identifiable at a glance and open for the details.

**The list** (example data is made up):

```
┌──────────────────────────────────┐
│ 🔍 Name, order # or tracking #   │  ← stays at top
├──────────────────────────────────┤
│ Dana Whitfield         ◐ Shipped │
│ #10482 · Dec 18                  │
│ 2× desk lamp, 1× monitor arm   ⌄ │
├──────────────────────────────────┤
│ Dana Whitfield       ✓ Delivered │
│ #10117 · Nov 2                   │
│ Office chair                   ⌄ │
└──────────────────────────────────┘
```

- **Line 1:** customer name in bold, and status at the right as a word plus icon, never color alone.
- **Line 2:** order number and date placed.
- **Line 3:** items, cut off with "…" after one line. This helps when the caller says "the one with the lamp."
- **Order:** newest first, since I'd expect most calls to be about recent orders.

**Tapping an order** expands it in place:

```
│ Dana Whitfield         ◐ Shipped │
│ #10482 · Dec 18                  │
│ 2× desk lamp, 1× monitor arm   ⌃ │
│                                  │
│ Tracking   1Z999AA10123456784    │
│            [Copy]  [Track ↗]     │
│ Ship via   UPS Ground            │
│ Total      $184.50               │
```

The full item text shows here. The tracking number wraps if it has to but is never cut off. A missing one reads "Not yet assigned" rather than being blank.

**Search** matters most. It should match partial customer names, order numbers with or without "#", and the last few characters of a tracking number. If nothing matches, show "No orders match 'whitfeld'" with a button to clear the search. Going back from the carrier's page should keep the search and the open order.

**Build notes**
- Switch to this layout below about 600px wide, and leave the dispatchers' table as it is.
- Keep text at 14px or larger (16px in the search box, so iPhones don't zoom in), and make tap targets at least 44px.
- The whole summary block should be a button that announces whether it's expanded. Copy and Track sit outside that button.
- Search all orders on the server, not just the ones already loaded on the phone.

**Check with a couple of reps:** if nearly every call is "where's my order?", they may want ship method visible without tapping. I'd also ask what callers usually have handy. If it's an email address or phone number, search should accept that too, even though it isn't a column today.
