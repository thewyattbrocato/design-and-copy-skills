**Change 2, 3 and 4 to empty alt (`alt=""`). Leave 1, 5 and 6 as they are.**

**Change**

- **2, gold rule:** It's purely decorative, so a screen reader shouldn't announce it.
  `<img src="gold-rule.svg" alt="">`
- **3, watercolor splash:** Also decorative. If you can easily move it to a CSS `background-image`, that's even cleaner.
  `<img src="splash.png" alt="">`
- **4, calendar icon:** The link text already says what it is, so the link currently reads as "Calendar icon Upcoming events."
  `<a href="/events"><img src="cal.svg" alt=""> Upcoming events</a>`

Keep the `alt=""` attribute rather than deleting `alt` altogether. Without it, some screen readers read out the filename.

**Leave alone**

- **1, pantry photo:** It describes what's happening and fits the article.
- **5, map:** It gives the useful information (Oak Street entrance, ramp on the west side) rather than just saying "map". If the map shows other things visitors need, such as parking or a transit stop, put those in the page text.
- **6, van photo:** It's concise and matches the paragraph about the van.

For 1, 5 and 6, I've assumed the descriptions match the images, since I only have the markup.

A rule of thumb for your junior developer: if removing the image would lose no information, use `alt=""`. Otherwise, describe what the reader needs from it.
