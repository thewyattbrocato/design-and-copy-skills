**Right-alignment lines up the last character of each cell, but your values have different numbers of decimal places** (0 to 3). The decimal points land in different spots, so the ones, tens and hundreds digits don't stack. You need to align on the decimal point.

Put the fraction in a fixed-width box, and move "km" to the header:

```html
<th scope="col" class="num">Distance (km)</th>

<!-- one per row -->
<td class="num">1,204<span class="frac">.5</span></td>
<td class="num">98<span class="frac"></span></td>
<td class="num">12,030<span class="frac">.25</span></td>
<td class="num">7<span class="frac">.125</span></td>
<td class="num">640<span class="frac">.0</span></td>
```

```css
.num  { text-align: right; white-space: nowrap; font-variant-numeric: tabular-nums; }
.frac { display: inline-block; width: 4ch; text-align: left; } /* point + 3 digits */
```

The result lines up like this:

```
 1,204.5
    98
12,030.25
     7.125
   640.0
```

- **Precision:** this keeps each value as recorded. If all of them were really measured to the same precision, you could instead show a fixed number of decimals, but don't add zeros that claim accuracy you don't have, or round away digits you do have.
- **Longer fractions:** if a value can have more than three decimals, widen `.frac` to match.
- **Font:** your font stack is unlikely to be the cause, since Verdana and Trebuchet MS digits are normally equal-width already. `tabular-nums` is there as a safeguard.

If the cells are generated from data, split each formatted string at the `.` and wrap the second part, including the point, in the span.
