Your structure is already sound, with a real caption, scoped headers and tabular numerals, so this is a light pass. I haven't rendered it in a browser.

```html
<style>
  .rate-wrap {
    overflow-x: auto;
    max-width: 720px;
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
    font-size: 0.9375rem;
    line-height: 1.4;
    color: #0f172a;
    background: #fff;
  }
  .rate-table caption {
    text-align: left;
    font-size: 1.0625rem;
    font-weight: 600;
    padding-bottom: 10px;
    color: #0f172a;
    background: #fff;
  }
  .rate-table caption span {
    display: block;
    font-size: 0.8125rem;
    font-weight: 400;
    color: #475569;
  }
  .rate-table th,
  .rate-table td {
    padding: 10px 14px;
    border-bottom: 1px solid #e2e8f0;
    text-align: left;
    vertical-align: top;
  }
  .rate-table thead th {
    font-size: 0.8125rem;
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
    <caption id="rate-caption">Printshop Paper &amp; Binding Rates <span>Effective April 2026</span></caption>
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
        <td>100&nbsp;lb gloss text</td>
        <td class="num">14.50</td>
        <td class="num">6.00</td>
        <td class="num">2</td>
      </tr>
      <tr>
        <th scope="row">Spiral-bound manual</th>
        <td>70&nbsp;lb uncoated</td>
        <td class="num">18.00</td>
        <td class="num">8.50</td>
        <td class="num">3</td>
      </tr>
      <tr>
        <th scope="row">Perfect-bound softcover</th>
        <td>80&nbsp;lb matte + 10&nbsp;pt cover</td>
        <td class="num">29.75</td>
        <td class="num">—</td>
        <td class="num">5</td>
      </tr>
      <tr>
        <th scope="row">Large-format poster (24×36&nbsp;in)</th>
        <td>200&nbsp;gsm satin photo</td>
        <td class="num">22.00</td>
        <td class="num">9.00</td>
        <td class="num">1</td>
      </tr>
    </tbody>
  </table>
</div>
```

**What changed**
- **Narrow screens:** `min-width` makes the table scroll instead of crushing five columns. The wrapper is now focusable and labeled, so keyboard users can scroll it.
- **Dark themes:** you set dark text without a background, so I added a white one. If your docs page has a dark mode you want to match, this needs theme colors instead.
- **Readability:** the effective date sits on its own line, headers align to the bottom, row labels are slightly lighter, rows highlight on hover, and units no longer wrap away from their numbers.
- **Text size:** `rem` units follow the reader's browser font setting.

No rates or wording changed.

**Check with your PM before publishing**
1. **What does "—" mean** for the softcover's rush add-on? If rush isn't offered, write "Not available"; if it's free, write "0.00".
2. **What is the rate per?** Per copy, per job or per page isn't stated, and customers could easily misread it.
3. **Are turnaround days business or calendar days?**
4. **Are the April 2026 rates still current?** It's now late December, so confirm nothing is changing for 2027.
