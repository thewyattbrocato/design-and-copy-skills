The 1.6-second sweeping reveal isn't a bad curve—it's a **stage-scale brand phrase being pasted onto UI-scale interactions**. A unified movement identity keeps the *physics* constant while scaling *duration, tail length, travel distance, and staging* to match visual mass, interaction frequency, and user attention.

For **Vespera Audio**, ground that physics in the product itself: **the acoustic transient and critically damped settle of a studio monitor**—a decisive, zero-lag launch followed by a taut, controlled rest with zero overshoot or ringing.

---

### 1. What Never Changes (The Movement DNA)

Keep these five invariants identical across every surface so a 24px badge and a 1080×1920 reel clearly belong to the same brand:

- **One curve polarity (Transient → Glide → Lock):** Fast initial attack, continuous deceleration (`y2 = 1.0`, zero-velocity stop), **no bounce, no elastic overshoot, and no slow ease-in lag** on interactive states.
- **One axis grammar:** On-axis emergence toward the viewer (subtle scale from center) or straight axial glide perpendicular to the edge/baffle. No tumbling rotations, diagonal swoops, or playful tilts.
- **One staging order:** *Boundary/chassis first → core signal/content second → precision metadata/wordmark last.* Collapse the stagger as size shrinks; never scramble the order.
- **Dead-still rest:** Once locked, elements sit pixel-still. The only continuous motion in Vespera's apps belongs to *real-time audio signal* (meters, waveforms, clipping indicators), never decorative ambient drift.
- **Clean property set:** `transform` and `opacity` everywhere; tight `clip-path`/mask reveals only on medium-to-large surfaces. Never animate `filter: blur` on tiny badges or dense control panels.

> **Why naive time-scaling fails:** Simply shrinking the 1.6s curve (`cubic-bezier(0.16, 1, 0.22, 1)`) down to 140ms still feels broken. That curve reaches **87.5% completion at just 27% of its duration**, spending the remaining 73% creeping across the final 12.5% of travel. On a 24px badge, that reads as a sudden pop followed by a sub-pixel stall. Scaling the identity down means **tightening the tail** alongside shortening the duration.

---

### 2. Unified Scaling Matrix

Each tier shares the exact same `y1 = 1, y2 = 1` zero-overshoot settle, monotonically increasing in initial punch and decay tail as mass grows:

| Dimension | 1. Tiny Toolbar Badge (24px) | 2. Desktop Panel | 3. Mobile App Launch | 4. 9:16 Social Bumper (1080×1920) |
| :--- | :--- | :--- | :--- | :--- |
| **Role & Frequency** | Peripheral state feedback (hundreds/session) | Deliberate tool switching (dozens/session) | Branded entry into live room control (few/day) | Passive feed capture & signature recall (once/twice) |
| **Enter Duration** | **120–160 ms** (target **140 ms**; ~8–9f @ 60fps) | **260–320 ms** (target **280 ms**; ~17f @ 60fps) | **750–1,000 ms** cold total (mark **460 ms**); **≤180 ms** warm | **3.0–3.5 s** full bumper (**1.1–1.6 s** hero reveal lives here) |
| **Exit Duration** | **90–110 ms** (or instant swap on newer state) | **180–200 ms** (~0.68× enter) | Dissolves directly into live UI (no hold) | Crisp **250–350 ms** axial pull-out or beat-matched hard cut |
| **Enter Curve** | `cubic-bezier(0.25, 1, 0.50, 1)` | `cubic-bezier(0.22, 1, 0.36, 1)` | `cubic-bezier(0.18, 1, 0.30, 1)` | `cubic-bezier(0.16, 1, 0.22, 1)` |
| **Initial Slope / 87.5% Mark** | `4.0×` / hits 87.5% at **41%** (~57 ms) | `4.55×` / hits 87.5% at **34%** (~96 ms) | `5.56×` / hits 87.5% at **31%** (~140 ms) | `6.25×` / hits 87.5% at **27%** (~428 ms of 1.6 s) |
| **Native Spring Equivalent*** | Critically damped (`ζ = 1.0`, response `~0.14–0.16 s`) | Critically damped (`ζ = 1.0`, response `~0.26–0.28 s`) | Critically damped (`ζ = 1.0`, response `~0.42–0.46 s`) | Keyframed curve in AE/NLE (speed-graph matched) |
| **Travel & Scale** | `scale: 0.92 → 1.0` + `opacity` (or `2px` rise; pick one) | `translate: 12–20px → 0` + `opacity` (`scale 0.985 → 1` if floating) | Mark `scale: 0.94 → 1.0`, UI `16–24pt` axial rise + mask | **6–12% frame height** (~115–230px) + layered parallax + `scale 0.88 → 1.0` |
| **Stagger** | **0 ms** (single atomic unit) | **20–30 ms**, max 3 groups (all settled ≤380 ms) | **40–60 ms**, overlapping mark's tail | **80–140 ms** beat-locked across layers |
| **Audio / Haptic** | Silent (passive telemetry); optional detent click on user toggle | **Silent** (never pollute a studio monitoring session) | Silent by default; optional subtle haptic at lock | **Audio-first:** transient hit → decay tail → cut to silence |
| **Reduced Motion** | `80–100 ms` pure `opacity` crossfade | `120–150 ms` `opacity` fade at final position | Static mark + `150–200 ms` fade to live controls | Accessible web cut: held cards + fades, no zooms/rim flashes |

*\*Perceptual equivalents, not mathematically identical curves; keep damping ratio at `1.0` so nothing bounces.*

---

### 3. Surface-by-Surface Playbook

#### 1. Tiny Toolbar Badge (`24px`) — *e.g., DSP Sync, Room-Correction Active, Mute*
- **What moves:** Single atomic layer—either color/opacity crossfade with a `0.92 → 1.0` center-anchored scale settle, or a `2px` vertical seat. Never pair wide slides, masks, or expanding rings on a 24px target.
- **Safety exception:** High-priority hardware faults (clipping, overheat, dropped monitor link) bypass brand easing and **snap in at 0–80 ms**. Utility beats style when a tweeter is at risk.
- **Interruption:** Rapid state toggles drop queued animations and redirect immediately to the latest state.

#### 2. Desktop Panel — *e.g., EQ/Crossover Inspector, Routing Drawer, Calibration Sheet*
- **What moves:** Container glides **12–20px** along its docking axis (right-docked panel slides gently left, bottom drawer rises gently up)—*never* off-screen from 400px away, which steals focus from meters and waveforms.
- **Beat sequence (`~360 ms` max total):**
  1. `0–280 ms`: Panel frame + background plane slides and fades in.
  2. `20–300 ms`: Primary controls/readout curve settles (`+20–30 ms` offset).
  3. `50–360 ms`: Secondary labels and hairline dividers lock in last (group whole sections, never animate every knob individually).
- **Interruption & exits:** Dismiss (`ESC`/click) reverses cleanly in **180–200 ms** using an accelerating retract (`cubic-bezier(0.32, 0, 0.67, 0)`) from the *current interpolated frame*—never force the entrance to finish before closing.

#### 3. Mobile App Launch — *Cold Launch vs. Warm Resume*
- **Cold launch (`~750–1,000 ms` total, piggybacking on real init):**
  1. `0–460 ms`: Centered Vespera mark / monitor-aperture emerges on-axis (`scale 0.94 → 1.0`, crisp vertical or radial mask wipe mimicking a flush baffle).
  2. `240–680 ms`: *Overlapping the mark's decay tail* (never waiting for a dead pause), the companion room/monitor dashboard rises **16–24pt** in 2–3 staggered groups (`40–60 ms` apart) as the mark scales cleanly into its header slot or fades behind.
  3. `680–1,000 ms`: Live connection statuses resolve via **Badge-tier (`140 ms`)** swaps as BLE/Wi-Fi telemetry arrives.
- **Warm resume (`0–180 ms`):** Skip the splash entirely. A returning engineer adjusting monitor level shouldn't sit through a launch ceremony.
- **Hard rule:** Never artificially hold the splash screen after the app is ready. If init finishes faster than 750 ms, shorten the overlap; if discovery takes longer, hold a calm, functional UI shell with live Badge-tier status updates rather than looping the hero reveal.

#### 4. 9:16 Social Bumper (`1080×1920`) — *Where the 1.6s Curve Actually Lives*
- **Beat sequence (`~3.2 s` total; tighten to `~2.0 s` for pre-roll cutdowns):**
  1. `0.00–0.20 s` *(Hook — frames 1–6 @ 30fps):* Frame opens **already in motion**—no black fade-in, no slow ease-in crawl. A razor-sharp acoustic rim/aperture pulse captures the thumb immediately.
  2. `0.10–1.70 s` *(Signature Hero Reveal — the `1.6 s` curve):* Monitor silhouette/driver assembly expands on-axis (`scale 0.88 → 1.0`, ~115–230px axial travel) with restrained depth parallax (backdrop `0.4×`, hardware `1.0×`, caption/wordmark `1.15×`).
  3. `1.00–2.00 s` *(Detail Lock):* Masked wordmark, product name, and hairline spec rule settle in `80–140 ms` staggers, locked strictly inside vertical-feed safe zones (clear of top/bottom/right platform UI chrome).
  4. `2.00–3.20 s` *(Settle Hold):* **Completely still.** Give viewers ~1.0–1.2 s to read and register the brand as the sonic tail resolves cleanly into room tone or silence.
- **Audio sync:** Fire the sonic transient directly at the steep opening slope (`t = 0.10 s`), ride harmonic/reverb decay across the long `1.17 s` coast tail, and align the dead-still hold with the audio decay reaching zero.

---

### 4. Implementation Tokens & Handoff Rule

Stop letting After Effects keyframes flow directly into product code. Split the system into semantic surface tokens so design, engineering, and motion share one source of truth:

```css
:root {
  /* Durations */
  --vespera-dur-fault:     0ms;     /* clipping / disconnect safety */
  --vespera-dur-micro:     140ms;   /* toolbar badges, toggles */
  --vespera-dur-panel:     280ms;   /* desktop drawers, inspectors */
  --vespera-dur-stage:     460ms;   /* mobile cold-launch hero beat */
  --vespera-dur-broadcast: 1600ms;  /* 9:16 social hero sweep only */

  /* Exit ratios */
  --vespera-dur-micro-exit: 100ms;
  --vespera-dur-panel-exit: 190ms;

  /* One acoustic-damped curve family (zero overshoot, tighter tail as size shrinks) */
  --vespera-ease-micro:     cubic-bezier(0.25, 1, 0.50, 1);
  --vespera-ease-panel:     cubic-bezier(0.22, 1, 0.36, 1);
  --vespera-ease-stage:     cubic-bezier(0.18, 1, 0.30, 1);
  --vespera-ease-broadcast: cubic-bezier(0.16, 1, 0.22, 1);
  --vespera-ease-exit:      cubic-bezier(0.32, 0, 0.67, 0);

  /* Stagger cadence */
  --vespera-stagger-panel:  25ms;
  --vespera-stagger-stage:  50ms;
}

@media (prefers-reduced-motion: reduce) {
  :root {
    --vespera-dur-micro: 90ms;
    --vespera-dur-panel: 135ms;
    --vespera-dur-stage: 180ms;
  }
}
```

**Ownership boundary:** Motion/brand owns `--vespera-ease-broadcast` and the physical metaphor (acoustic transient + zero-overshoot settle); product design/engineering owns every interactive token below `stage`, with a hard ceiling of **≤380 ms** for any recurring desktop interaction.

---

### 5. What to Cut Immediately

1. **Kill the 1.6s curve inside the desktop and mobile apps**—every interactive surface drops below `500 ms`, and frequent toolbar indicators drop below `160 ms`.
2. **Don't add bounce or "springy" overshoot to modernize it**—studio monitors are prized for damped precision, not ringing.
3. **Never gate warm mobile launches or play UI chimes on desktop**—speed and silence are signals of respect in a working studio.
4. **Never start a 9:16 bumper on a static frame or slow ease-in**—start moving on frame 1, spend the sweeping curve on the hero reveal, and protect a full second of stillness at the end so the mark lands.
