| Spot | Recommended format | Primary reason |
|---|---|---|
| **1. Feature page top:** drag-and-drop calendar rescheduling snapping conflicting shifts | **Short looping clip** (15–45s, silent by default) | Spatial UI motion explains snapping and conflict feedback faster than directional prose. |
| **2. Troubleshooting page:** expired OAuth refresh token error | **Written guide** | Readers scan for exact error states, jump straight to the fix step, and copy commands or parameters. |
| **3. Initial 15-minute multi-cloud IAM role setup** | **Written guide** *(optional companion: 60–120s narrated walkthrough)* | Security admins audit exact policies, copy CLI/JSON syntax, and jump non-linearly by cloud provider. |

### Why each format fits

1. **Feature page top — Short looping clip**
   Keep it **15–45 seconds, silent by default**, and open directly on the conflict and snap payoff inside the first few seconds (no title card, logo intro, or greeting). Motion shows how dragged shifts detect conflicts and snap into open slots far faster than paragraphs explaining cursor paths. Keep optional on-screen callouts brief so they reinforce the motion without blocking the calendar UI.

2. **Expired OAuth refresh token troubleshooting — Written guide**
   Skip video here. Someone hitting an auth failure needs to scan error messages, verify exact parameters, headers, or token-refresh payloads, and copy/paste fixes immediately. Putting troubleshooting behind a timeline scrubber slows readers down and forces error codes, URLs, and flags into an unsearchable format.

3. **Initial 15-minute multi-cloud IAM role setup — Written guide**
   Do **not** replace this with a 15-minute narrated walkthrough. Multi-cloud IAM setup depends on exact JSON policies, role names, flags, and CLI commands that admins need to inspect, diff, copy, and revisit out of order (for example jumping directly to step 4 or one cloud provider). Long screencasts also go stale fast whenever a single cloud console updates.
   - **Where a narrated walkthrough *does* fit:** Narrated walkthroughs (60–120s) work best for end-to-end workflow intent—showing how pieces connect across steps. If admins ask for big-picture orientation before reading, pair the written guide with a short **60–120s narrated overview** that explains *why* the cross-cloud trust relationships connect, while keeping all copyable syntax, commands, and policy templates in the written guide.

---

### Accessibility deliverables wherever video is used

Build these into scripting and production, not as post-production cleanup:

| Deliverable | Silent looping clip (#1) | Narrated walkthrough (if added to #3 or elsewhere) |
|---|---|---|
| **Integrated description** (or audio-description track) | Not applicable if there is no audio track (handled by the descriptive transcript/text alternative below). | Voice every essential number, warning, status change, or outcome naturally in the script (e.g., naming the conflict count or resulting role state instead of saying *"look at this badge here"*). If visual action moves too fast to voice naturally, leave a brief pause or add a separate audio-description track. |
| **Synchronized closed captions** | Required only if you add voiceover or meaningful UI sound cues. | Required. Timed closed captions must cover all spoken lines, speaker labels (if more than one voice speaks), and meaningful sound effects (such as an error chime or snap/confirmation tone). Do not burn permanent captions over bottom UI controls. |
| **Descriptive transcript** | **Required** as a concise text alternative adjacent to the clip summarizing the before, action, and snapped outcome (plus any on-screen callout text). | **Required.** Combine every spoken line with brief bracketed descriptions of key visual actions and state changes so readers who cannot watch still get the complete workflow. |
| **Playback and motion controls** | Provide a way to pause/stop auto-playing loops, keep a static poster frame, and respect reduced-motion preferences (`prefers-reduced-motion`). | Standard accessible player controls (keyboard-accessible play/pause, volume, caption toggle, and playback speed). |

---

### Two short production notes
- If you record an optional overview clip for #3, pace narration at **110–130 WPM** with 2–4 second pauses on major screen transitions so viewers can absorb console output, and disclose any edited or sped-up provisioning wait visibly on screen (for example: `Provisioning accelerated — real duration: [measured time]`).
- If you want a beat-by-beat storyboard for #1 or an overview script for #3, share the exact UI labels and confirmed snapping/trust-policy behavior first so nothing gets invented.
