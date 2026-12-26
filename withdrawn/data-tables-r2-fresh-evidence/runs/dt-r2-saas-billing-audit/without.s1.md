The foundation is sound, but I wouldn't ship it yet: it can tell CS things that aren't true, and it makes deleting an account too easy.

## Keep

- **Status badges** use text, shape and color, so they don't depend on color vision, and both color pairs have comfortable contrast.
- **Semantic table markup** with `thead`, `tbody` and `scope="col"` is right. A real table suits this data.
- **Sticky header** is useful once the list grows.
- **Quiet visual styling**, with consistent padding and light row dividers, is easy to scan.
- **Real `<button>` elements** give you keyboard support for free.

## Fix first

1. **Meridian's `$0` and `0` are false.** Untracked isn't zero. CS could read this as a churned or free account, and sorting or totals would treat it that way. Show "Not tracked · annual PO" and store it as `null`. **Keep Quarry's `0`**, since it's real, and worth noticing next to "Past due".
2. **Delete looks exactly like Edit** and sits right beside Pause. Move it into an overflow menu or separate it with danger styling, and require a confirmation that names the account. Enforce permissions on the server too.
3. **Renewal dates are ambiguous and look stale.** `03/04/26` could be March 4 or April 3. Under either reading, all three dates are already past, yet two accounts show "Active". If this is real data, check the source. Use `Mar 4, 2026`, and flag overdue renewals.
4. **Headers look sortable but nothing here sorts them**, including "Actions". Remove `cursor: pointer`, or add sorting with a button inside each sortable header and `aria-sort`. If a script elsewhere already does this, the buttons and `aria-sort` still apply.

## Fix next

- **Alignment:** left-align text, and right-align MRR and Seats with `font-variant-numeric: tabular-nums`.
- **Money:** put the unit in the header ("MRR (USD)") and format as `1,200.00` and `450.50`.
- **Screen readers:** make the account cell `<th scope="row">`, hide `●` and `▲` with `aria-hidden="true"`, and give buttons specific names such as `aria-label="Delete Helios Bio"`.
- **Sticky border:** with `border-collapse: collapse`, the header's bottom border may not stay with it on scroll. `box-shadow: inset 0 -1px #cbd5e1` is a simple fix.
- **"(Custom)":** make it a separate tag instead of part of the account name.

For Meridian, the cells could look like this:

```html
<th scope="row">Meridian Gov <span class="tag">Annual PO</span></th>
<td class="num muted">Not tracked</td>
<td class="num muted">Not tracked</td>
```

Also check what **Invoice** and **Pause** do for Meridian. If they act on Stripe, they may fail or do the wrong thing for a PO contract, so you might disable them with a visible reason.
