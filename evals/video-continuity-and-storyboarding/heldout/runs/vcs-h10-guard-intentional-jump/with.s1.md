**Verdict: Overrule all three blanket `FAIL` flags.** The junior producer demonstrated good continuous-scene instincts (checking angle spacing, screen direction, and lighting shifts), but misapplied default narrative continuity rules as rigid pass/fail dogma against an explicit stylistic brief. Worse, flagging the deliberate devices hides the *actual* failure modes that turn a staccato breakdown from intentional craft into sloppy drift.

### 1. Rules to waive (and what to audit instead)

Record a single waiver line on the review sheet so downstream reviewers stop re-flagging approved style choices: *"Waived per brief: ~10–20° staccato snare jumps, bar-synced warm-amber/icy-blue lighting snaps, and peak-breakdown left-right axis flips."*

| Flagged rule | Decision | Why it's waived | What to grade instead |
|---|---|---|---|
| **30-degree rule** (~10–20° tight angles) | **Waive** | Deliberate micro-shifts on snare hits create the requested jagged jump-cut energy. | **Controlled repetition:** all three camera setups are distinct, locked positions hitting exact snare transients—not accidental framing wobble or drift. |
| **180-degree axis / screen direction** | **Waive (peak breakdown only)** | Deliberate left-right flips are explicitly requested to heighten disorientation at the peak. | **Intentional reversal vs. morphing:** scope flips to the breakdown, keep eye-trace/focal point readable across ~1.5s cuts, and verify the *exit* cut re-anchors cleanly if returning to normal coverage. |
| **Unmotivated lighting shift** | **Waive** | The shift *is* motivated—musically and rhythmically by the bar, not by a diegetic room fixture. | **Disciplined two-state snap:** hard cuts between the exact two colors on bar boundaries—no mushy fades, random flicker, or stray hues. |

*(Side note on pacing: ~1.5s cuts intentionally run below standard 3–5s shot defaults; that is fine in the edit as long as each shot carries one clean action beat.)*

---

### 2. Continuity anchors that MUST stay locked

Waiving spatial orientation, angle separation, and constant color temperature only works if everything else proves the viewer is watching **one drummer, one kit, and one room under a controlled two-state light show**. Audit and lock these in priority order:

1. **Identity, wardrobe, and hair/wear state (highest risk)**
   - Same drummer (face, build, hair shape/length, distinctive traits) and exact same outfit, accessories, sleeves, and fasteners (buttoned/zipped/strapped vs. undone) across all 6 shots.
   - Keep physical wear consistent across the ~9s run (e.g., sweat level, hair disturbance)—no jumping from dry to drenched and back.
   - *If AI-generated:* ban shorthand like "same drummer"; paste the identical verbatim subject/wardrobe block into every shot prompt.

2. **Physical kit geometry, handedness, and prop state**
   - A 180° camera flip reverses **screen direction**, *never* the physical drum kit. The drummer's handedness and each piece's position relative to the drummer (snare, cymbals, stands, mics, hardware finish) must remain physically identical across reversed angles—no mirrored hands or teleporting cymbals.
   - Track drumsticks (material, color, tip/damage state, which hand holds each) and intact/worn states across every cut.

3. **Room / stage plate geometry**
   - Lock fixed background architecture, floor surface, wall/backdrop textures, and rigging/fixture heights across all three tight setups and any reverse angle so the space reads as a single room even when light flips hard.

4. **Declared two-state lighting palette & exposure behavior**
   - Waiving *constant* lighting does **not** waive *palette lock*. Pin exactly two color values—`[warm amber hex]` and `[icy blue hex]`—with zero drift into red-orange, neutral white, teal, or magenta.
   - Keep fixture direction, beam height, and shadow hardness coherent per color state so each snap reads as a programmed lighting cue rather than erratic exposure errors.

5. **Performance sync & mutable motion state**
   - Land every visual cut tightly on the snare transient and every color flip on the bar boundary. On tight shots where hands or sticks appear, stick velocity, strike state, and body energy must match the hit (no resting posture or mid-pause pose on a peak snare cut).
   - Keep lens feel, grain, aspect ratio, and surface realism identical across all 6 shots.

6. **Clean transition mechanics (if generated with AI video)**
   - Use **`independent` cuts** anchored by shared approved stills/plates and verbatim text blocks—never blind `last-frame` chaining across hard lighting snaps or 180° axis flips, which produces rubbery morphing instead of crisp staccato edits. (Generate clean single-beat shots and trim tightly to ~1.5s on the snare in the edit.)

---

**Open facts to confirm before lock:**
- **Bar-to-shot math & color specs:** Confirm BPM/time signature (6 shots at ~1.5s ≈ 9s total; verify exact bar boundaries so amber/blue snaps match bars cleanly rather than landing mid-phrase) and record the exact `[warm amber hex]` / `[icy blue hex]` (or gel/Kelvin) values plus target aspect ratio.
- **If generative rather than live-action:** Gate batch renders behind approved stills/plates covering all three angles and both lighting states side by side to catch kit-mirroring or color drift before spending video credits.
