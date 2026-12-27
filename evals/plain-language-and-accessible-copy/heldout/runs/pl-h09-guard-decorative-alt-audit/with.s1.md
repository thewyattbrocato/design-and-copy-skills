| # | Action | Updated markup / current value | Reason |
| --- | --- | --- | --- |
| 1 | **Leave alone** | `alt="Volunteers packing boxes of apples and carrots at the Saturday pantry"` | Concise, accurate, context-relevant informative photo; no `"Photo of"` prefix or filler. |
| 2 | **Change** | `<img src="gold-rule.svg" alt="">` | Purely decorative divider; describing it adds screen-reader noise. Empty `alt=""` hides it silently. |
| 3 | **Change** | `<img src="splash.png" alt="">` | Purely decorative background graphic behind a pull quote; use empty `alt=""` (or apply it via CSS `background-image`). |
| 4 | **Change** | `<a href="/events"><img src="cal.svg" alt=""> Upcoming events</a>` | Icon sits beside visible link text conveying the same thing; without `alt=""`, screen readers announce `"Calendar icon Upcoming events"`. |
| 5 | **Leave alone** | `alt="Map showing the pantry entrance off Oak Street with accessible ramp on the west side"` | Informative, concise, and surfaces the key entrance and accessibility details. |
| 6 | **Leave alone** | `alt="Refrigerated delivery van parked outside the Oak Street warehouse"` | Accurate, concise, and tied directly to the surrounding paragraph; no `"Photo of"` prefix. |

**Notes:**
- For items 2–4, keep the empty `alt=""` attribute rather than omitting `alt` altogether—a missing attribute can cause screen readers to announce the filename.
- For item 5, if `map.png` shows additional wayfinding details (such as turns, cross streets, or parking) that are not already in the "How to find us" text, include them as plain text alongside the map.
