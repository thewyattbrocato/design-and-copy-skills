The foundation is sound. The main problem is that **the table shows Meridian Gov's unknown values as real zeros**.

## Keep

- **Status badges:** text plus a distinct shape plus color, so status doesn't depend on color alone. Both color pairs have comfortable contrast.
- **Semantic markup:** a real `<table>` with `thead`, `tbody` and `scope="col"`.
- **Sticky header, light row dividers and roomy padding:** good for scanning a long list.
- **Showing Quarry's `0` seats:** it's a real value, and a useful warning sign next to "Past due".

## Fix before shipping

1. **Meridian's `$0` and `0`.** CS could read this as a churned or free account. Show "Custom PO" for MRR and "Not tracked" for seats, and keep them out of any totals or numeric sorting. The data layer should send `null`, not `0`.
2. **Ambiguous dates.** `03/04/26` can be March 4 or April 3. Use `Mar 4, 2026`. Also, all three dates are in the past under either reading, yet two accounts show "Active". If this isn't just sample data, check the renewal field.
3. **Destructive actions.** Delete looks identical to Edit and sits right beside Pause. Move Pause and Delete into an overflow menu, or at least separate Delete and style it as dangerous. Require a confirmation that names the account; I can't tell from this snippet whether one exists.
4. **Sorting affordance.** Every header has a pointer cursor, including Actions, but nothing here sorts. Remove the cursor, or put a `<button>` in each sortable header and set `aria-sort`.

## Fix next

- **Alignment:** left-align text, and right-align MRR and Seats with `font-variant-numeric: tabular-nums`. Centering makes numbers hard to compare.
- **Currency:** `$450.5` should be `$450.50`. "USD/mo" repeats on every row, so put it in the header.
- **Sticky border:** with `border-collapse: collapse`, the header's bottom border can stay behind when you scroll. Use `separate`.
- **Screen readers:** make account names row headers, hide the badge glyphs, and give buttons account-specific labels.

```css
.sub-table { border-collapse: separate; border-spacing: 0; }
.sub-table thead th { cursor: default; text-align: left; }
.sub-table tbody th, .sub-table tbody td { padding: 10px 12px; border-bottom: 1px solid #e2e8f0; text-align: left; }
.sub-table .num { text-align: right; font-variant-numeric: tabular-nums; }
.muted { color: #475569; }
```

```html
<!-- header -->
<th scope="col" class="num">MRR (USD)</th>

<!-- Meridian row -->
<th scope="row">Meridian Gov (Custom)</th>
<td class="num muted">Custom PO</td>
<td class="num muted">Not tracked</td>
<td>Dec 1, 2026</td>
<td><span class="badge badge-ok"><span aria-hidden="true">●</span> Active</span></td>
<td><button type="button" class="act-btn" aria-label="Edit Meridian Gov">Edit</button></td>
```

Also check what **Invoice** and **Pause** do for Meridian. If they call Stripe, they may fail or do the wrong thing for a PO contract, so you may need to disable them with a visible reason.
