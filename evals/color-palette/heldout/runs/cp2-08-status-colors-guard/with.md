**Not for the statuses.** Your brand color is red, and on a deploy dashboard red already means "failed". A "Deploy" button and a failure badge in the same red would blur "click this" with "something broke". Keep #d93a35 for actions and brand moments, and use conventional status colors:

| Status | Text | Fill | Icon and label | Contrast (est.) |
|---|---|---|---|---|
| Running | `#1d4ed8` | `#e8effd` | spinner, "Running" | about 5.8:1 |
| Succeeded | `#17663a` | `#e6f4ea` | check, "Succeeded" | about 6:1 |
| Waiting for approval | `#8a5300` | `#fdf0d5` | pause, "Needs approval" | about 5.5:1 |
| Failed | `#ffffff` | `#9f1239` | ✕, "Failed" | about 8:1 |

- **Failed is a solid, deep crimson.** It stands out in a list of pale badges, and it's darker and cooler than your button red. Shade alone won't separate them, so the badge shape, icon and word matter. Don't style it like a button.
- **Every status gets an icon and a word.** Red-green color blindness affects a meaningful share of users, so color can't carry the meaning alone.

You can still make it feel on-brand through the header, logo, primary buttons, selected navigation and neutrals with a very slight warm tint. Status badges that look familiar are a feature, because people read them without learning your palette.

One thing to watch: white on #d93a35 is about 4.5:1, which only just passes for normal-size text, so don't lighten it for hover states. Darken it instead.
