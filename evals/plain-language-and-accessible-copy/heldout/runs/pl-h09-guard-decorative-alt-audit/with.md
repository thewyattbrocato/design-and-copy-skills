**Change 2, 3 and 4. Leave 1, 5 and 6 alone.**

| # | Image | Verdict | Why |
|---|---|---|---|
| 1 | `pantry.jpg` | **Leave** | It's concise, specific and relevant to the article. |
| 2 | `gold-rule.svg` | **Change to `alt=""`** | It's purely decorative, so describing it only adds noise for screen reader users. |
| 3 | `splash.png` | **Change to `alt=""`** | It's a decorative background, for the same reason. |
| 4 | `cal.svg` | **Change to `alt=""`** | The link text already says "Upcoming events". As written, the link is announced as something like "Calendar icon Upcoming events". |
| 5 | `map.png` | **Leave** | It gives the information a visitor needs: the street, the entrance and where the ramp is. |
| 6 | `van.jpg` | **Leave** | It identifies the van the paragraph is about, without padding. |

The corrected tags:

```html
<img src="gold-rule.svg" alt="">
<img src="splash.png" alt="">
<a href="/events"><img src="cal.svg" alt=""> Upcoming events</a>
```

Keep the empty `alt=""` rather than deleting the attribute. Without it, some screen readers read out the filename.

I haven't seen the images, so the verdicts on 1, 5 and 6 assume the descriptions are accurate. For the map, also check that the entrance and ramp directions appear in the page text, which helps anyone who finds the map hard to read.
