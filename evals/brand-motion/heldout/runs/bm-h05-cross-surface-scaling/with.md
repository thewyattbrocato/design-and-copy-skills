*Assumptions: flat geometric vector mark, light and dark UI grounds, frequent studio control workflows separated from rare launch moments, and muted-first readability.*

Copying one 1.6-second sweep everywhere breaks both ends of Vespera Audio's ecosystem: it is roughly 6–11× too slow for daily studio controls and badges, yet lacks both a frame-0 hook for vertical openers and a readable end-hold for launch outros. Keep **one physical feel** and scale duration, travel, and beat count sub-linearly by surface size and frequency.

---

### 1. Movement thesis & trade-off

Anchor Vespera's movement in studio-monitor physics: a **critically damped speaker driver** and a **detented attenuator knob**—immediate transient attack, zero ringing, absolute stillness at rest.

- **Acceleration and settle:** Fast initial launch into a long, damped deceleration that locks cleanly onto its mark (starting curve family: `cubic-bezier(0.16, 1, 0.3, 1)`—zero overshoot, no mushy middle-weighted ease-in-out). Exits run faster and tuck cleanly without drifting.
- **Travel and axis discipline:** Orthogonal masked entry along one edge—horizontal for lockup extensions and signal/time paths, vertical for level/control panes. No diagonal arcs, swooping scale-ups, or multi-turn spins.
- **Timing contrast:** Crisp attack followed by calm stillness so eyes stay on meters, EQ curves, and mixes instead of chasing moving chrome.
- **Explicit trade-off:** Vespera gives up playful spectacle and loud, rubbery social-feed bounce. Inside a darkened control room, zero-ringing restraint reads as calibrated accuracy and prevents session fatigue; in crowded vertical feeds, it will look quieter than elastic, neon-lit consumer audio ads—so launch video must earn attention with sharp framing and pacing, never wobble or glow.

### 2. Invariants vs. variables (and swap test)

| Stays constant (invariants) | Flexes by surface (variables) |
|---|---|
| Fast-attack, zero-overshoot critically damped curve family | Total duration (120 ms up to ~2.4–3.0 s) |
| Orthogonal edge-mask entry (content wipes cleanly out of bounds, never flies from afar) | Travel distance (0–2 px in-place up to full lockup width) |
| One visual beat at a time (primary anchor locks before secondary copy moves) | Beat count (1 single state change in UI; staged lockup in video) |

**Distinctiveness check:** Drop a rival consumer-headphone logo onto these rules. If elastic overshoot, glowing waveforms, lens flares, or spinning emblems fit seamlessly, cut them—Vespera's flat mark has no reason to glow or bounce. Because brand recognition through motion cannot be claimed without audience data, mark recall as **unknown** and test muted clips with a small set of engineers and buyers before locking launch campaigns.

---

### 3. Productive vs. expressive polarity

Separate everyday tool states from rare brand moments so launch energy never slows down a session:

| Mode | Surfaces | Target feel | Purpose |
|---|---|---|---|
| **Productive** | Toolbar badge, desktop control panels, returning mobile utility launch | **120–260 ms**, short/masked travel, zero overshoot, 1 beat, silent | Confirm hardware state and move out of the way |
| **Expressive** | Rare first-run mobile header accent (`<= 1.0 s`), 9:16 social openers & bumpers, marketing pages | **0.5–3.0 s** (surface-dependent), staged mark-then-wordmark beats, crisp hold | Carry brand posture in low-frequency moments |

**Frequency rule:** Studio engineers glance at status badges and toggle dim/mute/EQ panels dozens of times per session. Never port a 1+ second expressive curve onto daily controls.

---

### 4. Scaling across the four surfaces

Going from a **24 px badge** to a **1080 px-wide 9:16 canvas** is a **45× width jump**, but duration scales sub-linearly—roughly **10×** for active build time (~150 ms → ~1.5 s) and **~16×** including the bumper end-hold (~2.4 s). Routine UI stays capped at 120–260 ms regardless of screen size.

| Surface | Mode | Total duration | Travel & choreography | Reduced motion | Audio |
|---|---|---|---|---|---|
| **Toolbar badge (24 px)** | Productive | **120–180 ms** (static at rest) | In-place (0–2 px max); single opacity/color state flip; zero multi-beat or stroke loops | Instant swap or `<= 100 ms` fade; keep state indicator clear | Always silent |
| **Desktop control panel** | Productive | **180–260 ms** enter / **140–180 ms** exit | Edge `clip-path` mask or 8–16 px orthogonal slide; 1 structural beat (no staggered waterfall delaying sliders) | `<= 120 ms` cross-fade, zero translation | Always silent |
| **Mobile app launch** | Productive default (rare Expressive exception) | **0 ms** blocking splash on returning use; **500–850 ms** max if first-run header accent | Returning: straight into last active controls (optional 180–250 ms non-blocking fade during hydration). First-run only: mark then wordmark | Instant land on ready controls (`<= 150 ms` fade on first-run header) | Always silent |
| **9:16 social bumper** | Expressive | Opener: **0.0–0.8 s**; Outro/bumper: **2.2–3.0 s** (incl. **0.8–1.0 s** end-hold) | Full orthogonal mask or modular build; staged mark → wordmark → optional tag; sized for phone viewing & safe zones | Static or `<= 150 ms` fade directly to final lockup | Muted-first; 1 optional dry transient cue |

#### Surface-by-surface execution

1. **Tiny toolbar badge (24 px link / mute / calibration status)**
   - Stays completely still when idle—no pulsing dot, breathing glow, or sweeping reveal.
   - Change state in a single **120–180 ms** beat using the damped curve (color/shape swap or tight in-place mask) with zero width shift so adjacent toolbar icons never jitter.
   - Use theme-aware color (`currentColor` / surface tokens) for light and dark menu bars; avoid `transition: all` and animate only composited properties (`opacity`, `transform`, `clip-path`).

2. **Desktop control panel (EQ, room calibration, trim, presets)**
   - Panels attach to their anchoring edge and open via a crisp **180–260 ms** masked slide (**8–16 px** max travel), closing slightly faster (**140–180 ms**).
   - Keep controls immediately interactive—never delay faders, mute, or preset buttons behind a cascading child stagger (at most a 20–30 ms micro-lead on the panel heading).
   - Zero audio feedback: never fire UI chimes inside a tool running alongside live reference monitoring.

3. **Mobile companion app launch (remote mute, dim, monitor switching)**
   - **Default: omit blocking splash screens.** Returning users opening the app from the mix position need instant volume/dim access; do not put the 1.6 s reveal (or any video ident) back onto launch, login, or reconnect screens. Route multi-second launch reels to marketing pages and release videos instead.
   - **Hydration fallback:** If hardware state takes a moment to sync, land directly on the ready shell with a non-blocking **180–250 ms** fade/mask.
   - **Only expressive exception (rare first-run onboarding):** A skippable, non-blocking **500–850 ms** (`<= 1.0 s`) header lockup accent inside the first screen—never covering controls:
     - *0–350 ms:* Symbol unmasks cleanly along Vespera's orthogonal axis.
     - *220–620 ms:* Wordmark slides out from an adjacent edge mask (~220 ms offset so symbol and wordmark never fight on the same beat).
     - *620–850 ms:* Clean settle at full contrast.

4. **9:16 social bumper (launch reels, Stories/Reels/Shorts)**
   - **Opener (0.0–0.8 s):** Start motion on **frame 0** (active transient within 0–300 ms) so scrollers never hit an empty or slow fading screen; wipe straight into the studio monitor shot or product hook.
   - **Standalone bumper / end-card outro (2.2–3.0 s total):** This is the only surface built for full staged choreography using one primary reveal archetype (clean geometric mask or modular build—never stacked effects):
     - *0.00–0.65 s (Beat 1 — Symbol):* Mark unmasks or builds orthogonally with fast-attack damped settle.
     - *0.40–1.10 s (Beat 2 — Wordmark):* Offset by ~0.40 s so the eye reads the symbol first; wordmark wipes horizontally from behind the mark's edge.
     - *0.95–1.50 s (Beat 3 — Optional tag/date):* Single calm snap beneath the lockup (skip if the clip is already dense).
     - *1.50–2.40 s (End-hold — ~0.9 s, scale up to 1.0 s within 3.0 s):* Complete, stationary, crisp lockup that doubles as the poster/thumbnail frame—never fade to blank.
   - **Vertical legibility & parity:** Scale type and mark margins up for arm's-length phone viewing and keep the lockup inside platform chrome safe zones (clear of top headers, bottom captions/CTAs, and right-side action rails). Keep light-ground, dark-ground, and flat one-color masters matched to adjacent edit mattes so cuts never flash white.
   - **Audio sync:** Build every cut to read 100% muted. For sound-on exports, pin one optional audio motif—a tight, dry low-mid transient impulse, not a loud cinematic riser—to the **symbol lock frame (~0.55–0.65 s)** so audio underscores the detent without carrying meaning.

---

### 5. Governance & implementation checks

- **Single source of truth, separate roles:** Store the shared curve family alongside separate productive and expressive duration ceilings. Treat campaign riffs (e.g., a special product-edition launch bumper) as scoped overrides with an expiry date—never fork core desktop/mobile app curves for a promo.
- **Asset hygiene before animating:** Keep symbol and wordmark on separate named layers (with normalized `pathLength="1"` only if stroked lines are drawn, and centered `fill-box` transform origins if any small pivot exists); end CSS/SVG reveals locked on the complete mark (`forwards`), never hidden at `t = end`.

*Next check:* audit the current codebase and video templates for every instance of the 1.6 s curve, replacing UI occurrences with the 120–260 ms productive curve and adding the beat offset + end-hold to vertical outros.
