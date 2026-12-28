### Visual Intensity Arc — *Glasshouse Nine* Opening Chapter

```text
100 |                                              ● 94
 80 |                                            /     \
 60 |                        ● 58         ● 66  /       \
 40 |              ● 48     /    \       /               \
 20 |  ● 24 ------/    \---/      ● 40 -/                 \-- ● 32
  0 +--------------------------------------------------------------
       S1          S2        S3a  S3b     S4a      S4b        S5
       Office      Tram      Nave Floor   Crack    Vault      Street
```

The whole opening holds back *contrast* (sharp visual difference) and relies on *affinity* (deliberate visual similarity across space, brightness, line, and color) for the first three scenes so **Scene 4b** has maximum headroom. One **withheld hue**—bioluminescent cyan-viridian (`#2CE8C6` / `#8DFCE6`, hue 168°–173°)—is **banned at 0%** everywhere in Scenes 1–3, including conservatory plants, glass reflections, UI prompts, and transit signage.

*All saturation (S) and brightness/value (V) caps below use HSV so lighting and art teams can check them directly in DCC/engine tools.*

---

### Master Structure Overview

| Scene | Intensity | Spatial Mode | Linear Motif | Tonal Reveal & Control Lever | Gamut Mask | Peak HSV Value / Sat Cap | Withheld Hue (168°–173°) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **1. Records office** | **24** | Flat space | Horizontal + even verticals | Clear separation (**art direction**) | Narrow analogous wedge | V 45–75% · Sat ≤ 27% | **0%** |
| **2. Commuter tram (dusk)** | **48** | Limited space | Vertical bays + subtle glide | Layered separation (**lighting**) | Muted atmospheric triad | V 18–72% · Sat ≤ 47% | **0%** |
| **3a. Conservatory nave** | **58** | Deep space (vertical pull) | Steep converging ribs, tall verticals | Partial concealment (**lighting**) | Low-chroma mood cluster | V 12–47% · Sat ≤ 36% | **0%** |
| **3b. Floorboards (pause)** | **40** | Compressed → near-ambiguous | Flat downward grid, broken plank | Hidden subject (**lighting**) | Compressed dark cluster | V 10–35% · Sat ≤ 22% | **0%** |
| **4a. Breach / first seam** | **66** | Ambiguous space (brief) | Single sharp diagonal slash | Concealed → razor-lit (**lighting + exposure**) | Pitch dark + single spark | V 4–91% · Sat ≤ 81% | **~3%** |
| **4b. Seed vault reveal** | **94** | Deep space (2-point descent) | Steep intersecting diagonals, radial arcs | High-contrast silhouette (**lighting + exposure**) | Mood & accent (dark + cyan-viridian) | V 4–99% · Sat ≤ 81% (95% HSL peak) | **~12%** |
| **5. Rainy midnight street** | **32** | Limited space | Restored horizontals + distant verticals | Soft separation (**lighting**) | Unequal complementary split | V 8–61% · Sat ≤ 48% | **0%** *(opt. 1–2% muted)* |

---

### Beat-by-Beat Visual Structure & Color Script

#### Scene 1 — Sterile Municipal Records Office (`Intensity: 24 / 100`)
**Why it sits low:** Opening this flat, bright, and slightly dull resets the player's eye to bureaucratic calm so the first shadow pool on the tram already registers as movement.

- **Space — Flat space** *(frontal walls and cabinets arranged parallel to the camera with compressed perspective so depth feels flattened and boxed in)*: Frame aisles and desks square-on with a longer, low-distortion game camera. No receding corridor vistas, no atmospheric haze.
- **Framing & linear motif** *(the simplified skeleton of dominant lines seen when squinting)*: **Closed frame** anchored by evenly spaced cabinet verticals, desk horizontals, and ceiling fluorescent grids—real architectural **surface divisions** that partition the screen into tidy, repeating boxes. Corners stay straight and stiff with zero dramatic diagonals.
- **Tonal reveal & lever:** **Coincidence of tone** *(subject stands clearly lighter or darker than the wall behind it for instant clarity)*. Owned by **art direction** (painted wall reflectance, matte laminate, paper stock) under broad, shadowless overhead light. Keep brightness squeezed between **45% and 75% V**—no true black, no pure white.
- **Playable beats:**
  - *1a. Opening spawn:* Straight-on frontal view across uniform desk and cabinet planes; steady rhythm, zero visual focal shout.
  - *1b. Moving through the archive:* Side-stepping past evenly spaced shelves keeps plane distances nearly identical; low-contrast amber-ochre folder tabs quietly guide interaction without breaking flatness.
- **Color script** (*narrow analogous wedge* spanning ~41°–86°—pale putty-olive and mineral gray):
  - **Dominant ground (68%):** `#BDBEB3` fluorescent putty-olive walls & tile (H 65°, S 6%, V 75%)
  - **Supporting range (25%):** `#90938C` slate-ash filing cabinets (H 86°, S 5%, V 58%) and `#9E9B8F` desk laminate/floor (H 48°, S 10%, V 62%)
  - **Subjective neutral** *(the muted midpoint color that reads as "gray" inside this room's tint)*: `#A1A29A` (H 68°, S 5%, V 64%). Avoid neutral `#808080`, which turns subtly pinkish under olive-tinted fluorescents.
  - **Controlled accent (7%):** `#A59779` faded manila-ochre / dulled brass (H 41°, S 27%, V 65%)
  - **Withheld hue (0%):** Zero cyan, teal, or bright green—including exit signs, computer cursors, folder labels, and glass glare.
- **Transition delta:** Chapter anchor.

---

#### Scene 2 — Old Commuter Tram at Dusk (`Intensity: 48 / 100`)
**Why it rises moderately:** Moving from sterile fluorescent flatness into motion and layered warmth/coolness wakes the eye up without spending the climax budget.

- **Space — Limited space** *(distinct parallel layers separated by overlap and scale, without strong steep perspective walls pulling toward a distant point)*: The camera sits laterally inside the carriage—foreground seat backs/handrails, mid-plane passenger zone, flat scrolling dusk horizon beyond the glass.
- **Framing & linear motif:** Window mullions act as vertical **surface divisions** carving the dusk sky into rhythmic panels. Strong uprights hold poise; only the gentle motion blur/drift of passing poles outside introduces mild horizontal velocity. Curved wooden seat backs and rounded glass edges soften tension compared to Scene 1's harsh office grid.
- **Tonal reveal & lever:** **Coincidence of tone** shifts from uniform surface paint to **lighting** (warm overhead incandescent pools vs. darker shadowed floors and deep blue glass). The value floor drops dramatically (**18%–72% V**)—for the first time, real shadow exists inside the world.
- **Playable beats:**
  - *2a. Boarding / settling in:* Slight contrast bump as warm interior bulbs separate foreground brass poles from the flat dusk slate outside.
  - *2b. Riding into dimming dusk:* Exterior sky value steadily lowers toward `#41485A`, letting interior reflections begin ghosting across the glass so window mullions double as subtle visual frames.
- **Color script** (*muted atmospheric triad*: indigo-slate dusk, aged sienna-timber, warm tungsten pool):
  - **Dominant ground (60%):** `#41485A` dusk slate-indigo exterior & shadowed paneling (H 223°, S 28%, V 35%)
  - **Supporting range (32%):** `#59463B` weathered mahogany/timber (H 22°, S 34%, V 35%) and `#6D6E82` twilight sky band & window reflection (H 237°, S 16%, V 51%)
  - **Subjective neutral:** `#635E61` muted plum-ash midpoint (H 324°, S 5%, V 39%) bridging cool indigo glass and warm wood.
  - **Controlled accent (8%):** `#B58D60` aged incandescent bulb pools & worn brass rails (H 32°, S 47%, V 71%)—reads vivid strictly because Scene 1 withheld warm light and deep shadows.
  - **Withheld hue (0%):** Dusk sky stays firmly blue-indigo-violet (no turquoise horizon band); interior bulbs stay warm amber (no cool-green fluorescent tubes).
- **Transition delta from Scene 1:** Value floor drops **27 points** (45% → 18%), tonal lever switches from art direction to lighting, subjective neutral cools and deepens (`#A1A29A` → `#635E61`), and first warm/cool split appears without exceeding 47% saturation.

---

#### Scene 3 — Abandoned Botanical Conservatory (`Intensity: 58 peak → 40 pre-climax valley`)
**Critical rule:** Do **not** let the conservatory look lush emerald green. Drained, dormant foliage keeps the eye starved of living color so Scene 4's living glow strikes like lightning.

- **Space — Deep space (3a) → Compressed / near-ambiguous (3b):**
  - *3a. Slipping inside:* First true **deep space** *(converging perspective lines pulling toward a vanishing point with big foreground-to-background scale shifts)*—tall iron-and-glass arches draw the eye high overhead and deep down the central walkway, creating scale vulnerability and trespass tension.
  - *3b. Beneath the canopy, at the floorboards (pre-climax valley):* Perspective collapses downward as the player bends or examines dark planks. Sightlines tighten and depth cues flatten; nearby debris briefly skirts **ambiguous space** *(unclear depth/scale cues inside dim shadow)* to hold breath before the breach.
- **Framing & linear motif:** Repeating curved iron ribs create an uneven, decaying rhythm down the nave (broken glass gaps disrupt spacing). At the floorboard pause, motif snaps back to stark flat horizontals/dark seams—visually mimicking a held breath.
- **Tonal reveal & lever:** Shifts deliberately to **non-coincidence of tone** *(key details sink into shadow values matching their surroundings so the eye must search)*, owned by **lighting** (dim overcast skylight shafts fading sharply into near-black under-bench shadow). **Audio handoff:** as visual clues darken across **3b**, ambient creaks, distant wind on glass, and hollow footsteps beneath the wood carry player focus until the breach.
- **Playable beats:**
  - *3a. Slipping across the abandoned nave (`Intensity 58`):* Towering iron arches pull upward against flat pewter sky light; dormant brown-olive growth silhouettes against overcast panes.
  - *3b. Finding the loose floorboard threshold (`Intensity 40`):* Warm tram memory is fully dead; value ceiling crushes down to **~35% V**, accent shrinks to ~2%, framing narrows onto dark damp boards.
- **Color script** (*tight low-chroma mood cluster*: pewter slate, dead olive-ash, rusted timber—**no vibrant green, no cyan-blue**):
  - **Dominant ground (65%):** `#495057` overcast slate-blue glass light & wet stone (H 210°, S 16%, V 34%) — keep firmly at or above H 208° so glass never drifts toward cyan.
  - **Supporting range (28%):** `#595C4C` dormant dried moss & bleached fern-ash (H 71°, S 17%, V 36%) and `#3B312B` damp iron & rotting floorboards (H 23°, S 27%, V 23%)
  - **Subjective neutral:** `#50524E` damp ash-gray (H 90°, S 5%, V 32%).
  - **Controlled accent (7% in 3a → 2% in 3b):** `#75604B` oxidized rust & aged parchment glass stain (H 30°, S 36%, V 46%).
  - **Valley shadow override (3b):** Floor-level shadow pools tighten to `#1F2124` (H 216°, S 14%, V 14%).
  - **Withheld hue (0%):** Zero bioluminescent glow leaks between the boards until **4a**.
- **Transition delta from Scene 2:** Warm comfort disappears completely; value ceiling drops **~25 points** (72% → 47%, then 35% in 3b), saturation collapses back toward ash, and space opens tall before clamping tight over the boards.

---

#### Scene 4 — Hidden Bioluminescent Seed Vault (`Intensity: 66 → 94 / 100`)
**Why this hits hard:** Every restraint from Scenes 1–3 cashes out at once—first appearance of the **withheld hue**, first full black-to-white tonal range (**4%–99% V**), first steep downward two-point deep space, and first **exposure + lighting** punch.

- **Space — Ambiguous space (4a) → Deep space (4b):**
  - *4a. Lifting the floorboards (`Intensity 66`, brief):* Hold the camera tight over a black void with no legible floor depth below—pure **ambiguous space** punctured by one sharp hairline of bioluminescent light.
  - *4b. Full vault reveal (`Intensity 94`):* Open abruptly into steep **two-point deep space** looking down into vaulted subterranean space with strong foreground-to-background size drop, wet timber framing the top edge of the shot, and repeating tiers receding into darkness.
- **Framing & linear motif:** **4a** splits the dark screen with a single sharp **diagonal seam** (maximum directional tension). **4b** explodes into intersecting steep diagonals (shafts of upward glow, angled cellar supports/stair or ladder geometry, layered glass rims) contrasted against curved organic silhouettes suspended inside the light. Close off the upper frame edge with dark floorboards to emphasize underground secrecy without losing depth below.
- **Tonal reveal & lever:** Snaps instantaneously from **non-coincidence** (dark hidden interior) to razor-sharp **coincidence of tone**—dark timber and player silhouette cut sharply against glowing teal-mint sources. Owned jointly by **lighting** (emissive bioluminescence overriding every local surface value) and **exposure** (briefly hold exposure dark on **4a** so the seam sears softly, then let gentle eye-adaptation lift midtones on **4b** just enough to read damp timber and earth walls without flattening the blacks).
- **Playable beats:**
  - *4a. First crack beneath the boards (`Intensity 66`):* Tiny **~3% screen area** sliver of `#2CE8C6` slicing `#11171C` darkness—zero spill across the conservatory above until opening completes.
  - *4b. Uncovering / entering the vault (`Intensity 94`):* Full reveal unfolds at **~10–12% direct emissive area** with controlled damp-wall bounce so every glowing seed vessel reads like a jewel set inside deep obsidian, never washing out into uniform neon fog.
- **Color script** (*mood & accent* — tight abyssal blue-charcoal/umber cluster pierced by withheld cyan-viridian):
  - **Dominant ground (64%):** `#11171C` abyssal blue-charcoal vault shadow (H 207°, S 39%, V 11%)
  - **Supporting range (24%):** `#2A241E` wet root-cellar timber & soil tying directly to Scene 3's floor (H 30°, S 29%, V 16%), plus restrained `#185751` indirect teal bounce on damp masonry/glass (H 174°, S 72%, V 34%)
  - **Subjective neutral:** `#1F2D2F` deep cool-teal charcoal (H 188°, S 34%, V 18%) — plain gray `#404040` turns muddy brown next to glowing cyan-viridian.
  - **Withheld turning-point accent (12% total: ~9% core body + ~3% hot filaments):**
    - Core bioluminescence: `#2CE8C6` (H 169°, S 81%, V 91% · HSL Sat 80%)
    - Peak filament highlight: `#8DFCE6` (H 168°, S 44%, V 99% · HSL Sat 95% — bright emissive cores naturally desaturate slightly toward white under filmic tonemapping without clipping into flat white)
- **Transition delta from Scene 3b:** Dynamic range detonates from ~14–35% to **4%–99% V**, focal saturation jumps **22% → 81% HSV (95% HSL peak)**, hue **168°–173° appears for the very first time**, spatial depth flips from cramped dark floor to dizzying vertical descent.

---

#### Scene 5 — Rainy Midnight Street (`Intensity: 32 / 100`)
**Why it lands:** Drops cleanly off the peak so the vault keeps echoing in memory. Echoes Scene 2's dusk blue-and-amber city palette—now darker, wetter, and stripped of rush—so the ordinary street feels fragile compared to what hides underneath it.

- **Space — Limited space:** Calm parallel street layers (foreground rain streaks and wet curb, mid-plane pavement/lamppost rhythm, darkened flat storefront facades and misted distant skyline). No dizzying subterranean convergence.
- **Framing & linear motif:** Returns to calm **horizontals** (curb line, glistening road edge, awning bars) braced by spaced lamppost **verticals** inside a quiet closed frame—echoing Scene 1's stability, now softened by wet reflections and falling rain.
- **Tonal reveal & lever:** Soft **coincidence of tone** owned by **lighting** (distant pools of dim streetlamp light separating silhouette from misted stone). Value ceiling drops sharply back to **8%–61% V**—restoring nocturnal calm after Scene 4's glare.
- **Playable beats:**
  - *5a. Stepping back through the threshold:* Immediate sensory exhale—bright cyan-viridian snaps off, cool wet mist fills peripheral depth, audio shifts from subterranean hum to steady open rain.
  - *5b. Looking down the midnight street:* Wet asphalt catches restrained sodium-amber pools while buildings dissolve softly into slate haze, closing the chapter in grounded equilibrium.
- **Color script** (*unequal complementary split* — heavy wet slate-navy vs. small tired amber pools, far calmer than Scene 4):
  - **Dominant ground (68%):** `#1E232B` wet midnight asphalt & dark brick silhouettes (H 217°, S 30%, V 17%)
  - **Supporting range (25%):** `#3F454F` mist-washed storefronts & damp curb reflections (H 218°, S 20%, V 31%) and `#2F2A28` rain-darkened mortar/shadow (H 17°, S 15%, V 18%)
  - **Subjective neutral:** `#35383E` wet slate-charcoal (H 220°, S 15%, V 24%).
  - **Controlled accent (7%):** `#9B7850` muted sodium-amber streetlamps & rain-stretched puddle reflections (H 32°, S 48%, V 61%).
  - **Withheld hue status (0% default):** Clean withdrawal makes the underground vault feel impossibly rare. *(Optional, only if the story brings physical residue or light out: allow at most **1–2%** at low chroma `#3F6863`, H 173°, S 39%, V 41% — never electric `#2CE8C6`.)*
- **Transition delta from Scene 4:** Bioluminescent hue cuts cleanly to **0%**, value ceiling drops **38 points** (99% → 61%), saturation pulls back sharply, steep downward diagonals relax into horizontal street calm.

---

### Interactive Game Guardrails (Protecting the Reveal)

- **UI, prompts & interactables:** Lock HUD icons, subtitles, and interaction highlights in Scenes 1–3 to each scene's subjective neutral or muted amber (`#A59779` → `#B58D60` → `#75604B`). **Never** default to cyan/teal quest markers or cool-blue outlines before Scene 4.
- **Player light / exposure clamping:** Any player-carried light source or inspection focus used inside Scene 3 must stay warm-neutral and dim—never bluish-white LED—so it cannot simulate the withheld hue on damp glass. Disable auto-exposure pumping in Scene 3b so dark floorboards stay truly dark before **4a**, and cap bloom in **4b** so emissive seeds keep crisp cyan-viridian cores rather than flooding the entire frame.
- **Grayscale playtest check:** Take one desaturated screenshot per beat; confirm Scene 1 reads flat mid-high gray, Scene 3b reads darker and compressed, and **4b** is the only frame spanning true black through glowing white.

*Assumptions:* Proposed hex codes are starting art-direction targets (no house palette was supplied), and interactive camera freedom means lighting, material reflectance, and level geometry carry spatial control rather than locked film lenses.
*Key trade-off:* Keeping Scene 3's conservatory foliage dried and desaturated—and resisting bright blue-green UI or moody rain glows beforehand—sacrifices early "lush indie game" screenshot pop so Scene 4 hits with unmistakable force.
