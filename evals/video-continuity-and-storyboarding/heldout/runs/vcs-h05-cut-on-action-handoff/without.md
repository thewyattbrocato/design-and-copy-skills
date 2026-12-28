# Cut-Handoff Specification: Shot 2 → Shot 3

> **Locked continuity conventions (added to prevent cross-generation drift):** Because the fact sheet does not fix screen direction, board progress, or exact hues, this spec locks **left-to-right (`L→R`) plane travel**, a **right-handed grip**, a **matte charcoal canvas apron**, and **natural off-white rolled linen sleeves**. Any of these locks may be changed, provided both clips change identically.

---

## 1. Outgoing End State — Shot 2 (`2.5s–3.0s` / Cut-Out Frame)

| Attribute | Target State at Final Frame (`~3.0s`) |
| --- | --- |
| **Action & phase** | Mid-stroke at steady forward velocity (no deceleration, no end-of-board stop, no plane lift). |
| **Plane position** | Roughly **55–65% along** the visible walnut board, moving cleanly `L→R` across the frame from center toward right-of-center. |
| **Hands & posture** | Woodworker standing on the far side of the bench, torso slightly leaned forward along `L→R`. **Right hand** (camera-side) firmly driving the rear tote/heel; **left hand** (far-side) gently weighting the front knob/toe. Neither hand releases or adjusts grip. |
| **Wardrobe state** | Dark matte canvas apron covering torso from chest to waist on **screen-left**; both linen sleeves rolled to the **same mid-forearm height** (just below the elbow), slightly wrinkled from the push. |
| **Blade & shavings** | Fine, continuous **walnut ribbon curls** already well formed and lifting upward/backward (`-X`) from the blade mouth/throat, mixed with light fine dark-walnut dust along the freshly planed strip immediately behind the sole. |
| **Board surface contrast** | Subtle continuous satin-sheen stripe directly **behind** the plane (`L`); slightly duller, rougher matte walnut grain **ahead** of the toe (`R`). |
| **Focus, motion & light** | Crisp focus on the brass plane and hands, soft falloff on background workshop clutter. Gentle natural horizontal motion blur along the plane toe/arms consistent with steady pushing speed. Soft overcast north-skylight highlight across the top brass bevel, right rolled cuff, and upper apron shoulder. |
| **Do not generate at tail** | Stroke completion or pause, plane nose tilting off the board, woodworker glancing at camera, zoom/push-in acceleration, or fresh/dry empty blade mouth. |

---

## 2. Incoming Start State — Shot 3 (`0.0s–0.5s` / Cut-In Frame)

| Attribute | Target State at First Frame (`~0.0s`) |
| --- | --- |
| **Action & phase** | **Already at full steady forward velocity on Frame 0** (no ramp-up, no static hero hold). Gliding continuously `L→R` past the lens at the exact speed exiting Shot 2. |
| **Plane position** | Entering from **left-of-center (lower third)**, already ~**60–70% down** the same walnut board—continuing forward from Shot 2's cut point rather than resetting to the board's start. |
| **Blade & shavings** | **No empty start-up frame:** a fresh, thin continuous walnut ribbon curl is **already actively rising out of the mouth and spiraling backward (`-X`)** over/beside the blade as more wood feeds past the sole. Light fine dust scatters along the board trailing behind (`L`). |
| **Hands & wardrobe entry** | Only the lower portion of the woodworker is in context: near-side **right hand/wrist and rolled linen cuff edge** driving the rear tote on screen-left; far-side **left fingers** partially visible anchoring the front knob ahead on the right. Dark matte canvas apron reads only as a soft, out-of-focus dark tonal shape in the upper-left deep background (if visible at all). |
| **Board surface contrast** | Identical finish split across the sole line: satin-smooth freshly planed walnut trailing **left**, matte unplaned walnut grain approaching **right**. |
| **Focus, motion & light** | Shallow bench-height focus locked on the brass mouth, cutting iron edge, and emerging curl; near foreground walnut edge and far background melt into soft bokeh. Natural slight horizontal motion blur matches Shot 2's apparent speed. Above-left overcast skylight gently rim-lights the thin curling shavings with soft, feathered shadow trailing lower-right. |
| **Do not generate at head** | Plane sitting still before starting, dry/empty blade mouth beginning a new pass, shavings curling *forward* in front of the toe, sudden slow-motion ramp, or abrupt rack focus during the first `0.5s`. |

---

## 3. Framing & Axis Shift (Geometry Between Shots)

```text
          [Overcast North Skylight — above-left]
                  \  (soft, diffused key)
                   v

Far side     [Woodworker: dark canvas apron, leaning +X]
of bench     (right arm near-side / rear tote · left arm far-side / front knob)
─────────────────────────────────────────────────────────────── <- Walnut board
  (planed satin trail)   ====[Brass Plane →]====>   (matte grain)
─────────────────────────────────────────────────────────────── <- 180° action line
                       ^                       ^
                      /                         \
          [Shot 2 Camera]                     [Shot 3 Camera]
   Near side, ~chest height,            Near side, bench height (0–5°),
   ~15–20° downward tilt,               moved forward along board (+X),
   medium shot (~35–50mm feel)          pivoted ~30–40° toward plane,
                                        tight close-up (~50–85mm feel)
```

| Parameter | Shot 2 (Outgoing) | Shot 3 (Incoming) | Cut Delta / Rationale |
| --- | --- | --- | --- |
| **Shot size** | Medium (waist/chest, full arms, plane, substantial board span) | Tight close-up (plane sole/throat, active curl, lower hands/cuffs, edge of walnut) | Large scale jump eliminates jump-cut feel. |
| **Camera side (180° line)** | Near side of bench | **Same near side of bench** | Preserves `L→R` travel and keeps apron/woodworker anchored screen-left. |
| **Horizontal angle** | Near-perpendicular / slight 3/4 side | Pivoted **~30–40° counter-clockwise** forward of the plane, grazing back across mouth/cheek | Satisfies the >30° rule and reveals blade mouth + curl depth cleanly. |
| **Camera elevation & tilt** | Standing/chest height, ~15–20° downward tilt | **Bench surface height**, 0–5° nearly level tilt | Distinct height shift sells physical proximity and tactile scale. |
| **Lens / DoF feel** | Moderate DoF (~35–50mm eq.); board, tool, torso readable | Shallow DoF (~50–85mm eq.); mouth & fresh curl sharp, foreground/BG soft | Natural optical progression into detail without looking hyper-macro/telephoto-flat. |
| **Plane screen vector** | `L→R`, ~center to right-of-center | `L→R`, lower-left/center gliding toward right | Matched screen direction prevents spatial snap. |
| **Motion feel & camera move** | Locked-off or very subtle forward drift tracking the stroke | Locked-off at bench height as the plane glides past | Avoids mismatched handheld wobble or conflicting pan inertia across the cut. |
| **Skylight orientation** | Above-left (top-keying shoulder, sleeve, brass cheeks) | **Still above-left** (softly top/back-raking thin curls; shadow lower-right) | Physically consistent across the ~30–40° camera pivot. |

### Cut-on-Action & Edit Assembly
- **Cut strictly mid-stroke** at peak, even pushing velocity—never on a pause or stroke reversal.
- **Allow a 2–4 frame motion advance (no overlap repeat):** trim out Shot 2's final 2–4 frames if AI motion softens at the tail, and trim Shot 3's first 2–4 frames if Frame 0 shows any stabilization stutter or startup drag. Aim for the eye to track the brass body's forward momentum seamlessly across the cut.
- **Audio bridge (recommended):** lay a single continuous walnut-planing glide (*shhht*) across the edit point rather than starting a fresh clip at `0.0s` of Shot 3; shift subtly brighter/closer in high-mid texture on the cut (with a 2–3 frame crossfade) so the ear sells the jump to bench height.

---

## 4. Shared Anchor Cues (Cross-Clip Continuity Checklist)

| Anchor Domain | Locked Cue Identical in Both Shot 2 & Shot 3 |
| --- | --- |
| **Lighting & exposure** | Soft, diffused overcast north skylight from **above-left** only; broad low-contrast shadows falling toward **lower-right**; cool-neutral daylight balance (~5600–6200K target); gentle matte-to-satin highlight roll-off on brass—no hard sunbeams, no warm tungsten desk-lamp spill. |
| **Wardrobe & hands** | **Dark matte canvas apron** (charcoal/near-black weave, no glossy leather/straps suddenly appearing); **natural off-white rolled linen sleeves** with matching texture and mid-forearm fold height; consistent bare hands (skin tone, nail/knuckle wear, no watches/rings appearing only in Shot 3). |
| **Hero brass hand plane** | Identical plane type and proportions (same brass sole/cheek height, lightly brushed satin brass patina with minor hand-wear, matching dark steel iron/cap iron finish, matching knob/tote wood tone and hardware). Avoid switching from a block plane to a bench plane with front knob across the cut. |
| **Walnut board & bench** | Same rich medium-to-dark chocolate **walnut** with straight-ish longitudinal grain running parallel to the `L→R` travel line; matching matte unplaned surface ahead of the toe vs. slightly smoother satin stripe behind the sole; muted worn wood workbench beneath. |
| **Shavings & sawdust** | Harmonize Shot 2's *"sawdust curls"* and Shot 3's *"fresh shavings curling off"* as the **same material**: thin, continuous warm cocoa-brown walnut ribbons (slightly lighter inner curl underside) spiraling upward and backward (`-X`), dusted lightly with fine dark walnut powder. No chunky pale pine chips; no pristine dust-free CGI ribbons. |
| **Frame pacing & image finish** | Identical filmic contrast curve, desaturated natural workshop palette, fine organic sensor/film grain, and natural motion blur (~24fps / 180° shutter feel). Do not let Shot 3 jump to hyper-crisp studio clarity or deeper saturation. |

---

## 5. Top 5 AI Continuity Failure Modes (Pre-Edit QC)
1. **Flipped travel direction:** Plane pushes `R→L` in either clip (breaks 180° line instantly).
2. **Board-position reset:** Shot 3 restarts on the dry front edge of the board with an empty blade mouth instead of entering mid-stroke with a curl already rising.
3. **Shaving material mismatch:** Shot 2 emits grainy pale sawdust while Shot 3 peels thick bright blonde ribbons instead of matching thin dark-walnut curls + light fine dust.
4. **Lighting flip:** Overcast key shifts to camera-right or turns warm/directional in Shot 3, reversing shadow falloff across the brass cheek and board.
5. **Tool/hand morph:** Plane profile swaps (e.g., block plane ↔ knobbed smoothing plane), curl bends *forward* in front of the toe, or Shot 3 shows a mismatched cuff/ring/hand side gripping the rear tote.
