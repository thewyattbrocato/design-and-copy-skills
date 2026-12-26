Your base is solid: a real `<caption>`, `scope` on headers and tabular numerals. This pass fixes narrow screens, keyboard access and hierarchy, and leaves your rates and wording as they were.

```html
<style>
  .rate-wrap {
    max-width: 720px;
    overflow-x: auto;
    background: #fff;
  }
  .rate-wrap:focus-visible {
    outline: 2px solid #2563eb;
    outline-offset: 2px;
  }
  .rate-table {
    width: 100%;
    min-width: 600px;
    border-collapse: collapse;
    font-family: system-ui, -apple-system, sans-serif;
    font-size: 15px;
    line-height: 1.4;
    color: #0f172a;
  }
  .rate-table caption {
    text-align: left;
    font-size: 17px;
    font-weight: 600;
    padding: 4px 14px 10px;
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
  .rate-table tbody th {
    font-weight: 500;
  }
  .rate-table .num {
    text-align: right;
    font-variant-numeric: tabular-nums;
  }
  .rate-table td.num {
    white-space: nowrap;
  }
  .rate-table tbody tr:hover {
    background: #f8fafc;
  }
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
- **Narrow screens:** `min-width` makes the table scroll instead of crushing five columns.
- **Keyboard access:** the scroll area can now be focused and is labeled by the caption.
- **Dark themes:** a white background keeps your dark text readable if the docs page is dark.
- **Caption:** it's slightly larger, and uses padding because margins on captions behave inconsistently.
- **Hierarchy:** row names are a bit lighter than full bold, and column headers sit on a shared baseline.
- **Small touches:** there's a row hover, and "24 pp" and "36 in" no longer split across lines.

**Confirm with the PM before publishing**
1. **What does "—" mean for softcover rush?** It could read as "not available," "no extra charge" or "ask us." I'd write that out in the cell, such as "Not offered," if that's the case.
2. **What is each rate per?** It could be per copy, per order or per poster, and the table doesn't say.
3. **Are these still the current rates?** "Effective April 2026" may well be right, but it's worth a check.
4. **Are "days" business days?** If so, label the column that way.

I haven't rendered this, so preview it on the docs page at phone width, since the site's own table styles could override some of these.
