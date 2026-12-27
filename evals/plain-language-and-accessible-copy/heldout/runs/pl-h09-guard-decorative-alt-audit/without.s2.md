**Change 2, 3, and 4** (all three should use an empty `alt=""`). **Leave 1, 5, and 6 alone.**

### Change to `alt=""`

Keep the `alt` attribute present with an empty string—do **not** delete the attribute entirely, or screen readers may fall back to reading the filename (`gold-rule.svg`, etc.).

2. **`gold-rule.svg` — Change**
   - **Fix:** `<img src="gold-rule.svg" alt="">`
   - **Why:** It is purely decorative. Describing a brush-stroke divider adds noise for screen-reader users. (Longer term, consider rendering it with CSS instead of an `<img>`.)

3. **`splash.png` — Change**
   - **Fix:** `<img src="splash.png" alt="">`
   - **Why:** It is a purely decorative background graphic behind a pull quote, so screen readers should skip it. (Also a good candidate for a CSS `background-image`.)

4. **`cal.svg` — Change**
   - **Fix:** `<a href="/events"><img src="cal.svg" alt=""> Upcoming events</a>`
   - **Why:** The icon is inside a link that already has the visible text "Upcoming events." With `alt="Calendar icon"`, screen readers announce something redundant like *"Calendar icon Upcoming events."* Setting `alt=""` makes the link read cleanly as *"Upcoming events."* *(Note: if the icon were ever used alone without text, it should describe the destination—`alt="Upcoming events"`—not its appearance.)*

### Leave alone

1. **`pantry.jpg` — Leave alone**
   - Concise, accurate, skips filler like "photo of," and conveys concrete scene details relevant to the article.

5. **`map.png` — Leave alone** *(with one content check)*
   - The `alt` text is focused and highlights the two most critical visual details (the Oak Street entrance and the west-side accessible ramp), and naming it a "Map" is helpful context here.
   - **Worth checking:** If the map contains additional wayfinding details readers need (street address, cross streets, parking, or transit stops) that are *not* already in the page text, put those in visible text beside the map rather than packing a long description into `alt`.

6. **`van.jpg` — Leave alone**
   - Concise, specific, and relevant to the accompanying paragraph, without redundant phrasing.
