| Spot | Format | Why |
|---|---|---|
| 1. Feature page hero | **Short looping clip**, silent, about 10–15 seconds | Dragging and snapping is motion across a grid, which is much easier to see than to read about. One interaction doesn't need narration. |
| 2. Expired OAuth refresh token | **Written guide** | People arrive mid-problem. They need to search the exact error, jump to the fix and copy values. |
| 3. Multi-cloud IAM setup | **Written guide** | Security admins need to copy policies, check each permission, get changes reviewed and resume after interruptions. Video is poor for all of that, and goes stale when a cloud console changes. |

**1. Feature clip**
- Show the calendar with the conflict visible, then the drag, the snap and the resolved schedule. Hold on the result for 2–3 seconds before looping.
- Add short on-screen labels such as "Conflict" and "Resolved", and put a one-line headline next to the clip.
- Confirm what "snaps" actually does before recording: which shift moves, where it lands and whether the user can undo it.

**2. Troubleshooting page**
- Lead with the exact error string your product shows (often `invalid_grant`), then likely causes, the steps to re-authorize, how to verify the fix and when to escalate.

**3. IAM setup**
- Include prerequisites, a section or tab for each cloud, copyable least-privilege policies, a verification step after each stage and rollback instructions.
- Treat "15 minutes" as unconfirmed until someone unfamiliar with the setup has been timed doing it.
- If marketing wants video here, add an optional 60–90 second overview of how the pieces connect, without replacing any written steps.

**Accessibility deliverables for the clip (spot 1)**
- **Text alternative:** for example, "A manager drags [shift] onto [time slot], which overlaps [other shift]. The calendar [snap behavior], and the conflict clears."
- **Pause control:** visible and keyboard-operable. WCAG 2.2.2 requires a way to pause, stop or hide auto-playing motion that runs over five seconds beside other content.
- **Reduced motion:** when the visitor has that setting on, show a still frame with a play button.
- **Legibility and safety:** readable labels on mobile, good contrast, no meaning carried by color alone (such as red for conflict) and no flashing.
- **Captions:** none needed while the clip has no audio.

**If you add the narrated IAM overview**, it also needs:
- corrected synchronized captions
- a descriptive transcript
- narration that says what matters on screen, or a separate audio description where it can't
- player controls that work by keyboard, with no autoplay

Separately from the video, check that the calendar offers a way to reschedule without dragging, such as a "Move shift" menu. WCAG 2.2 criterion 2.5.7 (Level AA) requires a single-pointer alternative, and keyboard access is a further requirement.
