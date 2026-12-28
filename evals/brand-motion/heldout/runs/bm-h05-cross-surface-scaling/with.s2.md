*Assumptions: flat geometric vector mark, light and dark UI/video grounds needed, daily studio utility separated from rare launch moments, and all social assets designed to read completely muted.*

---

## Core Problem

Copying a single 1.6-second sweep across every surface breaks both **sub-linear scaling** and **frequency discipline**. At 24 px, a 1.6-second sweep drags and obscures live monitor state (mute, DSP lock, clipping); on a desktop panel, it taxes engineers across dozens of adjustments per session; in a 9:16 opener, it stalls before the viewer hooks on the content. Keep the **motion feel** unified—not the clock.

---

## 1. Movement Thesis: Critically Damped Transient

Ground Vespera Audio's motion in what studio monitors are built to deliver: **accurate transient response with zero cabinet ringing or muddy overhang**.

- **Acceleration & settle:** Immediate initial impulse, decisive deceleration, dead-flat stop with **zero elastic bounce or overshoot** (starting entry curve: `cubic-bezier(0.16, 1, 0.3, 1)`, where Y never exceeds `1.0`; brisker exits at `cubic-bezier(0.4, 0, 1, 1)` so closing panels never lag behind the next click).
- **Travel & axis discipline:** Strictly orthogonal horizontal or vertical motion anchored to the monitor baffle and console grid (horizontal for stereo/panel alignment and masked lockups; vertical for docking strips or level shifts). No diagonals, rotations, spins, glows, or zooms.
- **Timing contrast:** Front-loaded arrival (most travel completed in the first third) into absolute stillness—no ambient pulsing, breathing, or trailing drift once settled.
- **Accepted trade-off:** Vespera gives up hype-feed theatrics. Compared to bass-boosted consumer audio brands built on elastic bounces and flashy hits, these rules feel deliberately understated in loud social feeds. Vespera trades instant adrenaline for studio-grade calm and zero visual fatigue inside dark control rooms during long sessions.

---

## 2. Productive vs. Expressive Polarity

| Mode | Where it lives | Physics & timing role | Goal |
|---|---|---|---|
| **Productive** | Toolbar badge, desktop control panels, routine mobile app opening | `120–260 ms`, minimal travel, zero stagger cascades, zero overshoot, always silent | Confirm state instantly and stay out of the engineer's way |
| **Expressive** | 9:16 social bumpers/launch reels, marketing pages, rare first-run pairing | `0.5–3.2 s` depending on surface, staged symbol → wordmark beats, larger masked travel, optional audio cue | Express Vespera's transient accuracy when attention is invited |

**Quarantine rule:** Vespera's current **1.6-second sweep belongs only to the expressive build phase of launch video outros**—never on routine product controls, login screens, or mute/calibration feedback.

---

## 3. Distinctiveness Check (Invariants vs. Variables)

**What never changes across surfaces (Invariants):**
1. **Critically damped settle:** Fast attack, flat stop, zero ringing/overshoot.
2. **Orthogonal baffle axis:** Horizontal/vertical masked travel from a shared edge or baseline.
3. **Arrival into stillness:** Front-loaded movement followed by crisp, unmoving rest.

**What scales by surface (Variables):**
Duration (scaled **sub-linearly**—roughly 1× to ~15× across a 45×+ jump in viewport scale), travel distance, reveal beat count, and stroke/module detail.

**Competitor-swap check:** Drop a DJ/club-audio or bass-heavy consumer headphone logo onto these rules and the zero-overshoot, zero-glow restraint immediately feels too clinical—which proves the rules reflect studio-monitor posture. By contrast, a generic 1.6-second upward sweep fits almost any SaaS or hardware brand. **Note on recall:** Whether viewers actually recognize Vespera from motion alone is **unknown** without testing; before making recall claims, run a quick muted-clip check with a small group of engineers or buyers alongside stripped competitor marks.

---

## 4. Scaling Matrix Across the Four Surfaces

*All durations, offsets, and curves are starting points to tune against the final artwork geometry and target hardware.*

| Surface | Mode & Frequency | Starting Duration | Travel & Archetype | Mark vs. Wordmark | Audio | Reduced Motion |
|---|---|---|---|---|---|---|
| **Tiny toolbar badge** (24 px) | Productive; glanced at constantly | Static (`0 ms`) at rest; `120–180 ms` on state change | In-place opacity swap + `0–2 px` orthogonal settle; no sweep or loops | Symbol only | Always silent | `0 ms` instant swap (or `≤ 100 ms` fade) |
| **Desktop control panel** | Productive; opened/dismissed all session | Enter `180–260 ms`; exit `140–180 ms` (non-blocking) | `8–16 px` orthogonal slide + mask from docking edge; no knob/meter cascade | Header mark static (optional `≤ 300 ms` once on cold load) | Always silent | No travel; instant or `≤ 120 ms` fade |
| **Mobile app launch** | **Default:** Productive (`0 ms`)<br>**First-run exception:** Expressive | **Returning:** omit splash (`0 ms`)<br>**First-run/pairing only:** `500–900 ms` (`≤ 1.0 s`), non-blocking | Single archetype (horizontal mask wipe or simple modular build-on) | Exception only: symbol first (`0–350 ms`), wordmark wipe (`200–550 ms`), handoff (`550–850 ms`) | Always silent | Straight to live UI (or `≤ 150 ms` fade on static mark) |
| **9:16 social bumper** (1080×1920) | Expressive; rare/marketing | **Opener:** frame `0–0.3 s` hook<br>**Outro/end card:** `2.0–3.2 s` total (`0.6–1.0 s` still hold) | Single archetype (geometric mask or modular build with `40–90 ms` staggers), scaled for phone safe zones | Staged beats (e.g., symbol `0–0.7 s`, wordmark `0.45–1.15 s`, tagline `1.15–1.8 s`, hold `1.8–2.6 s`) | Mute-safe; optional dry transient peak at one lockup frame | Exact static poster frame matching the end-hold |

---

## 5. Surface-by-Surface Implementation Rules

### 1. Tiny Toolbar Badge (24 px)
- **Replace the 1.6 s sweep with a crisp state shift.** At 24 px, multi-beat builds blur together and leave live statuses (Connected, DSP Locked, Dim, Clip) ambiguous mid-transition.
- Keep the badge **completely static** when idle—no spinning stroke draws, no ambient breathing, no glow pulses.
- On status change, cross-fade and shift `0–2 px` along one axis over `120–180 ms` using explicit composited properties (`transform`, `opacity`—never `transition: all`). Keep vector strokes heavy enough to stay crisp at 24 px and bind colors to theme variables (`currentColor` / surface tokens) for light and dark toolbars.

### 2. Desktop Control Panel (EQ, Routing, Calibration)
- **Keep input immediate.** Focus and clicks work immediately without waiting for the panel animation to finish.
- Use `180–260 ms` entry (`cubic-bezier(0.16, 1, 0.3, 1)`) and a tighter `140–180 ms` exit (`cubic-bezier(0.4, 0, 1, 1)`) over a short `8–16 px` travel along the docking axis (horizontal for side drawers, vertical for bottom strips), paired with `opacity` or `clip-path`.
- Do **not** stagger every fader, meter, or EQ band into view—staggered waves slow real-time telemetry reading. Keep the panel header wordmark static during tab/view switches.

### 3. Mobile Companion App Launch
- **Omit blocking splash screens for returning users.** Launch straight into monitor controls (volume, mute, preset recall, room check). An engineer adjusting levels between rooms or live takes cannot wait for brand choreography on cold launch or login.
- Reserve a **non-blocking `500–900 ms` reveal** strictly for rare, first-run onboarding or new-monitor pairing—never replayed on subsequent app entries. Pick one clean reveal (geometric mask wipe or compact modular build-on matching the mark's geometry), keep symbol and wordmark on separate beats so they never fight, and hand cleanly straight into live controls.
- Route multi-second brand reveals exclusively to app-store previews, launch videos, and marketing pages.

### 4. 9:16 Social Bumper (1080×1920 Launch Reels)
- **Split openers from outros.** Openers need immediate visual motion in frames `0–0.3 s` (straight into the monitor/hardware shot via a crisp orthogonal cut or mask) so scrolling viewers do not drop off. End cards and standalone bumpers run `~2.0–3.2 s` total—using roughly `1.2–1.8 s` for the staged build (where the original 1.6-second cadence belongs) followed by a mandatory **`0.6–1.0 s` dead-still end-hold** on the full lockup. Never fade out to black or leave the final frame blank.
- **Stage one archetype, separate beats.** On a 2.6 s outro example:
  1. `0.00–0.70 s` — **Symbol** wipes cleanly into place behind a horizontal mask (or builds modularly with `40–90 ms` staggers if multi-part).
  2. `0.45–1.15 s` — **Wordmark** resolves beside/behind an invisible mask along the same axis after the symbol establishes itself (never start both from `opacity: 0; scale(0.2)` on the same frame).
  3. `1.15–1.80 s` — Optional product line or URL settles with one tight orthogonal lift.
  4. `1.80–2.60 s` — **0.8 s static hold** at full contrast (serves as the resting poster/thumbnail frame).
- **Vertical framing & parity:** Scale typography and margins up for phone viewing distance inside platform chrome safe zones (avoiding top profile UI, bottom captions/CTAs, and right-side action rails). Ship light-ground, dark-ground, and flat one-color masters with exact surface mattes so dark studio cuts never flash white.
- **Sound-off first, optional sonic lockup:** The full reveal and hold must read cleanly muted. If Vespera adds a sonic mark (e.g., a dry, damped calibration transient), align its peak to one exact visual frame—the moment the wordmark hits stillness (`1.15 s` above)—without slowing the animation for audio-off viewers.

---

## 6. Governance & Pre-Ship Checks

- **Separate core roles from campaign overrides:** Store shared curves and productive/expressive duration roles once, and treat any launch-specific video twist as a temporary override with an expiry—never fork core desktop/mobile motion values for a one-off campaign.
- **Five quick checks before release:**
  1. Zero overshoot, glow, or diagonal drift slipped in from templates.
  2. Symbol and wordmark land on separate beats and finish on a crisp, complete resting frame.
  3. Toolbar badge, desktop panel, and mobile launch emit zero autoplay sound.
  4. `prefers-reduced-motion` / OS Reduce Motion swaps travel and masks for instant or `≤ 150 ms` cross-fades across app surfaces, and social reels include a crisp static poster frame.
  5. Muted vertical clip checked inside actual Reels/TikTok/Shorts safe-zone overlays.

Adjust the starting millisecond bands once real mark geometry is tested across displays; keep the zero-ringing, orthogonal, arrival-into-stillness invariants fixed.
