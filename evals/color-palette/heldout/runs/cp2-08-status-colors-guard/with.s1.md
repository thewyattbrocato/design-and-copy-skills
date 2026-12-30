**I wouldn't.** People read status colors by convention, and your brand color is red, which in a deploy tool means "failed". Pulling from the brand palette risks a "succeeded" that doesn't read as success, or a screen where the main button looks like an error. Keep the brand feel in your buttons, links and neutrals, and give statuses their own set:

| Status | Text and icon | Pill background | Contrast (estimated) | Icon |
|---|---|---|---|---|
| Running | `#1d5a96` blue | `#e4f0fb` | 6.1:1 | spinner |
| Succeeded | `#17663a` green | `#e3f4e8` | 6.1:1 | check |
| Waiting for approval | `#7a4d00` amber | `#fdf0d0` | 6.4:1 | pause |
| Failed | `#a8141c` deep red | `#fde7e5` | 6.4:1 | ✕ in an octagon |

**Failed vs. your buttons:** a deeper shade helps, but it's still red next to red. The difference has to come mostly from form: failed is a pale pill with an icon and the word "Failed", while `#d93a35` stays a solid fill used only for actions. Don't make status pills look clickable, or use a solid red badge for failures.

**Color blindness:** red, green and amber can be hard to tell apart, so always show the icon and label, never a colored dot alone.

If your brand palette has a blue, green or amber that clearly reads as that color, you can use it or tune these toward it. Send me the hex codes and I'll check them.
