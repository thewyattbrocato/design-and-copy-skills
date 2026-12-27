Right now all three elements share the same mass language because they share the same clock (**20 frames / 0.67s**) and the same **symmetric ease-in-out** curve. That combination causes two specific failures:
1. It adds an **ease-out cushion** to the bottom of the monitor’s drop (making cast iron land like foam) and a **dimmer ramp** to the LED (making a diode behave like an incandescent bulb).
2. It erases timing contrast. At **30 fps** (33.3 ms/frame), your target ratio between **fall : slide : light edge** should be roughly **9f : 28f : instant (step)**.

### Summary Comparison

| Object | Current | New Active Timing | Curve / Interpolation | Settle / Overshoot |
|---|---|---|---|---|
| **1. Cast-iron monitor** | 20f ease-in-out | **9f fall + 3f settle** (0.30s + 0.10s) | Linear velocity ramp / gravity `t²` → `cubic-bezier(0.33, 0, 0.67, 0.33)` | Dead stop; 1–2 mm micro-settle max, zero squash |
| **2. Laminated spec sheet** | 20f ease-in-out | **28f slide** (0.93s) | Asymmetric friction decay → `cubic-bezier(0.33, 0.67, 0.67, 1)` (or `0.30, 0.08, 0.28, 1` for a softer pull) | Zero overshoot; dead flush stop |
| **3. Green LED** | 20f ease-in-out | **6f binary blink-latch** (`3f ON / 3f OFF / ON`) | **Step / Hold** keyframes (`0` transition frames) | Optional 1f halo bloom only (camera cue), core stays binary |

---

### 1. Cast-Iron Studio Monitor (Gravity + High Mass)
Real gravity ($d = \frac{1}{2}gt^2$) drops an object **~44 cm (17 in)** in **9 frames (0.30s)**, and **~20 cm (8 in)** in **6 frames (0.20s)**. Heavy objects do **not** fall slower—dragging a fall out to 20 frames makes it look suspended on a wire. Match duration to the *distance* above the desk, and sell the weight at **impact**, not in mid-air.

* **Fall duration & curve:** **9 frames** from visible rest (use **6 frames** if it only drops ~20 cm). Use pure quadratic acceleration (`y = t²`), **`cubic-bezier(0.33, 0, 0.67, 0.33)`**. In a speed graph, that’s a straight diagonal line rising steadily to maximum speed on the contact frame—**zero deceleration handle** going into the desk. *(If the monitor enters already mid-fall from off-screen, start with nonzero velocity instead of `0%`.)*
* **Exact 9-frame spacing (fraction of total drop):**
  `f0: 0%` → `f1: 1.2%` → `f2: 4.9%` → `f3: 11.1%` → `f4: 19.8%` → `f5: 30.9%` → `f6: 44.4%` → `f7: 60.5%` → `f8: 79.0%` → `f9: 100%` (contact)
  *(Per-frame jumps grow linearly: 1, 3, 5, 7, 9, 11, 13, 15, 17 eighty-firsts of the fall height.)*
* **Micro-settle without cartoon bounce (3 frames after contact):**
  * **Impact (f9):** Dead hard stop on `Y`. Vertical motion blur snaps to **0** on this exact frame (keep directional vertical blur only on f7–f8). Contact shadow tightens to smallest radius and full opacity.
  * **f10:** Pick **one** real-world response—never squash/stretch the cast-iron body:
    * *Hard wood/metal desk, no feet:* **1–2 mm upward micro-hop** (~1–2 px at 1080p, never more than ~0.5% of monitor height).
    * *Rubber isolation feet:* **1–2 mm downward compression** on the rubber pads only (chassis shifts down with them), recovering up with zero overshoot.
    * *Optional realism upgrade:* Land **~1° off-level** on the rear/side edge on f9, slap flat to `0°` on f10, tiny `0.2°` tick on f11, dead flat on f12.
  * **f11–f12:** Back to `0`. Completely dead.
* **Weight cues outside the mesh:** A **1–2 px downward desk/camera impulse** lasting 2–3 frames (no oscillation) sells heavy iron far better than bouncing the product itself.

---

### 2. Laminated Paper Spec Sheet (Low Mass + Sliding Friction)
A laminated sheet is light, stiff, and governed by desk friction—not gravity. Give it **~3× the monitor’s fall time** so the contrast lands immediately.

* **Duration:** **28 frames (0.93s)** — stay in the 24–32f band depending on slide distance.
* **Curve (pick based on how it’s freed):**
  * *Clean constant-friction deceleration (instant breakaway):* **`cubic-bezier(0.33, 0.67, 0.67, 1)`** (`y = 1 - (1-t)²`, the exact physics curve of an object slowing under constant kinetic friction).
    * Progress checkpoints: `f0: 0%` → `f4: 27%` → `f8: 49%` → `f14: 75%` → `f20: 92%` → `f24: 98%` → `f28: 100%`.
  * *Slightly gentler hand-pull feel (breaks static friction over 3–4f, then glides):* **`cubic-bezier(0.30, 0.08, 0.28, 1)`**. Peak speed lands early (~f7–f8, not the midpoint f14), reaching ~53% by f10, ~86% by f16, ~94% by f20, ~98% by f24, and coasting cleanly to a stop on f28.
* **Spacing rule:** **Zero overshoot.** Paper stops the moment kinetic energy hits zero.
* **Physical cues that keep it grounded:**
  * Add a tiny **0.5°–1.2° yaw drift** (e.g., start at `−1.0°` and settle to `0°`, or finish at `+0.8°`) on the same ease curve so it doesn’t look rail-mounted.
  * Sweep a crisp **laminated specular sheen** across the surface as it slides past the key light.
  * **Wait to trigger it.** Don’t fire the sheet on the monitor’s impact frame—that reads like a cartoon air-puff gag. Let the monitor sit dead still first.

---

### 3. Green LED Power Light (Solid-State, Zero Mass)
A diode has no inertia and no warm-up filament; any fade longer than a frame turns it into a lava lamp.

* **Keyframes:** **Step / Hold** interpolation on both the emitter value and its cast bezel spill—**0-frame transition edges**.
* **Blink-on pattern (6 frames / 0.20s active):**
  * `f0` (start): **Step `0% → 100%`** — hold ON for **3 frames** (0.10s; long enough to survive 30fps playback and video compression cleanly).
  * `f+3`: **Step `100% → 0%`** — hold OFF for **3 frames** (0.10s).
  * `f+6`: **Step `0% → 100%`** — latch steady ON for the rest of the shot.
* **Optional polish (without softening the LED):** Keep the diode core binary, and put a **1-frame `115%` outer bloom/glow peak** on the latch frame (`f+6`) returning to `100%` by `f+8`. That mimics camera sensor clipping rather than slow electronics. Lock a tight green specular reflection onto the surrounding cast-iron bezel with **zero delay**.

---

### Full 10-Second (300-Frame @ 30fps) Pacing Map

| Frames | Time | Event | Notes |
|---|---|---|---|
| **000 – 014** | 0.00 – 0.47s | Empty desk hold | Brief visual anticipation before impact |
| **015 – 024** | 0.50 – 0.80s | **Monitor falls** (9f) | Hits desk on f024; shadow snaps tight, blur hits 0 |
| **025 – 027** | 0.83 – 0.90s | Micro-settle (3f) | 1–2 mm settle or 1°→0° rock; dead by f027 |
| **028 – 045** | 0.93 – 1.50s | **Dead weight hold** (18f) | Total stillness lets the iron feel heavy |
| **046 – 074** | 1.53 – 2.47s | **Spec sheet slides out** (28f) | Asymmetric friction decay to dead flush stop |
| **075 – 095** | 2.50 – 3.17s | **Reading beat** (21f) | Eye absorbs sheet, returns to monitor face |
| **096 – 102** | 3.20 – 3.40s | **LED blinks on** (6f) | ON (096–098), OFF (099–101), latch ON (102+) |
| **103 – 299** | 3.43 – 10.00s | **Hero hold** (197f) | Holds cleanly for callouts/reading; optional constant 1–2% linear camera drift |

**Key pacing rule:** If you want the sequence to fill more of the 10 seconds (say, letting a spec-sheet callout play before power-on), **only widen the quiet holds** (`028–045` and `075–095`). Never stretch the drop, slide, or LED blink durations.

### Quick Anti-Cartoon Guardrails
* No squash-and-stretch on cast iron, and no rebound taller than ~1–2 mm.
* No motion blur on the monitor’s **contact frame** (f024).
* No elastic/back-ease overshoot on the spec sheet.
* No fade-in, fade-out, or irregular multi-flicker on the LED (irregular flicker reads as a loose wire, not power-on).
