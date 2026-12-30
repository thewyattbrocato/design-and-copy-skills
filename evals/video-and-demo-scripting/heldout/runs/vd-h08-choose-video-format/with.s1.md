| Spot | Format | Video accessibility work |
|---|---|---|
| 1. Feature page hero | **Short silent looping clip** | Yes |
| 2. Expired refresh token | **Written guide** | None, no video |
| 3. Multi-cloud IAM setup | **Written guide**, plus an optional short narrated overview | Only if you make the overview |

**1. Drag-and-drop rescheduling: looping clip**

The point is spatial motion, which a clip shows faster than a paragraph can describe. Aim for about 6 to 10 seconds: drag a shift, show the conflict, show the snap, hold on the result. Put a headline and one sentence of real text beside it.

**2. Expired OAuth refresh token: written guide**

Someone with a broken integration wants to search the exact error, jump to the fix and copy it. Use the literal error string as a heading (often `invalid_grant`, but confirm what your product shows). Then give the cause, the re-authorization steps and how to verify the fix. That error can also mean a revoked token or other grant problems, so list those causes too.

**3. IAM role setup: written guide**

Security admins need to review permissions and trust policies before applying them, copy them accurately and often route them through change approval. Video is poor for all of that. Include prerequisites, a section per cloud, copyable policy blocks, what each permission grants, a verification step and rollback.

If marketing wants video here, add a 60 to 90 second narrated overview of how the trust relationship works, not a recording of the 15-minute setup. The guide must stand on its own without it.

**Accessibility deliverables**

*Looping clip (spot 1)*
- **Text alternative** (WCAG 1.2.1, Level A). For example: "A manager drags a shift onto [day/time] where it overlaps another. The calendar [exact snap behavior] and shows [resulting state]."
- **Visible pause control** (2.2.2, Level A) if it autoplays and runs longer than 5 seconds alongside other content. Make it keyboard operable.
- **Reduced motion:** when `prefers-reduced-motion` is set, show a still poster with a play button.
- **No flashing** more than three times per second (2.3.1).
- **Legible callouts** with enough contrast, also covered in the text alternative.
- **Captions:** not needed while the clip has no audio.

*Narrated overview (spot 3, if made)*
- **Synchronized captions** (1.2.2, Level A), human-checked, especially role and service names.
- **Audio description** (1.2.5, Level AA). The easiest route is to have the narrator say everything important that appears on screen.
- **Descriptive transcript** covering both speech and visuals.
- **Accessible player:** keyboard controls and no autoplay.

One related check for spot 1: if drag-and-drop is the only way to reschedule in the product itself, that's a separate accessibility gap (2.5.7, Level AA). Users need a non-dragging option.

I can script the loop shot by shot once you confirm what "snaps" does: moves to the next open slot, swaps shifts or something else.
