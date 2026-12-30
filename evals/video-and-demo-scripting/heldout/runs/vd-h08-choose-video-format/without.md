| Spot | Format | Video accessibility work |
|---|---|---|
| Feature page hero | **Short looping clip** (silent) | Yes |
| Expired OAuth refresh token | **Written guide** | None |
| Multi-cloud IAM role setup | **Written guide** | None, unless you add an optional video |

**1. Feature page: looping clip.** The point is movement: a shift is dragged, a conflict appears, the shift snaps into place. Text makes readers imagine that, while a clip of roughly 6–10 seconds shows it. Show one scenario, hold briefly on the result, and put a one-line headline next to it. Narration would be wasted on a visitor who is skimming.

**2. OAuth error: written guide.** Someone here is blocked and scanning for a fix. Text lets them search the exact error string, jump to their step and copy commands. Lead with the error message verbatim, then the likely cause, the steps to re-authorize, how to confirm it worked, and what to do if it recurs.

**3. IAM setup: written guide.** Security admins need to review permissions before granting them, copy policy JSON or CLI commands exactly, and often route the steps through change approval. Video is poor for all of that and goes stale whenever a cloud console changes. Use a tab per cloud, a prerequisites list, least-privilege policies with each permission explained, and a verification and rollback step. If marketing wants video, add a 2–3 minute narrated overview of how the trust relationships fit together, as a supplement only.

## Accessibility deliverables

The WCAG references are to version 2.2.

**Looping clip (required)**
- **Text alternative** (1.2.1), for example: "A manager drags a shift onto a time that overlaps another. The calendar flags the conflict and snaps the shift to the next open slot." Adjust this to match what the product actually does.
- **Visible pause/play control**, keyboard operable, since auto-motion lasting over 5 seconds needs one (2.2.2, 2.1.1).
- **Reduced-motion support:** when `prefers-reduced-motion` is set, show a still frame with a play button.
- **Conflict state not signaled by color alone** (1.4.1); add an icon or label.
- **No flashing** more than three times per second (2.3.1).
- **No captions needed** as long as it has no audio.

**Optional narrated walkthrough**
- Accurate, human-checked captions (1.2.2)
- Audio description, or narration that says everything shown on screen (1.2.5)
- A full transcript with commands as selectable text
- A keyboard- and screen-reader-accessible player with no autoplay

**Also check the product itself:** WCAG 2.5.7 (level AA) requires that drag-and-drop rescheduling can also be done with a single pointer without dragging, such as selecting a shift and then clicking a destination. Keyboard access is a separate requirement. A clip that only shows dragging won't reveal whether either exists.
