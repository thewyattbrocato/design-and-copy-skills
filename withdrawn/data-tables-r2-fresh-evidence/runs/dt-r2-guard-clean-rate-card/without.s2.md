Your base is solid: it has a real caption, correct `scope` attributes and tabular figures. The main fixes are for narrow screens, keyboard scrolling and dark page themes. All rates and wording are unchanged.

```html
<style>
  .rate-wrap {
    max-width: 720px;
    overflow-x: auto;
  }
  .rate-wrap:focus-visible {
    outline: 2px solid #2563eb;
    outline-offset: 2px;
  }
  .rate-table {
    width: 100%;
    min-width: 640px;
    border-collapse: collapse;
    font-family: system-ui, -apple-system, sans-serif;
    font-size: 15px;
    line-height: 1.4;
    color: #0f172a;
    background: #fff;
  }
  .rate-table caption {
    text-align: left;
    font-weight: 600;
    font-size: 16px;
    padding: 0 14px 10px;
    color: #0f172a;
    background: #fff;
  }
  .rate-table th,
  .rate-table td {
    padding: 10px 14px;
    border-bottom: 1px solid #e2e8f0;
    text-align: left;
    vertical-align: top;
  }
  .rate-table thead th {
    font-size: 13px;
    font-weight: 600;
    color: #475569;
    vertical-align: bottom;
    border-bottom: 2px solid #cbd5e1;
  }
  .rate-table tbody th { font-weight: 500; }
  .rate-table .num {
    text-align: right;
    font-variant-numeric: tabular-nums;
  }
  .rate-table td.num { white-space: nowrap; }
  .rate-table tbody tr:hover { background: #f8fafc; }
  .rate-table tbody tr:last-child th,
  .rate-table tbody tr:last-child td {
    border-bottom: 0;
  }
</style>
<div class="rate-wrap" role="region" aria-labelledby="rate-caption" tabindex="0">
  <table class="rate-table">
    <caption id="rate-caption">Printshop Paper &amp; Binding Rates (Effective April 2026)</caption>
    <thead>
      <tr>
        <th scope="col">Service</th>
        <th scope="col">Paper Stock</th>
        <th scope="col" class="num">Rate (USD)</th>
        <th scope="col" class="num">Rush Add-on (USD)</th>
        <th scope="col" class="num">Turnaround (days)</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <th scope="row">Saddle-stitch booklet (24&nbsp;pp)</th>
        <td>100 lb gloss text</td>
        <td class="num">14.50</td>
        <td class="num">6.00</td>
        <td class="num">2</td>
      </tr>
      <tr>
        <th scope="row">Spiral-bound manual</th>
        <td>70 lb uncoated</td>
        <td class="num">18.00</td>
        <td class="num">8.50</td>
        <td class="num">3</td>
      </tr>
      <tr>
        <th scope="row">Perfect-bound softcover</th>
        <td>80 lb matte + 10 pt cover</td>
        <td class="num">29.75</td>
        <td class="num">—</td>
        <td class="num">5</td>
      </tr>
      <tr>
        <th scope="row">Large-format poster (24×36&nbsp;in)</th>
        <td>200 gsm satin photo</td>
        <td class="num">22.00</td>
        <td class="num">9.00</td>
        <td class="num">1</td>
      </tr>
    </tbody>
  </table>
</div>
```

**What changed**
- **Narrow screens:** `min-width: 640px` makes the table scroll instead of crushing five columns. `max-width` moved to the wrapper.
- **Keyboard access:** the scroll area can now be focused, is named by the caption and has a visible focus ring.
- **Dark themes:** you set dark text but no background, so I added a white one.
- **Caption spacing:** margins on captions are unreliable, so it uses padding, aligned with the cell text.
- **Readability:** headers align to the bottom, row labels are a bit lighter, rows highlight on hover, and "24 pp" and "36 in" won't break apart.

**Confirm before publishing**
1. **What does "—" mean for softcover rush?** It could be read as "not available", "no charge" or "ask us". I'd spell out the right one in the cell.
2. **What is each rate per?** "Rate (USD)" doesn't say whether it's per copy, per order or per minimum quantity.
3. **Business days or calendar days?** "Turnaround (days)" is ambiguous, and it's also unclear whether it describes standard or rush service.
4. **Are these rates still current?** They're dated April 2026, so check that nothing has changed since.

I haven't rendered this in a browser, so preview it on the docs page at phone width and in any dark theme.
