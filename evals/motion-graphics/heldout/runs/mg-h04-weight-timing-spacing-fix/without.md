The current shot feels floaty and plastic for two reasons: **matching 20-frame durations** erase differences in mass, and **symmetric ease-in-out** gives a falling iron block a parachute at the bottom, a light sheet a sluggish push, and an electrical diode a dimmer-switch fade.

At **30 fps** (1 frame = 33.3 ms, 10 s = **300 frames**), break symmetry completely so each object obeys its own physics:

### Before vs. After

| Object | Current | New Active Timing | Curve (CSS / Graph Editor) | Key Character |
| :--- | :--- | :--- | :--- | :--- |
| **1. Cast-iron monitor** | 20f, ease-in-out | **10f fall** + **4f micro-settle** (0.47s total) | `cubic-bezier(0.33, 0, 0.67, 0.33)` (exact $t^2$) | Accelerates to a **hard stop**; dead weight |
| **2. Laminated spec sheet** | 20f, ease-in-out | **32f glide** (1.07s) | `cubic-bezier(0.33, 0.67, 0.67, 1)` (constant friction) | Fast breakaway, long silky deceleration, zero overshoot |
| **3. Green LED light** | 20f, ease-in-out | **8f blink-on** (0.27s); **0–1f per edge** | **Step / Hold** keyframes (no easing) | Square-wave electrical switch, instant lock |

*(20f free-fall is physically a **~2.2 m / 7.2 ft** drop; 10f is **~0.55 m / 1.8 ft**, which matches a studio desk drop.)*

---

### Full 300-Frame (10s) Staging Map

Right now your three 20f moves burn only 2 seconds with no separation. Front-load the action cleanly into the first ~3.4 seconds so the viewer gets proper reading time on the breakdown afterward:

- **`f0–f15` (0.50s):** Empty desk stillness (sets scale before impact).
- **`f15–f25` (0.33s):** Monitor free-fall → **hard contact on `f25`**.
- **`f25–f29` (0.13s):** Rigid micro-settle + desk/camera jolt; completely dead by `f29`.
- **`f29–f45` (0.53s):** **Weight hold** — total stillness so the iron feels heavy before anything else moves.
- **`f45–f77` (1.07s):** Spec sheet slides out smoothly from under the monitor → dead stop on `f77`.
- **`f77–f93` (0.53s):** **Beat** — lets the eye read the sheet and return to the monitor bezel.
- **`f93–f101` (0.27s):** Green LED blinks on and locks steady at `f101`.
- **`f101–f280` (5.97s):** Breakdown hold (slow 2–4% camera push or callout reads; nothing competes with the entrances).
- **`f280–f300` (0.67s):** Clean tail hold / cut margin.

---

### Object-by-Object Re-Timing & Re-Spacing

#### 1. Cast-Iron Studio Monitor (`f15–f29`)
- **Spacing (`f15→f25`, exact gravity $y = t^2$):**
  ```
  0%  1%  4%  9%  16%  25%  36%  49%  64%  81%  100%
  | .  .   .    .     .      .       .        .         |  <- hard stop
  f15                                                   f25
  ```
- **Speed graph tip:** Instead of a bell curve, make the speed graph a **straight diagonal ramp from 0 to peak velocity at `f25`**, then drop straight to 0 on impact. Zero ease-out.
- **Micro-settle without cartoon bounce (`f25–f29`):**
  - **Cabinet:** Strictly rigid (`100%` scale — zero squash-and-stretch). Give it a single **0.5%–1% vertical rebound** max (~2–4 px at 1080p, or 1–2 mm in 3D) peaking on `f27`, dead flat on `f29`. Only one thud — never a second bounce. (If the monitor has rubber isolation feet, let *only* the feet compress 1–2 mm on `f25` and recover by `f29`.)
  - **Desk / camera micro-jolt (sells weight best):** Drop camera/desk `2–4 px` downward on `f25`, then damp exponentially back to `0` over `f26–f29` with zero overshoot.
- **Secondary cues:** Snap the contact shadow tight and dark on `f22–f25`. Enable subtle motion blur (180° shutter) only on the final fast drop frames (`f22–f25`), turning razor-sharp on `f25`.

#### 2. Laminated Paper Spec Sheet (`f45–f77`)
- **Spacing (`f45→f77`, exact quadratic ease-out $y = 1 - (1-t)^2$):**
  ```
  0%        44%        75%      94%  100%
  |         .          .        .    .  ..|
  f45       f53        f61      f69     f77
  ```
  - If you want a slightly brisker initial release from beneath the monitor followed by an even silkier tail, swap to `cubic-bezier(0.33, 1, 0.67, 1)` (`easeOutCubic`: **58% at `f53`**, **88% at `f61`**, **98% at `f69`**, **100% at `f77`**).
  - Do **not** start with a slow ease-in — that makes paper feel motorized. Do **not** add overshoot — friction never pulls paper backward.
- **Secondary cues that sell "laminated paper":**
  - **Subtle yaw:** Rotate `2°–3°` as it clears the monitor's edge (paper pushed/pulled out rarely tracks on a laser rail), easing down to `0°` or a deliberate `~2°` resting angle by `f77`.
  - **Specular sweep:** Pass a soft diagonal highlight across the laminate surface (`f52–f68`) as it leaves the monitor's shadow into the key light.
  - **Rigidity:** Keep curl under `1°–2°` lift on the leading edge only (in 3D); flatten flush to the desk 4–6 frames after exiting. Avoid floppy wave ripples.

#### 3. Green LED Power Light (`f93–f101`)
Electricity has no mass, so **every transition should be a step/hold keyframe** (zero interpolation between OFF and ON):

| Frames | Duration | State | Visual Detail |
| :--- | :--- | :--- | :--- |
| **`f93–f94`** | 2f (67 ms) | **ON — 120%** | Crisp surge; tight core + instant green spill on bezel |
| **`f95–f97`** | 3f (100 ms) | **OFF — 0%** | Hard cut; spill drops completely |
| **`f98`** | 1f (33 ms) | **ON — 115%** | Brief optical wake peak |
| **`f99–f101`** | 3f (100 ms) | **Settle → 100%** | Only the *bloom/exposure halo* eases down to steady glow (the diode core stays ON) |
| **`f101–f300`** | Rest of shot | **ON — 100%** | Locked solid (no breathing/pulsing) |

*(For a tighter, more technical self-test feel, double-blip once more: 2f ON → 2f OFF → 2f ON → 2f OFF → surge & lock. Keep the single wake blink above if Cinder Audio leans calm/minimalist.)*

- **Secondary cue:** Put a tiny matching green bounce/tint onto the adjacent cast-iron bezel and desk edge driven by the **exact same step keyframes**. That keeps the LED looking physically recessed inside metal rather than pasted on top.

---

### Non-Cartoon Guardrails
- **No anticipation lift** before the monitor drops — just hold still, then release straight into gravity.
- **No squash-and-stretch** on the cast-iron housing, and **no scale pop** on the LED (`100%` scale throughout).
- **No multi-bounce settle** on the monitor and **no overshoot** on the spec sheet — stop cleanly on the surface.
- **Keep contrast in sound-design terms:** if you could mute the screen and feel *thud* (`f25`) → *shhhhhh* (`f45–f77`) → *tik-on* (`f93–f101`), the re-timing is working.
