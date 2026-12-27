| Spot | Recommended format | Core reason |
|---|---|---|
| **1. Top of product feature page** (drag-and-drop calendar rescheduling snapping conflicting shifts) | **Short looping clip** (15–45s, silent by default with crisp on-screen labels) | Spatial UI motion communicates drag-and-drop snapping faster and clearer than paragraphs of directional prose. |
| **2. Troubleshooting page** (expired OAuth refresh token error) | **Written guide** | Readers need to scan error states, jump straight to the matching cause, copy exact commands/parameters, and verify exact syntax. |
| **3. Initial 15-minute multi-cloud IAM role setup** (security admins) | **Written guide** | Security admins need copyable policies, exact CLI/config syntax, step-jumping across clouds, and auditable instructions—not a 15-minute video to scrub through. |

### Why each format fits

1. **Product feature page — Short looping clip:** Visitors at the top of a feature page want immediate proof of what the product does without hitting play or reading through setup. A 15–45s loop (leading with the conflict and showing the snap-to-resolution outcome) demonstrates the interaction directly. A written guide forces readers to parse spatial directions mentally, and a long narrated walkthrough delays the payoff.
2. **Expired OAuth refresh token troubleshooting — Written guide:** Error recovery is a lookup task, not a linear watch. Admins arrive mid-incident looking for exact error strings, flags, URLs, and copy-pasteable fixes. Neither a looping clip nor a narrated walkthrough helps here, and reading dense flags, token parameters, or URLs aloud is slower and more error-prone than text.
3. **15-minute multi-cloud IAM role setup — Written guide:** Multi-step security configuration requires copying JSON/IAM policies, pausing to audit permissions, jumping directly to step 4 for a specific cloud provider, and checking syntax line by line. Video is also harder to keep accurate when a single IAM field changes. If admins genuinely benefit from seeing how the cross-cloud trust flow connects before diving in, add an optional **60–120s narrated walkthrough** strictly as a high-level orientation—do not record the full 15-minute setup click-by-click.

---

### Accessibility deliverables wherever video is used

Build these into the script and production plan before recording, not as post-production cleanup:

#### For the short looping clip (Spot 1 — silent by default)
- **Descriptive text alternative / visual transcript:** A concise text summary beside or linked to the clip describing the initial conflict, the drag-and-drop action, and the snapped final state so non-visual viewers still get the full interaction.
- **Playback controls and reduced motion:** A visible pause/stop control for the auto-looping clip, plus a static poster/fallback frame when a viewer has reduced-motion preferences enabled (`prefers-reduced-motion`).
- **Clear visual framing and unobtrusive overlays:** Zoom/crop so calendar states stay legible on smaller screens, keep contrast high on any short callouts, and avoid placing labels over bottom UI controls.
- **Captions (only if audio is added):** A truly silent clip needs no speech captions, but if you add voiceover or meaningful sound effects (such as a snap chime), treat it like a narrated video below.

#### For any narrated walkthrough (e.g., an optional overview for Spot 3, or voiced Spot 1)
- **Synchronized closed captions:** Toggleable captions covering all spoken lines, speaker switches if more than one voice speaks, and meaningful sound cues (such as error chimes or alert tones). Avoid burning permanent captions over UI controls at the bottom of the screen.
- **Integrated description (or audio-description track):** Voice every essential number, conflict count, status shift, or error state naturally in the narration (for example, naming which shift moved rather than saying *"look at the red box here"*). Where fast visual action cannot fit cleanly into the main narration, add a brief pause or a separate audio-description track.
- **Descriptive transcript:** A clean text document combining all spoken lines with brief bracketed descriptions of key visual actions and screen state changes so users who cannot watch—or prefer reading—get the full workflow.
- **Readable visual presentation:** Zoomed or cropped UI frames so labels, flags, or policy snippets remain readable on smaller viewports.

---

**Follow-up notes:**
- If you speed up waiting periods, trim pauses, or show sample scheduling data in the looping clip, disclose that plainly on screen (e.g., marking edited waits rather than implying real-time speed).
- If you pair Spot 3 with an optional 60–120s narrated overview, budget roughly **125–150 words per 60s** (130–150 WPM, slowing toward 110–130 WPM if code or policies are visible) with 2–4 second pauses around major screen transitions.
