**Change 2, 3 and 4 to empty `alt`. Leave 1, 5 and 6 as they are.**

| # | Image | Verdict | Why |
|---|---|---|---|
| 1 | `pantry.jpg` | Leave | It's specific, concise and relevant to the produce article. |
| 2 | `gold-rule.svg` | **Change** to `alt=""` | It's purely decorative, so announcing it only adds noise. |
| 3 | `splash.png` | **Change** to `alt=""` | It's a background graphic with no information. The pull quote carries the content. |
| 4 | `cal.svg` | **Change** to `alt=""` | The link would be read as "Calendar icon Upcoming events". The visible text already names it. |
| 5 | `map.png` | Leave | It gives what visitors need: the street, the entrance and where the ramp is. |
| 6 | `van.jpg` | Leave | It describes the van in the context of the paragraph. |

The corrected lines:

```html
<img src="gold-rule.svg" alt="">
<img src="splash.png" alt="">
<a href="/events"><img src="cal.svg" alt=""> Upcoming events</a>
```

Keep the `alt` attribute even when it's empty. If it's removed entirely, some screen readers read out the filename instead.

I haven't seen the images, so the verdicts on 1, 5 and 6 assume the descriptions match what's in them.
