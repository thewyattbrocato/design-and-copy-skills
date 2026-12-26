The structure is sound, but I wouldn't ship it yet: it shows CS two false zeros, unclear dates and an easy-to-hit Delete button.

## Keep
- **Real table markup:** `<table>`, `<thead>`, `<tbody>` and `scope="col"`.
- **Status badges:** each has a word, a shape and a color, and the text colors read well on their backgrounds.
- **Light row separation:** hairlines only, with a slightly darker one under the header, comfortable padding and 14px text.
- **Sticky header** with an opaque background.
- **Column order:** account first, actions last.

## Fix first, in priority order

1. **Meridian Gov shows `$0` and `0` seats.** Those values are untracked, not zero, so CS could read this as a churned or free account. Show "—" with a note explaining why. Quarry's `0` seats is real and should stay.

2. **Renewal dates are ambiguous and all past.** `03/04/26` could be March 4 or April 3. Today is December 25, 2026, and under either reading all three dates have passed, yet two accounts show "Active". This may be sample data. If it's real, check whether the field holds the *last* renewal or is stale. Once the source order is confirmed, use a format like `Mar 4, 2026`.

3. **Delete looks exactly like Edit and sits next to Pause.** Move it into an overflow menu or set it apart, and require a confirmation that names the account (none is visible in this snippet). Twelve solid blue buttons also outweigh the data, so make the routine actions quieter.

4. **Numbers are hard to compare.** Everything is centered, `$450.5` is missing a digit and `USD/mo` repeats on every row. Right-align MRR and Seats with tabular figures, and put the unit in the header: `MRR (USD)`, then `1,200.00` and `450.50`.

5. **Headers look clickable but do nothing.** Remove `cursor: pointer`. If you have sorting code elsewhere or want to add it, use a button inside each sortable header and set `aria-sort`.

## Then
- **Screen readers:** make the account cell `<th scope="row">`, add a `<caption>`, label buttons with the account (`aria-label="Delete Helios Bio"`) and wrap `●`/`▲` in `aria-hidden="true"`.
- **Narrow windows:** wrap the table in a horizontal scroll container so the buttons don't stack. Check that the sticky header still works, since it will then stick to that container rather than the page.

## Sketch of the main fixes

```css
.sub-table thead th { text-align: left; cursor: default; }
.sub-table tbody th, .sub-table tbody td { padding: 10px 12px; border-bottom: 1px solid #e2e8f0; text-align: left; }
.sub-table .num { text-align: right; font-variant-numeric: tabular-nums; }
.act-btn { background: #fff; color: #1d4ed8; border: 1px solid #cbd5e1; white-space: nowrap; }
```

```html
<!-- headers -->
<th scope="col" class="num">MRR (USD)</th>
<th scope="col" class="num">Seats</th>

<!-- Meridian row -->
<th scope="row">Meridian Gov (Custom)</th>
<td class="num">—*</td>
<td class="num">—*</td>

<!-- below the table -->
<p>* Annual PO contract; MRR and seat caps not yet tracked in Stripe.</p>
```

If you total or average MRR anywhere, exclude Meridian and say so, rather than counting it as zero.
