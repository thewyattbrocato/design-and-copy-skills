**The decimal points don't line up.** Right-alignment lines up the *end* of each string, and your rows have 0, 1, 2 or 3 decimal places. So the same place value (ones, tens, hundreds) lands in a different horizontal position on each row. The font is unlikely to be the cause, since Trebuchet MS and Verdana normally draw all digits at the same width.

**The fix is to give every row the same number of decimals.** Three keeps all the precision you have:

```
12,030.250 km    ← how the widest row looks
 1,204.500 km
    98.000 km
     7.125 km
   640.000 km
```

```js
const fmt = new Intl.NumberFormat('en-US', {
  minimumFractionDigits: 3,
  maximumFractionDigits: 3,
});
cell.textContent = `${fmt.format(value)} km`;
```

```css
td.distance {
  text-align: right;
  white-space: nowrap;
  font-variant-numeric: tabular-nums; /* safeguard if the font changes */
}
```

If one decimal is enough for this report, set both values to `1`. It's easier to scan, but 7.125 will display as 7.1 and 12,030.25 as 12,030.3.

**If the trailing zeros would imply precision you don't have** (98 might not mean 98.000), keep the digits as they are and align on the decimal point. Put the fraction in a fixed-width box:

```html
<td class="distance">98<span class="frac"></span> km</td>
<td class="distance">7<span class="frac">.125</span> km</td>
```

```css
.frac {
  display: inline-block;
  width: 2.3em;      /* fits "." plus 3 digits in these fonts; adjust if needed */
  text-align: left;
}
```

This lines up the place values, at the cost of a gap before "km" on shorter values. Moving the unit into the header ("Distance (km)") removes that gap and the repetition, and I'd do that with either approach.
