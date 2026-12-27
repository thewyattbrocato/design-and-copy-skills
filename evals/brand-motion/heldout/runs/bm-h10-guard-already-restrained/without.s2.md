**Short answer: don't jazz it up.** Restraint is the right call for an architectural stationery shop—adding bounce, extra stagger beats, or flourishes would work against the brand and look like generic social motion. Your stated tradeoff ("less bubbly on social") is a good one.

What actually needs work is a **broken timeline calculation**, a **contradictory reduced-motion rule**, a **one-size-fits-all UI timing**, and **ambiguous export specs**.

---

### What's working (keep it)
- **Metaphor & zero bounce:** Crisp folded heavy stock is specific, tactile, and honest about its audience. Calling out the social tradeoff explicitly helps stop stakeholders from creeping overshoot back in later.
- **Short runtime & tight menu speed:** Aiming for ~1.7s on an end card and 140ms on small menus respects the viewer's time.
- **Baseline deliverables:** Planning light, dark, 1-color SVG, reduced motion, and video transparency from day one is solid discipline.

---

### What's wrong (fix order)

#### 1. The ident timing math doesn't add up to 1.7s
`650ms` frame + `500ms` wordmark + `750ms` hold = **1,900ms (1.9s)**—200ms over your 1.7s total.

Even if "at 500ms" means a timestamp rather than a duration, the sentence is still ambiguous:
- **If the wordmark finishes at 500ms:** it resolves 150ms *before* the frame finishes opening (`650 + 750 = 1.4s`, 300ms short).
- **If the wordmark starts at 500ms and lasts 500ms:** it ends at 1,000ms (`1,000 + 750 = 1.75s`, 50ms over).
- **If the wordmark starts at 500ms and ends at 950ms** to hit 1.7s, its duration is actually **450ms**, which isn't written down.

Also check **frame-rate snapping**: at 30 fps, `650ms` is `19.5` frames and `750ms` is `22.5` frames (both split a frame). At 60 fps all four numbers land cleanly (`39`, `30`, `45`, `102` frames); at 24 fps only `500ms` (12f) and `750ms` (18f) do (`1.7s` = `40.8f`).

And check whether a **750ms hold** is enough: fine for a pure mark + wordmark bumper, tight if a URL, handle, or shop location sits on the card (bump to ~1.2–1.5s if there's text to read).

#### 2. Reduced motion contradicts itself—and skips the UI
- **"Instant cross-fade"** is a contradiction: a cross-fade takes time; instant means 0ms. Pick one:
  - **0ms cut / static hold** (show the final lockup immediately), *or*
  - **Short opacity-only fade** (e.g., 100–150ms, no masks or translation).
- **UI is missing entirely:** You only specify reduced motion for the "final lockup." Under `prefers-reduced-motion: reduce`, menus and drawers need their own rule (strip shifts/translations; keep an instant swap or brief opacity-only fade).
- **Video vs. web note:** OS `prefers-reduced-motion` doesn't swap a baked MP4/MOV end card. Specify whether the reduced-motion rule governs a web-rendered ident (CSS/SVG/Lottie) or also requires shipping a static end-card still/clip.

#### 3. Menus and drawers shouldn't share `140ms ease-out`
- **Duration mismatch:** 140ms feels snappy for small, local **menus/popovers** (~120–160ms). For **drawers** (cart, filter, or mobile nav sheets traveling hundreds of pixels), 140ms will look abrupt—almost like a snap-cut—rather than heavy stock settling. Give drawers roughly **220–260ms on open** and a slightly faster **160–200ms on close**.
- **Generic `ease-out` feels too soft:** CSS's default `ease-out` (`cubic-bezier(0, 0, 0.58, 1)`) eases gently instead of delivering a "snappy settle." Use a sharper deceleration curve with no overshoot—e.g. `cubic-bezier(0.22, 1, 0.36, 1)` or `cubic-bezier(0.2, 0, 0, 1)` (or a spring with `bounce: 0`).
- **Missing UI details:** "Fades/shifts" alone won't evoke *folded* paper—specify short travel distances (e.g., 4–8px for menus), trigger-edge `transform-origin`, compositor-only properties (`transform`, `opacity`, `clip-path`), **enter vs. exit** durations, backdrop fade timing, and **interruptible** transitions (rapid re-toggling mid-flight).

#### 4. Exports are under-specified (and reuse the word "matte")
- **Terminology clash:** You use **matte** for both the background paper tone ("light or dark matte") and the video transparency file ("transparent video matte"). Separate them: e.g., **surface/background** vs. **alpha video**.
- **"Transparent video matte" is ambiguous:** In video pipelines, a **straight-alpha video** (e.g., ProRes 4444 `.mov`, transparent pixels baked in) is different from a **luma/alpha matte** (a separate black-and-white mask track). Specify the exact codec, alpha type (straight vs. premultiplied), color space (Rec.709/sRGB), resolution, fps, and whether you need **both light-ink and dark-ink** transparent masters.
- **No opaque or social fallbacks:** Social platforms strip alpha channels on upload. List opaque light/dark **H.264/MP4** end cards (and which aspect ratios you're delivering: `16:9`, `1:1`, `9:16`). For transparent *web* playback, note WebM (VP9 + alpha) and HEVC + alpha if you're targeting browsers directly rather than inline SVG/CSS.
- **SVG handoff details:** Clarify whether the three SVGs are **static** lockups or animated, convert wordmark type to **outlined paths**, note whether the 1-color SVG uses `currentColor` or a fixed ink hex, and confirm minimum stroke weight/clearspace so hairline architectural framing holds up at favicon size and under video compression.

---

### Tightened gaps to lock before handing off
1. **Ident choreography:** You have durations, not motion. Write *how* the square frame opens (center-out aperture vs. hinge/edge fold) and *how* the wordmark resolves (clipped slide, opacity fade, stroke draw), plus its easing curve.
2. **Other shop states:** Add one line covering press feedback, modals/toasts, and hover/swatch transitions so the motion grammar doesn't stop at menus and drawers.
3. **What stays still:** Explicitly ban parallax, ambient loops, scroll reveals, and elastic press bounce.

---

### Example cleaned-up spec (30 fps / 1.7s, overlapping ident)
- **Metaphor:** Crisp folded heavy stock—fast launch, clean settle, zero overshoot. No parallax, ambient loops, or elastic bounce. *Tradeoff: intentionally restrained on social.*
- **Shared curve:** `cubic-bezier(0.22, 1, 0.36, 1)` (no `y > 1`); compositor-only (`transform`, `opacity`, `clip-path`).
- **Productive UI:**
  - *Menus/popovers:* 140ms open / 110ms close, opacity + 6px shift from trigger edge.
  - *Drawers/sheets:* 240ms open / 180ms close, translate + backdrop opacity fade; interruptible on rapid toggle.
- **Video end-card ident (1.7s = 51 frames @ 30 fps):**
  - `0–633ms` (19f): Square frame masks open from center/hinge *(pick one)* on shared curve.
  - `400–900ms` (15f): Wordmark resolves via *(wipe / clipped rise / fade)*, overlapping the last 233ms of the frame settle.
  - `900–1700ms` (24f / 800ms): Full lockup holds on solid light or dark surface *(bump hold to 1.2–1.5s if adding URL/handle)*.
- **Reduced motion:** UI removes translation/masks (instant swap or ≤100ms opacity fade). Web ident renders the static final lockup at frame 0 (0ms cut); ship matching static PNG/end-card stills for non-dynamic placements.
- **Exports:**
  - *SVGs (static, outlined paths, documented min size/clearspace):* light, dark, 1-color (`currentColor`).
  - *Video (30 fps, Rec.709, state aspect ratios—16:9 / 1:1 / 9:16):* ProRes 4444 `.mov` with straight alpha (dark-ink + light-ink masters), plus opaque light/dark H.264 `.mp4` end cards for social; add VP9/HEVC alpha only if needed for transparent web video.

If you're willing to share whether the end card carries a URL/tagline or just the mark, and whether it plays in the browser or only in video edits, I can lock the exact hold duration and export list.
