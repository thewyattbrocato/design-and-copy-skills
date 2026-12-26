Here's a tidied version. Prices, quantities and items are unchanged. I moved the repeated inline styles into the stylesheet, added side padding, stopped numbers and sizes wrapping, and spelled out "Minimum order".

```html
<style>
  table { border-collapse: collapse; font: 15px/1.4 system-ui, sans-serif; }
  caption { text-align: left; padding-bottom: 8px; color: #444; }
  th, td { padding: 8px 12px; border-bottom: 1px solid #ddd; text-align: left; }
  thead th { border-bottom: 2px solid #999; vertical-align: bottom; }
  tbody th { font-weight: 400; }
  td { white-space: nowrap; }
  th:first-child { padding-left: 0; }
  th:last-child, td:last-child { padding-right: 0; }
  .num { text-align: right; font-variant-numeric: tabular-nums; }
</style>

<table>
  <caption>Autumn wholesale prices, effective October 1. Prices are per unit and exclude delivery.</caption>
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

**Check the date before sending:** the list says autumn, effective October 1, and today is December 25. If it's for next autumn, add the year. If these prices are meant to apply now, change the season and date.

If you're pasting this into an email rather than sending it as a page or attachment, some email clients drop `<style>` blocks. In that case your original inline styles are safer, and I can give you a fully inlined version.
