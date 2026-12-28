# Cut-Handoff Spec: Shot 2 → Shot 3

*Assumed defaults:* Forward push travels **left-to-right** across frame; camera stays on the **near side** of the bench axis; **right hand** drives the rear grip and **left hand** guides the front grip; target framing is `[aspect ratio]` (same in both clips).

## 1. Outgoing End State vs. Incoming Start State

Cut on action mid-stroke so the plane never pauses, resets, or lifts across the edit.

| Element | Outgoing End State — Shot 2 (3.0s) | Incoming Start State — Shot 3 (0.0s) |
|---|---|---|
| **Motion & pace** | Mid-stroke, actively pushing **left-to-right** past mid-board at steady even speed; do not finish or decelerate before the cut | Enters **already in motion** at the same left-to-right push velocity, gliding continuously past the lens across frame |
| **Plane contact & angle** | Brass sole flat and flush on the walnut surface, blade engaged, nose pointing screen right | Brass sole remains flat and flush along the same walnut grain line, blade engaged, nose pointing screen right |
| **Board surface & progress** | Freshly planed smoother strip trailing left behind the plane; untouched board grain ahead to screen right | Visible pass line behind the plane matches already-planed wood; unplaned surface ahead to the right |
| **Shavings & sawdust** | Fine sawdust curls and thin walnut shavings actively building at the blade mouth, trailing lightly left | Same active curl state already emerging from the blade mouth and peeling smoothly upward/back as the plane passes |
| **Hands & grip** | Right hand pushing rear grip, left hand pressing front grip forward; neither hand lifted or re-gripped | Same hand assignment and grip position visible as hands/wrists travel left-to-right (rear hand pushing, front guiding) |
| **Wardrobe & fasteners** | Dark canvas apron worn squarely; rolled linen sleeves folded evenly to the same height below the elbows | Lower edge of dark canvas apron (if glimpsed in soft focus) and rolled linen sleeve cuffs at the exact same height and fold |
| **Lighting & shadows** | Cool-neutral diffuse overcast skylight from above-left; soft highlights on upper-left brass edges, gentle shadow falling lower-right | Identical above-left diffuse skylight angle, cool-neutral white balance, upper-left brass highlights, and soft lower-right shadow fall |

*Shavings handoff note:* The brief describes "sawdust curls building" in Shot 2 and "fresh shavings curling off" in Shot 3. Keep both visibly present on both sides of the cut—fine curls clustering at the throat feeding into thin ribbon shavings peeling upward—so debris does not abruptly change texture or vanish at frame 0 of Shot 3.

---

## 2. Framing, Axis, and Transition Shift

- **180-degree axis & screen direction:** Hold both cameras on the same near side of the walnut board's travel line. The woodworker pushes left-to-right in Shot 2 and the plane glides left-to-right in Shot 3. Do not flip to the far side of the bench.
- **Shot-size & 30-degree separation:** Jump decisively from **medium shot** (Shot 2, woodworker torso + apron + bench + full board stroke) to **tight close-up at bench height** (Shot 3, camera dropped near tabletop level with the walnut plane's top edge, focused tightly on sole, blade mouth, and curling shavings). Add at least a **30° horizontal angle shift** on the same near side (e.g., Shot 2 slightly elevated ~3/4 front-side view; Shot 3 low near-profile grazing along the board from slightly forward or abreast of mid-board) so the cut reads as intentional coverage, never a jump cut.
- **Cut-on-action timing:** Trim both clips in the edit so Shot 2 cuts out mid-push and Shot 3 picks up with **~0.25–0.5s of overlapping motion** at matching speed. Do not cut from a finished stop into a restarted push.
- **Chaining mode:** **`independent`** (do **not** use `last-frame` chaining). The shot-size jump and vertical drop to bench height are too large for blind last-frame I2V chaining—feeding Shot 2's medium tail into Shot 3 will warp or morph the camera instead of producing a clean edit. Anchor both shots with matched approved reference stills plus the verbatim text blocks below.
- **Audio / Foley bridge:** Carry one continuous wood-planing rasp/shave sound across the cut—starting cleanly in Shot 2 and continuing for ~0.25–0.5s past the edit into Shot 3—shifting subtly from mid-distance room presence to crisp close bench presence to mask minor AI timing variation.

---

## 3. Shared Anchor Cues (Paste Verbatim in Both Shots)

Replace bracketed slots once, then paste these exact blocks unchanged into both Shot 2 and Shot 3 prompts (avoid shorthand like "same woodworker" or "matching apron").

- **Subject & wardrobe (paste verbatim):**
  `Woodworker ([age/build/skin/hair]); dark canvas apron worn over rolled linen sleeves ([linen color]), cuffs folded evenly just below the elbows; right hand on rear grip pushing forward, left hand guiding front grip.`
- **Prop, workpiece & shavings (paste verbatim):**
  `Brass hand plane gliding forward left-to-right across a flat dark walnut board, brass sole seated flush on the wood; fine sawdust curls and thin fresh walnut shavings actively curling up from the blade mouth.`
- **Lighting & workshop surfaces (paste verbatim):**
  `Diffuse overcast north skylight entering from above-left, casting cool-neutral daylight across the bench, soft highlight roll-off along upper-left brass edges, and gentle shadows falling lower-right. Plain [workbench/background tone] surfaces with natural matte realism.`
- **Palette lock (paste verbatim):**
  `Palette: dark walnut board, brass hand plane, dark canvas apron, [linen color] rolled sleeves, [workbench/background tone] bench and background under cool-neutral overcast north daylight.`

---

## Notes Before Generating

1. **Fill missing specifics once:** Confirm travel direction (defaulted left-to-right), hand placement (defaulted right pushing / left guiding), `[aspect ratio]`, `[age/build/skin/hair]`, `[linen color]`, and `[workbench/background tone]` (plus plane style/finish if you want exact hardware geometry locked) before generating either shot.
2. **Stills-first gate:** Generate and approve one still for Shot 2 and one bench-height close-up still for Shot 3 side by side—checking light direction, brass tone, walnut grain, sleeve roll, and grip—before spending video credits; if hands or shaving physics drift the same way twice, simplify the camera/stroke rather than re-rolling blindly.
