# Yardline Freight — Movement & Animation Guidelines

*Assumptions: flat geometric vector mark and wordmark, light/dark/one-color grounds, sound-off viewing required, and high-frequency web dispatch kept strictly separate from low-frequency marketing video.*

---

## 1. Movement Thesis

Yardline moves like **freight spotted onto a yard line and locked at a dock**: decisive departure, straight-line travel along painted lanes, and a clean stop the instant it seats.

- **Acceleration and settle:** Steep initial launch into a long, controlled deceleration that locks dead-still. **Zero elastic bounce, zero rubbery overshoot.**
- **Axis and travel discipline:** Strictly orthogonal—horizontal and vertical paths aligned to grid columns and yard rules. Forward status moves travel left-to-right (origin → dock → destination); expansions and stacks move vertically. No diagonal swoops, arcs, or multi-turn spins.
- **Timing contrast:** Elements either move with purpose or sit locked flat on the line. No ambient bobbing, pulsing halos, drifting parallax, or breathing loops.
- **Honest trade-off:** Committing to zero bounce, orthogonal lanes, and dead-still holds makes the interface calm and dependable across a 10-hour dispatch shift—and intentionally understated in noisy social feeds full of elastic pops, lens flares, and 3D tumbles. Video editors win attention through tight cut rhythm, footage energy, and scale contrast, **not** by loosening Yardline's motion physics.

### Invariants vs. Variables

Three invariants stay identical across the web app and video so both teams visibly speak one language:

1. **Orthogonal lane axis** — straight horizontal or vertical travel and hard-edge masking.
2. **Dock-lock settle** — crisp launch, weighted deceleration, zero-bounce stop.
3. **Staged beat separation** — primary anchor lands first; secondary mark, wordmark, or label follows on a distinct beat, never colliding on the same frame.

Duration, travel distance, stagger spacing, frame scale, and hold length flex by surface.

---

## 2. Productive vs. Expressive Polarity

Daily dispatch tools and launch reels share the same physical rules, but never the same speed or choreography budget.

| Dimension | Productive (Web App) | Expressive (Marketing & Video) |
|---|---|---|
| **Where it lives** | Load boards, lane filters, row updates, drawers, modals, inline alerts, command menus, keyboard focus | Launch reels, event bumpers, trade-show loops, site hero moments, release announcement videos |
| **Starting duration band** | **100–250 ms** (up to ~300 ms for full-height drawers) | **400 ms–3.5 s** depending on format (up to 5.0 s for rare keynote openers) |
| **Travel & choreography** | Short travel (4–24 px) or crisp mask/opacity shift; single-step clarity | Longer lane wipes, wider scale jumps, staged symbol-then-wordmark beats |
| **Overshoot / flourish** | None (`0%` overshoot); quiet state clarity | None elastic; optional weightier deceleration on full-bleed transitions only |
| **Audio** | Silent—no autoplay UI chimes | Mute-safe first; one optional lockup hit (see Section 6) |
| **Goal** | Keep dispatchers fast and never delay the next click or keystroke | Register Yardline's structure and confidence in low-frequency viewing moments |

**Frequency rule:** Dispatchers filter boards, assign carriers, and update loads hundreds of times per shift—often across multi-monitor setups and occasional lower-spec warehouse laptops. Never copy a 1+ second expressive curve, entrance cascade, or animated splash screen onto login, workspace boot, board refreshes, or controls clicked repeatedly. Multi-second reveals live strictly on marketing pages, launch assets, and video.

---

## 3. Distinctiveness Check (Competitor Swap)

Before approving a new component pattern or video template, **swap in a rival TMS or freight-brokerage logo and palette**:

- If the piece still feels completely native on them, it is relying on category clichés—usually elastic pop, glowing route pulses, spinning globes, or generic soft upward fades. Strip the cliché and anchor the move back in orthogonal lane masks, crisp rule draws, and dead-still holds.
- **Claims discipline:** Do not claim this motion system increases brand recall, trust, or conversion by any percentage without real viewer data. Brand recognition from motion is **unverified until tested**; validate hero idents with a quick muted clip check (5–8 dispatchers and buyers comparing Yardline against two swapped competitors) before treating recognition as proven.

---

## 4. Scaling Across Surfaces

Do **not** apply one fixed duration to both a 20 px badge and a 1080×1920 video frame. Larger canvases cover more distance, so durations scale **sub-linearly**—growing modestly rather than proportionally—to keep the same brisk, locked feel. All timings below are **starting points** to tune against actual artwork complexity.

| Surface | Starting Timing | Rule |
|---|---|---|
| **Tiny UI badges, icons & header marks (16–32 px)** | Static default; **120–250 ms** state shift | No multi-beat choreography, no brand-mark spinner loops, no fine hairlines. A rare non-blocking header accent stays within **300–600 ms** and never loops. |
| **Desktop dispatch panels, drawers & modals** | **100–250 ms** (large drawers ≤ **300 ms**) | Express identity through axis discipline and dock-lock easing, never added delay. Input focus and keyboard shortcuts are immediately usable. Live table updates settle in place (~150 ms background/opacity cue)—never stagger-cascade rows mid-click. |
| **App entry, login & splash** | **0 ms** (instant entry) | **Omit blocking splash screens.** Returning dispatchers land straight in the live workspace with cursor/focus ready. Only a rare, first-run onboarding welcome may use a non-blocking brand beat (**≤ 1.0 s** total, immediately dismissible). |
| **Social & launch openers (16:9 / 9:16)** | Immediate hook on **frames 0–0.3 s** | Open in motion aligned to the yard-line axis and cut straight into product or story—never spend the first 2 seconds tracing a logo. |
| **End cards, outros & event bumpers** | **1.5–3.5 s** total (**0.5–1.0 s** static end-hold) | Full lockup must sit crisp and completely readable through the end-hold; never end on a blank frame or mid-fade. |
| **Keynote / film title openers (rare)** | **3.0–5.0 s** total (**1.0+ s** hold) | Reserved for live events, flagship launches, or brand films only. |

**Vertical video (9:16) framing:** Keep the exact same orthogonal axis and dock-lock curve, but scale typography, stroke weights, and margins up for phone viewing distances. Place the lockup and captions inside platform safe zones clear of top headers, right-rail icons, and bottom caption bars.

---

## 5. Shared Timing & Easing Bridge (Product ↔ Video)

Both teams anchor movement to the same two velocity profiles so UI transitions and video bumpers match frame-for-frame.

| Motion Role | Product / CSS Starting Spec | Video / NLE Starting Spec (30 fps / 60 fps) | Use |
|---|---|---|---|
| **State Shift (Snap)** | **150 ms** · `cubic-bezier(0.16, 1, 0.3, 1)` | 5 f / 9 f · Out 16% / In 70% | Toggles, chip selects, row confirmation, micro-labels |
| **Lane Travel (Enter / Reposition)** | **200–300 ms** · `cubic-bezier(0.16, 1, 0.3, 1)` | 6–9 f / 12–18 f · Out 16% / In 70% | Drawers, modals, lower thirds, directional card wipes |
| **Exit / Clear** | **120–180 ms** · `cubic-bezier(0.4, 0, 1, 1)` | 4–6 f / 7–11 f · Out 40% / In 0% | Dismissing panels, clearing callouts, fast wipe-outs |
| **Ident Reveal / Lockup** | *Not used in daily UI* (header accent ≤ 600 ms) | **45–105 f** / 90–210 f total incl. **15–30 f** hold (30 fps) | Outros, event bumpers, launch end cards |

*Notes for video editors:* Percentages refer to normalized keyframe time-handle influence on the Value Graph (`x1` outgoing, `1 - x2` incoming), producing a steep peak on frames 1–3 and a flat, zero-bounce stop. Confirm visually on the Speed Graph so no curve dips negative.

---

## 6. Logo Lockups, Audio Parity & Accessibility

- **One reveal archetype, never stacked:** For Yardline's flat geometric mark, default to a **geometric orthogonal mask reveal**—clean edge wipes aligned to the grid with zero layout shift. Only use a directional **stroke draw** (with normalized path lengths rather than guessed dash values) or **modular build-on** (40–90 ms video stagger along one grid axis) when the specific mark asset is built from monoline strokes or discrete tiles.
- **Stage symbol and wordmark separately:** Anchor the symbol on the yard line first; bring the wordmark out cleanly from behind its mask **80–160 ms later** in video idents (never animate both from zero opacity/scale on the exact same frame). Keep proportions locked and transform origins centered—never squash, stretch, or spin.
- **Light, dark, and one-color parity:** Every animated mark and UI asset must read cleanly on light, dark, and flat one-color surfaces without baked drop shadows, glows, or muddy gradients. Ship every video ident with a crisp resting poster frame matching the final locked hold.
- **Sound-off first + optional audio cue:** Every bumper and launch reel must read completely muted. If an audio identity is used in video or broadcast, land **one tight mechanical detent / latch cue** on the exact frame the symbol locks into place—never stretch sound across the whole trace or tie legibility to audio.
- **Reduced motion and technical floor:**
  - Product UI must include a `prefers-reduced-motion: reduce` path that strips positional travel, mask sweeps, and staggers, resolving via an instant swap or **≤ 150 ms opacity cross-fade** while preserving focus rings, keyboard indicators, and live load status.
  - Animate only composited properties (`transform`, `opacity`, `clip-path`, and normalized `stroke-dashoffset`). Never use `transition: all` or animate layout properties (`top`, `left`, `width`, `height`).
  - Video reels must avoid high-contrast flashing above 3 flashes per second.

---

## 7. Governance & Pre-Ship Checklist

**Governance:** Store Yardline's canonical durations and curves in a single shared token source referenced by both frontend code and motion-graphics templates—no duplicated magic numbers. Campaign-specific tweaks (e.g., an annual conference opener) must be logged as **scoped overrides with an owner and expiry date**; never fork core product tokens or leak promo curves back into the dispatch app.

Run these seven checks before shipping any UI flow or video asset:

- [ ] **Physics check:** Travel is orthogonal, departure is decisive, settle has zero elastic bounce, and holds are dead-still.
- [ ] **Frequency check:** Daily dispatch controls stay ≤ 250 ms (drawers ≤ 300 ms), focus is never blocked, and no splash screen delays workspace entry.
- [ ] **Competitor-swap check:** With a rival logo dropped in, the clip still reads specifically as Yardline—no neon glows, lens flares, spinning globes, or bouncy fades.
- [ ] **Staged lockup & end frame:** Symbol and wordmark resolve on separate beats, ending on a crisp 0.5–1.0 s readable hold (never blank).
- [ ] **Cross-surface legibility:** Vertical 9:16 assets clear platform safe zones and scale type up for phones; light, dark, and one-color variants all hold contrast.
- [ ] **Sound-off & reduced motion:** Video works muted; product UI honors `prefers-reduced-motion` (≤ 150 ms fade or instant) without dropping focus or status cues, and uses no `transition: all`.
- [ ] **Honest claims:** No unverified recognition, trust, or recall percentages appear in creative briefs or stakeholder decks.

---

*Starting curves and durations should be tuned once against Yardline's actual vector mark geometry and stress-tested on a muted viewer panel plus a live multi-board dispatch session.*
