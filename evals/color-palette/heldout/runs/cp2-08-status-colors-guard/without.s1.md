I wouldn't. Status colors need to carry meaning, and a brand palette is built to look good together. Your brand red makes this sharper: **#d93a35 reads as "failed."** If it also marks running or waiting, people will think something broke.

I'd use a fixed set of status colors, kept separate from the brand:

| Status | Color | Hex | Icon idea |
|---|---|---|---|
| Running | Blue | `#257de0` | spinner or partial ring |
| Succeeded | Green | `#0aac23` | check |
| Failed | Red | `#dc3c3d` | ✕ |
| Waiting for approval | Amber | `#fbb315` | pause or person |

- **Always pair color with an icon and a text label.** Red and green are hard to tell apart for many colorblind users. Amber is also faint on white (1.82:1), so don't use it for text; keep labels in your normal text color.
- **Your buttons are the real conflict.** The failed red is nearly identical to your brand red, so a red "Deploy" or "Approve" button beside a red "Failed" badge muddies both. On the dashboard, I'd make routine actions neutral (dark fill or outline) and keep solid red for the logo and brand accents. If the red buttons have to stay, make statuses look clearly unlike buttons: an icon plus a label, with no solid pill.
- **"Waiting for approval" should stand out**, because it's the one state that needs someone to act. Consider sorting it near the top, next to failures.

You can still be creative and on-brand in the header, navigation, empty states, illustrations and typography. 

These hex values are a starting point from a reference palette. I haven't tested this particular set together for colorblind separation or against your backgrounds, including dark mode. I can mock up the status row with your red to compare the button options.
