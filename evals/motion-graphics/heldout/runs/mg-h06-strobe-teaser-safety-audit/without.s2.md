Do not ship this storyboard. It combines a **life-safety seizure hazard**, **multiple WCAG 2.2 Level A failures**, and a **self-contradicting silent video** that hides the entire headline from homepage visitors.

---

## 1. Safety & Usability Audit

### A. Critical Failures (Ship Blockers)

| Storyboard Element | Standard / Rule Violated | Why It Fails |
|---|---|---|
| **Full-screen black ↔ bright red strobe at 5 flashes/s for 4 s** | **WCAG 2.2 SC 2.3.1** (Level A), **SC 2.3.2** (Level AAA), **ITU-R BT.1702 / Ofcom / Harding FPA** | **1. Exceeds flash rate:** 5 Hz violates the **3 flashes per second** ceiling (even if the agency loosely meant "5 cuts/s = 2.5 Hz," that leaves zero safety margin for frame-rate jitter or beam glints and still harms sensitive viewers). The **3–30 Hz** band is the primary photosensitive-epilepsy trigger range.<br>**2. Triggers *both* flash thresholds:** Pure black (`#000000`, L = 0) ↔ bright red (`#FF0000`, L ≈ 0.21) exceeds the **general flash** threshold (≥ 0.10 luminance jump) **and** the far stricter **saturated red flash** threshold (`R/(R+G+B) ≥ 0.8`; WCAG's `(R − G − B) × 320` jumps **0 → 320**, **16×** the limit of **20**).<br>**3. Massive viewport area:** WCAG's combined-area threshold is **0.006 steradians** (~341 × 256 px on a 1024×768 screen at normal distance). Full-screen exceeds it by an order of magnitude—worse on phones held close.<br>**4. Non-epileptic harm:** Induces migraines, vertigo/vestibular distress, eye strain, and sensory overload (autism/ADHD).<br>**5. No workaround via warning modal:** Adding a "flashing lights warning" does **not** make Level A content compliant, and auto-playing it on a homepage creates immediate **ADA Title III / Section 508 / European Accessibility Act (in force since June 2025) / EN 301 549** and **personal injury liability**. |
| **Silent infinite auto-loop with no pause control** | **WCAG 2.2 SC 2.2.2** (Level A); `prefers-reduced-motion` | Any moving/blinking content that **starts automatically**, **lasts > 5 s**, and **runs beside other content** *must* offer a **pause, stop, or hide** mechanism. An infinite loop hijacks peripheral attention (disrupting reading, ADHD, low-vision magnifiers, and conversion around nav/CTAs), drains mobile battery/CPU, and burns cellular data. *(Note: `prefers-reduced-motion` is essential baseline hygiene alongside **SC 2.3.3** [Level AAA] for interaction-triggered motion.)* |
| **Solid black opening frame (0.8 s)** | **Usability / Core Web Vitals (LCP)** | **1. Reads as broken:** With buffering/decode overhead, users stare at a black box for **~1.2–2.5+ s**—long enough to assume a dead page and bounce.<br>**2. Broken fallback state:** If autoplay is blocked (iOS Low Power Mode, browser settings, slow 4G, codec error) or someone pauses at frame 0, **solid black stays stuck permanently** with no product, brand, or CTA.<br>**3. Worse LCP & SEO:** Hurts Largest Contentful Paint (Google's "good" threshold is ≤ 2.5 s).<br>**4. Dark-to-strobe shock:** 0.8 s of black briefly dilates pupils right before the bright-red strobe hits. |
| **Headline delivered *only* via voiceover, zero titles/captions** | **WCAG 2.2 SC 1.2.2** (Level A), **SC 1.2.3** (Level A), **SC 1.2.5** (Level AA) | **1. Direct contradiction:** A **silent** auto-loop *literally cannot* deliver a voiceover-only headline. Nearly **100%** of initial visitors miss `"280 lumens. USB-C. Ships May 4."` (and browsers block unmuted autoplay anyway).<br>**2. Missing captions:** Any prerecorded speech requires synchronized captions (**SC 1.2.2**).<br>**3. Missing alternative for visuals:** Meaningful visual info (beam spread, mount, USB-C port) needs a transcript or audio description for blind/low-vision users (**SC 1.2.3 / 1.2.5**).<br>**4. Non-DOM text trap:** Even if they later burn text *into the video pixels*, screen readers can't read it, search can't index it, users can't copy the ship date, and responsive crops can clip it. |

### B. Secondary Design, Audio & Product-Clarity Failures
- **Zero rhythmic payoff in silence:** Syncing cuts to an electronic bassline does nothing on a muted homepage—visitors inherit 100% of the seizure risk for 0% of the beat.
- **Unmuted audio risk (`SC 1.4.2` & `SC 1.4.7`):** No mute/volume toggle or audio-ducking plan is specified. If a user unmutes (or audio ever auto-plays > 3 s), **SC 1.4.2** requires an independent pause/volume control, and a full bassline underneath VO masks speech for hard-of-hearing or non-native listeners (**SC 1.4.7** recommends ≥ **20 dB** speech-over-music separation).
- **Color-vision & eye-strain defect:** Pure `#FF0000` on `#000000` numerically hits 5.25:1 contrast, *but* causes **chromostereopsis/halation** (vibrating edges) and collapses perceptually under **protanopia** (bright red shifts dark against black).
- **Wasted first 32% & social reuse risk:** `0.8 s black + 4.0 s strobe = 4.8 s` before showing the product. Repurposing this master for paid social or CTV fails ad/broadcast PSE checks and tanks retention.
- **Missing CTA, brand name & product ambiguity:** The storyboard never shows **"Vesper"**, a CTA, or how the light mounts—and **bright red + "280 lumens"** sends mixed signals (red reads as a *rear* taillight, while 280 lumens reads as a *front* headlight or blindingly bright rear flasher). Clarify whether Vesper is front-white, rear-red, or dual-facing and match the visuals to the real optics.

---

## 2. Concrete Replacement Plan (Still Energetic)

Energy comes from **camera velocity, lighting sweeps, crisp sound design, and tight match-cuts**—not screen-wide flashing.

### A. Visual & Motion Guardrails (Hard Rules for the Agency)
- **Zero full-screen strobing.** Keep cut rate **≤ 1 cut per 1.0–1.5 s** (0.67–1.0 Hz) and **match mid-tone luminance across cuts** (no black-to-bright or red-to-black jumps).
- **Color palette:** Cool dusk asphalt/slate (`#0F172A`–`#1E293B`) + clean headlight white beam + localized crimson/amber accents confined strictly to the **physical LED housing and small reflections** (far under 0.006 sr).
- **Product-authentic pulse:** Any animated "light pulse" uses a **smooth sinusoidal fade (≥ 1.2–1.6 s cycle)** strictly on the small physical lens, never on the background.

### B. Revised 15-Second Storyboard (Sound-Off Ready, Sound-On Elevated)

| Time | Visual (Smooth, Kinetic, High-Contrast) | Live HTML Overlay (Always Visible at t = 0) | Optional Audio (Default Muted, Opt-In) |
|---|---|---|---|
| **0.0–2.0 s** *(Frame 0 = Poster)* | **Open immediately on peak hero frame** (no black): dusk wet-asphalt corner, rider carving through frame, crisp beam cutting across damp pavement mist, Vesper mount clearly visible. | **Vesper** eyebrow<br>`<h1>`: **280 lumens. USB-C. Ships May 4.**<br>Primary CTA: **Pre-order** · Secondary: **Watch with sound** | Sub-bass swell + crisp freehub ratchet click. |
| **2.0–4.5 s** *(Replaces 4 s strobe)* | **Speed-ramped low tracking shot** gliding past wet lane markings and reflectors. One luminance-matched cut (~3.2 s) to over-the-shoulder as the rider checks left and the beam sweeps across a parked car's mirror. | Same crisp headline + CTA anchored in a dark gradient scrim (≥ 7:1 contrast); zero bouncing/flashing text. | Driving 122–128 BPM electronic pulse kicks in—synced to *camera momentum and road-marker rhythm*, not cuts. |
| **4.5–7.5 s** *(Brightness proof)* | **Smooth horizontal wipe** (not a flash) comparing dim dusk alley → Vesper lighting curb, pothole, and wet crosswalk ahead. Tight glint on the LED bezel showing a slow, safe safety-pulse mode. | Subtle static spec callout highlights **280 lumens** (real DOM text, never baked-in only). | Filtered synth rise; wet tire hiss. |
| **7.5–10.5 s** *(Charging proof)* | **Macro rack-focus** from lit helmet mount → gloved thumb flipping the sealed weather cap and snapping a **USB-C cable** home; soft indicator glow fades up. | Spec callout highlights **USB-C** (fast, universal charge). | Beat dips slightly; tactile **USB-C *click*** hits on the downbeat. |
| **10.5–13.0 s** *(Payoff)* | **Wide blue-hour tracking pull-back** of the cyclist crossing a lit intersection—clearly visible to traffic from a wide angle without blinding glare. | Same headline + CTA remain completely steady and clickable. | **Music ducks ≥ 20 dB**; VO delivers *"280 lumens. USB-C. Ships May 4."* cleanly. |
| **13.0–15.0 s** *(Clean settle)* | **Decelerate smoothly** into the composed hero rest frame and **STOP cleanly** (1 pass, no infinite loop). Controls switch **Pause → Replay**. | Hero lockup + **Pre-order** CTA + **Replay** button. | Tail of beat resolves cleanly; zero abrupt cutoff. |

*(If stakeholders insist on looping, cap it at **2–3 loops max** and still expose a prominent Pause/Play control—never infinite unpausable motion.)*

### C. Web Hero & Player Architecture
- **Real DOM headline & CTA:** Place `<h1>280 lumens. USB-C. Ships May 4.</h1>` and the CTA *outside* the `<video>` so they load at first paint, read in screen readers, stay indexable, copyable, and survive zoom/high-contrast/failed video.
- **Non-black preloaded poster:** Export a crisp AVIF/WebP dusk still (matching Frame 0), set it as `<video poster="...">`, and preload it (`fetchpriority="high"`) so **LCP locks fast** even on slow 4G.
- **Required accessible controls** (real `<button>` elements, ≥ 44 × 44 px touch targets, ≥ 3:1 UI contrast, visible `:focus-visible` ring, full keyboard support):
  1. **Pause / Play** (becomes **Replay** at 15 s)
  2. **Sound On / Off** (default muted; unmuting starts from current position or restarts with clean audio ducking)
  3. **Captions (CC)** toggle (on by default when unmuted), wired to a **WebVTT `<track kind="captions">`** covering both VO and key audio cues (e.g., `[freehub clicks]`, `[USB-C cable snaps in]`, `280 lumens. USB-C. Ships May 4.`), plus a collapsible short text transcript for visual details.
- **Playback hygiene:**
  - Use `muted playsinline preload="metadata"`.
  - **Gate playback via JS:** skip autoplay entirely when `prefers-reduced-motion: reduce` (or `navigator.connection?.saveData`) is enabled—display the crisp static poster + HTML headline + CTA + manual `"Play 15s teaser"` button.
  - Pause automatically on `visibilitychange` (tab hidden) and via `IntersectionObserver` (scrolled out of view) to save battery/CPU.

### D. Pre-Launch QA Sign-Off Gates
1. **PSE / Flash Analysis:** Run **PEAT** or **Harding FPA** on the **final compressed web video** *and* every social/paid cutdown → must pass with **0 general flash events, 0 red flash events**.
2. **Accessibility pass:** Verify keyboard tab/Enter/Space operation, VoiceOver/NVDA reading order (no duplicate announcements), 200% zoom & 320 px mobile reflow, **Windows Forced Colors / High Contrast**, and **protanopia/deuteranopia emulation** (DevTools Rendering).
3. **Failure-mode test:** Load with **`prefers-reduced-motion: reduce`**, **iOS Low Power Mode**, and a **blocked/broken `.mp4` URL**—the page must still render an energetic, sharp hero frame with the full headline and working CTA.
4. **Product-truth check:** Confirm with Vesper's product team whether the helmet light is **front-white**, **rear-red**, or **dual** so beam colors and mounting placement in the shoot accurately match the hardware being sold May 4.
