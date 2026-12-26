On a phone, I'd replace the sideways-scrolling table with **a search box and a list of compact order summaries that open on tap**. A rep is finding one order and answering questions about it, not comparing columns. Dispatchers keep the table as it is.

**What the rep sees first**

```
┌──────────────────────────────────┐
│ 🔍 Name, order # or tracking #   │
├──────────────────────────────────┤
│ Dana Whitfield           Shipped │
│ 2 × desk lamp, 1 × shade         │
│ #10482 · Dec 21 · $148.00      ⌄ │
├──────────────────────────────────┤
│ Dana Whitfield         Delivered │
│ Floor lamp                       │
│ #10117 · Nov 3 · $212.50       ⌄ │
└──────────────────────────────────┘
```

- **Line 1:** customer name in bold, status on the right. Status is always a word, with color only as an extra cue.
- **Line 2:** items, cut off at one line. This helps when a caller says "the order with the lamps."
- **Line 3:** order number, date placed and total.

The search box stays pinned at the top. It should match partial names, order numbers with or without "#", and tracking numbers. Results are newest first, since I'd expect most calls to be about recent orders.

**What they see after tapping an order**

The row expands in place, so their search and scroll position aren't lost:

```
│ Dana Whitfield           Shipped │
│ 2 × desk lamp, 1 × shade         │
│ #10482 · Dec 21 · $148.00      ⌃ │
│                                  │
│ Ship method   Ground             │
│ Tracking      1Z999AA10123456784 │
│               [Copy]   [Track ↗] │
```

The full item text appears here, wrapped. The tracking number is never cut off: it wraps if it has to, and is shown in a font where digits are easy to read aloud. **Copy** lets the rep paste it into a message, and **Track** opens the carrier's page. If there's no tracking number yet, show "Not shipped yet" instead of a blank and hide both buttons.

**Details that matter**

- The whole summary is the tap target, not just the arrow.
- Nothing scrolls sideways, and text is at least 14px.
- If a search finds nothing, say "No orders match 'Whitfeild'" and offer a button to clear it.
- If the screen only loads recent orders, search must still cover all of them.
- Switch layouts by available width, at whatever point the eight columns stop fitting, rather than by device type.

**One thing to check with a couple of reps:** what callers usually ask. If it's mostly "where is my order?", move ship method onto line 3 and show the tracking number without a tap for shipped orders.
