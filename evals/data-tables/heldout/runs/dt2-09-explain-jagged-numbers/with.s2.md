**The cause is the varying number of decimal places.** Right alignment lines up the *last character* of each cell, not the decimal point. In `7.125` and `640.0`, the last digits line up, but one is in the thousandths place and the other in the tenths, so place values drift sideways. `98` has no decimal part, so its 8 sits under other rows' decimals.

**The fix is to align on the decimal point.** Give the fractional part a fixed-width slot, and move "km" into the header:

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
  width: 4ch;          /* room for "." plus 3 digits */
  text-align: left;
}
```

The result:

```
Distance (km)
     1,204.5
        98
    12,030.25
         7.125
       640.0
```

- **Precision:** I wouldn't pad everything to three decimals, because `98.000` claims a precision that `98` may not have. If all these distances are really measured to the same precision and you're happy to round, a fixed count such as one decimal plus plain right alignment is simpler.
- **Longer decimals:** if a value can have more than three decimal places, widen `.frac` to match.
- **Font:** your stack is unlikely to be the main problem, as Trebuchet MS and Verdana digits are generally equal-width already. `tabular-nums` is there as a safeguard and can't add equal-width digits to a font that lacks them.
