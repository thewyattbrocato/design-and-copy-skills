# Movement and Animation

*Assumptions: flat vector mark, light/dark/one-color grounds, daily dispatch web app separated from low-frequency marketing video, sound-off readable by default.*

## 1. Movement Thesis

Yardline Freight moves like **a trailer aligning to a yard lane and locking cleanly at the dock**: fast, straight release along a fixed track, long controlled deceleration, and an exact stop with zero rattle.

- **Acceleration and settle:** Front-loaded release followed by firm, weighted braking into a dead stop. Zero elastic bounce in product UI. On rare, large-format video reveals only, a barely perceptible weighted seat (~1–2% max settle) is permitted—never rubbery overshoot.
- **Travel and axis discipline:** Strictly orthogonal—horizontal and vertical paths, straight edge masks, and crisp in-place reveals tied to the layout grid. No wandering diagonals, floating drift, or multi-turn spins.
- **Timing contrast:** Brisk, efficient transitions for state changes; calm, steady holds when a status, headline, or lockup needs to be read.
- **Accepted trade-off:** Restraint costs us loud spectacle. Inside noisy social feeds and trade-show floors, Yardline will look quieter and more composed than competitors chasing bouncy kinetic hype. We accept that understatement to protect dispatcher speed, legibility, and operational calm across an eight-hour shift.

## 2. One Identity Across Two Teams

Every product screen and marketing clip shares three constants and adjusts everything else to the surface.

**Invariants (never change)**
1. **Orthogonal rail travel:** Elements slide along horizontal or vertical axes or emerge from behind crisp straight-edge masks.
2. **Front-loaded brake to a firm lock:** Motion starts quickly, sheds speed early, and lands cleanly without bouncing back across its resting line.
3. **Anchor before label:** The primary reference (symbol, container frame, or focal figure) establishes its place first; supporting text or the wordmark resolves on the next beat.

**Variables (flex by surface)**
- Total duration, travel distance, stagger spacing, hold length, and supporting frame lines (such as lane ticks or wipe bars in video).

*Note on the mark's geometry:* The reveal archetype should follow Yardline's static vector geometry once final artwork is locked—a geometric edge-mask wipe or modular grid build-on fits flat straight-line marks best. Never stack stroke-tracing, morphing, glows, and rotation inside one reveal.

## 3. Productive vs. Expressive Split

Daily dispatch work and marketing storytelling have opposite goals. Never blur the two.

| Dimension | Productive (Dispatch Web App) | Expressive (Marketing & Events) |
|---|---|---|
| **Where it lives** | Load boards, filters, status updates, row edits, slide-over panels, modals, inline alerts | Launch reels, event bumpers, booth screens, marketing hero sections, rare release milestones |
| **Starting timing** | ~120–250 ms (up to ~300 ms for full-height drawers) | ~0.4–1.0 s web heroes; ~1.5–3.5 s video idents/end cards |
| **Travel & overshoot** | Minimal distance, zero overshoot, immediate input readiness | Longer orthogonal travel, staged mark-then-wordmark beats, optional ~1–2% weighted settle |
| **Goal** | Clarify what changed and get out of the dispatcher's way | Establish a recognizable Yardline signature in rare moments |

**Frequency rule:** Never copy a 1+ second brand curve onto controls a dispatcher clicks dozens or hundreds of times a shift.

**No blocking splash screens:** Returning dispatchers open directly into the live workspace with immediate keyboard, search, and table focus—no animated intro overlay, no login bumper, and no unskippable logo hold. Dispatch shifts run across rapid tab switches and varied hardware; multi-second reveals belong exclusively on marketing pages, launch videos, and event screens.

**UI execution rules:** Animate only lightweight properties (transform, opacity, clip masks) rather than blanket `transition: all` or layout-shifting dimensions. Keep product UI completely silent.

## 4. Scaling Across Surfaces

Never apply one fixed duration across a 20 px app badge and a full-bleed reel. Scale duration **sub-linearly** with physical size and viewing distance while keeping the same braking curve and orthogonal axis. All timings below are starting bands—tune to shot rhythm and mark complexity.

| Surface | Starting duration | End-hold | Guidance |
|---|---|---|---|
| **Tiny UI badges & header marks (16–32 px)** | Static (or ~150–250 ms single state shift) | Stays resting | Drop multi-beat choreography, looping strokes, and tiny flourishes. |
| **Dispatch panels, menus & modals** | ~120–250 ms (~300 ms max for large drawers) | Immediate readiness | Clarify state change only; zero brand delay added before interaction. |
| **In-app header accent / rare first-run note** | ~0.3–0.8 s (≤ 1.0 s absolute cap if ever shown) | Stays resting | Non-blocking; omit completely on daily returning sessions. |
| **Marketing web hero & release moments** | ~0.4–1.0 s | Stays resting | Play once on load or scroll-in; never loop behind body copy. |
| **Video openers (16:9 & 9:16)** | Motion hook within frame 0–0.3 s | Cuts straight to content | Open with immediate movement into the message—avoid slow dead-air logo intros that lose viewers. |
| **Video end cards, outros & event bumpers** | ~1.5–3.5 s total build | ~0.5–1.0 s readable hold | Complete lockup stays sharp and legible through the final frame; never fade to blank. |
| **Keynote / flagship event title openers** | ~3.0–5.0 s | ≥ 1.0 s hold | Reserved for rare live events and major announcements; never reused inside the app or routine social clips. |

**Vertical video adjustments:** For 9:16 reels and social bumpers, increase type size, lockup scale, and stroke weight for arm's-length phone viewing, and keep all moving marks clear of platform interface chrome (captions, handles, and side-rail buttons).

## 5. Logo Lockup Choreography

- **Two-beat staging:** Bring the symbol in first along a primary orthogonal axis or clean edge mask; introduce the wordmark on a separate beat once the symbol is nearly seated (~100–180 ms offset in web/marketing, scaled proportionally in longer bumpers). Symbol and wordmark must never launch from invisible scale-zero on the exact same frame.
- **Proportion lock:** Keep aspect ratios rigid. No squash, stretch, blur transitions, or spin-to-resolve entrances.
- **Complete resting frame:** Every animation lands at full opacity on the sharp, finished lockup. Deliver a clean final frame suitable as the video thumbnail and static fallback.

## 6. Accessibility, Sound, and Surface Parity

- **Reduced motion:** Honor user reduced-motion settings in web and product environments by removing travel, masks, and multi-beat builds and landing immediately—or via a single cross-fade of ≤ 150 ms—on the final state or lockup. Keep focus rings and status cues intact.
- **Sound-off parity:** Every reel, bumper, and web reveal must read cleanly with audio muted. If marketing adds an optional sonic cue, pin it to one exact frame where the wordmark locks into place; comprehension and pacing may never depend on audio.
- **Light, dark, and one-color parity:** Motion behavior stays identical across light, dark, and flat one-color masters. Avoid baked-in drop shadows, neon glows, lens flares, and mismatched background mattes that flash white on video cuts.

## 7. Do / Don't Guardrails

| Do | Don't |
|---|---|
| Move straight along horizontal and vertical grid lines | Add diagonal swoops, floating loops, or 360°/720° spins |
| Keep dispatch transitions fast, quiet, and interruptible | Copy 1+ second launch curves onto menus, drawers, or row updates |
| Open social reels with immediate motion into the story | Put a slow unskippable logo reveal at app login or reel frame 0 |
| Stage symbol first, then mask the wordmark cleanly | Animate symbol and wordmark together at identical speed and opacity |
| End every bumper on a crisp, readable 0.5–1.0 s hold | Fade the lockup out to an empty or dark closing frame |
| Cut to matched background surfaces or clean transparency | Bake in glow halos, drop shadows, or white cut-point flashes |

## 8. Governance and Distinctiveness Check

- **Single source of truth:** Core durations, easing curves, and reduced-motion fallbacks live in one shared motion specification used to build both UI component defaults and video motion templates.
- **Scoped campaign overrides:** If a launch requires a faster punch or special keynote intro, document it as a campaign-scoped override with an expiry date. Never fork core product motion values or loosen dispatch UI rules for a one-off promo.
- **Competitor-swap check:** Before shipping any new template, drop a rival B2B freight platform's logo and colors onto the motion. If nothing feels wrong, strip back any generic upward fade-in, bounce, or glowing route flourish until the three invariants carry the piece.
- **Evidence check:** Impact on brand recall, recognition, or trust is **unknown until tested**—never attach assumed percentages to these rules. Validate video idents by showing muted clips to a small group of buyers and dispatchers, and monitor whether dispatchers ever notice lag during shift tasks.

---

*Share Yardline's finalized vector mark geometry and exact easing curve values once locked to turn this section into component defaults and video motion templates.*
