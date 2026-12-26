On a narrow screen, replace the table with a **searchable list of cards, one per order**, with no sideways scrolling. A rep on a call needs to find the order, then answer "where is it?"

**Top of screen (stays put while scrolling)**

A search box labeled "Customer, order # or tracking #", matching partial entries. Newest orders come first.

**Each card, collapsed**

```
┌─────────────────────────────────────┐
│ Acme Hardware             [Shipped] │
│ #10482 · Dec 22                     │
│ 3 × hinge set, 1 × door closer…     │
└─────────────────────────────────────┘
```

- **Customer** is the largest text, because it's usually what the caller gives first. It wraps rather than truncating.
- **Status** sits top right as a word in a colored badge, so color isn't the only cue.
- **Order number and date placed** tell apart several orders from the same customer.
- **Items** get one line, cut off with "…". This helps with "the one with the door closers".

**Tap a card and it expands in place**

```
┌─────────────────────────────────────┐
│ Acme Hardware             [Shipped] │
│ #10482 · Dec 22                     │
│ 3 × hinge set, 1 × door closer,     │
│ 2 × strike plate                    │
│                                     │
│ Ship method   Ground                │
│ Tracking      1Z999AA1…    [Copy]   │
│ Total         $214.50               │
└─────────────────────────────────────┘
```

- The full items text shows.
- Tracking number appears in full (shortened only in my sketch), with a Copy button. If you know the carrier, link it to their tracking page.
- If there's no tracking yet, say "No tracking number yet" instead of leaving a blank, so the rep knows it isn't a loading problem.

**Behavior that matters on a call**

- Going to another app and back keeps the search and the open card.
- No match shows "No orders match 'acmee'" with a button to clear the search.
- Search covers all orders, not just the ones already loaded on the phone.

**Wide screens** keep the current table, so dispatchers see no change. Switch to cards at the width where the table would start scrolling sideways, rather than by device type.

I've assumed reps mostly look up by customer name or order number. If they usually start from something else, such as "everything that hasn't shipped", add status filter buttons under the search box. Watching a rep take a couple of calls would settle that.
