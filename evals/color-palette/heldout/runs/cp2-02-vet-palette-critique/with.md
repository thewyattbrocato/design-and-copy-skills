**Nearly everything is the same khaki-olive: greyed, and close in lightness.** Nothing stands out, so it reads as muddy and tired. In order of impact:

1. **Body text is close to invisible.** `#a39b82` on `#cfc8b0` is about 1.7:1, and body text needs 4.5:1.
2. **The background is dingy.** `#cfc8b0` is a fairly dark greige, so it pulls down everything on it. Warmth reads better from a light cream.
3. **Buttons and links sink into the page.** They're only about 2.0–2.4:1 against the background. White button labels would also fall short, at about 4.0:1 on primary and 3.7:1 on secondary.
4. **There's no clear lead.** Primary, secondary and highlight look like three versions of one color, so people can't tell what to tap first.
5. **Errors don't stand out.** `#b5654a` is a muted clay, about 2.6:1 on your background.

## A warmer replacement

I kept a warm base and made the lead a deep teal. It feels calm and caring, pairs well with cream and apricot, and stays clearly different from error red.

| Role | Now | New | Contrast |
|---|---|---|---|
| Page background | `#cfc8b0` | `#fdf8f0` cream | base |
| Body text | `#a39b82` | `#33291f` warm brown | 13.5:1 on cream |
| Primary button | `#8a7f5c` | `#1f6f62` teal, white label | 6.0:1 |
| Secondary button | `#7d8a6b` | `#dcefe8` fill, `#17554b` label, `#1f6f62` border | label 7.2:1, border 5.7:1 |
| Links | `#9c8b5e` | `#1f6f62`, underlined | 5.7:1 on cream |
| Highlight (badges, callouts) | `#9c8b5e` | `#f4a259` apricot, `#33291f` text | 6.9:1 |
| Error messages | `#b5654a` | `#b3261e`, with an icon and message | 6.2:1 on cream |

Links and highlights are now separate: apricot is too pale to use for link text on cream. Use it sparingly, so the teal button remains the obvious next step.

For quieter text such as timestamps and hints, use `#6b5d4f` (6.0:1) rather than a paler tan.

I worked out these ratios by hand, so run the final pairs through a contrast checker before launch, including any hover and disabled states you add.
