Copying one 1.6-second sweeping curve across every touchpoint fails because perception scales with **screen coverage, travel distance, and trigger frequency**. A curve calibrated for a 6-foot viewing moment feels broken on a 24px toolbar indicator and sluggish inside an active mixing tool.

For **Vespera Audio**, the movement identity should come from the product itself: a **damped acoustic transducer**—fast, confident initial transient, magnetic braking into a dead-flat rest, zero sloppy bounce. Keep the *temperament* locked everywhere, and scale the *magnitude* by surface.

---

### 1. The Shared DNA (What Never Changes)

Every surface inherits four invariants so they unmistakably belong to Vespera Audio:

| Invariant | Rule Across All 4 Surfaces | What It Prevents |
| :--- | :--- | :--- |
| **Attack-to-settle asymmetry** | Front-load energy: **~74–88% of travel happens in the first ~25% of duration**, followed by a calm exponential tail. | Mushy `ease-in-out` or robotic linear glides |
| **On-axis geometry** | Move along a single functional axis (z-axis push, dock edge, or center acoustic axis). No diagonal swoops or spinning reveals. | Generic SaaS floatiness and gimmick motion |
| **Aperture masking over long slides** | Reveal larger elements through clean `clip-path` / matte edges with short physical travel, never full-screen sweeping glides. | Visually noisy smears across meters and waveforms |
| **Dead-flat rest** | Elements stop decisively with zero idle bobbing or ambient bounce (motion during rest occurs *only* for live audio/sync telemetry). | Distracting UI during critical listening sessions |

**What scales per surface:** duration, travel distance, property count, choreography beat count, exit cutoff speed, damping/overshoot ceiling, and interruptibility. Duration scales **sub-linearly** with size and inversely with frequency of use.

---

### 2. At-a-Glance Scaling Matrix

| Parameter | 1. Toolbar Badge (`24px`) | 2. Desktop Panel (`320–640px`) | 3. Mobile App Launch (`390–430px`) | 4. 9:16 Social Bumper (`1080×1920`) |
| :--- | :--- | :--- | :--- | :--- |
| **Hardware feel** | Relay LED snap | Damped rack drawer / fader | Powered monitor wake-up | Full-range transient & room decay |
| **Trigger frequency** | Dozens–hundreds / session | Frequent active workflow | Cold start once; warm resume often | One impression per feed scroll |
| **Primary duration** | **120–160ms** (target **140ms**) | **260–340ms** shell (**≤420ms** w/ stagger) | **650–900ms** cold (**180–240ms** warm) | **1.6s hero phrase** inside **3.5–4.0s** bumper |
| **Exit / close duration** | **90–110ms** (~70%) | **180–220ms** (~68%) | Skips / immediate handoff | **180–240ms** loop seam / tail decay |
| **Curve family** | `cubic-bezier(0.2, 0.9, 0.3, 1)` | `cubic-bezier(0.16, 1, 0.3, 1)` | `cubic-bezier(0.16, 1, 0.3, 1)` + `(0.22, 1, 0.36, 1)` | `cubic-bezier(0.12, 1, 0.22, 1)` + `(0.16, 1, 0.3, 1)` |
| **Spring / overshoot** | `ζ ≈ 1.00` (**0%** overshoot) | `ζ ≈ 0.98` (**0%** overshoot) | `ζ ≈ 0.94` (**0%** visible bounce) | `ζ ≈ 0.78–0.82` allowed on optical accent (**~1–2%**) |
| **Travel / scale** | `0–2px` max; scale `0.94 → 1.0` | `12–20px` dock axis + edge clip | `24–40px` mark handoff + `24–32px` cards | Multi-layer parallax; `4–6%` frame height type |
| **Beat count** | **1 beat** (welded unit) | **2 beats** (shell + ≤3 groups) | **3 beats** (mark → handoff → controls) | **4 beats** (hook → hero sweep → detent → hold) |
| **Interruptible?** | Yes, frame-0 retarget | Yes, active mid-flight | Yes (tap-to-control / skip) | No (fixed frame-locked timeline) |

---

### 3. Surface-by-Surface Breakdown

#### A. Tiny Toolbar Badge (`24px` — sync lock, mute, EQ bypass)
* **Job:** Confirm a state change in peripheral vision without pulling focus off meters or waveforms.
* **Timing:** **140ms** enter (`91%` shorter than 1.6s), **100ms** revert. Never `0ms`—a tiny transition preserves continuity so the eye catches *which* indicator flipped.
* **Curve & Spring:** `cubic-bezier(0.2, 0.9, 0.3, 1)` (~74% travel in the first ~24% of duration). Slightly softer initial slope than the canonical curve so a 24px icon does not look like a harsh 1-frame blink at 60Hz. Spring: `stiffness: 550`, `damping: 47`, `mass: 1` (`ζ ≈ 1.00`).
* **Choreography (1 beat):** Move border, icon, and status dot as one welded LED cap. Opacity crossfade + micro-scale `0.94 → 1.0` + color shift. **No sweeping masks, no inner stagger.**
* **One-shot confirmation:** When monitor sync locks, allow a single trailing ring (`scale 1.0 → 1.35`, `opacity 0.35 → 0` over **260ms**). Loop only while actively connecting; rest completely flat once locked.
* **Reduced motion:** Instant icon/color swap with a **100ms** opacity fade; no scale or ring.

#### B. Desktop Panel (`320–640px` — room calibration, EQ inspector, routing drawer)
* **Job:** Show spatial origin and destination while keeping repetitive mixing edits fast.
* **Timing:** **280ms** container open (up to **340ms** for wide multi-column sheets); total sequence finishes by **380–420ms**. Close in **200ms** using a tighter cutoff curve (`cubic-bezier(0.4, 0, 1, 1)`) so dismissal clears the canvas decisively.
* **Curve & Spring:** Canonical Vespera spline **`cubic-bezier(0.16, 1, 0.3, 1)`** (~82% travel in the first ~25% of duration). Spring: `stiffness: 340`, `damping: 36`, `mass: 1` (`ζ ≈ 0.98`).
* **Choreography (2 beats):**
  1. **Beat 1 (`0–280ms`):** Shell opens from its dock edge via `clip-path` aperture + **12–20px** directional travel (never sweeping across the monitor width). Opacity hits `1.0` inside the first ~55% of duration so labels stay readable immediately.
  2. **Beat 2 (`40–380ms`):** Stagger **at most 3 logical groups** (header → primary control/curve view → footer actions) by **30–40ms** with an **8px** settle. Never ripple individual faders or knobs.
* **Stability & input:** Keep adjacent RTA/LUFS meters rock steady (no background blur/zoom sweep). Accept clicks and key commands once ~40% open, and reverse seamlessly if toggled mid-flight.
* **Reduced motion:** **120ms** opacity crossfade only; zero slide, clip sweep, or stagger.

#### C. Mobile App Launch (Full-screen handheld companion)
* **Job:** Deliver a tactile hardware-grade brand greeting on cold open, while getting straight to volume trim and input switching on repeat opens.
* **Separate cold vs. warm launch:**
  * **Warm start / foreground resume:** Skip the launch animation entirely. Settle straight into the last active screen in **180–240ms**.
  * **Cold start:** **750ms** target (**650–900ms** hard cap; if DSP discovery takes longer, switch to a restrained connection status state—never loop the reveal).
* **Curve & Spring:** Shared-element mark and aperture use **`cubic-bezier(0.16, 1, 0.3, 1)`**; secondary control cards ease in slightly softer via `cubic-bezier(0.22, 1, 0.36, 1)` (~76% travel in the first ~25%). Spring: `stiffness: 240`, `damping: 29`, `mass: 1` (`ζ ≈ 0.94`).
* **Choreography (3 beats):**
  1. **Beat 1 — Aperture (`0–280ms`):** Match OS launch background seamlessly (no flash). Driver/wordmark emerges from center acoustic axis via radial/linear mask + `scale 0.92 → 1.0`.
  2. **Beat 2 — Shared-element handoff (`220–560ms`):** Overlap Beat 1 by 60ms. The mark glides straight up **24–40px** into its header resting slot rather than fading out and popping back in.
  3. **Beat 3 — Operational arrival (`340–850ms`):** Master volume dial/monitor card slides up **24–32px** behind a clean bottom mask, staggering **2 tiers** (primary dial → room/input presets + nav) at **45–60ms** intervals.
* **Tactile & control detail:** Pair Beat 2/3 lock with one optional light haptic transient (respecting device settings). Allow immediate touch/skip once controls clear ~600ms.
* **Reduced motion:** **220ms** cross-dissolve from static launch mark to interactive controls; zero shared-element flight or stagger.

#### D. 9:16 Social Bumper (`1080×1920`, `30/60fps` — Reels, Shorts, TikTok)
* **Job:** Stop a thumb inside 0.3s and deliver the full cinematic expression of the brand—**the one surface where the original 1.6-second duration belongs**, refactored from a flat curve into a multi-layer, audio-synced phrase.
* **Concrete 4.0s blueprint (`240 frames @ 60fps` — halve counts for `30fps`):**
  1. **Beat 1 — Scroll-Stop Transient (`0.00–0.35s` / `f0–21`):** Frame 1 is never empty black. Launch straight into a high-contrast rim-lit waveguide/baffle push (`scale 1.08 → 1.0`) with the steepest attack curve, **`cubic-bezier(0.12, 1, 0.22, 1)`** (~87.5% travel in the first ~25% of duration). First visual hook lands by `200ms`.
  2. **Beat 2 — The 1.6s Signature Sweep (`0.25–1.85s` / `f15–111`):** Split into **3 depth layers** instead of one uniform move:
     * *Foreground matte / aperture:* fastest (`0.16, 1, 0.3, 1`), completes ~65% through the phrase.
     * *Hero hardware z-push:* `scale 0.94 → 1.0`, silky long tail drifting through `1.85s` so the frame stays alive without dragging.
     * *Typography / spec readout:* delayed **80–120ms**, riding `cubic-bezier(0.22, 1, 0.36, 1)`, rising **4–6% of frame height** (`~75–115px` at 1920px) out of a crisp horizontal baseline mask.
  3. **Beat 3 — Audio-Synced Detent (`1.85–2.65s` / `f111–159`):** Hairline spec rule draws from center axis and subtle driver-cone pulse lands squarely on the transient decay. This is the *only* place where `ζ ≈ 0.78–0.82` (**~1–2% inertial overshoot**) is allowed—felt as physical weight, not bounce.
  4. **Beat 4 — Hold & Loop Seam (`2.65–4.00s` / `f159–240`):** Hold the lockup steady for **1.0–1.35s** inside platform safe zones (keep clear of top ~250px UI, bottom ~450px caption rail, and right ~120px action icons). Close with an optional **180–240ms** aperture decay back to dark matte for clean feed looping.
* **Audio, blur & safety:** Hit audio transients on **frame 0 of the waveform peak** (never visually late), while ensuring muted autoplay still reads via silhouette contrast and masked luminance alone. Use `180°` shutter motion blur on hardware moves only—keep type razor-sharp at rest. Stay well under the 3Hz flash threshold for photosensitivity.

---

### 4. Unified Token Spec & Tool Parity

Ship one shared set of tokens across desktop CSS/Qt, iOS/Android, and After Effects/Rive so designers and engineers never eyeball durations or copy curves manually:

```css
/* Shared asymmetric physics family (fast transient → damped rest) */
--vespera-ease-impulse:   cubic-bezier(0.12, 1, 0.22, 1); /* video hook / heavy mass */
--vespera-ease-signature: cubic-bezier(0.16, 1, 0.30, 1); /* canonical brand spline */
--vespera-ease-micro:     cubic-bezier(0.20, 0.90, 0.30, 1); /* tiny UI icons / badges */
--vespera-ease-soft:      cubic-bezier(0.22, 1, 0.36, 1); /* secondary cards / video type */
--vespera-ease-exit:      cubic-bezier(0.40, 0, 1, 1);    /* decisive UI dismissal */

/* Duration tiers */
--vespera-dur-badge-in:   140ms;
--vespera-dur-badge-out:  100ms;
--vespera-dur-panel-in:   280ms;
--vespera-dur-panel-out:  200ms;
--vespera-dur-launch-cold: 750ms;
--vespera-dur-launch-warm: 200ms;
--vespera-dur-bumper-hero: 1600ms;
```

* **After Effects parity warning:** For `cubic-bezier(0.16, 1, 0.3, 1)`, horizontal handles are **`16%` outgoing / `70%` incoming**—but a default flat Speed Graph keyframe (`0` outgoing velocity) flattens the signature transient attack. Match it in the **Value Graph** (elevated initial slope decaying flat across the last 70%) or via a cubic-bezier easing expression/plugin so the video matches the app's exact snap.
* **GPU discipline:** Animate only `transform`, `opacity`, and `clip-path` in product UI—never `width`, `height`, `top`/`left`, or animated `box-shadow` blurs.

---

### 5. Guardrails Before Rollout

1. **Ban the 1.6s UI copy:** Reserve durations over `1.0s` strictly for non-interactive video/hero film sequences.
2. **Never stagger micro-controls:** Group panels into at most 3 choreographed bands; sliders, meters, and badge sub-elements move together.
3. **Never trap warm-starts behind theater:** Repeat app opens and workspace toggles prioritize control access over brand showcase.
4. **Side-by-side audit:** Play all four surfaces on one screen at **actual physical viewing scale** with sound muted. If the badge snaps like a studio LED, the panel glides like a damped rack drawer, the app wakes like a powered monitor, and the bumper hits like a full-range sweep—with the exact same fast-attack / dead-flat-stop signature—the system is locked.
