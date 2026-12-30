**Change 2, 3 and 4 to empty alt text (`alt=""`). Leave 1, 5 and 6 as they are.**

| # | Image | Verdict | Why |
|---|---|---|---|
| 1 | `pantry.jpg` | Leave | It concisely describes a photo that adds to the produce article. |
| 2 | `gold-rule.svg` | **Change** | It's purely decorative, so a screen reader shouldn't announce it. |
| 3 | `splash.png` | **Change** | It's a decorative background, and describing it interrupts the pull quote. |
| 4 | `cal.svg` | **Change** | The link text already says what it is. It's currently read as something like "Calendar icon Upcoming events". |
| 5 | `map.png` | Leave | It gives the useful information: the entrance, the street and the ramp location. |
| 6 | `van.jpg` | Leave | It describes what the photo shows and fits the paragraph. |

The fixes:

```html
<img src="gold-rule.svg" alt="">
<img src="splash.png" alt="">
<a href="/events"><img src="cal.svg" alt=""> Upcoming events</a>
```

Keep the `alt` attribute and leave it empty. If you remove it entirely, some screen readers read out the filename instead.

For your junior developer, a useful test is: "If this image disappeared, what information would the reader lose?" If the answer is nothing, or nothing that isn't already in the adjacent text, use `alt=""`.

For the map, also check that the page text gives the address and accessible-entrance directions, since that helps anyone who can't make out the map. I haven't seen the images, so the "leave" verdicts assume the descriptions are accurate.
