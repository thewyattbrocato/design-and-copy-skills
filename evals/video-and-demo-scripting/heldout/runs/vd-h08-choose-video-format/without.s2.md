| Spot | Format |
|---|---|
| Feature page: drag-and-drop rescheduling | **Short looping clip** |
| Expired OAuth refresh token | **Written guide** |
| Multi-cloud IAM role setup | **Written guide** |

**1. Feature page: looping clip.** The selling point is motion: a shift is dragged, a conflict appears, and it snaps into place. Text describes that poorly. Aim for about 6–10 seconds showing one conflict and one resolution, with no narration, since visitors are skimming and may have sound off.

**2. OAuth error: written guide.** People arrive mid-failure, often by searching the error string, and want the fix now. Text is searchable, scannable, copyable and cheap to update. Lead with the exact error message, then the likely causes, the re-authorization steps, and how to confirm it worked.

**3. IAM setup: written guide.** Security admins need to copy policies and role names exactly, review permissions before granting them, work at their own pace and often hand the steps to change control. Use a tab or section per cloud, with prerequisites, least-privilege policy blocks, a verification step and rollback. If marketing wants video here, add a short narrated overview of the trust model as a supplement, never as the only source of any step.

## Accessibility deliverables for the clip
These follow WCAG 2.2:

- **Pause control:** required if the clip autoplays, runs longer than 5 seconds and sits alongside other content (2.2.2, Level A).
- **Text alternative:** a visible description covering what the animation shows (1.2.1, Level A). For example: "Dragging Sam's shift onto an overlapping slot highlights the conflict, then snaps the shift to the next open time." Make sure that matches what the product really does.
- **No flashing** more than three times per second (2.3.1, Level A). Check any conflict highlight.
- **Reduced motion:** show a still frame with a play button when `prefers-reduced-motion` is set. This is good practice rather than an AA requirement.
- **Accessible controls and visuals:** the pause/play button works by keyboard and has a label, and the conflict is signaled by more than color, such as an icon or text.

## If you add the narrated IAM overview
- Synchronized, human-reviewed captions (1.2.2, A)
- Audio description, or narration that speaks everything important shown on screen (1.2.5, AA)
- A full transcript, including relevant on-screen actions
- A keyboard-accessible player with no autoplay
- Legible on-screen text and sufficient contrast

**Also check the product itself:** WCAG 2.2 criterion 2.5.7 (AA) requires a way to do dragging actions with a single pointer without dragging, such as select a shift, then click the destination. Keyboard access is a separate requirement (2.1.1). A captioned or described clip doesn't satisfy either one.
