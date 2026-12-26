**Right-alignment lines up the last character of each number, but your rows have different numbers of decimal places** (0, 0, 2, 3 and 1). The decimal points, and so the ones, tens and hundreds, land in different positions. You need to align on the decimal point instead.

Give the fractional part of every cell the same fixed width, including cells that have no fraction:

```html
<th scope="col" class="num">Distance (km)</th>

<td class="num">1,204<span class="frac">.5</span></td>
<td class="num">98<span class="frac"></span></td>
<td class="num">12,030<span class="frac">.25</span></td>
<td class="num">7<span class="frac">.125</span></td>
<td class="num">640<span class="frac">.0</span></td>
```

```css
.num {
  text-align: right;
  white-space: nowrap;
  font-variant-numeric: lining-nums tabular-nums;
}
.frac {
  display: inline-block;
  width: 4ch;          /* room for the point and 3 digits */
  text-align: left;
}
```

The column will then read like this:

```
 1,204.5  
    98    
12,030.25 
     7.125
   640.0  
```

- **Precision:** this keeps each value exactly as recorded. If the differences in decimals are only a formatting accident, and one decimal place is enough for your readers, rounding every value to it is simpler: `1,204.5`, `98.0`, `12,030.3`, `7.1`, `640.0`. Don't pad everything to three places, since that claims precision you may not have.
- **Unit:** I moved "km" into the header so it isn't repeated in every row. The header stays right-aligned with the numbers.
- **Font:** I don't think your font stack is the cause, as Trebuchet MS and Verdana digits are normally equal-width already. `tabular-nums` only has an effect if the font that actually renders supports it.
- **Longer fractions:** if a value can have more than three decimals, increase the `4ch`.
