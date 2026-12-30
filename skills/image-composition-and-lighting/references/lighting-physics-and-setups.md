# Lighting physics and setups

Load this reference when explaining why light behaves the way it does, designing studio or natural-light diagrams, taming specular glare on glossy surfaces, shaping portrait mood with minimal gear, or fixing mismatched composite lighting.

## The three physical levers of every light

Before adding fixtures, diagnose the **size**, **distance**, and **angle** of the light source relative to the subject:

### 1. Apparent angular size controls shadow softness

Softness is never a built-in badge of a diffuser or window; it comes from **how wide the light looks from the subject's spot** (its angular diameter).

- **Large apparent source** (big north window, large softbox brought close): rays strike from many directions at once, creating a wide **penumbra** (gradual transition from highlight to shadow) that wraps gently around contours and calms skin/surface flaws.
- **Small apparent source** (bare overhead bulb, midday sun, small strobe moved far away): rays travel nearly parallel, casting narrow, crisp, high-contrast shadow edges that emphasize surface grain, wrinkles, and harsh eye sockets.
- **Practical fix:** Soften harsh light by making the source *bigger* (bounce off a white wall/curtain, pass through diffusion) or moving it *closer* to the subject.

### 2. Distance ratio controls background falloff (inverse-square law)

Intensity from a point-like source drops proportionally to `1 / distance²`. What matters visually is **not** a magic meter limit where light disappears — it is the **ratio** between lamp-to-background distance and lamp-to-subject distance.

- **Close key light:** Suppose a light sits `0.7 m` from a subject and the wall stands `2 m` behind (`2.7 m` total from the light). The distance ratio is nearly `4:1`, so the wall receives roughly `1 / 16` as much light as the subject (about four stops darker once you dial exposure for the subject).
- **Far key light:** Pull that same light back to `3 m` from the subject with the wall still `2 m` behind (`5 m` total). Now the ratio is only `5:3`, so the wall receives over a third of the subject's intensity — looking bright and evenly matched after adjusting exposure.
- **How to uncouple softness from backdrop darkness:**
  1. Keep the soft key close for wrap, and light the backdrop with a **separate dedicated background light**.
  2. Move the subject **much closer to the backdrop** (trading depth/blur for even exposure ratio).
  3. Replace the diffuser with a **much larger light panel further back** so apparent angular size stays big while the lamp-to-backdrop distance ratio flattens out.

### 3. Angle of incidence controls texture and flatness

- **On-axis / flat front light** (near the camera lens): fills every crevice, hides form modeling, flattens matte objects, and throws direct glare straight back into the lens from shiny planes.
- **Side light / three-quarter light (roughly 45°–90° off axis):** rakes across bumps, weave, crust, or contours, creating highlight, core shadow, and subtle texture relief.
- **Back-side / rim light (behind the subject's plane):** kicks an edge highlight onto translucent items, steam, fabric edges, or dark hair separating them from a dark background — use purposefully rather than automatically.

## Glossy, curved, and reflective subjects (family of angles)

Shiny materials (glass, glazed stoneware, brushed/polished metal, screens, coated packaging) act like curved mirrors. They show **direct reflections** wherever a surface normal splits the angle cleanly between camera and light (`angle of incidence = angle of reflection`).

- **The direct reflection zone (family of angles):** Trace straight lines from the camera lens to every part of the glossy surface, bounce them off at the equal opposite angle, and map the envelope those rays hit. Anything bright sitting inside that envelope appears as a sharp white glare blob on the surface.
- **Why front flash fails:** Placing a bare light near the camera puts the fixture dead inside the front surface's reflection zone, printing a harsh clipped white square or dot right across curved shoulders or labels.
- **Two clean solutions:**
  1. **Kill unwanted glare:** Move small or hard lights **outside** the direct reflection zone so the lens sees only calm dark or neutral surround reflected in the face/label.
  2. **Paint graceful curved highlights:** For glossy bottles, glazed vessels, or polished metal, place a **large, even, diffused strip or panel** just inside the side reflection zone (angled slightly off the camera axis so the front face stays readable). That creates a sleek, continuous gradient band tapering softly around the curve instead of a harsh pinhole or raw square.
- **Add negative fill on the opposite side:** Surround-wall bounce washes shiny dark surfaces milky gray. Place a **black card / negative-fill flag** on the shadow side (just outside the camera frame) to absorb stray spill, lock rich deep tones, and carve crisp dark edge outlines separating the vessel from the table or wall.
- **Check elevation too:** Trace reflections in *both* top-down plan view AND side elevation view. Raising or lowering a panel shifts where horizontal specular ribbons fall across rounded shoulders and rims.
- **Distance changes reflection size, not brightness:** Unlike diffuse matte surfaces that obey inverse-square brightness falloff, a direct mirror-like reflection stays the same brightness regardless of source distance—moving the lamp closer makes the bright reflection *larger*, not brighter. The matte parts around it do get brighter as the lamp approaches, so the contrast between glare and surface falls. To reduce its visual dominance, soften or widen the source, darken its intensity, or move it out of the reflection zone.
- **Metal versus non-metal glare (polarization):** Electrical insulators (glass, glossy plastic, painted wood, water, leather) produce polarized glare. The effect peaks when the camera looks at the surface roughly 55° away from perpendicular (about 35° up from the surface itself, a starting point that shifts with the material) and fades to nothing head-on, so a circular polarizer helps most near that angle. Bare conductive metals produce *unpolarized* direct reflection—a lens polarizer alone does nothing unless the light source itself is polarized (cross-polarization) or shifted outside the reflection zone. Dark or transparent surfaces show glare more starkly not because they reflect more light, but because their weak diffuse reflection provides less competing tone underneath.

## Minimal-gear portrait lighting & key-to-fill ratios

With one soft continuous light (or big window) and a single two-sided board (white on one side, matte black on the other), you control mood across the entire range:

- **Low ratio (`~1:1` to `2:1`, starting point):** Open, approachable, clean, energetic. Keep the light slightly forward and higher than eye level; place the **white bounce side** close to the shadow cheek to lift shadows gently. Broad lighting (main side turned toward the lens) widens and opens the face.
- **Moderate ratio (`~3:1` to `4:1`, starting point):** Natural editorial dimensionality with calm shadow depth. Turn the face slightly away from the light (**short lighting** — light hits the far narrow cheek, camera sees more of the shaded near cheek) for sculpted slimming form; classic 3/4 placement creates a small downward cheek shadow (loop) or gentle triangle (Rembrandt).
- **High ratio (`~8:1+`, starting point):** Quiet, contemplative, dramatic low-key mood. Use short or side/split lighting, bring the soft key closer for fast background falloff, push the sitter further from the wall, and replace white bounce with the **black negative-fill side** close to the shadow cheek to deepen shadows intentionally.
- **Avoid overhead bare fixtures:** A single ceiling bulb puts bright hotspots on forehead/nose/shoulders and dark shadows inside eye sockets. Turn it off first, then angle beside a window or bounce off an open wall.
- **Silver versus white bounce and colored spill:** A smooth silver reflector behaves like a mirror of the main light—large/soft only when the key is large, hard when the key is small, and sensitive to exact angle—whereas a matte white card scatters diffuse fill from any wide angle. Watch out for saturated nearby backdrops or tabletops bouncing an unwanted color cast onto white, pastel, or neutral subjects; block that spill with a black card or add neutral white fill.
- **Blocking flare with a gobo:** Whenever backlighting or side-aimed lamps threaten low-contrast veil flare or streaks, flag the lens with an opaque card (gobo) just outside the frame—with the camera on a tripod, watch the front glass element and slide the flag in until its shadow covers the glass and the lamp's reflection is gone. Then check the frame edges through the camera; if the flag shows, move it nearer the lamp or trim its angle instead of backing it off the glass.

## Motivated light & composite matching checklist

Every light needs a believable real-world source (window, overcast sky, shaded awning, practical lamp) and consistent shadow logic. When placing a cutout subject onto a background plate, clean edge masking alone never sells realism. Match **all six cues** in priority order:

1. **Direction:** Match where key highlights land and which side cast shadows fall (an upper-left studio highlight screams fake on an upper-right overcast plate).
2. **Shadow-edge hardness:** Hard studio flash edges clash instantly against soft overcast/dusk shadow wrap.
3. **Black point & atmospheric contrast:** Cutout studio shots carry crushed blacks and high micro-contrast; hazy outdoor scenes lift deep shadows and soften mid-distance contrast. Match the plate's floor black level before boosting saturation.
4. **Color temperature & ambient bounce:** Match white balance to the sky/ambient key (e.g., cooler blue sky top-light vs. warmer horizon haze) and tint undersides softly toward the ground surface color (earth, pavement, foliage, wood).
5. **Focus plane & edge softness:** Match lens sharpness and grain to the background depth plane where the subject rests — never leave razor-sharp seams floating inside a soft mid-distance shot.
6. **Grounding contact shadow:** Build a tight, soft dark ambient-occlusion shadow directly beneath straps, soles, or base edges where light is blocked, fading out into the directional cast shadow.

If direction and shadow hardness fundamentally contradict the background plate, state honestly what post grading can adjust (black point, color temperature, grain, haze, soft contact shadow) versus what requires **reshooting** the subject under matching soft angled light.

## Quick diagnostic table

| Symptom | Likely optical cause | First move (cheapest) |
| --- | --- | --- |
| Flat, plastic, no texture | On-axis front light filling micro-relief | Move light 45°–75° to the side; keep slight angle to subject face |
| Harsh eye-socket shadows | Small hard overhead source | Kill ceiling bulb; drop light closer to eye-plus-slight-elevation or move beside a window |
| Harsh square glare on glossy object | Source sits straight inside direct reflection zone | Shift light outside zone, or substitute a tall diffused side strip + black negative fill |
| Dark backdrop after softening light | Closer key steepened inverse-square distance ratio | Add separate backdrop light, move subject closer to wall, or use a bigger source further back |
| Pasted-in cutout despite clean mask | Direction, hardness, black point, temp, or contact shadow mismatch | Match plate's shadows/haze/color/contact shadow; reshoot if key direction fights the plate |
