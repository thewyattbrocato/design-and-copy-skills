**Change (items 2, 3, and 4)** — replace their `alt` text with `alt=""`:

2. **Change** — purely decorative divider; describing it adds screen-reader noise.
   ```html
   <img src="gold-rule.svg" alt="">
   ```
3. **Change** — purely decorative background behind a pull quote.
   ```html
   <img src="splash.png" alt="">
   ```
4. **Change** — redundant icon beside visible link text; keeping the text makes screen readers announce "Calendar icon Upcoming events."
   ```html
   <a href="/events"><img src="cal.svg" alt=""> Upcoming events</a>
   ```

**Leave alone (items 1, 5, and 6)** — all three are informative, concise, context-relevant, and skip redundant `"Image of"` / `"Photo of"` prefixes:

1. **Leave alone** — `alt="Volunteers packing boxes of apples and carrots at the Saturday pantry"` adds concrete detail to the produce-distribution article.
5. **Leave alone** — `alt="Map showing the pantry entrance off Oak Street with accessible ramp on the west side"` gives the key wayfinding takeaway concisely.
6. **Leave alone** — `alt="Refrigerated delivery van parked outside the Oak Street warehouse"` accurately describes the subject in context.

**Notes**
- Use an empty attribute (`alt=""`), not a missing `alt` attribute; removing `alt` entirely causes some screen readers to read the filename (`gold-rule.svg`, `splash.png`, `cal.svg`).
- For item 5, if the map shows extra details readers need (cross streets, parking, transit stops, or turn-by-turn directions), add them as regular text in the "How to find us" section instead of packing them into `alt`.
