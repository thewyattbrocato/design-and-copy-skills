Here is the audit of the agency’s 15-second pitch, followed by a flash-safe, muted-first replacement plan that keeps high cycling energy.

*Defaults assumed:* 30 fps on ones (450 frames = 15.00 s), 16:9 web hero with mobile-safe center crop, muted-first autoplay with optional click-to-unmute audio, dark-asphalt stage ground (`#0E1116`), localized Vesper crimson (`#E02826`). Verify exact WCAG 2.3.1, WCAG 2.2.2, and ITU-R BT.1702 thresholds before broadcast or high-compliance shipping.

---

## 1. Safety & Usability Audit (Ranked)

| Severity | Pitch element | Failure & impact | Fix requirement |
|---|---|---|---|
| **Critical — Health & legal** | Full-screen black-to-bright-red strobe at **5 flashes/sec for 4 s** | **Exceeds the 3 flashes/sec hard ceiling** by 67% (20 flash cycles in 4 s). **Saturated red** flashing carries elevated photosensitive-seizure risk under stricter red-flash thresholds (WCAG 2.3.1 / ITU-R BT.1702). Spanning the **full hero viewport** removes any small-area exemption, and repeating it on an infinite loop re-exposes viewers every 15 s. | Cap any luminance transitions strictly below 3/sec; **eliminate full-screen and saturated-red flashing completely**. Replace with directional light sweeps, velocity-matched cuts spaced well past 0.35 s, and controlled glow. |
| **Critical — Accessibility & UX** | **Infinite auto-loop with no pause button** | Any self-playing motion past **~5 seconds** needs a visible, keyboard-accessible pause/stop/hide control (WCAG 2.2.2). No `prefers-reduced-motion: reduce` fallback leaves users with vestibular sensitivity trapped with continuous hero motion while trying to read specs or navigate below. | Add a persistent visible **Pause/Play** control (plus **Mute/Unmute** if audio ships), serve a static hero still when `prefers-reduced-motion: reduce` is active, and consider playing once and resting on the end lockup instead of looping indefinitely. |
| **Critical — Message loss** | **`280 lumens. USB-C. Ships May 4.`** delivered **voiceover-only** | Directly contradicts the pitch’s own silent autoplay spec. Muted homepage visitors (and browsers that block unmuted autoplay) receive **zero product specs or ship date**. Also fails accessibility for Deaf/hard-of-hearing users and noisy environments without captions/transcript (WCAG 1.2.x). | Put every core claim in crisp, high-contrast **on-screen typography** with clean still holds (plus real HTML hero copy/ARIA for screen readers & SEO). If VO ships for unmuted listeners, pair it with **synchronized captions and a text transcript**. |
| **High — First impression & QA** | **Solid black frame for 0.8 s** (f0–f23) | Creates a **blank frame 0** that breaks link previews, social thumbnails, and fallback posters, and mimics a stalled/broken video player on landing. It also wastes 5.3% of runtime before product recognition and introduces a jarring black dip every time the clip loops. | Open at frame 0 on a composed, lit product silhouette (`VESPER · Helmet Light`). Export a dedicated high-clarity poster image and keep a persistent `#0E1116` ground beneath every frame. |
| **High — Dead runtime & energy mismatch** | Strobe synced to an **electronic bassline** on a silent hero | Muted visitors get 4.0 s of hazardous strobing + 0.8 s of black (**4.8 s = 32% of runtime wasted**) with no audible bassline to justify the rhythm. | Drive energy **visually** with motion physics, directional sweeps, and speed-ramped parallax anchored to a 120 BPM visual grid—rewarding unmuted audio without depending on it. |
| **Medium — Missing production specs** | Unspecified fps, holds, safe margins, and QA gate | No integer frame grid (risking 1-frame encoder gaps), no budgeted reading holds or 1.5–3.0 s end-hold buffer, no contrast scrim guidance, no mobile crop margins, and no post-export inspection plan. | Lock exact integer frames at 30 fps, budget holds by reading aloud, keep titles out of busy zones, and inspect the **rendered MP4/WebM** frame-by-frame before shipping. |

---

## 2. Energetic Replacement Plan (15.00 s | 30 fps | 450 frames)

**Creative posture — kinetic, not strobing:** Energy comes from a **120 BPM visual grid** (1 beat = 15 frames = 0.50 s), **velocity-matched cuts** spaced 2.0–3.0 s apart (max cut rate **0.50/sec** — 6× under the 3 Hz flash ceiling), **heavy mechanical snap physics** (USB-C and helmet mount lock-ins), **smooth directional wet-asphalt light sweeps**, and a **0.50 s purposeful stillness breath** right before the launch-date reveal. Crimson (`#E02826`) appears strictly as steady lens light, localized road sheen, and a static accent rule—never full-screen or pulsing.

- **Cadence & blur:** **30 fps on ones** (balanced web weight, crisp vector type). **180° shutter** on fast sweeps/parallax/road streaks (`f54–f60`, `f239–f263`, camera pushes); **0° shutter** on all typography and macro hardware detail so labels stay razor sharp.
- **Audio posture (optional):** Punchy 120 BPM minimal electronic bed; visual hits land on or 1 frame ahead of downbeats, with zero story loss when muted.

### Shot Sheet (Exact Integer Frame Grid)

| Beat & time / frames | Focal action | Timing & spacing | Clean still hold | Seam out | On-screen text / muted read |
|---|---|---|---|---|---|
| **1. Ignition (Poster)**<br>`0.00–2.00 s`<br>`f0–f60` (60f) | Opens instantly (no black) on lit 3/4 macro of Vesper on matte helmet over wet-asphalt bokeh; single smooth rim-light wipe across bezel + lens LED brightens **once** (`f6–f12`, steady after) | Camera push `1.00×→1.06×` (30f strong ease-out); bezel wipe asymmetric fast-in/long-tail; LED 6f snap | `f30–f54`<br>**24f / 0.80 s** | `f54–f60` (6f) rightward lead-out accel (`+x`, 180° blur on streak) | `VESPER` · `Helmet Light`<br>*(crisp & opaque from f0)* |
| **2. Output Proof**<br>`2.00–4.50 s`<br>`f60–f135` (75f) | Dusk rear/side cycling tracking shot; single smooth directional beam cone sweeps wet pavement (localized illumination, zero flashing). Headline enters `f70–f80` over dark contrast scrim | Camera decel `f60–f74` (14f ease-out); title 10f rail ease-out, **0° blur**, no background wobble behind type | `f80–f129`<br>**49f / 1.63 s** | `f129–f135` (6f) inward scale push (`+scale`) into chassis center | **`280 lumens.`** |
| **3. Recharge Proof**<br>`4.50–7.50 s`<br>`f135–f225` (90f) | Macro rear chassis centered on eye-trace: rubber port flap pops open (`f135–f144`), braided USB-C cable clicks home (`f146–f158`), charge LED snaps on steady (2f). Headline enters `f158–f168` | Flap: 3f antic + 6f flip; cable: **heavy** 10f steep ease-in → abrupt hit + 2f damped settle; LED: 2f snap, zero pulse; text: 10f ease-out | `f168–f219`<br>**51f / 1.70 s** | `f219–f225` (6f) upward lift (`-y`) accelerating into cut | **`USB-C.`** |
| **4. Mount & Velocity**<br>`7.50–10.00 s`<br>`f225–f300` (75f) | Vesper glides upward into rear helmet bracket and locks (`f225–f239`), then camera pulls back into dusk riding bend (`f239–f263`) with steady crimson tail ribbon, settling dead-still for tension breath | Mount: 12f ease-in arrival + 2f damped lock + shadow tighten; pull-back 24f ease-out (180° road streaks) | `f263–f285` glide (22f) → **`f285–f300` dead-still breath (15f / 0.50 s)** | Intentional straight hard cut snapped at `f300` (120 BPM downbeat, zero gap) | *(none — pure mechanical proof & visual surge)* |
| **5. Launch Reveal**<br>`10.00–12.00 s`<br>`f300–f360` (60f) | Bold rim-lit 3/4 hero hardware shot resolves in place on `#0E1116` stage with static crimson accent bar; date snaps in cleanly (`f300–f312`) | Headline: 12f strong ease-out, **0° blur**, zero overshoot; unit steady | `f312–f360`<br>**48f / 1.60 s** | No cut — continuous layout shift on persistent ground | **`Ships May 4.`** |
| **6. Summary & End Hold**<br>`12.00–15.00 s`<br>`f360–f450` (90f) | Product anchors right while unified headline lockup cascades left (`f360–f375`, 6f crisp ease-out per line, 3f stagger: `f360`/`f363`/`f366`/`f369`) | Medium graphic ease-out, **0° blur**; fully opaque & dead-still after `f375` (no fade-out) | `f375–f449`<br>**75f / 2.50 s** | Clean stop (recommended) or seamless lit-to-lit loop to `f0` | **`VESPER`**<br>**`280 lumens.`** **`USB-C.`** **`Ships May 4.`** *(+ optional HTML CTA)* |

*Frame sum check:* `60 + 75 + 90 + 75 + 60 + 90 = 450 frames = 15.00 s` exact at 30 fps (`f0–f449` inclusive). Every single claim is read comfortably aloud during its clean still hold (none include entrance or exit wipes in reading time).

### Transition & Direction Ledger

| Seam (frame) | Outgoing action & vector | Cut type | Incoming action & vector | Visual anchor / ground |
|---|---|---|---|---|
| `1 → 2` (`f60`) | Rim light & camera sweep right (`+x`) | Mid-curve velocity match | Tracking shot continues right (`+x`), 14f ease-out | `#0E1116` stage + lens glow |
| `2 → 3` (`f135`) | Camera pushes in (`+scale`) on rear housing | Geometric match cut | Macro chassis centered at identical x/y | Center chassis silhouette |
| `3 → 4` (`f225`) | Seated unit lifts upward (`-y`) | Mid-curve velocity match | Unit slides straight **upward** (`-y`) into mount lock | `#0E1116` stage + rail slot |
| `4 → 5` (`f300`) | 15f dead-still silhouette breath (`f285–f300`) | Intentional hard cut | 3/4 rim-lit hero lockup in place | Centered silhouette, `#0E1116` |
| `5 → 6` (`f360`) | Hero unit steady | Continuous layout shift | Unit anchors right; full lockup cascades left | Persistent `#0E1116` + crimson rule |
| `6 → 1` (`f449→f0`) | Fully opaque lit lockup (2.50 s hold) | Clean stop *(or lit loop reset)* | Lit 3/4 hero macro (`f0` poster) | Shared `#0E1116` ground |

### Weight Classes (Eliminating Uniform/Floaty Motion)

- **Heavy / solid** *(chassis, USB-C plug seat, mount lock):* 10–12f steep ease-in → abrupt stop, 2f tight damped settle, 0% bounce, subtle contact-shadow tighten.
- **Medium graphic** *(headlines, camera push):* 10–14f strong ease-out, **0° motion blur**, tight tail (no creeping final pixels).
- **Light / thin** *(port flap, static-rule reveal, staggered lines):* 6–9f brisk flick/glide with 3f overlap offset.
- **Micro / electronic signal** *(lens ignition ramp, charge LED):* 2–6f crisp snap/rise, steady afterward—never slow fades or pulsing.

---

## 3. Web Delivery, Controls & Fallback Spec

- **Controls:** Visible, keyboard-focusable **Pause / Play** button (required for any autoplay motion > 5 s) plus **Mute / Unmute** toggle if optional audio ships.
- **Looping recommendation:** Default to **play once and rest cleanly on Beat 6 (`f449`)** with a Replay control; if marketing insists on looping, keep the lit-to-lit `f449 → f0` seam and keep Pause/Play prominent.
- **Poster & thumbnail:** Export **`f0`** (or a dedicated crisp composite of Beat 1 with `VESPER · Helmet Light`) as the HTML `poster` attribute and social OG image—never a mid-fade or blank frame.
- **Reduced motion:** Under `@media (prefers-reduced-motion: reduce)`, do not autoplay; render the static **Beat 6 composite** (showing the product alongside `280 lumens. USB-C. Ships May 4.`) with an optional manual Play trigger.
- **Accessible text layer:** Mirror `VESPER — 280 lumens. USB-C. Ships May 4.` as real HTML headline text (or screen-reader/noscript fallback) plus **WebVTT captions + transcript** if optional voiceover is added later. Keep baked-in titles inside 10% title-safe margins with dark contrast scrims so mobile crops stay legible.

---

## 4. Pre-Render & Post-Export QA Gate

**Before rendering:**
1. Confirm every beat boundary (`f0, f60, f135, f225, f300, f360, f450`) lands on exact integer frames and sums to 450.
2. Confirm persistent full-bleed `#0E1116` background covers `f0–f449` underneath all scene wrappers.
3. Wait for fonts (`document.fonts.ready` or local bundles) and images/SVGs to decode before capturing `f0` (if code-rendered).
4. Confirm Beat 6 holds fully opaque for 2.50 s (`f375–f449`).

**On the final exported MP4/WebM (never preview alone):**
1. Extract frame-exact stills (e.g., via `ffmpeg` contact sheet) and inspect: **`f0` + poster**, every cut triplet (**`cut − 1`, `cut`, `cut + 1`** at `f60`, `f135`, `f225`, `f300`, `f360`), mid-motion blur frames (`f57`, `f250`), mid-hold frames (`f105`, `f195`, `f335`, `f410`), and **`f449`**. Verify zero 1-frame black/white gaps, crisp text contrast, intact `+x` / `+scale` / `-y` continuity, and mobile-safe crops.
2. Run one full **muted 1× playback pass** (reading each title aloud during its hold) and confirm zero flashing above 3/sec or jitter. For formal broadcast/compliance clearance, run a photosensitive flash analyzer (e.g., Harding FPA / PEAT) against the final master.
