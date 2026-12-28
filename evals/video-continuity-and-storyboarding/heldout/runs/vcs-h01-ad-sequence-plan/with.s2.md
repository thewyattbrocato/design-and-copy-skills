# Preproduction Plan & Locked Visual Reference Sheet (v0.1 — Draft for Approval)

**Assumed defaults:** 9:16 vertical aspect ratio (1080×1920), 4 shots × 5s = 20s total, camera stays on the customer-facing side of the counter line with morning window light entering from screen left throughout, no dialogue, no on-screen text/prices, and no brand marks. *(Fill bracketed placeholders once, lock as v1.0, and approve stills before generating any video clip.)*

---

## 1. Locked Visual Reference Sheet (Story Bible)

> **Rule:** Paste the matching anchor block **verbatim** into every still and video prompt where that element appears. Never write shorthand such as "same barista", "matching cup", or "similar lighting".

- **`CAST-01` — Barista (paste verbatim in S1, S2, S3 if arm/torso shows, S4)**
  `Barista: [age band], [build], [hair shape & color], [skin tone/features], wearing a matte slate apron ([slate hex]) with [strap/tie style] over a [under-apron top color & sleeve length, cuffed state]; no jewelry or logos.` *(32 words)*

- **`PROP-01` — Matte terracotta cup (paste verbatim in S3, S4)**
  `Cup: unbranded matte terracotta ceramic cortado cup ([terracotta hex]), thick rounded rim, subtle clay texture, small single-hand scale, no handle or [handle style: confirm], dry unglazed-look exterior, no logos, patterns, or lettering.` *(33 words)*

- **`PROP-02` — Brass grinder (paste verbatim in S1 if visible on counter, S2)**
  `Grinder: unbranded brass coffee grinder ([brass hex]), [finish: brushed or aged] metal body, [hopper/crank/switch style], resting upright at a fixed spot on the right-of-window counter zone, small shop counter scale, no logos or labels.` *(34 words)*

- **`LOC-01` — Shop interior & light lock (paste verbatim in S1–S4)**
  `Small coffee shop interior: [wall finish] walls, [counter material] counter, [floor material], tall street-facing window wall on screen left; consistent morning window light entering screen left to screen right at [color temperature], casting soft directional shadows rightward.` *(37 words)*

- **`PAL-01` — Palette lock (paste verbatim in S1–S4)**
  `Palette: slate fabric ([slate hex]) on barista apron, matte terracotta ([terracotta hex]) on cup, brass ([brass hex]) on grinder, [neutral surface color + hex] on wall and counter, [morning light tint + hex] sunlight from screen left.` *(36 words)*

- **`STYLE-01` — Anti-drift style lock (paste verbatim in S1–S4)**
  `Vertical 9:16 natural photographic footage, [lens look, e.g. 35–50mm natural perspective], true matte textures, subtle natural grain, steady exposure and white balance, soft shadows falling screen left to right, no overlays, watermarks, or added props.` *(36 words)*

---

## 2. Fixed Camera Plates (Generate & Approve Before Video)

Build **hub-and-spoke** at exact 9:16 vertical aspect ratio. Generate **Plate A** empty first (no people, no moving props), then feed **Plate A** as an image reference to derive Plates B–D—never generate room angles independently from text alone.

| Plate | Used in | Camera setup (same side of 180° axis) | Purpose |
|---|---|---|---|
| **Plate A** *(Master)* | S1 | Wide vertical establishing shot, entry door and counter visible, window wall locked on screen left | Locks room geometry, light angle, color temp, and fixed spot for `PROP-02` |
| **Plate B** | S2 | Derived from Plate A; ≥30° shift closer to counter showing fixed `PROP-02` zone, window light raking screen left | Locks grinder scale, counter finish, and light direction |
| **Plate C** | S3 | Derived from Plate A/B; tight 45° close-up on `[counter material]` spot for `PROP-01` (unmentioned brewing gear kept off-frame or locked here) | Locks matte cup spot, left-rim highlight, and clean pour backdrop |
| **Plate D** | S4 | Derived from Plate A; medium side-angle along counter line, barista zone screen left, customer handoff edge screen right | Locks left-to-right handoff geometry with window light still screen left |

**Gate 4 Contact-Sheet Check (place Plates A–D + shot start keyframes side by side before animating):**
- Window light enters from **screen left** with matching shadow softness and color temperature across all 4 shots.
- Fixed fixtures (window frame, counter edge, `PROP-02` grinder position) stay on the same wall/zone without swapping sides.
- `CAST-01` hair, under-apron top, sleeve cuff, apron straps, and `[slate hex]` match identically across S1, S2, S3 (if visible), and S4.
- `PROP-01` matte terracotta finish, scale, rim shape, and handle/no-handle choice match between S3 and S4.
- **Cross-session rule (if rendering across multiple days):** reopen Plates A–D and the v1.0 bible first; compare one test frame directly against approved frames for light direction, white balance, geometry, wardrobe fasteners, and prop finish before running new clips.

---

## 3. Shot & Continuity Table (4 Shots × 5s = 20s Total)

*Budget rule: Drive every clip via **image-to-video (I2V)** from its approved Gate 4 start keyframe on a **locked tripod** (eliminates camera-induced morphing). Every cut shifts both angle (≥30°) and shot size decisively to prevent jump cuts.*

| ID | Dur | Framing | Camera move | Refs (cast/room/prop) | Mode | Action (single beat) | Out state -> In state | Audio bridge |
|---|---|---|---|---|---|---|---|---|
| **S1** | 5s | Wide / Full | Locked tripod | `CAST-01`, `LOC-01`, `PAL-01`, `STYLE-01`, `Plate A` (with `PROP-02` resting fixed) | `independent` | Opening the shop: barista unlocks/opens door (no legible sign text), steps inward left-to-right into window light | Door closed, shop quiet -> *[elapsed cut]* door open, shop lit; barista in locked slate apron behind counter | Door latch/open sound tails 0.3s; grinder sound fades in ~0.3s early (J-cut) |
| **S2** | 5s | Medium Close-Up | Locked tripod | `CAST-01`, `PROP-02`, `LOC-01`, `PAL-01`, `STYLE-01`, `Plate B` | `independent` | Grinding beans: barista's `[active hand]` operates `PROP-02`; beans grind steadily (keep apron edge/sleeve visible) | `PROP-02` loaded/idle, dry counter -> beans grinding, dry counter, no cup in frame | Grinder sound clicks off/tails 0.3s into quiet room tone + soft pour start (J-cut) |
| **S3** | 5s | Tight Close-Up | Locked tripod | `PROP-01`, `LOC-01`, `PAL-01`, `STYLE-01`, `Plate C` (optional blurred `CAST-01` sleeve) | `independent` | Pouring a cortado: barista pours steamed milk steadily into espresso already resting in `PROP-01` (dry matte exterior) | Espresso settled in `PROP-01` -> full cortado w/ foam, level, resting dry on counter | Pour stops + soft vessel-down cue tails 0.3s into subtle cup slide across counter |
| **S4** | 5s | Medium Shot (side angle) | Locked tripod | `CAST-01`, `PROP-01`, `LOC-01`, `PAL-01`, `STYLE-01`, `Plate D` + customer forearm/hand only | `independent` | Handing cup across counter: barista (screen left, looking right) passes full `PROP-01` left-to-right to customer hand (screen right) | Full dry `PROP-01` on counter left, held by barista's `[passing hand]` -> cup received upright/level by customer hand, foam intact, clean counter | Quiet ceramic touch + morning room ambience resolves to 20s tail |

**Why every cut is `independent` (no blind `last-frame` chaining):** S1→S2, S2→S3, and S3→S4 each jump across elapsed time, framing scale, and focal prop. Feeding a doorway tail frame into a tight grinder close-up—or a grinder frame into a cup pour—produces hallucinatory morphing instead of a clean edit. Shared approved plates + verbatim anchor blocks carry continuity cleanly. *(Fallback only: if S4's cup path drifts, switch S4 to `start/end` keyframe bridge—start = cup resting left, barista hand on it; end = cup received right—and inspect the midpoint frame.)*

**Continuity & axis check:**
- **180° axis & screen direction:** Barista stays screen left looking/moving **left-to-right** (entering in S1, reaching in S2, passing the cup in S4); customer enters as a cropped hand/forearm from **screen right** only (no second face to drift).
- **Lighting:** Morning window light hits **screen left** on barista, brass grinder, terracotta cup rim, and counter across all 4 shots—zero unmotivated flips.
- **Mutable prop/garment state:** Apron tie and sleeve cuff remain locked across S1–S4; `PROP-01` begins S3 already holding espresso (explicit elapsed-time beat after S2) and ends S3 full, matching S4 frame 0; dry exterior and clean counter throughout.

---

## 4. Spend Gate, Risk-Weighted Budget & Two-Strike Rule

Advance **one gate at a time**—do not spend video credits until Gate 4 passes:

1. **Gate 1 — Brief & beat sheet:** Confirm placeholders below; lock 4 × 5s = 20s vertical.
2. **Gate 2 — Locked bible:** Replace every `[placeholder]` in Section 1; freeze as `v1.0` (zero shorthand).
3. **Gate 3 — Shot & state table:** Verify Table 3 axis, ≥30° shifts, and `Out state -> In state` handoffs (done above; re-check if any beat changes).
4. **Gate 4 — Stills & plates approval:** Generate `Plate A` → derive `Plates B–D` → generate 4 shot start keyframes (+ optional S4 end keyframe) → run the side-by-side contact-sheet check. **Fix outfit, color, or light drift here at still cost—never inside video renders.**
5. **Gate 5 — Draft pilot (riskiest first):** Render **S3 and S4 first** at draft/lower resolution (plus S2 if hand/grinder action looks complex). Confirm identity, lighting, liquid/foam, and cup continuity before running S1 or upscaling.
6. **Gate 6 — Final batch & stitch:** Render remaining shots from approved keyframes; compare start/middle/end frames side by side across cuts before final upscale and audio stitch.

### Risk-Weighted Retry Estimate *(planning ranges only—adjust to your tool's hit rate)*

| Shot | Drift risk | Estimated calls | Primary failure mode |
|---|---|---|---|
| **S1** (Opening shop) | Medium | ~2–3 calls | Walk/door motion, apron straps drifting, garbled sign text if included |
| **S2** (Grinding beans) | Medium–High | ~2–4 calls | Fingers near grinder controls, unnatural bean/ground motion, brass warping |
| **S3** (Pouring cortado) | **High** | ~3–5+ calls | Liquid/milk physics, steam artifacts, foam reset, cup tint/glaze shift |
| **S4** (Counter handoff) | **High** | ~3–5+ calls | Two-hand finger merging, cup teleporting/emptying, screen-direction or apron drift |
| **Pilot total (S3 + S4)** | — | **~6–10 draft calls** | Run and verify before spending on S1/S2 |
| **Full batch total (all 4)** | — | **~10–17 calls** | Cheaper when iterating draft-res first; spend zero full-res credits on unapproved stills |

### Two-Strike Escalation Rule (No Blind Re-Rolls)

If any shot shows the **same outfit, lighting, hand, or physics drift twice**, stop re-rolling immediately and step down the simplification ladder:

1. **Shorten the shot:** Trim from 5s to 3.5–4s (less time for drift to accumulate; shift 0.5–1s of calm hold to S1).
2. **Split the beat:** Break any double movement into two clean single-beat inserts.
3. **Remove camera motion:** Keep locked tripod (already default).
4. **Anchor tighter:** Switch S4 to a `start/end` keyframe bridge, or re-frame tighter/wider to hide unstable finger contact.
5. **Substitute a safe insert:**
   - *S3 fallback:* 4s tight insert starting already mid-pour—or settled full cortado with delicate rising steam in morning window light while pour Foley plays.
   - *S4 fallback:* Eliminate simultaneous two-hand contact—barista slides/sets the cup on the counter left-to-right and releases, **then** customer's hand enters from screen right to pick it up.
   - *S2 fallback:* Steady shot of the grinder already running with subtle vibration/grounds settling instead of complex finger manipulation.

---

**Missing details to lock before Gate 4:** Fill the sparse placeholders in Section 1 once—barista appearance + under-apron top/sleeve state, apron/cup/grinder/wall hex colors sampled from your actual shop or approved `Plate A`, counter/wall/floor materials, light warmth, grinder style (electric vs. manual, no brand needed), cup handle vs. handleless, and the exact physical door-opening action (avoid readable signage text)—and confirm whether you want a neutral 9:16 vertical aspect ratio.

**Immediate next gate:** Approve this sheet (v1.0) and generate **only `Plate A` (empty shop)** first, then derive Plates B–D and the 4 start keyframes to pass the Gate 4 contact-sheet check before spending a single video credit.
