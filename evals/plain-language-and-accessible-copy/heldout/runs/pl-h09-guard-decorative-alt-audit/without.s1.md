**Change #2, #3, and #4** to `alt=""`. **Leave #1, #5, and #6 alone** (with one quick check on #5).

### Change these to `alt=""`

- **#2 (`gold-rule.svg`)** — Purely decorative divider. Change to `<img src="gold-rule.svg" alt="">` so screen readers skip it instead of announcing *"Horizontal gold brush stroke decorative divider line"* between every article. (Even better: handle it with CSS.)
- **#3 (`splash.png`)** — Purely decorative background graphic. Change to `<img src="splash.png" alt="">` so it doesn't interrupt the pull quote. (Moving it to a CSS `background-image` keeps it out of the accessibility tree altogether.)
- **#4 (`cal.svg`)** — Redundant icon next to visible link text. Change to `<img src="cal.svg" alt="">` so screen readers announce *"Upcoming events, link"* instead of *"Calendar icon Upcoming events, link."*

> Don't delete the `alt` attribute altogether on #2–#4—an empty `alt=""` tells screen readers to ignore the image, whereas omitting `alt` causes many to read out the filename (`gold-rule.svg`, `cal.svg`, etc.).

### Leave these alone

- **#1 (`pantry.jpg`)** — Concise, concrete, and directly relevant to the article without filler like *"Photo of…"* (assuming apples, carrots, and volunteers are what's actually pictured).
- **#5 (`map.png`)** — Good short summary, and naming *"Map showing…"* is helpful because the format itself signals spatial info. One check: make sure any other wayfinding details on the map (street address, cross streets, parking, transit, or directions to the west-side ramp) are also written out as normal text in the "How to find us" section—don't rely on `alt` text to carry full map directions.
- **#6 (`van.jpg`)** — Clear, factual, and matches the paragraph's subject without unnecessary verbosity. (Just verify it's visually accurate and not merely repeating a caption word-for-word right underneath.)
