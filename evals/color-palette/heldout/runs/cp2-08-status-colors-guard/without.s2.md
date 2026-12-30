I'd advise against it. In a deploy tool, status colors need to carry meaning people already know, and your brand color already means something: red reads as "failed". Keep brand colors for brand and actions, and use a separate, conventional set for status:

| Status | Color | Icon | Label |
|---|---|---|---|
| Running | Blue `#257de0` | spinner or half-circle | Running |
| Succeeded | Green `#0aac23` | check | Succeeded |
| Waiting for approval | Amber `#fbb315` | pause or clock | Needs approval |
| Failed | Red `#dc3c3d` | ✕ | Failed |

**Your red and the failure red are nearly the same.** `#d93a35` and `#dc3c3d` won't look different to anyone, and shifting "failed" to another shade won't reliably fix that. So separate them by shape and placement:

- **Buttons:** solid red fill with white text, in action areas.
- **Failed status:** a ✕ icon and the word "Failed" in normal dark text, with red on the icon only (or a very pale tint behind it). Never make it a solid red pill, which would look clickable.
- **Approve button:** this is the spot I'd watch. A solid red "Approve" next to a pending deploy can look like "Reject" or "danger". Consider a neutral or dark button for approval actions, even if red stays your primary elsewhere.

**Don't rely on color alone.** Red and green are hard to tell apart for many colorblind users, so every status should have its icon and label. Amber is also faint on white (about 1.8:1 contrast), so don't use it for text. Give its icon a darker outline or glyph.

You can still feel on-brand through your logo, navigation accents, buttons, typography and icon style.

These values come from a reference palette, with blue added for "running". I haven't run a colorblindness check on this exact set of four or tested it on your backgrounds, so do both before shipping, especially if you have a dark mode.
