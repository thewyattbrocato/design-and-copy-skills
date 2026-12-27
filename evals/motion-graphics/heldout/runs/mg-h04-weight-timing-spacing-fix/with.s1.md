Right now all three layers share the same **timing** (20 frames / 667 ms) and the same **spacing** (symmetric ease-in-out), which slows the monitor down *before* it hits the desk, adds mushy drag to both ends of the paper slide, and turns an electronic LED into a sluggish fade. Separate those two controls by physical mass and keep all extra frames in clean still holds rather than stretching the moves.

*Assumptions: 30 fps on ones (300 frames total, `f0`–`f300` = 10.00 s), muted-first playback, restrained industrial tone.*

### Frame-aligned shot sheet (30 fps = 300 frames)

| Beat | Frames | Duration | Focal action | Timing & curve feel | Motion blur |
|---|---|---|---|---|---|
| 1. Stage establish | `f0` → `f24` | 24 f (0.80 s) | Lit empty desk (no blank frame 0) | Static hold for contrast before drop | Off |
| 2. Monitor drop | `f24` → `f36` | 12 f (0.40 s) | Cast-iron monitor falls to contact | Gravity ease-in (`y = t²`), peaks on hit | 180° shutter |
| 2b. Impact settle | `f36` → `f39` | 3 f (0.10 s) | Dead stop + desk micro-recoil | Value-graph keys, zero squash/bounce | Off |
| 3. Weight hold | `f39` → `f69` | 30 f (1.00 s) | Everything locked still | Dead still so the iron feels planted | Off |
| 4. Spec sheet slide | `f69` → `f79` | 10 f (0.33 s) | Laminated sheet slides out on a rail | Friction ease-out (`1 - (1 - t)²`), no overshoot | 0°–90° max |
| 5. Read & pause | `f79` → `f156` | 77 f (2.57 s) | Read specs while LED stays dark | Clean still hold (optional 2 f yaw settle `f79`–`f81`) | Off |
| 6. Green LED on | `f156` → `f159` | 3 f (0.10 s) | LED snaps on + tight glow settle | Step jump `0% → 115%`, 2 f settle to `100%` | Off |
| 7. Final hold | `f159` → `f300` | 141 f (4.70 s) | Complete powered-on hero state | Dead still (no idle pulsing/drift) | Off |

*If 4.70 s feels long at the end, move time into the spec-sheet reading hold (Beat 5) or add a clean static end lockup — never stretch the three entrances back toward 20 frames.*

---

### Object-by-object timing and spacing

#### 1. Cast-iron studio monitor — **15 f total (12 f drop + 3 f settle)**
- **Curve (drop, `f24` → `f36`):** Exact constant-acceleration gravity `y = t²` → `cubic-bezier(0.33, 0.00, 0.67, 0.33)`. Do **not** slow into the desk; velocity must peak on the contact frame. *(If the monitor enters cropped from above the frame already moving, raise the start slope slightly to `cubic-bezier(0.33, 0.15, 0.67, 0.55)` so frame 1 isn't sluggish.)*
- **Spacing across the 12 frames (`%` of drop distance, `Δ` step per frame):**
  - `f24`: `0%` → `f25`: `0.7%` (+0.7) → `f26`: `2.8%` (+2.1) → `f27`: `6.3%` (+3.5) → `f28`: `11.1%` (+4.9) → `f29`: `17.4%` (+6.3) → `f30`: `25.0%` (+7.6) → `f31`: `34.0%` (+9.0) → `f32`: `44.4%` (+10.4) → `f33`: `56.3%` (+11.8) → `f34`: `69.4%` (+13.2) → `f35`: `84.0%` (+14.6) → `f36`: `100.0%` (+16.0, hard stop).
- **Settle without cartoon bounce (`f36` → `f39`, value graph):**
  - **Zero** squash/stretch and **zero** high rebound — cast iron is rigid. Lock the monitor at `y = 0` on `f36` (at most a 1 px vertical chatter that clears by `f38`).
  - Sell the weight through **secondary reaction** instead:
    - **Desk/camera recoil:** `f36` = `0 px` → `f37` = `+2 px` down → `f38` = `-0.5 px` → `f39` = `0 px`.
    - **Contact shadow:** Wide and soft during the drop, snapping razor-tight and dark directly under the feet on `f36`.
- **Blur:** **180° shutter** during `f24`–`f36` so the final `13–16%` jumps don't strobe; drop to **0°** once landed.

#### 2. Laminated paper spec sheet — **10 f slide (+ optional 2 f overlap)**
- **Path:** Straight rail aligned to the desk plane (no arcs, no overshoot past the resting mark).
- **Curve (`f69` → `f79`):** Constant sliding friction `y = 1 - (1 - t)²` → `cubic-bezier(0.33, 0.67, 0.67, 1.00)`. Avoid `easeOutExpo` (`0.16, 1, 0.3, 1`), which rushes the first 40% and leaves a floaty dead tail creeping the last few pixels for 6+ frames. If you want a slightly snappier initial flick out from under the base, stop at `cubic-bezier(0.33, 1.00, 0.67, 1.00)` (cubic ease-out) and trim any final sub-pixel tail.
- **Spacing across the 10 frames (`%` of slide distance, `Δ` step per frame):**
  - `f69`: `0%` → `f70`: `19%` (+19) → `f71`: `36%` (+17) → `f72`: `51%` (+15) → `f73`: `64%` (+13) → `f74`: `75%` (+11) → `f75`: `84%` (+9) → `f76`: `91%` (+7) → `f77`: `96%` (+5) → `f78`: `99%` (+3) → `f79`: `100%` (+1, dead rest).
- **Follow-through:** Because laminated stock is thin and semi-stiff, keep the shadow tight to the desk and optionally rotate `0.5°–1°` out of square during travel, straightening cleanly over `f79`–`f81` (2 f overlap, borrowing 2 frames from Beat 5). No floppy curl or overshoot.
- **Blur:** **Off (0°)** or minimal (**≤ 90°**) so printed specs never smear into unreadable gray.

#### 3. Tiny green LED power light — **3 f snap-on (or 8 f single-latch blink)**
- **Primary (cleanest studio-hardware read, `f156` → `f159`, 100 ms):**
  - `f156` (Hold/Step key): Instant jump `0% → 115%` core luminance with a tight green halo and subtle spill on the cast-iron bezel.
  - `f157`–`f158`: Tight glow settle down toward resting output.
  - `f159`: Steady `100%` luminance; completely static through `f300`.
- **Optional literal "blink" before latching on (`f156` → `f164`, 267 ms, borrows 5 f from Beat 7):**
  - `f156`–`f157` (2 f): Step ON (`100%`).
  - `f158`–`f160` (3 f): Step OFF (`0%`).
  - `f161` (1 f): Step ON (`115%` pop + bezel spill).
  - `f162`–`f164` (3 f): Settle to steady `100%`.
  - Keep it to **one** power-check blink total (well under the 3-flashes-per-second ceiling) — do not flutter it rapidly or leave it pulsing/breathing during the end hold.
- **Blur:** **Off (0°)** — motion blur softens an emissive snap into a fade.

---

### Finishing checks before you export
- **Audio sync (optional polish):** Place the impact thud at `f36`–`f37` (visual contact right on or 1 frame ahead of the transient), a soft laminated slide across `f69`–`f79`, and a crisp micro-click on `f156`. Ensure the spec sheet still tells the story clearly when muted.
- **Poster / thumbnail:** Use a settled frame from Beat 7 (e.g., `f200`) showing monitor, legible sheet, and green LED rather than `f0`.
- **Export QA:** Inspect frame-exact stills from the *rendered* video (not just timeline preview) at `f0`, `f35`/`f36`/`f37` (pre-impact, contact, recoil), `f78`/`f79` (sheet stop), `f155`/`f156`/`f159` (LED off, snap, settled), and `f299`.
