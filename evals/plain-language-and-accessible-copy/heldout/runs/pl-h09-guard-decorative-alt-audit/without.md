**Change 2, 3 and 4 to an empty `alt=""`. Leave 1, 5 and 6 as they are.**

| # | Image | Verdict | Why |
|---|---|---|---|
| 1 | Pantry volunteers | **Leave** | It's informative and describes what matters for the article. |
| 2 | Gold rule divider | **Change** to `alt=""` | It's purely decorative, so a description only interrupts screen reader users. |
| 3 | Watercolor splash | **Change** to `alt=""` | Also decorative. |
| 4 | Calendar icon | **Change** to `alt=""` | The link would be announced as "Calendar icon Upcoming events". The visible text already names it. |
| 5 | Entrance map | **Leave** | It gives the information a visitor needs: the street, the entrance and the ramp's side. |
| 6 | Delivery van | **Leave** | It's concise and matches the paragraph's subject. |

The fixes:

```html
<img src="gold-rule.svg" alt="">
<img src="splash.png" alt="">
<a href="/events"><img src="cal.svg" alt=""> Upcoming events</a>
```

Keep the `alt` attribute even when it's empty. If it's missing altogether, some screen readers read out the filename instead.

**A tip for the junior developer:** ask "what would someone miss if this image didn't load?" If the answer is nothing, or the nearby text already says it, use `alt=""`. For 3, moving the splash to a CSS `background-image` would also work well.

For 5, check that the page text also gives the entrance and ramp directions, if it doesn't already. That helps anyone who can't make out the map, not only screen reader users.
