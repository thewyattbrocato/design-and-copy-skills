On a phone, stop showing it as a table. A rep on a call is looking up one order, not comparing columns, so show **a search box and a list of compact order rows that expand on tap**. Dispatchers keep the table as it is.

**What the rep sees** (made-up data):

```
┌──────────────────────────────────┐
│ 🔍 Name, order # or tracking #   │  ← stays pinned at top
├──────────────────────────────────┤
│ Dana Whitfield        ● Shipped  │
│ #10482 · Dec 22          $148.50 │
│ 2 desk lamps, 1 power strip    ⌄ │
├──────────────────────────────────┤
│ Marcus Oyelaran       ▲ On hold  │
│ #10479 · Dec 21           $62.00 │
│ Replacement filter, 3-pack     ⌄ │
└──────────────────────────────────┘
```

**Tapping a row** opens it in place:

```
┌──────────────────────────────────┐
│ Dana Whitfield        ● Shipped  │
│ #10482 · Dec 22          $148.50 │
│ 2 desk lamps, 1 power strip    ⌃ │
│                                  │
│ Ship method    Ground            │
│ Tracking       1Z999AA101234     │
│                84        [Copy]  │
└──────────────────────────────────┘
```

**The details**

- **Line 1:** customer and status, the two things needed first: "am I looking at the right person, and where's their order?" Status is always a word, with shape and color as extra cues.
- **Line 2:** order number, date and total, to tell apart several orders from the same customer.
- **Line 3:** items, cut to one line. The expanded row shows the full text. Callers often describe what they bought rather than quote a number.
- **Expanded:** ship method and the full tracking number, wrapped rather than cut off, with a Copy button. If you know the carrier, make the number a link to its tracking page.
- **No tracking yet:** show "Not yet assigned", not a blank.
- **Search:** matches partial customer names, order numbers with or without "#", and the last few characters of a tracking number. It should search all orders, not only those already loaded.
- **Order:** newest first. A name search then puts the latest order at the top.
- **No matches:** "No orders match 'Whitfeld'", with a button to clear the search.
- **No sideways scrolling:** long names wrap, and body text stays around 16px.

**Building it:** switch to this layout below roughly 700px, then adjust to where your table actually starts to overflow. Use a list with a real button for each row's expand control, so screen readers get the same structure the eye does.

I've assumed reps mostly start from a name or order number. If they need to scan for something else, such as every held order, add status filter buttons under the search box. If you share the table's code, I can build this into it.
