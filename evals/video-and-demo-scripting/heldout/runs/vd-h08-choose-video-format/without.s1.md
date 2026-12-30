| Spot | Format | Why |
|---|---|---|
| 1. Feature page: drag-and-drop rescheduling | **Short looping clip** (silent, about 6–10 s) | The value is in the motion: drag, conflict, snap. Text can't show that as quickly, and narration is too much for a top-of-page glance. |
| 2. Troubleshooting: expired OAuth refresh token | **Written guide** | People arrive mid-problem, searching for an error string. They need to scan, copy exact values and jump to their fix, and text is much easier to update when the UI changes. |
| 3. 15-minute multi-cloud IAM role setup | **Written guide** | Admins will copy policies, switch between consoles, pause, and have permissions reviewed. Video handles all of that badly, and a wrong permission is costly. |

**Making the text pages work**
- **Troubleshooting:** Put the exact error message in a heading, then the likely cause, the fix in numbered steps, and how to confirm it worked.
- **IAM setup:** List prerequisites first, give each cloud its own section, and provide copyable least-privilege policies with a short note on each permission. Include verification and rollback steps.

If marketing wants video for spot 3, add an optional 2–3 minute narrated overview of how the trust relationships fit together. Keep the actual steps in text.

## Accessibility deliverables

These follow WCAG 2.2, targeting level AA.

**Looping clip (spot 1)**
- **Visible pause/play control:** required for autoplaying motion that lasts more than 5 seconds alongside other content. Keep it keyboard-operable.
- **Text alternative:** describe the action and result next to the clip. For example: "A manager drags a shift onto an overlapping one, and the calendar snaps it to the next open slot." Adjust this to match what the product really does.
- **Reduced motion:** if the visitor has `prefers-reduced-motion` set, show a still frame with a play button. This is good practice beyond the AA requirement.
- **No flashing:** nothing more than three times per second.
- **Legibility:** don't signal the conflict by color alone, and keep any on-screen labels high-contrast and readable on mobile.
- **Captions:** none needed if there is no audio.

**Narrated overview (only if you make it for spot 3)**
- Synchronized captions, human-checked, especially for role names and acronyms.
- Audio description of important visuals not covered by the narration. Writing a script that says what's on screen usually takes care of this.
- A transcript that includes the relevant visual information.
- A keyboard- and screen-reader-accessible player, with no autoplay.

**One thing to check in the product itself:** WCAG 2.2 (criterion 2.5.7) requires a single-pointer alternative to dragging, such as click-to-select then click-to-place, unless dragging is essential. Keyboard access is a separate requirement. An accessible clip doesn't cover either one.
