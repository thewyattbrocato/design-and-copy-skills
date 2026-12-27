**Change 2, 3, and 4** (all three should use an empty `alt=""` attribute). **Leave 1, 5, and 6 alone.**

### Change (set to `alt=""`)

- **2. `gold-rule.svg`** — Change to `alt=""`.
  - Purely decorative divider. Describing it adds noise for screen reader users. *(Optionally, use `<hr>` or CSS borders instead of an `<img>`.)*
- **3. `splash.png`** — Change to `alt=""`.
  - Purely decorative background graphic behind a pull quote, so assistive tech should skip it. *(Optionally, apply it as a CSS `background-image` instead.)*
- **4. `cal.svg`** — Change to `alt=""`.
  - The adjacent link text (`Upcoming events`) already states the link's purpose. Leaving `alt="Calendar icon"` makes screen readers announce redundant text like *"Calendar icon Upcoming events, link."*

> **Important:** Use `alt=""` (empty string, no space) rather than removing the `alt` attribute altogether—a missing `alt` can cause screen readers to read the raw filename (e.g., `cal.svg`).

### Leave alone

- **1. `pantry.jpg`** — Informative, concise, and specific to the article without filler like *"Photo of…"*
- **5. `map.png`** — Clearly states the key spatial and accessibility details (Oak Street entrance, west-side ramp). Using *"Map showing…"* is appropriate here because the graphic type is useful context. *(Just verify that any other critical wayfinding details on the map—cross streets, parking, transit stops, signage—are also written in the surrounding section text.)*
- **6. `van.jpg`** — Concise, relevant description that complements the paragraph without filler.
