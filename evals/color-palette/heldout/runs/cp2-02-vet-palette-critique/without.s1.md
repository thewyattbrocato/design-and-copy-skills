**Nearly everything is a dusty yellow-olive at medium-to-light strength.** Your background, body text, primary button and link color are all close to the same hue, with low saturation. Yellow is especially unforgiving there: once you gray and darken it, it reads as khaki. That gives you "muddy," and the lack of light-dark contrast gives you "tired."

It's also a readability problem:

| Element | Contrast now | Target |
|---|---|---|
| Body text on background | **1.7:1** | 4.5:1 |
| Links on background | **2.0:1** | 4.5:1 |
| Error messages on background | **2.6:1** | 4.5:1 |
| White label on primary button (if white) | **4.0:1** | 4.5:1 |
| White label on secondary button (if white) | **3.7:1** | 4.5:1 |

Body text is the urgent one. Someone reading care instructions on a phone while worried about a sick dog would struggle.

**Warm doesn't have to mean brown.** It comes across better from a clean cream, a deep brown for text and one cheerful accent, with a clear color for actions:

| Role | New color | Contrast |
|---|---|---|
| Page background | `#FFF8F0` cream | n/a |
| Body text | `#33261F` cocoa | about 14:1 on cream |
| Primary buttons | `#1F6F6A` teal, white label | about 6:1 |
| Secondary buttons | teal outline and teal label, no fill | about 5.6:1 |
| Links | `#1F6F6A` teal, underlined | about 5.6:1 |
| Highlight | `#FFB38A` apricot, cocoa text on it | about 8:1 |
| Error messages | `#B3261E` red, with an icon | about 6:1 |

- **Apricot is for surfaces only,** such as badges, illustration backgrounds and selected states. It's too light to use as text on cream.
- **The secondary button becomes an outline** so it no longer competes with the primary one.
- **Teal leads instead of terracotta** so that "Start video call" never looks like an error. If you'd rather have a coral-led brand, that can work, but the error styling would need more care to stay distinct.

For a quick test, change only the background and body text first. I expect that alone will remove much of the tiredness.
