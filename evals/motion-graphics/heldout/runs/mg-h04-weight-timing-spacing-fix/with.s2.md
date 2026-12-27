Assuming **30 fps on ones**, a restrained hardware tone, and muted-first web/social delivery (all keyframes snapped to exact integer frames; curves are tool-agnostic).

Right now all three objects share one **20-frame (667 ms) symmetric ease-in-out**, which strips out mass hierarchy: the cast-iron monitor brakes *before* hitting the desk, the sheet creeps in and out like a sliding door on molasses, and the LED fades on like a dimmer switch. **Timing** (frame count) and **spacing** (where each object sits per frame on the speed/value graph) both need to separate by physical role.

### Before vs. after at a glance (30 fps)

| Object | Current | New timing | New spacing / curve shape | Settle |
|---|---|---|---|---|
| **1. Cast-iron monitor** | 20f (667 ms), symmetric ease-in-out | **12f drop + 3f settle** (400 ms + 100 ms) | Gravity acceleration (`t²` / `cubic-bezier(0.11, 0, 0.5, 0)`) — hits at peak speed | Zero cartoon bounce; tight shadow lock + 1–2 px desk recoil |
| **2. Laminated spec sheet** | 20f (667 ms), symmetric ease-in-out | **14f slide** (467 ms) | Constant sliding friction (`1 - (1 - t)²` / `cubic-bezier(0.5, 1, 0.89, 1)`) — brisk launch, smooth brake | Clean dead stop on a straight rail; optional 2–3f sheen/shadow offset |
| **3. Green LED light** | 20f (667 ms), symmetric ease-in-out | **3f snap** (100 ms) *(or 9f relay double-blip)* | Hard 1–2f step `0% → 100%` + 1–2f glow settle | Dead steady once lit; zero fade ramp, zero idle pulsing |

---

### 1. Heavy cast-iron studio monitor — gravity into a dead stop
* **Timing:** **12 frames** for the fall (`f15–f27`, 400 ms) plus **3 frames** for impact absorption (`f27–f30`, 100 ms). *(If dropping in from out of frame instead of starting visible in frame, shorten the visible fall to **8–10 frames** since it enters already moving fast.)*
* **Spacing / curve:** Pure quadratic ease-in, `y(t) = t²` (`cubic-bezier(0.11, 0, 0.5, 0)`). On the speed graph, velocity climbs in a straight diagonal ramp straight into a cliff edge at contact (`f27`) — **no deceleration handle before impact**.
  * **Per-frame cumulative position (`f15→f27`):** `0.0% → 0.7% → 2.8% → 6.3% → 11.1% → 17.4% → 25.0% → 34.0% → 44.4% → 56.3% → 69.4% → 84.0% → 100.0%`.
  * The final frame covers **~16%** of the drop vs. **~0.7%** on frame 1 (23× faster at impact).
* **How to sell weight without cartoon bounce:**
  * **Zero squash-and-stretch and zero big rebound** on cast iron.
  * **Contact shadow leads and locks:** tighten and darken the shadow across `f25–f28`, snapping fully opaque at contact (`f27`).
  * **Surface reaction instead of monitor bounce (`f27–f30`):** dip the desk plane or camera by **1–2 px** at `f27`, rebound 0–1 px at `f28–f29`, and seat dead flat at `f30`. If the monitor itself rebounds at all, cap it at **≤1 px** so it reads as rigid mass seating onto wood, not rubber.
* **Post-impact stillness:** hold everything dead still for **30 frames (1.0 s)** after landing (`f30–f60`). Contrast against silence is what makes heavy hardware feel heavy.

### 2. Laminated paper spec sheet — brisk launch, constant friction
* **Timing:** **14 frames** (`f60–f74`, 467 ms).
* **Spacing / curve:** Mirror the monitor using quadratic ease-out, `x(t) = 1 - (1 - t)²` (`cubic-bezier(0.5, 1, 0.89, 1)`), which models **constant kinetic friction** decelerating a rigid card to zero.
  * **Per-frame pace:** starts brisk at **~14%** of travel on frame 1 (`f61`), reaches **75%** by halfway (`f67`), and glides cleanly through the last three frames (`98.0% → 99.5% → 100.0%`) with **no sluggish sub-pixel creeping tail**.
  * *If you want a punchier initial eject:* use `cubic-bezier(0.33, 1, 0.68, 1)` (`easeOutCubic`), **but shorten duration to 11–12 frames** — stretching `easeOutCubic` across 14+ frames leaves the last 3 frames crawling roughly 1% total, which brings back the floaty tail.
* **Path & follow-through:**
  * Animate along a **straight rail** aligned to the bottom slot edge of the chassis, not a curved arc.
  * Keep laminated stock stiff — **no floppy wave or bounce**. To keep it tactile instead of sterile, offset a subtle **specular sheen sweep or trailing contact-shadow edge by 2–3 frames** (`f63–f76`). Optional micro-detail: ≤0.3°–0.5° yaw settling flat only if the straight rail feels too robotic.

### 3. Tiny green LED power light — electronic snap
* **Timing:** **3 frames** (`f134–f137`, 100 ms).
* **Spacing / curve:** Treat it as voltage, not mass — **no curve ramp on the diode core**.
  * **Clean single power-on:** `f134` off (`0%`) → `f135` instant snap on (`100%` core, brief `115–120%` tight halo peak if optical bloom fits your look) → `f136–f137` halo tightens down cleanly to steady resting brightness (`100%`).
  * **Optional authentic "blink on" power-up chirp (9 frames total, `f134–f143`):** `f134` on (`2f`) → `f136` off (`5f`) → `f141` snap on permanently (`1f` core + `2f` glow settle). That reads as a capacitor/relay check with **2 transitions in under a second** — safely below the 3-flashes-per-second limit.
* **After turn-on:** lock completely steady. Do not pulse or breathe the LED during the hold.

---

### Full 10-second shot sheet (300 frames exact at 30 fps)

| Frames (`[start, end)`) | Time | Length | Focal action | Key feel / note |
|---|---|---|---|---|
| `f0–f15` | 0.00–0.50 s | 15f | Composed lit desk stage | Non-blank opening frame (locked surface & lighting) |
| `f15–f27` | 0.50–0.90 s | 12f | **1. Monitor drop** | Gravity `t²` (`cubic-bezier(0.11, 0, 0.5, 0)`); hits at max velocity |
| `f27–f30` | 0.90–1.00 s | 3f | **1b. Impact settle** | Shadow locks tight (`f26–f28`), 1–2 px desk/camera recoil, zero bounce |
| `f30–f60` | 1.00–2.00 s | 30f | Stillness pause | Dead still (1.0 s) so mass registers |
| `f60–f74` | 2.00–2.47 s | 14f | **2. Spec sheet slide** | Straight rail, `1-(1-t)²` (`cubic-bezier(0.5, 1, 0.89, 1)`); sheen trails `f63–f76` |
| `f74–f134` | 2.47–4.47 s | 60f | Spec sheet read hold | 2.0 s clean stillness for eye-trace and muted reading |
| `f134–f137` | 4.47–4.57 s | 3f | **3. Green LED on** | Hard snap + 2f halo settle *(or `f134–f143` relay double-blink)* |
| `f137–f300` | 4.57–10.00 s | 163f | Hero end hold | 5.43 s locked final state (no idle motion or LED pulsing) |

*(Sum: `15 + 12 + 3 + 30 + 14 + 60 + 3 + 163 = 300 frames` = `10.00 s` exact.)*

**Pacing note on the 5.43 s tail:** if the spec sheet carries dense specs meant to be read muted, 5.4 s is comfortable and clean. If it only holds a few words you can read aloud in ~2 seconds, either trim the total shot toward **7 seconds** (~3 s end hold) or place a clean final brand/title lockup over that beat rather than padding with floating idle motion.

---

### Motion blur, delivery, and render check
* **Motion blur:** turn **on at a 180° shutter baseline** for the fast monitor drop (`f15–f27`) so it does not strobe; reduce to **0°–90°** (or disable on the text layer) for the spec sheet so printed specs stay crisp; keep **off** on the LED.
* **Safety & silent-first:** keep any diagnostic LED blink strictly below **3 flashes/sec**; keep essential spec info readable muted on the still hold; add a **pause/stop control** if auto-looping (clip > 5 s); export the **settled hero frame** as the poster/thumbnail and reduced-motion static fallback.
* **Export check:** inspect frame-exact stills from the *rendered MP4* (not just live preview) at `f0`, impact (`f26–f29`), sheet stop (`f73–f75`), LED snap (`f133–f138`), and `f299`.
