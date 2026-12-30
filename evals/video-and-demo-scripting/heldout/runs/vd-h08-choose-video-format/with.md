| Spot | Format | Video needed? |
|---|---|---|
| 1. Feature page hero | Short silent looping clip, about 15 seconds, no voiceover | Yes |
| 2. Expired OAuth refresh token | Written guide | No |
| 3. Multi-cloud IAM role setup | Written guide | No |

**1. Drag-and-drop rescheduling: looping clip.** Snapping is spatial motion, which is quicker to see than to read. Show one action: drag a shift into a conflict, watch it snap, and hold on the resolved calendar. Add one or two short labels, and start close to the drag rather than on a logo or login.

**2. OAuth error: written guide.** Someone with this error wants to search the exact message, jump to the fix and copy commands. Lead with the error string, then the likely causes, re-authorization steps and how to confirm it worked. A cropped screenshot can help if the fix involves a hard-to-find button.

**3. IAM setup: written guide.** Security admins need to copy policies exactly, check permissions before applying them and resume partway through. Use a section per cloud, a prerequisites list, copyable policy blocks and a verification step after each stage. The 15 minutes is setup time, not a reason for a 15-minute video. If marketing wants video here, a 60–90 second narrated overview of what gets connected could sit *alongside* the guide, not replace it.

### Accessibility deliverables for the clip
- **Text alternative:** a description next to the clip that covers the whole action. For example: "A user drags [shift] onto a time that conflicts with [shift]. The calendar [describe exact snap result]."
- **Pause control:** required under WCAG 2.2.2 for motion like this that starts automatically, runs longer than five seconds and sits beside other content.
- **Reduced motion:** when the visitor has `prefers-reduced-motion` set, show a still frame with a play button.
- **Readability:** legible labels with strong contrast, readable on mobile, not relying on color alone to show the conflict, and no flashing.
- **Captions:** none needed while the clip has no audio.

### If you add the narrated IAM overview
It also needs:
- Corrected synchronized captions.
- Narration that says every important visual change aloud, or a separate audio description.
- A descriptive transcript.
- Keyboard-accessible player controls, with no autoplay.

Before recording the clip, confirm what "snaps" actually does: whether it moves the dragged shift, moves the other one or only flags the conflict.
