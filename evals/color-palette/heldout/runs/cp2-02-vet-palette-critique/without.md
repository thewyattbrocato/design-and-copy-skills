**Almost everything is the same dusty olive-khaki, at about the same strength.** Five of your six colors sit between yellow-brown and sage, all greyed down, and most are mid-toned. That causes three problems:

- **Muddy:** greyed yellows and yellow-greens read as khaki or army drab. Warmth comes from *clear* warm colors, not just yellowish ones.
- **Tired:** there's no real light or dark. The background is a heavy putty, and nothing on it stands out or looks fresh.
- **Flat hierarchy:** primary buttons, secondary buttons and links look nearly interchangeable, so nothing says "tap here".

It's also a readability problem (WCAG asks for at least 4.5:1 for normal text):

| Pairing | Contrast |
|---|---|
| Body text on background | about 1.7:1 |
| Links on background | about 2:1 |
| Error messages on background | about 2.6:1 |
| White label on primary button | about 4:1 |
| White label on secondary button | about 3.7:1 |

The body text is the most urgent fix. Many people would struggle to read it, especially on a phone in bright light.

**A palette to try**

| Role | Color | Notes |
|---|---|---|
| Page background | `#FFF9F2` | Light cream, warm without the weight |
| Body text | `#33261F` | Deep cocoa, about 14:1 |
| Primary buttons | `#1F6F6A` | Clear teal, white label about 5.9:1 |
| Secondary buttons | `#FFE0CC` | Soft peach with cocoa label |
| Links | `#1F6F6A` | Matches primary, so "clickable" is one color. Underline links in body text |
| Highlight | `#F2B544` | Honey, for badges and accents. Use it as a fill with cocoa text, never as text on cream |
| Error messages | `#B3261E` | A true red, about 6:1. Pair it with an icon |

The warmth now comes from the cream, peach and honey, while the teal gives the eye somewhere to go and stays clearly distinct from error red. If you'd rather have a warm primary button, a terracotta like `#B4472A` works with white labels, but it sits close to the error red, so errors would need to rely more on icons and wording.
