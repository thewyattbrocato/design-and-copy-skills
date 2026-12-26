Right alignment only lines up the last character of each cell, so two things here are throwing off the columns:

1. **Varying decimal places.** `98`, `640.0`, `12,030.25` and `7.125` have 0, 1, 2 and 3 decimals, so the decimal points land in different places. This is probably most of the jaggedness.
2. **Possibly proportional digits.** If the font gives digits different widths (a `1` narrower than an `8`), places won't stack even with matching decimals. I haven't checked how Trebuchet MS or Verdana draw them on your users' systems. Verdana's digits are, as far as I know, already equal-width.

**Fix the decimals in the formatting code.** Pick one precision for the whole column:

```js
const km = new Intl.NumberFormat('en-US', {
  minimumFractionDigits: 3,
  maximumFractionDigits: 3,
});

cell.textContent = `${km.format(value)} km`;
```

This gives:

```
 1,204.500 km
    98.000 km
12,030.250 km
     7.125 km
   640.000 km
```

I used 3 so that no value gets rounded. If 1 or 2 decimals is enough for your readers, use that, keeping in mind that `7.125` will then display rounded. Padding with zeros can also suggest more measurement precision than you have (`98.000`). If that matters, the alternative is aligning on the decimal point while leaving the digits as they are, which takes more markup.

**Ask for equal-width digits in CSS:**

```css
td.distance {
  text-align: right;
  font-variant-numeric: tabular-nums;
  white-space: nowrap;
}
```

`tabular-nums` only works if the font includes tabular figures; it can't create them. If digits still don't stack after fixing the decimals, set this column in a font that has them, for example `font-family: Arial, sans-serif`.

Since every row is in km, you could also move the unit into the header (`Distance (km)`) to reduce clutter.
