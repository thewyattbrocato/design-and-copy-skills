**Verdict: Do not jazz it up—fix the spec gaps.** The restraint and heavy-stock metaphor fit an independent architectural stationery shop, and accepting a "less bubbly on social" tradeoff is a real brand decision rather than a weakness. Adding bounce, overshoot, or flashy flourishes would undercut the brand.

Before handing this to a motion designer or engineer, fix these issues:

### 1. The ident timing doesn't add up (and is ambiguous)
- **Math mismatch:** `650ms` + `500ms` + `750ms` = **1,900ms (1.9s)**, not **1.7s** (200ms over).
- **`"at 500ms"` is ambiguous:**
  - If the wordmark *runs for* 500ms after the frame opens → **1.9s** total.
  - If the wordmark *starts at* 500ms and takes 500ms → finishes at 1,000ms + 750ms hold = **1.75s** total.
  - If the wordmark *finishes at* 500ms (inside the 650ms frame mask) → 650ms + 750ms hold = **1.4s** total.
- **Half-frame drift at 30fps:** At 30fps, `650ms` (19.5f) and `750ms` (22.5f) split frames. All four numbers only land on exact whole frames at **60fps** (`39f`, `30f`, `45f`, `102f`). Pick exact timestamps and lock a target frame rate (for 30fps/60fps compatibility, stick to multiples of 100ms).
- **Short hold:** A **750ms** hold is tight for reading a full lockup on social feeds or player end-cards. If runtime isn't locked at 1.7s, **1.0s** reads more comfortably.

### 2. `"Instant cross-fade"` contradicts itself—and UI reduced motion is missing
- **Pick one:** "Instant" is `0ms` (a hard swap/static end state); a cross-fade takes time (e.g., `120–150ms` opacity only). Specify which.
- **UI isn't covered:** Your reduced-motion rule only addresses the video lockup, leaving menus and drawers unspecified. Under `prefers-reduced-motion: reduce`, remove slides, shifts, and mask wipes—use an instant toggle or a short opacity-only fade (`≤120ms`).
- **Delivery note:** Standard video files cannot read a viewer's OS `prefers-reduced-motion` flag. Clarify that reduced motion applies to web-rendered versions (SVG/CSS/Lottie) or swaps to a static end-card fallback.

### 3. Menus and drawers shouldn't share `140ms`, and `ease-out` is too vague
- **Separate durations by mass:** `140ms` works well for small **menus and popovers**, but a full side **drawer** moving much farther at `140ms` can feel abrupt and jittery—the opposite of heavy paper. Give drawers slightly more time on enter (e.g., `220–260ms`) and make closes faster than opens (e.g., `100–120ms` menus, `160–180ms` drawers).
- **Name a real curve:** Default CSS `ease-out` (`cubic-bezier(0, 0, 0.58, 1)`) feels fairly soft. A sharp architectural curve with quick departure, long calm settle, and zero overshoot (e.g., `cubic-bezier(0.22, 1, 0.36, 1)`) actually feels like folded heavy stock.
- **Specify mechanics & bounds:** Replace `"shifts"` with concrete limits (e.g., `4–8px` menu offset; GPU-composited `transform`, `opacity`, and `clip-path` only; scrim fade for modal drawers).

### 4. The metaphor isn't yet visible in the ident mechanics
- `"Geometric square frame masks open"` and `"wordmark resolves cleanly"` aren't buildable specs. Right now an animator could produce a generic scaling box and opacity fade.
- Define the actual crease/reveal behavior (e.g., square frame unfolds from center or a single edge via `clip-path`; wordmark wipes up from its baseline with the same zero-overshoot curve), the **exit behavior** (hard cut vs. hold on final frame), and **audio** (explicitly silent, or ultra-dry paper/fold foley—no chimes or whooshes).
- Note the **small-size / compression risk:** Thin geometric square strokes can shimmer or drop out after social video compression. Set a minimum stroke thickness or verify readability at mobile/thumbnail sizes.

### 5. Exports need sharper production specs
- **Polarity ambiguity:** `"light"` and `"dark"` SVG frequently get flipped in handoff. Name files explicitly by background contrast—`on-light` (dark ink) and `on-dark` (light ink)—plus `1-color` (`currentColor`, outlined paths, clean `viewBox`). Also specify whether those SVGs are **static** lockups or animated.
- **`"Transparent video matte"` is underspecified:**
  - Clarify **embedded alpha** (straight/unpremultiplied alpha to avoid white/black fringe halos on crisp square edges) vs. a **separate luma matte** file.
  - Standard H.264/MP4 does **not** carry alpha. Name target codecs:
    - *Editing master:* ProRes 4444 (`.mov`, straight alpha)
    - *Web overlay (if actually needed over video/color):* WebM VP9 w/ alpha + HEVC w/ alpha (`.mov`) for Safari
  - Specify **ink color** for the transparent overlay (otherwise a dark lockup vanishes on dark footage), **aspect ratios/safe zones** (e.g., 16:9, 9:16, 1:1), **resolution**, and **fps**.
  - Include a **static end-card PNG/SVG** (for reduced-motion swaps and video posters), and consider **CSS/SVG or Lottie/Rive** instead of video if the ident animates live on the website.

---

### Tightened Spec (Example Revision)

- **Metaphor:** Crisp folded heavy stock—quick departure, calm heavy settle, zero overshoot or bounce. Shared curve: `cubic-bezier(0.22, 1, 0.36, 1)`. *Intentional tradeoff:* restrained and architectural rather than bubbly on social.
- **Productive UI (`transform` / `opacity` only):**
  - *Menus/popovers:* `140ms` enter / `100ms` exit, opacity + `6px` shift.
  - *Drawers:* `240ms` enter / `180ms` exit, slide + subtle scrim fade.
- **Video end-card ident — `1.7s` total (`1,700ms`, 30/60fps-clean, silent):**
  - `0–600ms` (`18f @ 30fps`): Square frame unfolds via `clip-path` from *[edge/center]* using shared curve.
  - `400–900ms` (`15f @ 30fps`, overlapping 200ms): Wordmark wipes in cleanly along baseline, zero overshoot.
  - `900–1,700ms` (`24f @ 30fps`): Hold full lockup for `800ms` on light or dark matte; hard cut / hold last frame.
  - *(If you prefer no overlap plus a fuller read, bump to `2.0s`: `600ms` unfold → `400ms` resolve → `1,000ms` hold.)*
- **Reduced motion:**
  - *UI:* Remove shifts/slides; instant toggle or `≤120ms` opacity-only fade.
  - *Ident (web/animated SVG):* Swap immediately (`0ms`) to static final lockup; no masking or movement.
- **Exports:**
  - *Static SVGs (outlined paths, `viewBox`):* `on-light` (dark ink), `on-dark` (light ink), `1-color` (`currentColor`).
  - *Video (16:9, 9:16, 1:1; `[1080p/4K]`, `[30/60fps]`, silent):* light/dark matte H.264/MP4 + straight-alpha **ProRes 4444 `.mov`** overlays (both `on-light` and `on-dark` ink). Add WebM VP9 + HEVC alpha (or CSS/SVG/Lottie) only if rendered live on web.
  - *Fallback:* Static PNG/SVG end-card frames for posters and reduced-motion swaps.
