Assumptions: **30 fps on ones** (300 frames total, `f0`–`f300`), muted-first web/social delivery, and a restrained, hardware-accurate tone for Cinder Audio.

Right now every object shares the same **timing** (20 f / 667 ms) and **spacing** (symmetric ease-in-out), which tells the eye that cast iron, laminated paper, and electricity share the same mass—slowing cast iron down before it hits the desk, dragging the sheet through a slow ramp-up, and turning an instant diode into a sluggish fade.

### Side-by-side re-time

| Object | Current | New timing | Spacing / curve profile | Settle & secondary cue | Motion blur |
|---|---|---|---|---|---|
| **Cast-iron studio monitor** | 20 f symmetric ease-in-out | **12 f drop + 3 f settle** (`15 f` / 500 ms) | **Gravity ease-in** (`y = t²`); peak speed *on* the contact frame | Hard stop; zero cartoon bounce (optional ~0.8% / 1–2 px rubber-foot seat) + shadow lock + 3 f desk micro-jolt | **180° shutter** during drop; off once seated |
| **Laminated spec sheet** | 20 f symmetric ease-in-out | **10 f slide + 2 f edge settle** (`10–12 f` / 333–400 ms) | **Friction ease-out** (`y = 1 − (1−t)²`); brisk breakaway, constant deceleration, straight rail | Clean stop with no dead creeping tail; optional 1°–2° trailing corner/shadow settle | **0°–90°** so printed text stays crisp while gliding |
| **Green LED power light** | 20 f symmetric ease-in-out | **2 f snap-on + 2 f glow settle** (`4 f` / 133 ms) | **Hard step / instant rise** (no smooth ramp) | Brief local bloom (115% → 100%) + same-frame bezel light spill; zero idle pulsing | **0° (off)** |

---

### Exact per-object spacing (30 fps)

#### 1. Heavy cast-iron studio monitor (`f15`–`f30`)
- **Drop (`f15`–`f27`, 12 f / 400 ms):** Use a steep accelerating curve with a sharp, **unrounded corner** on the value graph at `f27` so velocity peaks at impact instead of braking before the desk.
  - Bezier baseline: `cubic-bezier(0.33, 0.00, 0.67, 0.33)` (true constant gravity `y = t²`), or `cubic-bezier(0.55, 0.055, 0.675, 0.19)` for slightly denser punch.
  - Per-frame vertical progress (`%` of drop distance, widening every frame):
    `f15: 0.0` · `f16: 0.7` · `f17: 2.8` · `f18: 6.3` · `f19: 11.1` · `f20: 17.4` · `f21: 25.0` · `f22: 34.0` · `f23: 44.4` · `f24: 56.3` · `f25: 69.4` · `f26: 84.0` · **`f27: 100.0` (contact)**.
- **Settle without cartoon bounce (`f27`–`f30`, 3 f / 100 ms):**
  - Skip squash-and-stretch and wind-up anticipation—on cast iron, both read cartoonish.
  - *Option A (hard matte/wood desk):* Dead stop at `100%` on `f27`, carrying weight through secondary reaction instead of rebound.
  - *Option B (rubber isolation feet):* Single ultra-tight micro-seat—`f27: 100.0%` → `f28: ~99.2%` (1–2 px max) → `f29: ~99.8%` → `f30: 100.0%`. No second bounce.
- **Weight cues (same frames, subtle amplitude):**
  - **Contact shadow:** Tighten and darken sharply over `f22`–`f27`, snapping to full edge density on `f27`.
  - **Desk/camera micro-jolt:** `+1.5–2 px` down on `f27` → `−0.5–1 px` on `f28` → `0 px` on `f29`–`f30`. Viewers *feel* the thud even muted.
  - **Audio sync (if sound is added):** Land the low-frequency thud on `f27` (or 1 f ahead at `f26`).

#### 2. Laminated paper spec sheet (`f60`–`f72`)
- **Slide (`f60`–`f70`, 10 f / 333 ms):** Put it on a **straight horizontal rail** aligned to the desk plane—no floaty arc. Real sliding friction decelerates at a nearly constant rate (`y = 1 − (1−t)²`), giving a crisp launch out from under the chassis and a clean stop with **no creeping 2-pixel tail**.
  - Bezier baseline: `cubic-bezier(0.33, 0.67, 0.67, 1.00)` (quadratic ease-out). Avoid steep quintic curves (`easeOutQuint`), whose final 2–3 frames barely move and re-introduce float.
  - Per-frame horizontal progress (`%` of slide distance):
    `f60: 0` · `f61: 19` · `f62: 36` · `f63: 51` · `f64: 64` · `f65: 75` · `f66: 84` · `f67: 91` · `f68: 96` · `f69: 99` · **`f70: 100`**.
  - *Distance scaling:* 10 f fits a short pull out from under the monitor edge. If the sheet travels more than half the frame width, extend to **12–13 f** so it doesn't strobe or teleport.
- **Follow-through (`f69`–`f72`, 2–3 f overlap):** Optional subtle `1°–2°` trailing yaw or outer-edge lift as it glides clear, flattening smoothly into the desk plane with a tight contact shadow by `f72` (zero bounce).

#### 3. Tiny green LED power light (`f210`–`f214`)
- **Primary recommendation — crisp power-on snap (`4 f` / 133 ms):**
  - `f210`: `0%` (dark lens).
  - `f211`: `75%` core (or jump straight to `100%` on a 1-frame step).
  - `f212`: `100%` core + `115%` local halo/glow radius + **same-frame** faint green spill on the adjacent bezel/desk.
  - `f213`–`f214`: glow settles cleanly from `115%` → `100%` steady state. No idle breathing or pulsing afterward.
- **Alternative — single boot "blink" (`9 f` / 300 ms, `f210`–`f219`):** If you want a literal power-check blink before locking steady on: **ON** `f210`–`f212` (2 f) → **OFF** `f212`–`f216` (4 f / 133 ms dark gap) → **steady ON** `f216`–`f217` (1 f) + glow settle `f217`–`f219` (2 f), then locked on. That stays well below the 3-flashes-per-second ceiling while keeping the rest of the final hold completely still (`f219`–`f300`, 2.70 s).

---

### Frame-aligned 10-second shot sheet (`f0`–`f300` at 30 fps)

Every boundary sits on an exact integer frame, summing cleanly to **300 frames (10.00 s)**.

| Beat | Frames | Time | Focal action | Hold / transition role |
|---|---|---|---|---|
| **1. Stage establish** | `f0`–`f15` (15 f) | `0.00–0.50 s` | Styled desk plate, lighting, Cinder Audio mark | Clean entry (never a blank black/white frame) |
| **2. Monitor drop** | `f15`–`f27` (12 f) | `0.50–0.90 s` | Vertical gravity drop + shadow tighten | Peak speed hits `f27` |
| **3. Impact settle** | `f27`–`f30` (3 f) | `0.90–1.00 s` | Dead stop (or 1–2 px seat) + desk micro-jolt | Momentum transfers to desk |
| **4. Weight hold** | `f30`–`f60` (30 f) | `1.00–2.00 s` | Complete stillness on the seated monitor | Purposeful stillness sells mass |
| **5. Spec sheet slide** | `f60`–`f70` (10 f) | `2.00–2.33 s` | Straight-rail friction glide from under chassis | Brisk breakaway, crisp stop |
| **6. Sheet settle** | `f70`–`f72` (2 f) | `2.33–2.40 s` | Trailing edge/shadow flattens | Zero bounce or creep |
| **7. Reading hold** | `f72`–`f210` (138 f) | `2.40–7.00 s` | Completely still spec sheet; zero wobble/drift | Read every spec aloud once at normal pace—if you finish early, trigger the LED earlier (e.g., `f165`) and split the freed frames across holds |
| **8. LED power-on** | `f210`–`f214` (4 f) | `7.00–7.13 s` | Green diode snaps on + 2 f glow settle | Eye-trace shifts from sheet back up to hardware |
| **9. Final hero hold** | `f214`–`f300` (86 f) | `7.13–10.00 s` | Monitor, legible sheet, and lit LED fully opaque | Settled 2.87 s end hold (no fade-out truncation) |

---

### Quick export & delivery checks
- **Flash safety & playback:** Keep the LED strictly to one brief blink max (far below 3 flashes/sec), add pause/stop controls if the 10 s clip loops automatically, and provide a `prefers-reduced-motion` static fallback.
- **Poster frame:** Export the thumbnail from the settled end state (around `f240`), not `f0`, so social/web previews show the monitor, spec sheet, and lit LED clearly.
- **Verify the exported file, not just preview:** Extract frame-exact stills from the rendered MP4/WebM at `f0`, mid-drop (`f22`), impact/settle (`f27`–`f30`), mid-slide (`f64`), reading hold (`f140`), LED snap (`f210`–`f214`), and final frame (`f299`), checking for crisp spec-sheet type, intact shadow contact, and zero blurred LED smear or unintended bounce.
