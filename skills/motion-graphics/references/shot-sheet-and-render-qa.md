# Shot sheets, safety, and render QA

Load this when writing a production shot sheet, designing a pre-render/post-export QA checklist, or auditing flash safety, muted-first delivery, and fallback deliverables.

## Locking the shot sheet before animating

Write a beat-by-beat shot sheet before setting keyframes so timing, continuity, and deliverables are agreed up front. For each beat, specify:

| Field | What to lock |
|---|---|
| **Beat & time / frames** | Exact start–end seconds and integer frames at target fps (summing exactly to total runtime) |
| **Focal action** | The single primary change happening on screen |
| **Timing & spacing** | Approximate entrance duration in frames/ms and curve feel (not vague adjectives alone) |
| **Hold** | Explicit still hold duration for reading or registering the state |
| **Seam out** | How this beat hands off to the next (velocity-matched cut, match cut, straight cut, or end hold) |
| **On-screen text / muted read** | Exact concise words visible if audio is off |

Keep total runtime tight: cut secondary detours so each remaining beat gets enough hold time to breathe.

## Safety and silent-first rules

These reflect external accessibility standards (such as WCAG 2.3.1, WCAG 2.2.2, and ITU-R BT.1702); verify current thresholds before shipping broadcast or high-compliance deliverables.

- **Three-flash ceiling:** Never flash more than three times in any one-second window, and avoid large high-contrast luminance alternations at any rate. Treat saturated red transitions with heightened caution—they carry higher photosensitive-seizure risk. Replace strobe effects with safe high-energy alternatives: directional light wipes, crisp rhythmic cuts spaced well above 0.35 s apart, scale/camera beats, or high-contrast stillness before a clean reveal.
- **Pausable loops:** Any auto-playing animation or hero video lasting longer than roughly 5 seconds needs a visible pause, stop, or hide control.
- **Silent-first clarity:** Social feeds and homepage heroes play muted by default. Carry every essential claim, figure, or call to action in readable on-screen titles (with clean contrast scrims/plates when over busy imagery), and ship synchronized captions plus a text transcript whenever speech carries meaning.
- **Opening frame and poster:** Never open on a blank black, white, or mid-fade frame that becomes an empty social thumbnail. Start immediately on an informative visual (or export a deliberate poster frame showing the subject/result clearly).
- **Reduced-motion fallback:** Always pair a motion clip on the web with a static fallback (the key resting still plus optional play control) served when `prefers-reduced-motion: reduce` is active.

## Pre-render and post-export QA (especially code-rendered pipelines)

Live browser or editor previews frequently hide encoder, timing, and asset-loading bugs. Run a lightweight, repeatable gate on every export:

### Pre-render checks
1. **Frame-grid audit:** Confirm every scene boundary, keyframe, and total duration sits on exact integer frames (`frame / fps`) with no floating-point gaps.
2. **Persistent stage ground:** Confirm a full-bleed background layer covers frames `0` through `last` beneath all scene wrappers.
3. **Deterministic asset readiness:** Wait for fonts (`document.fonts.ready` or bundled local fonts), images, and SVGs to finish decoding before capturing frame 0; never rely on live network fetches during capture.
4. **End-hold buffer:** Verify the final message holds fully opaque and settled for at least roughly 1.5 to 3 seconds before the clip ends—never truncating mid-fade.

### Post-export inspection (on the actual rendered MP4/WebM)
Extract frame-exact stills (or stitch a labeled contact sheet via `ffmpeg`) directly from the **exported file** and inspect:
- **Frame 0 and poster image:** Informative, properly styled, fonts loaded, zero blank or unstyled flash.
- **Every cut boundary (`cut - 1`, `cut`, `cut + 1`):** No 1-frame white/black gap, no unintended opacity dip, direction and anchor continuity intact.
- **Mid-motion frames:** No clipped layers, broken masks, or unreadable motion blur on UI text.
- **Mid-hold frames:** High text contrast, clean safe margins for target aspect ratio (especially mobile/vertical overlays), no stray moving clutter.
- **Final resting frame:** Complete, legible, fully opaque end state matching the poster or clean loop seam.
- **Playback sanity pass:** Watch once muted from start to finish at 1x speed (confirming every title can be read aloud comfortably) and verify no rapid flashing or jitter.
