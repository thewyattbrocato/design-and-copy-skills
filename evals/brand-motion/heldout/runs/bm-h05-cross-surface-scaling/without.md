Copying a single `1.6 s` reveal curve onto every surface confuses **brand signature** with **literal keyframes**. On a `24 px` badge, a `1.6 s` sweep crawls at `15 px/s` and reads as lag during a mixing session. On a full-screen `9:16` launch reel, that same `1.6 s` span earns anticipation and drama. Worse, forcing theatrical timing into high-frequency tools trains users to hate the motion—and strips the launch reveal of its contrast.

The fix is to **keep the `1.6 s` sweep where it belongs (the hero beat of the `9:16` bumper)** and derive every smaller surface from one shared physical DNA.

---

### 1. The Invariant DNA ("Critically Damped Studio Motion")

Think of Vespera Audio's hardware truth: a studio monitor driver has a fast, decisive transient attack and zero cabinet ringing or overhang. Every surface—from a toolbar dot to a vertical video—shares four invariants:

1. **Zero overshoot (`ζ ≥ 1.0`).** No rubbery bounce or elastic wobble on any surface. Everything lands cleanly on its resting mark like a detented console control.
2. **One asymmetric landing.** Every entrance spends its final `65–75%` gliding smoothly to a dead-flat stop (`y2 = 1.0`). Only the *initial attack* (`y1`) relaxes as canvas scale shifts from functional instrument to broadcast theatre.
3. **Axial glide + edge unmask.** Elements move along a single dominant axis (vertical or horizontal) paired with a crisp clip/opacity reveal—matching stereo alignment and precision tooling. No tumbling rotations, diagonal swoops, or floaty arcs.
4. **Faster, quieter exits.** Dismissing UI leaves at **`75%` of its enter duration** on a shared accelerate-out curve (`cubic-bezier(0.40, 0.00, 1.00, 1.00)`) so controls clear the workspace immediately.

---

### 2. How the Identity Scales (Three Rules)

- **Scale duration sublinearly with distance and inversely with frequency.** Moving further adds time, but gently—never proportionally. Things clicked dozens of times per session must finish before the user's eye shifts back to the DAW or meters.
- **Dial a "Layer Budget" instead of shrinking a storyboard.** Subtract secondary motion on the way down; add harmonic layers on the way up:
  - Micro utility = 1 property
  - Desktop surface = 2 properties
  - Mobile cold launch = 2–3 properties (single beat)
  - `9:16` bumper = full multi-layer arc + sound sync
- **Shift from fixed timers to interruptible springs on touch and interactive surfaces.** If a user retoggles a badge, closes a panel mid-flight, or taps past a splash screen, motion must retarget from current velocity instead of waiting out a clock.

---

### 3. Surface-by-Surface Scaling Matrix

| Dimension | Tiny Toolbar Badge (`24 px`) | Desktop Panel | Mobile App Launch | `9:16` Social Bumper (`1080×1920`) |
|---|---|---|---|---|
| **Role & frequency** | Confirmation (hundreds/session) | Spatial orientation (frequent) | Brand handshake (rare; cold start only) | Narrative theatre (external broadcast) |
| **Enter / Exit duration** | **`120 ms` / `90 ms`** | **`240 ms` / `180 ms`** | **`600 ms` total** (`≤ 160 ms` warm resume) | **`2.4 s` full bumper** (`1.6 s` hero sweep) |
| **Easing token** | `cubic-bezier(0.22, 0.61, 0.36, 1.00)` | `cubic-bezier(0.16, 1.00, 0.30, 1.00)` | `cubic-bezier(0.22, 0.00, 0.18, 1.00)` | `cubic-bezier(0.32, 0.00, 0.14, 1.00)` |
| **Spring equiv. (`m=1`)** | `stiffness: 1600, damping: 80` (`ζ = 1.0`) | `stiffness: 500, damping: 45` (`ζ ≈ 1.0`) | `stiffness: 144, damping: 24` (`ζ = 1.0`) | Timeline / keyframe curve (non-interactive) |
| **Travel & properties** | `0–2 px` nudge or `0.94 → 1.0` scale + opacity | `16–24 px` single-axis slide + opacity/clip | Center mark unmask + modest `0.96 → 1.0` scale + fade | Full-bleed vertical unmask, baffle/type parallax, depth |
| **Stagger / layering** | None (single atomic state) | Optional `20–30 ms` header→body (max 2 groups) | Overlapping 2-beat lockup (mark → wordmark) | Multi-beat overlap + held end card |
| **Reduced motion** | Instant color/glyph swap (`0 ms`) | `100 ms` opacity crossfade, `0 px` slide | Static mark → `150 ms` crossfade to home | Optional reduced-flash cut version / calm fade |

> **Why the curve shape shifts slightly from top to bottom:** On the badge (`120 ms`), `y1 = 0.61` avoids wasting frames on imperceptible ease-in or sub-pixel drift—it moves cleanly across ~7 frames at 60 Hz. On the desktop panel (`240 ms`), `y1 = 1.0` gives a taut, console-fader snap that glides to rest. On mobile launch (`600 ms`) and the `9:16` bumper (`1.6 s`), `y1 = 0.0` introduces a brief, deliberate wake-up ramp before handing into the exact same long, critically damped deceleration tail.

---

### 4. Execution Specs by Surface

#### 1. Tiny Toolbar Badge (`24 px`)
*Example: Room-correction active, DSP clip warning, monitor link status.*
- **What changes:** State shifts (color dot, glyph crossfade, or subtle `0.94 → 1.00` scale-in) finish in **`120 ms`** and clear in **`90 ms`**.
- **What to strip:** Zero horizontal sweep, zero clip-mask wipe, zero loop/pulse gimmick (reserve subtle pulsing strictly for active hardware pairing or live fault states, capped below `1 Hz` amplitude drift).
- **Interruption:** Rapid state changes (e.g., muting/unmuting or link flapping) cancel cleanly and settle to the latest truth without queuing transitions.
- **Physical hardware echo:** Vespera's physical monitor chassis status LEDs should mirror this exact tier—a crisp `100–140 ms` damped brightness ramp, never a theatrical fade.

#### 2. Desktop Panel
*Example: Collapsible EQ/calibration inspector, routing drawer, monitor-group popover.*
- **What changes:** Slide only **`16–24 px`** from the anchoring edge (not off-screen from `400 px` away), paired with opacity and a clean clip-mask edge so it reads as unfolding straight out of its toggle control in **`240 ms`** (`180 ms` exit).
- **Stagger discipline:** Keep the panel body locked together on frequent opens. If you reveal internal sections, cap it at **two beats** (frame + header first, body `25 ms` later) so total settle stays inside **`265 ms`**.
- **Interaction rule:** Never block pointer or keyboard shortcuts while animating; if the user drags a fader or hits `Esc` at `60 ms`, the panel accepts input or reverses immediately.

#### 3. Mobile App Launch
*Example: Companion app opening to check speaker presets or acoustic calibration.*
- **Split cold launch from warm resume:**
  - **Cold launch (`600 ms`, single non-blocking beat):** Hand off seamlessly from the OS static launch screen on a matching background color (no double flash).
    - `0–420 ms`: Vespera mark unmasks vertically along the core axis (`0.96 → 1.0` settle) on `cubic-bezier(0.22, 0.00, 0.18, 1.00)`.
    - `180–520 ms`: Wordmark or calibration line settles beneath it (`240 ms` desktop-tier ease) while the mark finishes gliding home.
    - `420–600 ms`: Crossfade directly into the live UI—**never stall** on a mandatory animation once cached speaker state is ready, and let early taps dismiss/handoff on the spring curve.
  - **Warm resume (`≤ 160 ms`):** Skip the logo reveal entirely. Return straight to the last control screen with a quick fade or the OS default transition.

#### 4. `9:16` Social Bumper (`1080×1920`)
*This is where Vespera's existing **`1.6 s` sweeping reveal** actually belongs—giving it contrast by keeping it out of daily tools.*
- **Beat-by-beat timeline (`2.4 s` full bumper):**
  - `0.00–0.20 s` — **Cue:** Near-still dark frame and hairline edge wake; sets quiet tension before motion starts.
  - `0.20–1.80 s` — **Hero Sweep (`1.60 s`):** Full-bleed vertical unmask and gentle parallax revealing the monitor silhouette / waveguide geometry on `cubic-bezier(0.32, 0.00, 0.14, 1.00)` (builds over the first `~30%`, peaks smoothly, and spends the remaining `~70%` gliding dead-flat to zero).
  - `0.95–1.95 s` — **Overlapping Lockup:** Product name and model mark enter along the same vertical axis using the tighter desktop curve (`cubic-bezier(0.16, 1.00, 0.30, 1.00)`), locking in *while* the hero image finishes decelerating so the frame reads as one unified gesture.
  - `1.80–2.40 s` — **Acoustic Hold:** `600 ms` of crisp stillness for legibility before cutting to the reel (for fast mid-roll stings, trim the wake and hold so the `1.6 s` sweep plays cleanly end-to-end).
- **Audio & framing:** Align a tight, dry transient hit right at peak sweep velocity (`~0.65–0.75 s`), with a short studio-damped tail matching the curve's landing—no booming riser wash. Keep logo and primary type inside the central vertical safe zone so Reels/TikTok/Shorts overlays never clip them.

---

### 5. Shared Tokens & Three-Test Guardrail

Replace hardcoded `1.6s` values in shared libraries with four named tokens so product and brand teams pull from the same scale:

```text
vespera.motion.micro    → 120ms / 90ms   | ease: (0.22, 0.61, 0.36, 1) | spring(1, 1600, 80)
vespera.motion.surface  → 240ms / 180ms  | ease: (0.16, 1.00, 0.30, 1) | spring(1, 500, 45)
vespera.motion.arrival  → 600ms cap      | ease: (0.22, 0.00, 0.18, 1) | spring(1, 144, 24)
vespera.motion.theatre  → 1600ms sweep   | ease: (0.32, 0.00, 0.14, 1) | broadcast / bumper only
vespera.motion.exit     → 0.75× enter    | ease: (0.40, 0.00, 1.00, 1) | shared UI exit
```

Before shipping any new animation, run three checks:
1. **Mute-the-brand test:** Strip Vespera's logo and colors and play the badge, panel, launch, and bumper side by side. Do all four share the same decisive attack, axial direction, and zero-ringing stop?
2. **10× Repeat test:** Trigger the component ten times in a row. If it ever feels irritating or makes you wait on repeat #4, drop it down one tier.
3. **Reduced Motion parity:** Flip the OS accessibility setting. Every state change must still read clearly via instant swap or brief opacity crossfade—never a stalled sweep.
