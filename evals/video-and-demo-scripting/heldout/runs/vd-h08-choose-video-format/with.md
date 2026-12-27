| Placement | Recommended format | Primary reason |
|---|---|---|
| 1. Top of product feature page (drag-and-drop calendar snapping) | **Short looping clip** (15–45s, silent by default) | Spatial UI motion communicates conflict detection and snapping faster than paragraphs of directional prose. |
| 2. Expired OAuth refresh token troubleshooting page | **Written guide** | Readers arrive mid-incident needing to scan directly to the cause, copy exact commands or error strings, and verify syntax. |
| 3. Initial 15-minute multi-cloud IAM role setup | **Written guide** (optional 60–120s narrated overview *only* to orient the mental model) | Security admins must audit policies, copy exact JSON/CLI syntax, jump straight to a specific cloud step, and revisit steps later without scrubbing a 15-minute timeline. |

### Why each format fits

1. **Product feature page — Short looping clip (15–45s)**
   - Dragging a shift, triggering a conflict highlight, and watching it snap into place is a visual, spatial interaction; words force the reader to simulate motion in their head.
   - Start on the friction or payoff within the first 5–10 seconds (skip logos and intros), keep it silent by default so it works cleanly on auto-playing marketing pages, and hold briefly on the final snapped state so viewers absorb the result.
   - If you ever add optional light voiceover (instead of silent), budget **135–150 WPM** (about **60–75 words** for 30s or **95–115 words** for 45s) and disclose any trimmed wait or sped-up motion on screen rather than implying real-time speed.

2. **OAuth refresh token troubleshooting page — Written guide**
   - Troubleshooting is non-linear and copy-heavy. Engineers need to scan headers, inspect token-expiry conditions, copy exact curl/CLI commands or config snippets, and verify exact error strings.
   - A video slows time-to-fix and turns minor error-message or UI changes into expensive re-records.

3. **15-minute multi-cloud IAM role setup — Written guide**
   - Security admins cannot audit IAM policies, permissions, or role trust JSON from a linear video stream, and re-entering step 4 during a rollout across clouds is painful in a recording.
   - If stakeholders still want video here, limit it to a **companion 60–120s narrated walkthrough** covering only how the cross-cloud trust flow connects end to end (linking straight down to the written guide for all syntax, ARNs, and CLI flags). Keep conceptual voiceover around **130–150 WPM** (or **110–130 WPM** if showing live console/code output), show exact syntax crisply on screen rather than reading raw URLs, UUIDs, or dense flags aloud, and leave 2–4 seconds of breathing room after major transitions.

---

### Accessibility deliverables (wherever video is used)

No video accessibility deliverables are required for **spot 2** (written only). Plan the following directly in scripting/production for **spot 1** — and for **spot 3** only if you add the optional companion narrated walkthrough:

- **Descriptive transcript (all video):** A readable text version combining any spoken lines with brief bracketed descriptions of key visual actions (for example: `[Shift is dragged onto an occupied slot; conflict indicator appears and the shift snaps to the next open slot.]`). This gives users who cannot watch or listen the complete workflow.
- **Text alternative / integrated description:**
  - *Silent looping clip (spot 1, no audio):* Pair the clip with a concise adjacent text description (or descriptive transcript) covering the start state, drag action, conflict cue, and final snapped state so non-visual users get the same information.
  - *Any narrated video (spot 1 if voiced, or optional spot 3 overview):* Build **integrated description** into the script—voice essential visual states and outcomes directly (`"two overlapping shifts highlight and snap apart"` rather than `"look at this here"`). Where fast screen action cannot fit inside the main narration, leave a pause or supply a separate **audio-description track**.
- **Synchronized closed captions (any video with audio):** Deliver a toggleable caption track (e.g., WebVTT/SRT) covering all spoken lines, speaker labels if multiple voices appear, and meaningful sound effects (such as an error chime or snap tone). Do **not** burn permanent captions over UI controls along the bottom of the screen.
- **Looping & motion controls (spot 1):** Because auto-looping video can distract or affect motion-sensitive users, include a visible **pause/stop control** and honor `prefers-reduced-motion` (showing a static keyframe image instead of auto-playing motion).
- **Legibility, color-independence & edit honesty (all video):** Zoom/crop UI captures so labels stay readable on smaller viewports, show conflicts via shape, label, or border shift (not color alone), and place a visible disclosure on screen if any wait or interaction is accelerated or trimmed.

---

**Two quick follow-up notes:**
- Plan captions, integrated description, and the descriptive transcript *before* recording—not as post-production cleanup—so lines are paced for both clarity and screen transitions.
- Keeping exact IAM policies, flags, and OAuth commands solely in text lets documentation update Markdown directly whenever APIs or cloud consoles change, without re-recording video.
