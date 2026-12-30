**Nearly all your colors are the same greyed olive-khaki at a similar middle lightness.** Low saturation reads as "tired", yellow-green greys read as "muddy", and the lack of light-dark contrast means nothing stands out.

| What's wrong | Now (approx. contrast) | Target |
|---|---|---|
| Body text nearly disappears into the page | `#a39b82` on `#cfc8b0`: **1.7:1** | 4.5:1 |
| Links fade into the page and look like body text | `#9c8b5e`: **2.0:1** on page, 1.3:1 against text | 4.5:1 on page |
| Button labels are weak, if they're white | **4.0:1** primary, **3.7:1** secondary | 4.5:1 |
| Primary and secondary buttons look like equals | both dull olive, almost the same lightness | clearly different weight |
| Errors don't jump out | `#b5654a`: **2.6:1** | 4.5:1 |

Darkening the text would fix readability but not the mood. For warm and friendly, I'd keep the warmth in a cream page, brown text and an apricot accent, and give the actions a clean, deep teal:

| Role | New color | Contrast | Why |
|---|---|---|---|
| Page background | `#fff8ef` cream | | Warm and light, not khaki |
| Body text | `#33271f` dark brown | 13.7:1 on page | Softer than black, very readable |
| Primary button | `#0f6e66` teal, white label | 6.1:1 | Calm and trustworthy, and clearly the main action |
| Secondary button | `#d9eeea` fill, `#0b524c` label, `#0f6e66` border | 7.5:1 label | Same family, visibly quieter |
| Links | `#0f6e66`, underlined | 5.8:1 on page | Obviously clickable |
| Highlight | `#f4a261` apricot, `#33271f` text on it | 7.0:1 | The friendly spark, for badges and illustration accents |
| Error messages | `#b3261e` red, with an icon | 6.2:1 on page | Unmistakably a problem |

I split your "highlight / links" into two roles because apricot is too light for link text on cream (about 2:1). Use it as a fill, in small doses.

If teal feels too clinical for your brand, the alternative is a deep terracotta lead. It's cozier, but it sits close to error red, so errors would have to rely more on icons and wording.
