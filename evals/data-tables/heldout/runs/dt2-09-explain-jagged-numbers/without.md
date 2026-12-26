The cause is the **differing number of decimal places**. Right-alignment lines up the end of each cell (the `km`), so each decimal point, and every digit left of it, lands in a different spot. Your fonts are unlikely to be the problem, since Trebuchet MS and Verdana both use equal-width digits by default.

**Fix: give every row the same number of decimals.**

```js
const fmt = new Intl.NumberFormat('en-US', {
  minimumFractionDigits: 3,
  maximumFractionDigits: 3,
});

cell.textContent = `${fmt.format(value)} km`;
```

```
 1,204.500 km
    98.000 km
12,030.250 km
     7.125 km
   640.000 km
```

Three places shows all these values without rounding. If one decimal is enough for comparing distances, set both options to `1`. That is easier to read, but 12,030.25 will show as 12,030.3 and 7.125 as 7.1.

**If each row must keep its own precision** (say, because it reflects how accurately it was measured), pad with invisible characters so the decimal points still line up:

```html
<td class="num">1,204.5<span class="pad">00</span> km</td>
<td class="num">98<span class="pad">.000</span> km</td>
<td class="num">7.125 km</td>
```

```css
.num { text-align: right; font-variant-numeric: tabular-nums; white-space: nowrap; }
.pad { visibility: hidden; }
```

`tabular-nums` is only a safeguard here, in case the font stack changes later. You could also move "km" into the header, "Distance (km)", to cut the repetition in the column.
