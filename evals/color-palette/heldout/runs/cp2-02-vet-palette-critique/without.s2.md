**Almost every color is a greyed olive-khaki at a similar, middling lightness.** That causes both problems:

- **Muddy:** the colors are low in saturation and lean yellow-green. That reads as khaki, cardboard or faded canvas rather than warm. Warmth tends to come from clear creams, corals, apricots and browns.
- **Tired:** there's very little light-dark contrast, so nothing stands out and people have to work to read it.

The second is also a real usability problem, especially for a worried owner reading vet advice on a phone:

| Pairing | Contrast | Usual minimum (WCAG AA, normal text) |
|---|---|---|
| Body text on background | **1.7:1** | 4.5:1 |
| Links on background | **2.0:1** | 4.5:1 |
| Error text on background | **2.6:1** | 4.5:1 |
| White label on primary button | **4.0:1** | 4.5:1 |
| White label on secondary button | **3.7:1** | 4.5:1 |

Your primary and secondary buttons are also nearly the same lightness, so neither looks like the main action.

Here's a palette that keeps it warm and friendly:

| Role | Color | Contrast |
|---|---|---|
| Page background | `#FFF8EF` (cream) | |
| Body text | `#3D2E26` (cocoa) | about 12:1 on cream |
| Primary button | `#1F6F6A` (teal), white label | about 6:1 |
| Secondary button | Cream fill, teal border and label | about 5.6:1 |
| Links | `#1F6F6A`, underlined | about 5.6:1 |
| Highlight | `#FFC56E` (apricot), cocoa text | about 8:1 |
| Error messages | `#B3261E` (red), with an icon | about 6:1 |

The warmth comes from the cream, cocoa and apricot. The teal gives your actions a clear, calm color that stands apart from them. I avoided a terracotta primary button because it would look too much like an error.

Use apricot as a fill behind things, never as text on cream, where it would be too faint. If you share your stylesheet or theme file, I can apply these.
