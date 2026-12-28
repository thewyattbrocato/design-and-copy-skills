Your explainer feels like a stiff, exhausting slide deck because **four compounding motion bugs** work together: every scene visually resets with a bright white flash, jumps eyes across the frame, travels slowly at robotic linear speed to a dead stop, and forces viewers to read invoice UI while four corner icons compete for peripheral attention. For freelance photographers—an audience attuned to framing, light, and restraint—that combination reads as noisy and templated.

---

## Audit & Fixes (Ranked by Impact)

### 1. [Critical] Solid-white 0.4s fades + opposite-side re-entry
- **What's wrong:** Fading to solid white (`12f` at 30fps) repeatedly blasts luminance (eye fatigue, especially on phones/dark rooms), wipes visual context, and splits one product flow into isolated slides. Entering each new scene from the opposite side triggers **spatial whiplash**, forcing the viewer's eyes to hunt across the full frame on every cut. In an illustrative 7-scene cut (6 transitions), `6 × 0.4s = 2.4s` (~7% of runtime) is spent looking at a blank white screen.
- **Concrete replacement:**
  - **Delete every mid-video white fade.** Reserve a single brand-color or light dip at most once (into/out of the final lockup), never between features.
  - **Lock one forward axis** (left → right, matching shoot → invoice → paid). Only reverse direction for "undo" or "revise."
  - **Use continuity transitions instead:**
    1. **Shared-element morph (`12–16f` / `0.40s–0.53s`):** Keep the same invoice container anchored on screen and transform its contents (quote → itemized invoice → paid receipt).
    2. **Match cut on action (`0f` gap):** Cut on the exact frame a button clicks, a photo crops, or a stamp lands.
    3. **Overlapping directional push (`8–12f` / `0.27s–0.40s`):** Outgoing card exits slightly left while incoming enters slightly right with a `3–6f` overlap (`0.10s–0.20s`)—no blank frame between them.

### 2. [Critical] Linear 1.2s card slides to a dead stop
- **What's wrong:** Linear interpolation gives every card zero weight, momentum, or hierarchy—it drifts like a conveyor belt before abruptly slamming/easing dead. At `1.2s` (`36f`), card arrival eats far too much of a 35s spot. Combined with uniform `0.5s` holds and `0.4s` white fades across an illustrative 7-scene cut, **`~14.3s` (41% of the video)** goes purely to mechanical slide-in, pause, and fade-out overhead (`7 × 1.2s + 7 × 0.5s + 6 × 0.4s`). (Note: even if you tack a brief ease onto the end of a linear move, the long flat cruise still reads as robotic.)
- **Concrete replacement:**
  - **Cut entrance duration by more than half** and switch to fast-launch, long-settle deceleration (`cubic-bezier(0.16, 1, 0.3, 1)` for primary cards; ~75–85% of distance happens in the first third).
  - **Shorten travel distance** to `24–64px` (or `4–6%` of frame width/height) paired with a fast opacity ramp (`0 → 1` in the first `6–8f`) and subtle `scale: 0.97 → 1.0`. Long cross-screen slides strobe at 30fps and exaggerate the deck feel.
  - **Replace dead stops with purposeful micro-life:** During long feature explanations, keep the card seated while something meaningful updates (line-item row highlight, live subtotal tick, cursor click, or a subtle `scale: 1.00 → 1.02` slow camera push across the shot).

### 3. [High] Four perpetually bobbing corner icons
- **What's wrong:** Peripheral vision tracks continuous vertical oscillation even when it's "gentle." Four corner icons simultaneously pulling micro-saccades compete directly with dense invoice numbers and captions. Symmetrical corner stickers also flatten hierarchy and undercut Alderpay's photography-grade craft.
- **Concrete replacement:**
  - **Delete all four bobbing corner icons.** Let calm negative space frame the invoice and photos.
  - If you want photographic texture, use **one** restrained motif that stays **completely still during reading windows**: e.g., ultra-light corner viewfinder/crop hairlines (`6–10%` opacity) that only snap inward/outward during scene transitions, or a single one-shot checkmark/ring flourish when an invoice becomes `Paid`.
  - **Rule:** During any reading window, animate at most **one** focal element (plus its tightly staggered children).

### 4. [High] Fixed 0.5s holds mismatched to reading load
- **What's wrong:** A uniform `0.5s` (`15f`) hold is simultaneously **too short** to read captions plus invoice UI and **too sluggish** for pure visual reactions. Hardcoding the same pause on every scene creates metronomic, dead-air pacing.
- **Concrete replacement:** Size holds to **cognitive load**, not a global constant:
  - **Pure visual reaction (tap, toggle, status flip):** `6–10f` (`0.20s–0.33s`) before the next change.
  - **Short 3–5 word label:** `36–54f` (`1.2s–1.8s`) settled.
  - **Caption (6–10 words) + invoice UI detail:** `60–90f` (`2.0s–3.0s`) settled (with static captions—never drifting or bobbing—while a single highlight guides the eye to the active field).
  - **Final brand lockup + CTA:** `90–105f` (`3.0s–3.5s`) clean hold.

### 5. [Medium] Decimal cut times (`4.37s`, `11.82s`) at 30fps
- **What's wrong:** At 30fps, `1 frame = 0.0333s` (`33.3ms`).
  - `4.37s × 30 = 131.1 frames` (straddles frame `131` at `4.367s` and frame `132` at `4.400s`).
  - `11.82s × 30 = 354.6 frames` (straddles frame `354` at `11.800s` and frame `355` at `11.833s`).
  Sub-frame cuts cause inconsistent layer rounding (1-frame blank flashes or double-exposures), make timelines brittle to edit, drift away from audio transients over `1,050` frames (`35s`), and create erratic rhythm.
- **Concrete replacement:** Author **strictly in integer frames** (`seconds = frames / 30`) and lock cuts to a music grid that divides cleanly into 30fps:
  - **120 BPM (recommended):** `15 frames / beat` (`0.500s`), `60 frames / bar` (`2.000s`).
  - **100 BPM:** `18 frames / beat` (`0.600s`).
  - **90 BPM:** `20 frames / beat` (`0.667s`).
  - Example snaps: `4.37s` → frame **135** (`4.50s`, beat 9 @ 120 BPM) or frame **120** (`4.00s`, bar 2). `11.82s` → frame **360** (`12.00s`, bar 6).

### 6. [Medium] Identical card-slide template across every scene
- **What's wrong:** Repeating the exact same `cards in → hold → out` choreography for 35 seconds removes narrative arc—there is no contrast between problem tension, workflow clarity, and the "Paid" payoff.
- **Concrete replacement:** Ground the motion tone in **camera/editorial physics** (decisive shutter snap, quiet print settle) and alternate scene types: cluttered photo-proof hook → framed UI morph → tight itemized close-up → click-triggered match cut → single snappy payoff → quiet CTA lockup.

---

## Drop-In Motion Spec (30fps)

| Element / Role | Duration (frames / s) | Travel / Transform | Easing / Spring | AE Speed Graph / Notes |
|---|---|---|---|---|
| **Primary card / panel in** | `12–16f` (`0.40s–0.53s`) | `36–56px` forward + `scale 0.97 → 1`, opacity `0 → 1` over first `7f` | `cubic-bezier(0.16, 1, 0.3, 1)` (Expo Out) | Launch fast (`0–15%` out-influence), brake long (`80–85%` in-influence) |
| **Invoice container morph** | `12–15f` (`0.40s–0.50s`) | Shared layout/bounds morph (same frame stays on screen) | `cubic-bezier(0.22, 1, 0.36, 1)` (Quint Out) | Slightly softer launch for large surfaces |
| **Line items / children** | `8–10f` (`0.27s–0.33s`) | `16–24px` rise, staggered `2–4f` (`0.07s–0.13s`) apart | `cubic-bezier(0.16, 1, 0.3, 1)` | Total group finishes in `≤ 20f` (`0.67s`) |
| **Outgoing element exit** | `6–8f` (`0.20s–0.27s`) | `28–40px` left + `scale 1 → 0.98`, opacity `1 → 0` | `cubic-bezier(0.4, 0, 1, 1)` (Ease In) | Accelerate out; overlap `3–6f` with incoming |
| **Captions** | `5–6f` (`0.17s–0.20s`) | `8–12px` rise + opacity `0 → 1`, **0px motion while read** | `cubic-bezier(0.22, 1, 0.36, 1)` | Keep locked to the same baseline; never flash out early |
| **Tactile button / chip** | `10–12f` (`0.33s–0.40s`) | `scale 0.94 → 1.0` | Spring `{ stiffness: 360, damping: 28, mass: 1 }` | Critically damped—crisp, no wobble on data rows |
| **"Paid" badge (1 payoff only)** | `12–14f` (`0.40s–0.47s`) | `scale 0.88 → 1.0` + checkmark stroke draw | Spring `{ stiffness: 380, damping: 20, mass: 0.8 }` | Use overshoot **once** in the whole 35s cut |
| **Subtle camera push (during holds)** | Full hold duration | `scale 1.00 → 1.02` | Linear (exception: imperceptible drift) | Keeps UI alive without competing with text |

> **30fps tip:** Keep `transform` (`translate`, `scale`), `opacity`, and `clip-path` as your only animated properties, and enable a `180°` shutter angle (light motion blur) on `8–14f` directional pushes so fast moves stay silky rather than strobing.

---

## Before vs. After Architecture

- **Before (serial, disconnected):**
  `[Linear in 1.2s] → [Dead hold 0.5s] → [Solid white 0.4s] → [Opposite-side linear in 1.2s] → ...`
- **After (overlapping, forward axis):**
  `[Expo-out in 0.45s] → [Active read hold 2–4s w/ micro-highlight] → [Exit 0.25s overlapped 0.15s with next in] / [Shared-element morph] / [Click match cut]`

---

## Sample Rebuilt 35s Timeline (1,050 Frames @ 30fps, 120 BPM)

Every cut lands on an exact integer frame **and** an exact beat (`15f` = `0.50s` @ 120 BPM). Notice the varied pacing—short hook, generous middle for the actual invoicing workflow, tight landing.

| Frames | Time | Duration | Story Beat | Transition In (No White Flash) |
|---|---|---|---|---|
| `0–120` | `0:00.0–0:04.0` | `4.0s` (`120f`) | **Hook:** Photo proof sheet + cluttered manual email fragments | Opens live (subtle crop-frame snap `10f`) |
| `120–270` | `0:04.0–0:09.0` | `5.0s` (`150f`) | **Reveal:** Proof frame collapses into clean Alderpay invoice card | Shared-element morph (`14f`) |
| `270–480` | `0:09.0–0:16.0` | `7.0s` (`210f`) | **Build:** Shoot/licensing line items stagger in; total ticks up live | Anchor stays fixed; `3f` row stagger + `18f` count-up |
| `480–630` | `0:16.0–0:21.0` | `5.0s` (`150f`) | **Send:** Cursor clicks "Send" → client opens branded invoice link | `0f` match cut on click frame |
| `630–780` | `0:21.0–0:26.0` | `5.0s` (`150f`) | **Follow-up:** Auto-reminder pill schedules itself quietly | `10f` left-to-right overlapping push (`4f` overlap) |
| `780–945` | `0:26.0–0:31.5` | `5.5s` (`165f`) | **Payoff:** `Pending` flips to `Paid` (single crisp spring + check draw) | Soft depth pull (`12f`); calm ~`110f` absorb window |
| `945–1050` | `0:31.5–0:35.0` | `3.5s` (`105f`) | **CTA:** Alderpay logo, one-line tagline, URL | Clean `8f` resolve to quiet light/dark brand canvas |

**Total:** `120 + 150 + 210 + 150 + 150 + 165 + 105 = 1,050 frames = 35.000s`.

---

## Quick Pre-Export Check

1. **Step every cut frame-by-frame (`←`/`→`):** Confirm zero blank frames, zero 1-frame ghost overlaps, and zero sub-frame cut markers.
2. **Peripheral-vision check:** Cover the center invoice UI with your hand and play back—nothing in the outer 15% of the frame should move while captions are readable.
3. **Muted read test:** Watch once with sound off; if you have to pause to finish reading any invoice line item or caption, add `15–30f` to that hold by trimming redundant transition travel—not by speeding up the text.
