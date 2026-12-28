**Verdict: Reject the storyboard as pitched.** It creates a severe medical safety hazard (photosensitive seizure risk), fails multiple **WCAG Level A** compliance requirements, wastes roughly a third of the runtime on black/unsafe frames, and contradicts itself so badly that first-time visitors receive **zero product information**.

You do **not** need strobes to make a cycling light teaser feel fast. You can replace flash violence with kinetic camera motion, beam sweeps, tactile cuts, and opt-in sound design.

---

## 1. Safety & Usability Audit

### Summary Matrix

| Storyboard Element | Severity | Standard / Rule Violated | Real-World Failure |
|---|---|---|---|
| **Full-screen black ↔ bright-red strobe, 5 Hz × 4 s** | **Critical (Safety / Legal)** | WCAG 2.3.1 (A), 2.3.2 (AAA), ITU-R BT.1702, Ofcom; ADA / Section 508 / EAA / EN 301 549 | High photosensitive seizure trigger; also provokes migraines, vestibular nausea, eye strain, and panic. |
| **Silent auto-play + voiceover-only headline** | **Critical (Accessibility / Conversion)** | WCAG 1.2.2 (A), 1.2.1 (A), 1.2.3 (A); browser autoplay policies | Muted by default on first load → `'280 lumens. USB-C. Ships May 4.'` is completely invisible and unheard. Excludes Deaf/HoH, muted, and screen-reader users. |
| **Infinite auto-loop, no pause button** | **High (Accessibility / UX)** | WCAG 2.2.2 (A), 2.3.3 (AAA) | No way to pause/stop auto-playing motion lasting >5 s; endlessly re-triggers the strobe/black reset; distracts from reading and drains battery/data. |
| **0.8 s solid black opening frame** | **High (Usability / Performance)** | Core Web Vitals (LCP / perceived load), usability heuristics | Looks like a broken/stalled video load on first paint; freezes on a black box when autoplay is blocked or paused; spikes contrast shock into frame 1. |
| **Unheard bassline sync + no on-screen product/CTA anchor** | **Medium (UX / Brand)** | Usability, visual hierarchy, SEO | ~27%–32% of runtime (`4.0 s` if black overlaps, `4.8 s` if sequential) communicates nothing about the product; silent cuts look arbitrary; zero scannable HTML text or CTA. |

---

### Detailed Failure Breakdown

#### A. Full-Screen Black ↔ Bright-Red Strobe (5 Hz for 4 s) — *Showstopper*
- **Exceeds flash-frequency limits:** WCAG **2.3.1** (Level A) prohibits flashing **more than 3 times in any 1-second period** unless below general and red flash thresholds; **2.3.2** (Level AAA) bans >3 flashes/sec outright. Five flashes per second for 4 seconds delivers **20 consecutive flashes** (or ~16 if the 0.8 s black frame sits inside the first 4 s).
- **Fails both WCAG flash thresholds mathematically (pure `#000000` ↔ `#FF0000` worst case):**
  - **General flash:** Relative luminance jumps from `0.00` to `0.2126` — a **21.3% swing** with the darker state below `0.80`, more than **double** the `10%` threshold.
  - **Saturated red flash:** Pure bright red triggers heightened visual-cortex sensitivity in long-wavelength (L) cones, making red/black the single highest-risk color pair for photosensitive epilepsy (PSE). Linearized `R / (R + G + B) = 1.0` (`>= 0.8` saturated-red cutoff) and the `(R − G − B) × 320` transition delta is **`320`**, **16×** the `20` threshold.
- **No small-area exemption:** WCAG's threshold exception applies only when combined flashing covers **≤ 25% of any 10° visual field** (historically ~341 × 256 px on a 1024 × 768 reference display). A **full-screen** hero fills 100% of the viewport — far worse on a phone held close to the face at night.
- **Non-seizure harm & brand irony:** Rapid full-screen red/black strobing also triggers **migraines, vertigo/nausea, eye pain, and cognitive overload** in users without epilepsy. For a cycling *safety* product, launching with a medically hazardous hero carries severe PR and legal exposure (ADA Title III, Section 508, EN 301 549, and the European Accessibility Act).
- **Audio sync doesn't help:** Because homepage video autoplays silently, visitors endure jarring visual violence *without even hearing the bassline*. (And even when unmuted, musical sync does not reduce seizure risk.)

#### B. Infinite Auto-Loop With No Pause Button
- **Direct WCAG 2.2.2 (Level A) failure:** Any auto-starting moving content lasting **more than 5 seconds** shown alongside other page content must provide a visible, keyboard-operable control to **pause, stop, or hide** it. An infinite 15-second loop violates this continuously.
- **Ignores OS reduced-motion preferences:** No handling for `prefers-reduced-motion: reduce`, forcing intense animation on users who explicitly asked their OS to suppress it.
- **Compounds the hazard:** Infinite looping re-fires the 0.8 s black gap and the 4 s strobe attack **every 15 seconds** as long as the tab stays open.
- **Hurts reading, UX, and devices:** Continuous above-the-fold motion hijacks peripheral attention away from navigation, copy, and CTAs (especially hard for users with ADHD, low vision, or reading disabilities), prevents pausing to inspect product details, drains mobile/laptop battery, spikes GPU decoding, and wastes cellular data if improperly buffered.

#### C. Solid Black Frame for 0.8 Seconds at Start
- **Reads as a broken page:** Almost a full second (`800 ms`) of pure black above the fold looks like a failed load, buffering stall, ad-blocker casualty, or crashed render — inviting immediate bounces within the first second.
- **Permanent black box on blocked/paused states:** On iOS Low Power Mode, Data Saver, restricted browsers, or reduced-motion setups where autoplay doesn't start, frame 0 remains on screen indefinitely — leaving visitors staring at a dead black rectangle.
- **Thumbnail & share fallout:** Auto-captured link previews, video posters, and paused frames grab frame 0, turning your brand hero into a blank black tile.
- **Degrades perceived load & LCP:** Deliberately delaying visual clarity by 800 ms on top of network/decode time hurts Speed Index and perceived responsiveness (pushing hero clarity toward or past Google's 2.5 s "good" LCP budget on mobile).
- **Amplifies flash shock:** Jumping straight from dead black to saturated red maximizes pupil and luminance shock at `0.8 s`.
- **Repeats on every loop:** Every 15 s, the hero blanks out completely (5.3% of runtime showing literally nothing).

#### D. Voiceover-Only Headline (`'280 lumens. USB-C. Ships May 4.'`) With No Titles or Captions
- **Self-contradictory brief:** Modern browsers (Chrome, Safari, Firefox, Edge) **block unmuted autoplay**, and the storyboard itself specifies **silent** auto-looping. On nearly **100% of first visits**, the voiceover is muted — so the entire value proposition (`280 lumens. USB-C. Ships May 4.`) is **completely absent**.
- **WCAG Level A violations:**
  - **1.2.2 Captions (Prerecorded):** Spoken audio in video requires synchronized captions.
  - **1.2.1 / 1.2.3 Media Alternatives / Audio Description:** Essential info cannot live exclusively in one sensory channel without an equivalent alternative.
- **Fails real-world viewing habits:** Most mobile and office/public-space visitors browse sound-off and will not click an unmute toggle (especially since the storyboard doesn't specify one). Even sound-on viewers miss fleeting spoken specs/dates if they can't scan or re-read them.
- **Invisible to assistive tech, SEO, and browser tools:** Audio-only copy cannot be read cleanly by screen readers (which also collide with auto-playing speech), indexed by search engines, translated by browser tools, highlighted, or remembered accurately (`May 4` vs. `May 14`, `280` lumens).
- **Speech intelligibility risk when unmuted:** Fast electronic basslines directly mask spoken mid-range frequencies unless ducked and EQ-carved (WCAG 1.4.7 recommends speech stay clearly separated above background audio).

#### E. Secondary / Product-Specific Risks
- **Overlap ambiguity:** Clarify whether the `0.8 s` black frame sits *before* or *inside* the `4 s` strobe (`4.8 s` = **32%** vs. `4.0 s` = **26.7%** of the entire hero wasted before the viewer knows Vesper is even a helmet light).
- **B-roll strobe risk:** If filmed footage shows the physical Vesper light in a blinking/flash safety mode, verify the light itself stays steady or pulses slowly (`<= 1 Hz`) across a tiny lens area — never let reflected flashes flood the frame or exceed 3 Hz.
- **No hero CTA or semantic anchor:** The storyboard omits a brand lockup, visible HTML `<h1>`, and primary action path.

---

## 2. Replacement Plan: 15-Second Kinetic Storyboard

**Creative principle:** Trade *strobing* for **speed, camera momentum, spatial light, tactile mechanical clicks, and rhythmic cut pacing.** Every frame stays within a balanced twilight exposure envelope (deep slate asphalt `#0B0F14`–`#18202B` with steady illuminated highlights — **0 flashes > 3 Hz**, **no hard black-to-bright slams**).

> *Note: Bracketed hardware details below (`[mount mechanism]`, `[port cover]`, `[beam color]`) should be confirmed against Vesper's final production unit before shooting.*

| Time | Visual Beat (Energetic, Zero Strobe) | On-Screen HTML Text (Always Readable) | Optional Sound / VO (Only When Unmuted) |
|---|---|---|---|
| **0.0 s (Poster / Frame 0)** | **Instant hero image** (loaded via high-priority `poster`, no black frame): crisp 3/4 twilight shot of a cyclist rounding a damp city bend with Vesper lit steadily on the helmet, casting a clean directional glow against deep slate asphalt. | **Vesper** eyebrow + `<h1>` **`280 lumens. USB-C. Ships May 4.`** + primary CTA button (subtle dark scrim guarantees high contrast). | Silent by default. |
| **0.0 – 2.5 s** | **Speed hook:** Low-angle tracking camera accelerates right behind/beside the rider. Wet asphalt parallax, drifting dusk air, and passing streetlight reflections create instant momentum. Steady camera flow — zero flashing. | Headline rests cleanly; subtle left-anchored framing keeps motion on the right/background. | *If unmuted:* Bassline fades in smoothly over 250 ms; crisp freehub/tire-hum SFX layers under beat. |
| **2.5 – 5.0 s** | **Beam reveal:** Motion-matched cut to an underpass/bridge exit. Vesper's steady beam widens cleanly across damp pavement and reflective lane markers, showing elevated helmet-level visibility above road clutter. Smooth luminance continuity between shots. | Visual highlight gently emphasizes **`280 lumens.`** (soft `opacity` + `translateY` ease-out, no blink). | VO: *"280 lumens."* (Bassline ducks −12 to −15 dB under voice.) |
| **5.0 – 7.5 s** | **Tactile proof:** Tight macro push-in on gloved hands accessing Vesper's `[mount / port cover]` and clicking a braided **USB-C** cable home; a tiny steady charging indicator illuminates smoothly (no rapid blink). Cut hits squarely on the plug click. | Highlight shifts to **`USB-C.`** | Crisp mechanical *click* synced to beat; VO: *"USB-C."* |
| **7.5 – 10.5 s** | **Context mini-montage** (two 1.5 s luminance-matched cuts):<br>• `7.5–9.0 s`: Wide over-the-shoulder commuter shot through twilight traffic bokeh — Vesper reads unmistakably above car rooflines.<br>• `9.0–10.5 s`: Dynamic side profile sweeping cleanly through a tight corner, air/light streaks gliding past the housing. | Persistent readable lockup stays calm and stationary so the eye isn't fighting moving text. | Bassline rides forward at full groove (still mid-range carved). |
| **10.5 – 13.0 s** | **Payoff pull-back:** Camera pulls up and wide as the rider surges into a clean twilight horizon, transitioning smoothly into a crisp hero studio/location composition of the Vesper unit lit steadily. | Highlight shifts to **`Ships May 4.`** | VO: *"Ships May 4."* |
| **13.0 – 15.0 s** | **Composed settle & hold:** Smooth camera deceleration into the final still hero frame (matching Frame 0's tonal family and contrast), holding cleanly on the product + headline + CTA. **No cut to black; no infinite jump.** | Full `<h1>` **`280 lumens. USB-C. Ships May 4.`** + `[Pre-order / Notify me]` CTA hold permanently in place. | Bassline resolves cleanly with a short decay tail and stops. |

**Why this still feels energetic:**
- Cuts occur every **1.5–2.5 seconds** (snappy, modern sports-film pacing) without exceeding 3 Hz or oscillating brightness.
- **Velocity comes from camera parallax, subject acceleration, and match-cuts** — which actually reads *better* silently than cuts timed to an unheard kick drum.
- **The electronic bassline survives** as an opt-in reward for visitors who click **Sound on** — syncing the USB-C snap and scene drops to the groove without punishing muted users.

---

## 3. Homepage Implementation & Accessibility Spec

1. **Playback & Looping Policy**
   - **Recommended default:** **Play once (`15 s`) and stop cleanly** on the composed end-frame (`no loop` attribute), with a clear **Replay** button. Best for WCAG 2.2.2, battery life, data use, and reading focus.
   - *If stakeholders strongly insist on ambient looping:* Cap it at **1 repeat (30 s max)** *or* require a prominent, always-visible **Pause** button, seamless luminance-matched dissolve between 15 s and 0 s, **zero** black frame, and automatic stop on tab-hidden (`visibilitychange`) or scrolled off-screen (`IntersectionObserver`).

2. **Semantic HTML Overlay (Never Trapped in Video Pixels)**
   - Keep **`280 lumens. USB-C. Ships May 4.`** as real, selectable DOM text inside `<h1>` / hero subhead — crisp on HiDPI screens, responsive on mobile, crawlable by SEO, translatable, and announced cleanly by screen readers.
   - Apply a directional gradient scrim behind all text so contrast holds **`>= 4.5:1`** (normal text) / **`>= 3:1`** (large text `>= 24 px` or bold `>= 18.66 px`) and UI icons hold **`>= 3:1`** against **the brightest single frame** of the video.
   - Add a clear primary CTA button (`Pre-order` / `Reserve Vesper` — confirm exact wording and whether you want to specify the year/region near checkout for `May 4`).

3. **Always-Visible, Keyboard-Operable Controls**
   - **Play / Pause / Replay** button (`aria-label` updates with state: *"Pause teaser video"* / *"Play teaser video"* / *"Replay teaser video"*).
   - **Sound off / Sound on** button (`aria-pressed`), muted by default (`muted playsinline autoplay`).
   - **Captions (`CC`)** button shown when audio is enabled (default **on** when unmuted if VO adds any lines beyond the visible headline), powered by a synchronized `<track kind="captions" srclang="en">` **WebVTT** file.
   - Provide a **concise text transcript** (e.g., accessible disclosure or `aria-describedby` note) for screen-reader users and Deaf/HoH visitors who stay muted.
   - Target size: **`>= 44×44 px`** hit targets (exceeding WCAG 2.5.8 AA's `24×24 px` floor), visible keyboard focus ring, and a subtle **15-second linear progress bar** along the hero edge so users know it has a definite end.

4. **Audio Mixing (When Unmuted)**
   - Keep the agency's electronic bassline, but **carve 1–4 kHz EQ** and **duck the track −12 to −15 dB** under every spoken word so `'280 lumens. USB-C. Ships May 4.'` stays unmistakably clear (aligning with WCAG 1.4.7 speech-separation guidance).
   - Apply a smooth ~250 ms fade on unmute/mute so audio never pops.

5. **`prefers-reduced-motion`, Poster & Performance**
   - Check `window.matchMedia('(prefers-reduced-motion: reduce)')` **before** triggering autoplay. If enabled, show the crisp **static hero poster** (`<picture>` AVIF/WebP) with headline, CTA, and a manual **Play video** button.
   - Set `<video poster="hero-frame-0.webp" muted playsinline preload="metadata">` (paired with a `<link rel="preload" as="image" fetchpriority="high">` for the poster) so Frame 0 renders instantly with **zero black flash**, protects **LCP `<= 2.5 s`**, and serves gracefully when iOS Low Power Mode or Data Saver blocks autoplay.
   - Encode lightweight web assets: H.264 MP4 + VP9/AV1 WebM, targeting **~2–4 MB** desktop (1080p) and **~1–2 MB** mobile (720p).

---

## 4. Pre-Launch Safety & QA Gate

Before the agency handoff goes live, require all of the following to pass:

- [ ] **Automated PSE check:** Run the final rendered MP4 (including any real-world B-roll of the helmet light) through **PEAT** (Photosensitive Epilepsy Analysis Tool) or **Harding FPA / IRIS** — confirm **zero** general flash, red flash, or spatial pattern violations (target: **0 flashes**, never relying on the 3 Hz ceiling).
- [ ] **WCAG 2.3.1 / 2.3.2 & 2.2.2:** Confirm no screen-wide brightness/color oscillation, visible Pause/Replay button works with mouse/touch/keyboard (`Space`/`Enter`), and video stops cleanly at `15.0 s`.
- [ ] **WCAG 1.2.2 & 1.4.3 / 1.4.11:** Verify HTML headline + WebVTT captions + transcript match VO verbatim; spot-check text and control contrast over the **brightest** frame of the video.
- [ ] **Device & preference matrix:** Test on desktop Chrome/Safari/Firefox/Edge, iOS Safari (**with Low Power Mode on**), Android Chrome, **VoiceOver/NVDA**, **`prefers-reduced-motion: reduce`**, and throttled 3G/4G — confirming **no black first frame** in any state.
- [ ] **Core Web Vitals:** Verify hero poster paints immediately and LCP stays **`<= 2.5 s`** on mobile emulation.

If you want, share whether Vesper is primarily a **rear** (red), **front** (white), or **dual** helmet light and whether you'd like exact shot-list copy or a developer-ready `<video>` + reduced-motion React/HTML component spec.
