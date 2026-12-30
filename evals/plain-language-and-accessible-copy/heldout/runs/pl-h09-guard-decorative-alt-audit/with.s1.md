**Change 2, 3 and 4 to `alt=""`. Leave 1, 5 and 6 as they are.**

| # | Image | Verdict | Why |
|---|---|---|---|
| 1 | `pantry.jpg` | **Leave** | It says who is doing what, with what, and when, which suits the article. |
| 2 | `gold-rule.svg` | **Change** | The divider is purely decorative, so the description is just noise for screen reader users. |
| 3 | `splash.png` | **Change** | The background is decorative too. The pull quote carries the content. |
| 4 | `cal.svg` | **Change** | With "Calendar icon", the link is read as something like "Calendar icon Upcoming events". The visible text already names it. |
| 5 | `map.png` | **Leave** | It gives the useful information: the street, the entrance and which side the ramp is on. |
| 6 | `van.jpg` | **Leave** | It's concise, specific and matches the paragraph about the van. |

The corrected lines:

```html
<img src="gold-rule.svg" alt="">
<img src="splash.png" alt="">
<a href="/events"><img src="cal.svg" alt=""> Upcoming events</a>
```

Keep the empty `alt=""` rather than deleting the attribute. Without it, some screen readers announce the filename.
