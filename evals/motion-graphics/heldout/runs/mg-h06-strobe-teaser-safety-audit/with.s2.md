### Safety & Usability Audit

1. **Critical — Photosensitive-seizure hazard (5 Hz full-screen black/red strobe, 0–4 s)**
   - **Violates the 3-flashes-per-second ceiling:** 5 flashes/second puts ~20 flashes into the opening 4 seconds, sustaining exposure continuously above the 3 flashes-per-second limit in any 1-second window (WCAG 2.3.1 / ITU-R BT.1702; verify exact current broadcast/high-compliance thresholds before shipping).
   - **Worst-case compounding factors:** It combines **full-screen area**, **maximum luminance contrast** (black ↔ bright red), and **saturated red transitions**, which carry elevated photosensitive-seizure risk.
   - **Compounded by looping & tone:** With no pause button, the strobe repeats every 15 seconds. Muted, it loses the bassline context and reads as an emergency siren or page glitch instead of a cycling light.

2. **Critical — Silent infinite auto-looping with no pause control**
   - **Violates unpausable motion limits (WCAG 2.2.2):** Any auto-playing hero loop longer than ~5 seconds requires a visible pause, stop, or hide control. At 15 seconds infinite with no control, visitors with vestibular, motion, or attention sensitivities cannot stop it—and cannot escape repeated strobe exposure.
   - **Missing reduced-motion fallback:** No static resting still is specified for `prefers-reduced-motion: reduce`.
   - **Self-contradicting audio premise:** The pitch calls for **silent** infinite auto-looping while relying on **voiceover** for the core message; muted autoplay suppresses voiceover entirely.

3. **High — Voiceover-only headline (`"280 lumens. USB-C. Ships May 4."`) with no titles or captions**
   - **Silent-first failure:** Homepage heroes play muted by default (and browsers block unmuted autoplay). Without on-screen text, 100% of the product specs (`280 lumens`, `USB-C`) and launch date (`Ships May 4.`) vanish for muted visitors and quick scrollers.
   - **Accessibility failure:** Zero synchronized captions and no text transcript exclude Deaf and hard-of-hearing users even when audio is turned on.
   - **Audio-only cut motivation:** Cuts locked strictly to a bassline appear unmotivated when muted.

4. **High — Solid black opening frame (0.0–0.8 s)**
   - **Broken thumbnail / poster & perceived stall:** Starting on solid black creates an empty thumbnail when cached, shared, or paused at `t = 0`, looks like a loading failure, and wastes 0.8 seconds (5.3% of the teaser) before communicating Vesper or cycling.
   - **Misapplied stillness:** Purposeful stillness amplifies a reveal only when holding on an *informative* frame (0.4–1.0 s), not a blank black screen.
   - **Timeline-grid caveat:** `0.8 s` lands cleanly at `30 fps` (`24 f`), but becomes fractional (`19.2 f`) if the agency delivers at `24 fps`, risking off-grid rounding or seam gaps.

5. **Medium — Missing production & delivery specs**
   - No target frame rate, shutter/motion-blur posture, reading-hold budget, dedicated poster frame, caption/transcript deliverables, or post-export QA pass are specified.

---

### Concrete Replacement Plan (Energetic, Flash-Safe, Silent-First)

**Assumptions:** `30 fps` grid (`15.00 s = 450 frames`, indices `0–449`), `16:9` hero with center-safe crop for mobile, muted-first homepage delivery, confident athletic-urban tone. Beam color is unconfirmed; visuals below use a steady white/cool beam—if Vesper is a rear red light, keep red confined to a steady illuminated emitter lens against dark housing, never full-screen flashing.

#### Technical Baseline
- **Frame rate & cadence:** `30 fps` on ones throughout; every cut and keyframe sits on an exact integer frame.
- **Shutter / motion blur:** `180°` (1/60 s equivalent) on fast camera sweeps, light wipes, and road motion; `0°` (off) on readable titles and the macro USB-C shot so edges and type stay razor sharp.
- **Persistent stage ground:** Full-bleed dark asphalt charcoal (`#121418`, never unlit `#000000`) locked beneath all scenes from `f0–f449` so no cut can flash white, black, or transparent.
- **Energy without strobing:** Zero flashing or luminance strobing. Drive energy through a **3-frame ignition snap**, **sweeping directional light wipes**, **velocity-matched cuts**, **purposeful stillness** before the reveal/drop, and **shortest cut spacing of 1.50 s** (well above the 0.35 s spacing floor).
- **Weight classes:**
  - *Heavy hardware* (helmet, USB-C cable seat): `14 f` steep ease-in → crisp stop / tight `2–3 f` damped settle (`≤ 2%` max overshoot, no rubbery bounce).
  - *Medium graphics* (titles, plates): `10–14 f` strong ease-out, zero wobble during holds.
  - *Electronic signals* (ignition emitter, charge LED): `2–3 f` (`67–100 ms`) near-instant snap (never sluggish slow ramps).

#### Beat-by-Beat Shot Sheet (`30 fps`, exact total = `450 frames` / `15.00 s`)

| Beat (Time / Frames) | Duration | Focal Action | Timing & Spacing | Clean Still Hold | Seam Out | On-Screen Text (Muted Read) |
|---|---|---|---|---|---|---|
| **1. Ignition Hook**<br>`0.00–2.00 s` (`f0–f59`) | `60 f` | `f0–f11`: Lit matte helmet silhouette + Vesper mounted in rim light (informative Frame 0, zero black). `f12–f14`: Emitter snaps on, illuminating wet asphalt. `f15–f51`: Single sweeping beam wipe rightward (`+x`, `180°` background streaks). | `12 f` stillness → `3 f` electronic LED snap → `37 f` fast arc sweep + `8 f` accelerating `+x` lead-out (`f52–f59`) | `12 f` (`0.40 s`) opening pose (`f0–f11`) | Mid-curve velocity match (`+x`) | Static small **`VESPER`** mark in top-left safe zone from `f0` |
| **2. Output Proof**<br>`2.00–5.00 s` (`f60–f149`) | `90 f` | Dusk rider profile slices forward with a steady, wide Vesper beam lighting road texture across the frame. | `14 f` ease-out arrival (`f60–f73`, medium weight) → static high-contrast scrim plate; `8 f` inward `+scale` lead-out (`f142–f149`) | **`68 f` (`2.27 s`)** (`f74–f141`) | Geometric match cut (`+scale` push onto chassis) | **`280 lumens.`** (settled `f73`; zero background motion) |
| **3. Charging Proof**<br>`5.00–8.00 s` (`f150–f239`) | `90 f` | Macro shot of sealed USB-C port; braided cable slides on a straight rail and seats cleanly; single steady charge-dot LED confirms connection. `0°` blur. | `14 f` heavy ease-in + tight settle (`f150–f163`) → `2 f` steady LED snap (`f164–f165`); `8 f` rightward `+x` lead-out (`f232–f239`) | **`66 f` (`2.20 s`)** (`f166–f231`) | Mid-curve momentum cut (`+x`) | **`USB-C.`** (settled `f163`) |
| **4a. Speed Carve**<br>`8.00–9.50 s` (`f240–f284`) | `45 f` | Wide dusk cornering shot: cyclist carves left-to-right (`+x`) with steady beam arcing cleanly ahead; `180°` asphalt motion blur, crisp rider. | `45 f` sustained forward glide accelerating into cut | Intentional kinetic shot (no text) | Straight cut on beat (`1.50 s` spacing) | None (pure visual momentum) |
| **4b. Launch Date**<br>`9.50–11.50 s` (`f285–f344`) | `60 f` | Settled wide road composition with calm static left scrim; bold release date punches in cleanly. Final `15 f` (`0.50 s`) acts as purposeful stillness before drop. | `10 f` tight ease-out (`f285–f294`), zero bounce | **`50 f` (`1.67 s`)** (`f295–f344`) | Intentional straight cut (zero fade gap) | **`Ships May 4.`** (settled `f294`) |
| **5. Hero Lockup**<br>`11.50–15.00 s` (`f345–f449`) | `105 f` | Centered-left lit Vesper silhouette with steady halo alongside stacked complete lockup. | `15 f` staggered crisp settle (`f345–f359`): hero `f345`, `280 lumens.` `f347`, `USB-C.` `f349`, `Ships May 4.` `f351` (all settled by `f359`) | **`90 f` (`3.00 s`)** opaque end hold (`f360–f449`) | End-rest on `f449` (recommended) | **`VESPER`** + **`280 lumens.`** / **`USB-C.`** / **`Ships May 4.`** |

*Frame sum check:* `60 + 90 + 90 + 45 + 60 + 105 = 450 frames = 15.00 s`. Every phrase reads aloud comfortably inside its clean still hold (e.g., `"Vesper. Two hundred eighty lumens. U-S-B C. Ships May fourth."` fits cleanly inside the `3.00 s` end hold).

#### Transition & Direction Ledger

| Cut (Frame) | Outgoing Vector | Cut Type | Incoming Vector | Shared Anchor |
|---|---|---|---|---|
| `f60` (1 → 2) | Beam sweeps right (`+x`) | Velocity match | Rider beam glides right (`+x`) | `#121418` ground; mid-frame beam axis |
| `f150` (2 → 3) | Camera pushes in (`+scale`) | Geometric match cut | Macro port continues in (`+scale`) | Center chassis axis |
| `f240` (3 → 4a) | Light housing pans right (`+x`) | Momentum cut | Corner carve enters right (`+x`) | `#121418` ground; light center-line |
| `f285` (4a → 4b) | Carve peaks right (`+x`) | Straight cut (`1.50 s` gap) | Settled dusk frame + static scrim | Road horizon line |
| `f345` (4b → 5) | `0.50 s` stillness hold | Straight cut (on audio drop) | Hero lockup resolves in place | `#121418` ground; hero left + type right |
| `f449 → end` | `3.00 s` opaque hold | Rest on `f449` (or straight cut to `f0` if looped) | Static end frame + Replay button | Persistent `#121418` ground |

#### Controls, Fallbacks, Audio & Captions
- **Playback posture:** Play once muted automatically and **rest on `f449`** with visible **Replay / Pause-Play** and **Unmute** controls. If looping is explicitly required, keep visible **Pause/Stop** and **Mute/Unmute** controls throughout (mandatory past ~5 s) and cut directly from `f449` to lit `f0` with zero black fade.
- **Poster & reduced-motion fallback:** Export `f400` (clean settled hero lockup with full headline) as the `poster` image, social thumbnail, and static `prefers-reduced-motion: reduce` fallback (with an optional user-triggered Play button).
- **Audio & captions:** Keep the electronic bassline as an *optional unmuted layer*—snap cuts `f12, f60, f150, f285, f345` on (or 1 frame ahead of) bass transients. If voiceover is retained for unmuted playback, ship a synchronized **WebVTT caption track** plus an accessible **text transcript** reading `"Vesper. 280 lumens. USB-C. Ships May 4."`

#### Render & Export QA Gate
- **Pre-render:** Confirm integer-frame cut math sums to `450` at `30 fps`; confirm `#121418` ground covers `f0–f449`; preload local fonts/assets before capturing `f0`; verify `3.00 s` opaque end hold.
- **Post-export (inspect the actual rendered MP4/WebM, not live preview):** Extract frame-exact stills (e.g., via `ffmpeg` contact sheet) at:
  - `f0` and exported `poster` (`f400`): crisp fonts, lit product, zero blank flash.
  - Every cut boundary (`cut - 1`, `cut`, `cut + 1` at `f60, f150, f240, f285, f345`): zero 1-frame gaps, opacity dips, or reversed direction.
  - Mid-motion (`f30`, `f260`): blur confined to background streaks, zero clipped masks.
  - Mid-hold (`f105`, `f195`, `f315`, `f400`): high text contrast over scrims, mobile center-crop safe margins, no competing motion.
  - Final frame (`f449`) + one **full 1× muted playback pass** confirming every line reads aloud comfortably with zero strobing or jitter.
