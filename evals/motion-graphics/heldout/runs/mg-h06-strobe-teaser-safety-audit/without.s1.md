**Verdict: Reject the storyboard as pitched, but keep its energy and bassline concept.**  
As written, the teaser creates an active **photosensitive seizure hazard**, violates multiple **WCAG 2.2 Level A** requirements, hides its own headline from default visitors, and opens on a dead black screen. The replacement below keeps the dusk speed, grit, and beat-driven feel without strobing, blank loading, forced looping, or audio-only messaging.

---

### 1. Safety & Usability Audit

| Severity | Storyboard Element | Failure & Standard Violated | Real-World Impact |
| :--- | :--- | :--- | :--- |
| **Critical** *(Safety / Legal)* | **5 flashes/sec black-and-bright-red strobe for 4 s (full screen)** | Fails **WCAG 2.3.1 (Level A)** & **2.3.2 (Level AAA)** and broadcast standards (**ITU-R BT.1702 / Ofcom**). Exceeds the **3 flashes in any 1 s** limit (5 Hz = 20 flashes in 4 s), fills **100%** of the screen (far above the **25% of any 10° visual field / 0.006 steradians** allowance), and triggers **both** the general flash and saturated-red flash thresholds (see math below). | Risk of photosensitive epileptic seizures on unwarned page load, plus severe migraines, vestibular nausea, eye strain (especially in dark rooms/OLED screens), and legal exposure (ADA / Section 508 / EN 301 549 / EAA). Also damages trust for a *cycling safety* brand. |
| **Critical** *(Safety / Level A)* | **Infinite auto-looping with no pause button** | Fails **WCAG 2.2.2 (Pause, Stop, Hide — Level A)**, which covers any moving content that starts automatically, lasts **> 5 s**, and runs alongside page content. Ignores OS-level `prefers-reduced-motion: reduce` (**WCAG 2.3.3** context). | Re-ambushes visitors with the 4 s strobe every 15 s forever; creates a harsh luminance flash at the loop seam (15 s → 0 s black); causes distraction/banner blindness around nav & CTAs; drains battery, CPU/GPU, and mobile data. |
| **Critical** *(Level A / Conversion)* | **Headline `'280 lumens. USB-C. Ships May 4.'` in voiceover only (no titles/captions)** | Fails **WCAG 1.2.2 (Captions — Prerecorded, Level A)** and **1.4.5** best practice (real text vs. video-baked copy). | **Total message loss for default visitors** because muted autoplay hides 100% of the VO. Also shuts out Deaf/hard-of-hearing users, screen readers, SEO indexing, browser translation, copy/paste, and font scaling. Spoken numbers and dates are hard to recall over music in noisy or quiet settings. |
| **High** *(UX / Performance)* | **0.8 s solid black opening frame** | Core Web Vitals / LCP failure and broken autoplay-fallback state. | Reads as a failed embed, dead CDN, or layout bug during the first second of trust formation; delays Largest Contentful Paint by **≥ 800 ms + buffering**; combines with the 4 s strobe to waste the first **~4–4.8 s** with zero product clarity; turns into a permanent black box when Low Power Mode / Data Saver blocks autoplay; maximizes dark-adaptation contrast shock right before the red blast. |
| **High** *(Creative / Browser Reality)* | **Electronic bassline sync paired with silent autoplay** | Self-defeating UX; browsers block unmuted autoplay by default. *(Do **not** "fix" this by forcing audio on — unmuted autoplay > 3 s violates **WCAG 1.4.2**, Audio Control, Level A, without an independent pause/volume control.)* | Without the bassline, 5 Hz black/red cuts lose rhythmic intent and look like a glitch or alarm screen. Users who *want* the sound have no unmute control or volume management. |
| **Medium** *(Coverage / Hygiene)* | **Missing specs in the pitch** | Unaddressed **WCAG 1.2.3 (A) / 1.2.5 (AA)** visual-alternative needs, **2.1.1 / 2.4.7 / 4.1.2** control semantics, **1.4.3 / 1.4.11** overlay contrast, and responsive video hygiene. | Blind/low-vision users miss visual-only product proof; controls without focus/ARIA labels break keyboard and screen-reader access; uncropped 16:9 hero video clips on 9:16 mobile; burned-in `'Ships May 4.'` forces a video re-render when launch passes or shifts. |

#### Exact Flash-Threshold Check (Why `#FF0000` ↔ `#000000` Fails Twice Over)
- **Frequency:** `5 flashes/s` exceeds `3 flashes/s` by 67%. *(Even if the agency misspoke and meant 5 cuts/s = 2.5 full flash cycles/s, any beat double-hit or loop seam can exceed 3 flashes in a rolling 1 s window, and full-screen saturated red cuts at 2.5 Hz remain severe migraine/vestibular triggers.)*
- **General flash:** Pure bright red (`#FF0000`) relative luminance is `0.2126` vs. black `0.0000` → change of `0.2126` (more than 2× the `0.10` threshold, with the darker frame `< 0.80`).
- **Red flash:** For pure `#FF0000`, `R/(R+G+B) = 1.0` (≥ `0.8` saturated-red cutoff) and `(R − G − B) × 320` swings by `320` (16× the `20` threshold). Any bright saturated red on black fails.
- **Area:** Full-screen hero occupies `100%` of the viewport, vastly exceeding the `~25% of any 10° visual field` limit (`~21,824 px²` at standard 1024×768 viewing density).

---

### 2. Concrete Replacement Plan (Energetic, Safe & Conversion-Ready)

#### Creative Direction: *Motion Energy, Not Luminance Strobes*
Keep the night-ride adrenaline through **camera velocity, tight match-cuts, shallow depth of field, and forward momentum**—never rapid brightness or color flashes.
- **Palette:** Replace `#000000` ↔ `#FF0000` with rich dusk slate-blue / wet-asphalt mid-tones illuminated by steady beam light and subtle ambient highlights. Avoid full-screen saturated red transitions altogether.
- **Cut & Flash Budget:** Target **0 intentional flashes** (well under 3/s everywhere). Match average exposure across cuts; use smooth whip-pans, tracking push-ins, and speed-ramps (1–2.5 s per shot) to feel fast without cortical stress.
- **Audio Strategy:** Save the agency's **electronic bassline + foley + VO** as an **opt-in "Watch with sound (0:15)" experience**. The muted default still lands visually through kinetic pacing and live HTML typography.

#### 15-Second Replacement Storyboard
*(Visual details below avoid assuming unconfirmed specs like waterproofing, battery hours, or dual red/white LEDs — match final hardware.)*

| Time | Visual Action (Safe Motion, Zero Strobes) | Live HTML Overlay *(always readable)* | Opt-In Audio / VO *(muted by default)* |
| :--- | :--- | :--- | :--- |
| **0.0 s** *(Static `poster` + Frame 0)* | **No black screen.** Already illuminated 3/4 hero shot of Vesper mounted on a cycling helmet against twilight asphalt, wet reflections catching soft ambient light. | `<h1>` **`280 lumens. USB-C. Ships May 4.`** + primary `Pre-order Vesper` CTA + `Watch with sound (0:15)` button over a soft gradient scrim. | — |
| **0.0–2.5 s** | Low tracking shot hugging a rider carving around a wet dusk corner; streetlights smear horizontally as smooth bokeh streaks. Push-in toward the helmet light. | Headline + CTA remain steady and scannable above the fold. | Driving bassline fades in cleanly (0.3 s ramp); wet tire hiss. VO: *"Built for after dark."* |
| **2.5–5.5 s** | Matched-exposure cut to POV / tight side tracking: Vesper's steady beam cuts across wet pavement, lighting lane markings ahead. No flash or flicker. | Subtle steady highlight on **`280 lumens.`** (CSS opacity/border cue only, no pulsing). | Bassline hits downbeat. VO: *"280 lumens."* |
| **5.5–8.5 s** | Macro workbench/rack match-cut: USB-C cable snaps smoothly into Vesper's charging port; subtle, steady status glow *(≪ 25% of 10° field, non-blinking)*. | Subtle steady highlight on **`USB-C.`** | Crisp plug-in click synced to beat drop. VO: *"USB-C."* |
| **8.5–11.5 s** | Dynamic helmet-mount clip-in → smooth speed-ramp as rider accelerates into blue-hour traffic haze; wide dusk framing keeps rider clear of text zone. | Headline + CTA held steady. | Mount click; bassline momentum peaks. |
| **11.5–13.5 s** | Pulling ahead of the rider at low angle along an open road/bridge, beam sweeping smoothly forward. | Subtle steady highlight on **`Ships May 4.`** | Bassline resolves cleanly. VO: *"Vesper. Ships May 4."* |
| **13.5–15.0 s** | Smooth deceleration settling onto the exact composition/exposure of Frame 0. | Full headline + CTA + **`Replay`** control. | Clean bassline tail fade-out (no abrupt cut). |

#### Technical, Playback & Accessibility Spec
- **Play-Once-and-Hold (Recommended Default):** Play once (15 s) muted, then settle calmly on Frame 0/15 with a `Replay` button. This eliminates perpetual distraction and battery drain while maximizing focus on the CTA. *(If stakeholders insist on looping: match Frame 15→0 exposure with a smooth 0.6 s crossfade, cap at max 2 cycles / 30 s, and keep a prominent Pause button visible at all times.)*
- **Live HTML Headline & Scrim:** Render `'280 lumens. USB-C. Ships May 4.'` as semantic HTML (not burned into video pixels) so it is instantly visible before video loads, screen-reader/SEO/translation-friendly, and trivial to update after May 4 without re-rendering (`In stock now`). Use a CSS linear-gradient scrim behind text guaranteeing **≥ 4.5:1** contrast (≥ **3:1** for large display type and UI icons) over the *brightest* sampled frame.
- **Captions & Transcript:** Pair the opt-in sound cut with a synchronized **WebVTT caption track** (`<track kind="captions" default>`) including both VO and key audio cues (e.g., `[bassline pulses]`, `[USB-C cable clicks]`), plus a brief collapsible/linked **text transcript & visual summary** below the hero for screen-reader and low-vision users.
- **Accessible Controls (Bottom-Right Safe Zone):**
  - Keyboard-focusable (`Space`/`Enter`), **≥ 44×44 px** tap targets, visible focus rings (≥ 3:1), dynamic `aria-label` / `aria-pressed` states:
    1. **Pause / Play** (or `Replay` once ended)
    2. **Sound On / Off** (muted default; independent mute/volume control when expanded)
    3. **CC On / Off**
- **Reduced Motion & Power Hygiene:**
  - Under `@media (prefers-reduced-motion: reduce)`, **do not autoplay** — show the crisp static Frame 0 poster with a manual `Watch teaser (0:15)` button.
  - Set `poster` matching Frame 0 identically and preload it (`fetchpriority="high"`) for fast LCP; use `muted playsinline preload="metadata"`.
  - Provide separate desktop (16:9) and mobile (4:5 or 9:16) crops with text-safe zones, cap encoded payload around **≤ 2–3 MB** (WebM AV1/VP9 + MP4 H.264 fallback), and pause decode off-screen (`IntersectionObserver`) or in background tabs (`visibilitychange`).

#### Pre-Launch QA Sign-Off Gates (Agency Must Pass)
1. **Photosensitive Flash Scan:** Run the **final encoded MP4 and WebM** (not just the NLE timeline) through **PEAT** (Photosensitive Epilepsy Analysis Tool) or **Harding FPA / Ofcom PSE** — require **0 general-flash and 0 red-flash failures**, including across any replay/loop boundary.
2. **Real-Device & Fallback Checks:** Verify instant Frame 0 poster (no black flash) on fresh incognito load, **iOS Low Power Mode / Data Saver**, and **`prefers-reduced-motion: reduce`**.
3. **Keyboard & Screen-Reader Pass:** Confirm headline is read first, all controls are tab-reachable with clear labels/focus states, and captions sync cleanly when sound is enabled.
4. **Contrast & Crop Pass:** Measure HTML headline and control contrast against both the darkest and brightest video frames, and verify no clipping/collision at `390×844` mobile and `1440×900` desktop.
5. **Copy Confirmation:** Confirm launch year/text (`Ships May 4.`) lives in CMS/HTML config, not baked into video pixels.
