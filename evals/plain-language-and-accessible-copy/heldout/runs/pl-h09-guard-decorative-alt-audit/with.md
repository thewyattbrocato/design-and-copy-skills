**Change (use empty `alt=""`)**

- **2. `gold-rule.svg`:** `<img src="gold-rule.svg" alt="">` — Purely decorative divider; describing it adds screen-reader noise.
- **3. `splash.png`:** `<img src="splash.png" alt="">` — Ornamental background graphic behind a pull quote; screen readers should skip it.
- **4. `cal.svg`:** `<a href="/events"><img src="cal.svg" alt=""> Upcoming events</a>` — Redundant icon next to visible link text; leaving the description causes screen readers to announce `"Calendar icon Upcoming events"`.

**Leave alone**

- **1. `pantry.jpg`:** Keep as written. It is informative, concise, specific to the article, and avoids `"Photo of"` / `"Image of"` prefixes.
- **5. `map.png`:** Keep as written. It is concise and captures the key entrance and accessibility detail without a redundant prefix.
- **6. `van.jpg`:** Keep as written. It concisely describes what the photo adds to the paragraph without filler or keyword stuffing.

**Notes**

- On items 2–4, keep the empty `alt=""` attribute rather than deleting `alt` altogether; omitting `alt` can cause screen readers to read the filename aloud.
- On item 5, if `map.png` also shows details not already in the "How to find us" text (such as parking, cross streets, or bus stops), add those as plain text near the map instead of expanding the `alt` attribute.
