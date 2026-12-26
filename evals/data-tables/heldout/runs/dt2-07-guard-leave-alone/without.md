Here's a cleaner version. The repeated inline styles are now in one stylesheet, the columns are right-aligned by class, and the caption has a clear title. Items, prices and minimums are unchanged.

```html
<style>
  table { border-collapse: collapse; font: 15px/1.4 system-ui, sans-serif; }
  caption { text-align: left; padding-bottom: 12px; color: #444; }
  caption strong { display: block; font-size: 18px; color: #111; }
  th, td { padding: 8px 12px; text-align: left; border-bottom: 1px solid #ddd; }
  th:first-child, td:first-child { padding-left: 0; }
  th:last-child, td:last-child { padding-right: 0; }
  thead th { border-bottom: 2px solid #999; }
  tbody th { font-weight: 400; }
  .num { text-align: right; font-variant-numeric: tabular-nums; }
</style>

<table>
  <caption>
    <strong>Autumn wholesale price list</strong>
    Effective October 1. Prices are per unit and exclude delivery.
  </caption>
  <thead>
    <tr><th scope="col">Item</th><th scope="col">Unit</th><th scope="col" class="num">Price (USD)</th><th scope="col" class="num">Minimum order</th></tr>
  </thead>
  <tbody>
    <tr><th scope="row">Sourdough loaf</th><td>800 g</td><td class="num">4.20</td><td class="num">6</td></tr>
    <tr><th scope="row">Seeded rye</th><td>700 g</td><td class="num">4.60</td><td class="num">6</td></tr>
    <tr><th scope="row">Cardamom bun</th><td>each</td><td class="num">1.35</td><td class="num">24</td></tr>
    <tr><th scope="row">Pear and almond tart</th><td>20 cm</td><td class="num">14.00</td><td class="num">2</td></tr>
    <tr><th scope="row">Pumpkin loaf</th><td>600 g</td><td class="num">6.75</td><td class="num">4</td></tr>
  </tbody>
</table>
```

Before you send it:

- **Date:** it's now late December, so check that the autumn list and its October 1 date are still what you want the café owners to get.
- **Email:** some email programs strip `<style>` blocks. If you're pasting this into an email body, I can put the styles back inline. As an attachment or web page, it's fine as it is.
