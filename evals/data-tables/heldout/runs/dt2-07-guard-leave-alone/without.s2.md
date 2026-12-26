I moved the repeated inline styles into the stylesheet, so it should look the same and be much easier to edit. The wording, prices and quantities are unchanged.

```html
<style>
  .prices { border-collapse: collapse; font: 15px/1.4 system-ui, sans-serif; }
  .prices caption { text-align: left; padding-bottom: 8px; color: #444; }
  .prices th, .prices td { padding: 8px 16px 8px 0; border-bottom: 1px solid #ddd; text-align: left; }
  .prices thead th { border-bottom: 2px solid #999; }
  .prices tbody th { font-weight: 400; }
  /* Price and minimum order columns */
  .prices tr > :nth-child(n+3) { text-align: right; font-variant-numeric: tabular-nums; }
</style>

<table class="prices">
  <caption>Autumn wholesale prices, effective Oct 1. Prices per unit, excluding delivery.</caption>
  <thead>
    <tr><th scope="col">Item</th><th scope="col">Unit</th><th scope="col">Price (USD)</th><th scope="col">Min. order</th></tr>
  </thead>
  <tbody>
    <tr><th scope="row">Sourdough loaf</th><td>800 g</td><td>4.20</td><td>6</td></tr>
    <tr><th scope="row">Seeded rye</th><td>700 g</td><td>4.60</td><td>6</td></tr>
    <tr><th scope="row">Cardamom bun</th><td>each</td><td>1.35</td><td>24</td></tr>
    <tr><th scope="row">Pear and almond tart</th><td>20 cm</td><td>14.00</td><td>2</td></tr>
    <tr><th scope="row">Pumpkin loaf</th><td>600 g</td><td>6.75</td><td>4</td></tr>
  </tbody>
</table>
```

**Check the date before sending:** the caption says "Autumn" and "effective Oct 1", but today is December 25. If this is for next autumn, add the year. If it's meant as your current list, update the season and date.
