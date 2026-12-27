Right now everything reads as floaty and plastic for two reasons: **identical 20-frame durations** erase the contrast in mass, and **symmetric ease-in-out** violates the physics of all three objects—it brakes the monitor *before* it hits the desk (a 20-frame gravity drop would be ~2.2 m / 7 ft tall), makes paper feel motorized, and turns an electronic LED into a fading filament.

At 30 fps (300 frames total), separate them by **duration, curve polarity, and settle behavior**:

| Object | Material Feel | Active Transition | Curve / Speed-Graph Peak | Secondary Weight Cue |
| :--- | :--- | :--- | :--- | :--- |
| **1. Cast-iron monitor** | Heavy, rigid, dead-damped | **8f drop + 5f settle** (0.43 s) | Pure ease-in; **peak speed *at* impact** | Tight contact shadow + 1–2 px desk dip / micro-tilt |
| **2. Laminated spec sheet** | Light, stiff, friction-damped | **32–36f glide** (~1.13 s) | Front-loaded ease-out; **peak at ~12–15%** | 1.5° yaw straighten + laminate sheen sweep |
| **3. Green LED light** | Massless, electronic | **1f step** (7f boot-blink) | Stepped / Hold (no ease) | Core stays binary; tiny bloom/bezel spill |

---

### 1. Heavy Cast-Iron Studio Monitor (8f drop + 5f settle)

- **Timing:** Cut the fall from 20 frames to **8 frames** (`y = ½gt²` puts 8 frames at ~35 cm / 14 in—realistic desktop drop height). Use **10 frames** only if it drops from higher up (~55 cm), never 20.
- **Spacing (pure acceleration, zero slow-in before contact):**
  - If starting **from rest in frame**, use constant-acceleration ease-in: `cubic-bezier(0.33, 0.0, 0.67, 0.33)` (exact $y = u^2$).
  - If entering **already moving from off-frame**, start with non-zero initial velocity (steepen the first handle slightly so frame 1 already covers ~8–10% instead of 1.6%).
  - **Per-frame cumulative position (8f drop from rest):**
    - `f0`: 0.0% → `f1`: 1.6% → `f2`: 6.3% → `f3`: 14.1% → `f4`: 25.0% → `f5`: 39.1% → `f6`: 56.3% → `f7`: 76.6% → `f8`: **100.0% (hard contact)**
    - Frame-to-frame steps grow evenly (`+1.6%, +4.7%, +7.8%, +10.9%, +14.1%, +17.2%, +20.3%, +23.4%`) right through the contact frame.
- **Settle without cartoon bounce (5 frames, `f8–f13`):**
  - **Zero squash-and-stretch** on the cast-iron body.
  - Replace a rubber-ball bounce with **one** restrained dead-weight cue:
    - *Best option (dead thud):* Monitor stops flat on `f8`, while the **desk/camera** takes a tiny damped dip (`+2–3 px` down on `f8`, `-1 px` recoil on `f10`, `0` on `f12`).
    - *Alternative (micro-rock):* Have one corner land **1 frame** ahead of the other, tilting `0.4°–0.6°` into flat contact over 4–5 frames.
    - *If using a rebound:* Keep it under **1–2% of drop height** (a few pixels), up for 1 frame and dead down 2 frames later—anything larger reads hollow.
  - **What actually sells the weight:** Snapping the **contact shadow** from soft/wide/pale during the drop to razor-tight and dark *on* `f8`, plus crisp 180° motion blur on `f6–f7` and **zero blur on `f8`** so the landing locks sharply.

---

### 2. Laminated Paper Spec Sheet (34f asymmetric slide)

- **Timing:** Stretch this to **32–36 frames (1.07–1.20 s)**—roughly 3–4× longer than the monitor drop so it reads as smooth, calm, and friction-controlled.
- **Spacing (quick release, long glide, zero overshoot):**
  - Move the speed-graph peak from 50% back to **~12–15%** (frames 4–5 of a 34-frame slide).
  - For a clean graphic release straight out from under the chassis: `cubic-bezier(0.33, 1.0, 0.67, 1.0)` (exact cubic ease-out, $y = 1 - (1 - u)^3$) or slightly snappier `cubic-bezier(0.16, 1.0, 0.30, 1.0)`.
  - Milestone positions on cubic ease-out (`u = elapsed fraction`):
    - `u = 0.0`: 0.0%
    - `u = 0.2` (~`f7`): **48.8%**
    - `u = 0.4` (~`f14`): **78.4%**
    - `u = 0.6` (~`f20`): **93.6%**
    - `u = 0.8` (~`f27`): **99.2%**
    - `u = 1.0` (`f34`): **100.0%**
  - Notice the last ~7 frames travel less than 1% of the total distance (a few subtle pixels)—that long, monotonic taper reads like sliding friction without stopping abruptly or snapping back.
  - If the sheet starts **visibly stationary** before pulling out, add a tiny **3-frame breakaway ramp** (static → kinetic friction covering ~5–8% of travel) before merging into the long deceleration tail.
- **Subtle material cues (no cartoon flutter):**
  - Lamination keeps paper stiff, so don't bend/wave it like tissue. Instead, start it rotated **~1.5° off-axis** as it clears the chassis edge and ease it flat to `0°` across the final ~12 frames.
  - Track a **tight 1–2 px contact shadow** underneath the entire time and sweep a subtle **specular highlight/glint** across the laminate face as it enters the key light.

---

### 3. Tiny Green LED Power Light (1f step / 7f boot-blink)

- **Timing & curve:** Switch keyframes to **Stepped / Hold** interpolation—zero ease-in, zero ease-out, zero position or scale pop. Real indicator LEDs switch in microseconds, so at 30 fps the emitter goes `0% → 100%` in **1 frame**.
- **Cadence for "blinks on" (authentic hardware power-on self-test):**
  - `f0` (start of blink): **ON 100%** — hold **3 frames** (100 ms; long enough to survive H.264/web compression cleanly without looking like a dropped frame).
  - `f+3`: **OFF 0%** — hold **4 frames** (133 ms).
  - `f+7`: **ON 100% steady** — lock permanently.
- **Optical polish (without softening the switch):**
  - Separate the **emitter core** from the **glow/bezel spill**: keep the core strictly binary (`0` / `100`).
  - Only on the **turn-off edge** (`f+3`), an optional 1-frame **~20% afterglow** adds retinal realism.
  - Only on the **final lock-on** (`f+7`), an optional **1-frame 110–115% bloom flare** settling to 100% over 2 frames (`f+7` → `f+9`) gives subtle lens halation without looking like an animation pop.

---

### Full 10-Second (300-Frame) Shot Pacing

Don't chain them back-to-back with zero air—add short, intentional holds so cause and effect read cleanly:

- **`f0–f15` (0.00–0.50 s):** Empty desk establishing hold.
- **`f15–f23` (0.50–0.77 s):** Monitor **drops** (8f gravity ease-in; impact at `f23`).
- **`f23–f28` (0.77–0.93 s):** Monitor **settles** (5f desk dip / micro-tilt; zero rubber bounce).
- **`f28–f40` (0.93–1.33 s):** **Weight hold** (12f of dead stillness so the thud lands).
- **`f40–f74` (1.33–2.47 s):** Spec sheet **slides out** (34f front-loaded ease-out, peaking around `f45`).
- **`f74–f94` (2.47–3.13 s):** **Eye-reset hold** (20f so the viewer registers the sheet and looks back at the monitor bezel).
- **`f94–f103` (3.13–3.43 s):** LED **blinks on** (`f94–f96` ON, `f97–f100` OFF, `f101` solid ON, optional bloom settle through `f103`).
- **`f103–f300` (3.43–10.00 s):** **Breakdown hero hold** (6.57 s for spec callouts, rack focus, or a very slow **linear** camera push-in—avoid eased starts/stops on the camera or you'll re-introduce floatiness).

### Quick Anti-Cartoon Guardrails
- No overshoot curves (`back.out`, elastic, or underdamped springs) on the monitor or the paper.
- No scale bounce (`0% → 120% → 100%`) on the LED or spec sheet.
- No shared start frames or shared durations—keep the active transition contrast near **8f : 34f : 1f** instead of **20f : 20f : 20f**.
- Do not let the monitor shadow linger soft after `f23` or let the desk dip run longer than 4–5 frames.
