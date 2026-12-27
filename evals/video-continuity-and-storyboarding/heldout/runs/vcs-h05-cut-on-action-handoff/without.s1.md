### Cut-Handoff Specification: Shot 2 → Shot 3

**Working coordinate system** (bench-relative, used across both prompts):
- **180° Axis of Action:** Straight down the centerline of the walnut board, running **left → right (L→R)** along the plane’s travel path.
- **Camera side:** Both cameras stay strictly on the **near side** of the board (no axis crossing).
- **Assumed timing baseline:** 24 fps (**72 frames per 3s clip**). Treat timestamps as the trimmed editorial window; discard any AI ease-in/ease-out tails if present.

```text
   OVERCAST NORTH SKYLIGHT (wide, diffused, high above-left)
         ↘        ↘
  [Tail / 0%] ═══════════════════╤══════════════► [Nose / 100%]   ← 180° board axis
                     cut point ~55% (L → R travel)

                            ╲            ╱
                         Shot 2 Cam   Shot 3 Cam
                       (MS, ~25° up,  (tight CU, ~3–5° up /
                        ~5–10° right   bench height, ~40–45°
                        of broadside)  right of broadside)
```

---

### 1. Outgoing End State — Shot 2 (3s, Medium Shot)
*Target trim-out point: **~2.7–3.0s** (cut **mid-stroke**, never at rest or decelerating).*

- **Plane position & travel:** Brass hand plane is **~55% along the visible walnut board**, oriented strictly **L→R**, sole flat and dead-level against the wood. Toe points slightly downstream (right); heel sits near center-left.
- **Velocity & energy:** Steady, controlled forward push (~0.15–0.20 m/s in world space) with **no pause, lift, or slowing** into the final frame. Slight 180° shutter motion blur (~1/48s) on the leading edge of the brass toe and woodworker’s forearms.
- **Hands & posture:** Woodworker’s torso leans gently forward from the hips; **left hand cupped on the front knob (leading), right hand wrapped around the rear tote (driving)**, forearms parallel to the board surface.
- **Shaving / sawdust state at the blade:** Transition state (critical so Shot 3 doesn't look like a material swap) — **not** loose powdery sawdust alone. A **tight, damp-fresh walnut curl cluster** (~5–7 cm high) is actively feeding up and back out of the brass throat, surrounded by a few **fine loose dust flecks and 1–2 tiny broken curls** scattered on the freshly planed track behind the mouth.
- **Board surface split:** Clearly visible transition directly at the blade line — **slightly richer, satin-sheened freshly planed walnut** extending left behind the heel; **slightly duller, matte, lightly dusty walnut** extending right ahead of the toe.
- **Wardrobe in frame:** Matte **dark charcoal-slate canvas apron** spans the upper-center/background mid-ground; **unbleached oatmeal rolled linen sleeves** stop evenly at **mid-forearm** (soft natural creases, light dust dusting on knuckles/wrists).
- **Lighting at exit:** Broad, cool-neutral overcast north skylight (**~5600K–6000K**) from **above-left** creates a soft elongated highlight along the plane’s upper-left brass bevel/cheek and upper linen forearms, with soft-edged shadows falling gently **down and screen-right**.

---

### 2. Incoming Start State — Shot 3 (3s, Tight Bench-Height Close-Up)
*Target trim-in point: **0.0s** (clip opens **already moving**, never on an empty board or from stillness).*

- **Plane position & travel:** Opens **already mid-stroke at ~55% board progress** (or **2–3 frames overlapping back** on the exact same push to absorb the large scale jump smoothly). Plane enters frame **left-of-center** — throat/blade anchored around **~30%–35% from the left edge**, heel near or just grazing frame-left, sole flat on the walnut, traveling **L→R** on a shallow diagonal toward lower-right.
- **Velocity & full 3s arc:** Identical **~0.15–0.20 m/s world speed** (looks noticeably brisker on screen purely because of the tighter focal length — **do not** generate slow-motion macro drift). Glides steadily past the focal plane at **~1.2–1.6s** and clears toward **frame-right (~85%–100% exit)** by **~2.7–3.0s**.
- **Hands & crop:** Tight bench-height crop shows the **front-knob left hand** and **rear-tote right hand** entering at frame margins/lower-upper edges (same grip, same orientation), plus only the **soft, out-of-focus dark canvas apron mass** reading behind the forearms and upper background edge.
- **Shaving / sawdust continuation:** Frame 1 carries the **exact active walnut curl** emerging upward from the throat at ~5–7 cm height, plus the **sparse fine dust flecks** along the board. Over the next ~1.5–2.5s, that ribbon unspools continuously into **longer, translucent paper-thin walnut curls** spilling gracefully upward and over the rear edge of the mouth.
- **Board surface split:** Exact same track boundary at frame 1 — **freshly sheened, cleaner walnut ribbon trail** trailing off left behind the sole; **slightly matte, dusty rough grain** visible ahead toward frame-right.
- **Lighting at entry:** Same **above-left diffused overcast north skylight** (**~5600K–6000K**), now skimming slightly more across the **translucent curved edges of the fresh shavings** (soft rim luminance) and grazing the walnut pore relief, while keeping the **brass cheek highlight on the upper-left bevel** and **soft shadow falloff down-right**. No added warmth, hard sun flare, or auto-contrast macro punch.

---

### 3. Framing & Axis Shift

| Parameter | Shot 2 (Outgoing) | Shot 3 (Incoming) | Delta / Why It Cuts Cleanly |
| :--- | :--- | :--- | :--- |
| **Shot scale** | Medium shot (~1.2–1.5 m wide field) | Tight close-up (~0.45–0.55 m wide field) | ~2.5–3× scale jump — clear editorial intent, avoids a "bad punch-in" look |
| **Horizontal angle (yaw)** | **~5°–10° downstream** of broadside (near side) | **~40°–45° downstream** of broadside (near side) | **~35° shift** — clears the 30° rule while staying on the near side of the 180° line (strict **L→R** preserved) |
| **Vertical angle (pitch)** | **~25° downward** onto bench & board | **~3°–5° above bench** (bench-height grazing) | **~20°–22° drop** — shifts context from craftsman effort to tactile blade/shaving glide |
| **Lens feel / DoF** | ~35–50mm equiv., moderate DoF (apron + bench legible) | ~85mm equiv., shallow DoF (sharp on blade throat & curling edge; apron & foreground edge soft) | Natural telephoto compression keeps plane motion crisp and "gliding past" |
| **Camera motion** | Locked tripod (or ultra-subtle L→R drift matching stroke) | Locked bench-height tripod (no sudden handheld shake) | Stability mismatch won't jar the eye across the cut |

---

### 4. Shared Anchor Cues (Cross-Clip Continuity Checklist)

- **Hero tool (Brass Hand Plane):** Same **~24 cm smoothing-plane silhouette** — satin-patinated warm brass cheeks and lever cap with light micro-wear (no chrome, logos, or wood-bodied block-plane morphs), **matching dark walnut front knob and rear tote**, steel blade bevel.
- **Grip & anatomy:** Left hand on front knob (leading), right hand on rear tote (pushing); consistent thumb/knuckle geometry, faint wood dust on skin — **never mirrored**.
- **Wardrobe anchors:**
  - **Apron:** Heavy matte **dark charcoal-slate canvas** (avoid glossy vinyl/leather drift). Primary mid-ground mass in Shot 2; soft out-of-focus dark anchor plane in Shot 3’s background.
  - **Sleeves:** **Unbleached oatmeal linen**, rolled evenly to **mid-forearm** with consistent soft folds and grain (no optical white, no cotton dress cuffs, no bare upper-arm shift).
- **Walnut board & debris:** Longitudinal **straight-to-wavy chocolate-brown American black walnut** (no sudden pale sapwood streak). Preserve the **matte/dusty ahead vs. freshly-sheened behind** track split at the blade and **1–2 stray tiny curls + sparse fine dust flecks** already resting on the bench/board so Shot 3 doesn't look "wiped clean."
- **Workbench context:** Same worn mid-tone matte hardwood bench edge running horizontally behind/beneath the board, parallel to the `L→R` travel line.
- **Light, color & texture:**
  - Diffused **5600K–6000K overcast north skylight**, strictly **above-left** in both frames — brass specular on upper-left bevels, shadow falloff toward down-right.
  - Matched **exposure, brass hue** (warm muted brass, not neon yellow-gold), **shadow density**, **24 fps / 180° shutter motion blur**, and subtle organic grain (prevent Shot 3 from snapping hyper-sharp or overly contrasty).
- **Shaving physics:** Explicitly prompt **continuous thin curls emerging out of fine initial buildup** in Shot 2 and **same curl continuing + opening into translucent ribbons** in Shot 3 — eliminates the "dry sawdust → shiny ribbon" pop.
- **Audio bridge (recommended for AI cuts):** Lay one continuous quiet workshop room tone plus a steady soft shearing scrape (*"shhhh-crkk"*) across the edit, with a **3–4 frame crossfade / J-cut** bringing Shot 3’s closer mic proximity slightly under Shot 2’s final ~4–6 frames.

---

### 5. Practical AI-Generation & Edit Notes
- **Reference conditioning (don't lock Frame 1 literally):** Because the camera drops ~20° and swings ~35°, do **not** feed Shot 2’s final frame as a strict first-frame image-to-video lock (that causes warping/zoom-morphs). Instead, pass it as a **style/subject/lighting reference** for Shot 3 so it inherits the exact brass patina, walnut hue, apron charcoal, oatmeal linen, and skylight softness.
- **Quick pre-export cut check:**
  1. Scrub frame-by-frame across the seam: plane moves **L→R** in both frames (no hidden flip).
  2. Neither clip eases out or eases in near the cut point — trim directly into peak steady glide (**~2–3 frame overlap back** on Shot 3 if the jump feels abrupt; **0 frame overlap** if motion blur carries cleanly).
  3. Confirm walnut color, brass warmth, and apron charcoal match without exposure pumping on a static A/B toggle.
  4. Verify the shaving at the mouth matches in scale and material on `Shot 2 last frame` vs. `Shot 3 first frame`.
