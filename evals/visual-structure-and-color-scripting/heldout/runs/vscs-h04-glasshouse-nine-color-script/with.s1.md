## *Glasshouse Nine* — 5-Scene Visual Structure & Color Script

```text
Intensity (0–100)
100 |                                          ● 94 (Vault)
 80 |                                        /   \
 60 |                         ● 62          /     \
 40 |             ● 48      /      \       /       \      ● 34
 20 |   ● 24    /          /     (hush ~40)         \___/
  0 +-------------------------------------------------------
       S1        S2         S3     floor-    S4       S5
     Office     Tram    Conservatory boards  Vault   Street
```

*Values below use HSV brightness (`V%`) and HSV saturation (`S%`).*

| Scene | Intensity | Spatial depth mode | Linear motif | Tonal reveal & owning lever | Gamut mask (hue slice) | Value band (`V`) | Max `S` (large / peak) | Withheld hue (`142°–156°`) |
| --- | ---: | --- | --- | --- | --- | --- | --- | --- |
| **1. Records Office** | **24** | Flat | Horizontal + grid verticals | Separated (`coincidence`) · **Art direction** | Narrow cool wedge (`202°–224°`) | 56%–89% | 10% / 15% | **0%** (banned) |
| **2. Commuter Tram** | **48** | Limited | Rhythmic verticals + soft curves | Mostly separated · **Lighting** (+ exposure hold) | Muted twilight split (`218°–238°` / `22°–38°`) | 22%–72% | 35% / 46% | **0%** (banned) |
| **3. Conservatory** | **62** *(→ ~40 at boards)* | Limited *(brief Ambiguous pocket)* | Broken curves + irregular verticals | Blended into shadow (`non-coincidence`) · **Lighting** (+ brief exposure dip) | Weathered ochre + violet-ash (`24°–42°` / `255°–285°`) | 10%–47% | 26% / 26% | **0%** (banned) |
| **4. Seed Vault** | **94** | Deep *(brief Open feel)* | Steep diagonals + radial shafts | Shadow snapping to stark separation · **Lighting** (+ exposure ramp) | Dark mood + withheld accent (`265°` / `25°` + **`149°–154°`**) | 6%–99% | 37% / **76%** | **12%** direct *(+18% bounce)* |
| **5. Midnight Street** | **34** | Limited | Balanced horizontals + verticals | Softened separation · **Lighting** | Cool slate wedge (`215°–238°`) + faint amber (`28°`) | 12%–68% | 31% / 43% | **0%–3%** *(optional echo)* |

### Three levers held back strictly for Scene 4
1. **Withheld hue — living emerald-mint (`142°–156°`):** Completely absent from Scenes 1–3. No green fluorescent office tint, no green transit seats or signal bulbs, no green moss/ivy in the conservatory, and **no teal/green UI or interaction prompts** (keep "inspect / interact" markers locked to each scene's pale neutral or muted accent until Scene 4).
2. **Full brightness range:** Scenes 1–3 cap either shadows (too high in S1) or highlights (too low in S3) so full `~6%–99%` contrast exists only once the vault opens.
3. **True deep converging space:** Perspective depth stays suppressed or layered until the floor gives way downward into Scene 4.

---

### Scene 1 — Sterile Municipal Records Office · Intensity `24`
*Quiet baseline built on **affinity** (visual similarity across depth, tone, line, and color so Scene 4 has maximum room to climb).*

- **Spatial mode & framing:** **Flat space** — camera planes run parallel to walls and filing rows; use a narrower field of view / long-lens framing to turn off converging perspective lines, depth haze, and strong size drop-offs. Evenly spaced desk partitions and ceiling light grids act as real **surface divisions** (in-frame architectural borders compressing space into tidy boxes). Closed, symmetrical frame.
- **Linear motif & shape energy:** Dominant **horizontals + even verticals**, hard 90° corners, zero diagonals. Metronomic spacing creates bureaucratic stillness.
- **Tone & owning lever:** **Coincidence of tone** (dark silhouettes of coats, binders, and desks read immediately against pale plaster walls). Value compressed into a flat upper-mid band (`V 56%–89%` — no true black, no blown white). Owned by **art direction**: matte painted surfaces, pale Formica, and even overhead fill dictate value rather than dramatic cast shadows.
- **Color script (narrow cool analogous wedge, `202°–224°`):**
  - **65% Dominant ground:** `#C5CBD1` (`210°`, `S 6%`, `V 82%`) — walls, cabinet sides, desk tops.
  - **25% Supporting range:** `#9BA4AD` (`210°`, `S 10%`, `V 68%`) metal drawers/floor tiles; `#D8DFE3` (`202°`, `S 5%`, `V 89%`) bleached ledgers and tube diffuser faces.
  - **10% Recessed shadow / trim:** `#7A8590` (`210°`, `S 15%`, `V 56%`) kickplates, under-desk shade.
  - **0% Accent** — color withheld entirely.
  - **Subjective neutral** *(the muted midpoint that reads as "gray" in this lighting)*: `#B0B6BC` (`210°`, `S 6%`, `V 74%`). Avoid raw `#808080`, which turns dingy pinkish-brown next to the cool blue-white tubes.
- **Playable watch-out:** Resist the genre habit of tinting municipal fluorescents sickly green — keep tubes cool steel-blue (`202°–210°`) and use slate or off-white exit signage so hue `142°–156°` stays untouched.

---

### Scene 2 — Old Commuter Tram at Dusk · Intensity `48`
*First controlled shift away from affinity: introduces motion, a deeper shadow floor, and warm/cool separation without rushing into full drama.*

- **Spatial mode & framing:** **Limited space** — stack parallel planes (foreground seats/poles, mid-plane scratched window glass, distant dusk building facades) separated by overlap and slight brightness steps, keeping strong angled vanishing lines OFF. Repeating window **mullions** partition the outside world into a ticking horizontal strip while closing the cabin frame around the player.
- **Linear motif & shape energy:** **Rhythmic verticals + drifting motion horizontals** softened by rounded seat backs and curved grab straps. Subtle off-vertical sway from passing overhead wires gives the first hint of instability without full diagonal urgency.
- **Tone & owning lever:** Mostly **coincidence**, with edges of foreground riders/poles dipping into **light non-coincidence** against dark seats while window reflections keep faces readable. Range widens and drops to `V 22%–72%`. Owned by **lighting** (warm overhead practicals vs. cooling exterior twilight), with an **exposure** hold preventing window sky glare from clipping white.
- **Color script (muted atmospheric split, `218°–238°` dusk vs. `22°–38°` tungsten/wood):**
  - **60% Dominant ground:** `#434D5E` (`218°`, `S 29%`, `V 37%`) shaded panels/glass; `#2C3240` (`222°`, `S 31%`, `V 25%`) exterior twilight blocks.
  - **30% Supporting range:** `#6E5647` (`23°`, `S 35%`, `V 43%`) worn wood slats/burgundy-brown upholstery; `#7D6959` (`27°`, `S 29%`, `V 49%`) dusk brick dust and tarnished brass.
  - **10% Controlled accent:** `#B88B63` (`28°`, `S 46%`, `V 72%`) tungsten cabin bulbs and passing sodium street smears.
  - **Subjective neutral:** `#636064` (`S 4%`, `V 39%`) — dusty ash midpoint between dusk slate and warm wood.
- **Transition delta from Scene 1:** Highlight ceiling drops `17` points (`89% → 72%`), shadow floor drops `34` points (`56% → 22%`), neutral darkens and warms slightly (`#B0B6BC → #636064`), and muted warm/cool tension replaces monochrome flatness.
- **Playable watch-out:** Avoid traditional green tram upholstery, green route numbers, or cyan interior LEDs; use faded tobacco-brown, worn oxblood-umber, and warm amber filaments.

---

### Scene 3 — Abandoned Botanical Conservatory · Intensity `62` *(drops to `~40` at the floorboards)*
*Builds quiet tension while starving the frame of both bright highlights and living color — setting up a stark silence directly before the hatch opens.*

- **Spatial mode & framing:** **Limited space** tightened by stacked iron bays, frosted glass arches, and overlapping dead foliage planes (soft haze dials back receding size contrast so full deep perspective stays unspent). Right as the player peers into the gap beneath the loosened floorboards, allow a **brief Ambiguous space pocket** — withholding scale, floor depth, and horizon cues for a beat or two before Scene 4 resolves them.
- **Linear motif & shape energy:** **Broken curves + irregular fractured verticals** — sagging fronds, cracked panes, and uneven spacing replace the tram's steady beat. Tension rises through irregularity rather than steep diagonal speed.
- **Tone & owning lever:** **Non-coincidence of tone** (structural details, pathways, and the seam in the floorboards sink near the brightness of surrounding shadows). Let audio take over during the pre-hatch **hush (~40 intensity)**: creaking boards, wind on loose glass, dripping condensation. Low, tightly capped range (`V 10%–47%`). Owned by **lighting** (grime-filtered skylight and deep unlit corners), backed by a subtle **exposure** pull-down when looking into the dark subfloor gap.
- **Color script (narrow weathered ochre + violet-ash, `24°–42°` / `255°–285°`):**
  - **65% Dominant ground:** `#27222D` (`267°`, `S 24%`, `V 18%`) soot-stained iron shadows and unlit stone; `#16141A` (`260°`, `S 23%`, `V 10%`) deep crevices and subfloor void.
  - **30% Supporting range:** `#5E5146` (`28°`, `S 26%`, `V 37%`) desiccated stalks, cracked clay, weathered floorboards, rusted ribs.
  - **5% Value-only mist (0% saturated accent):** `#78706A` (`26°`, `S 12%`, `V 47%`) thin dusk skylight veiled through dirty roof glass.
  - **Subjective neutral:** `#474348` (`288°`, `S 7%`, `V 28%`) — smoky violet-ash stone.
- **Transition delta from Scene 2:** Highlights fall another `25` points (`72% → 47%`), shadows plunge to `10%`, saturation contracts across the whole frame (`46%` lamp peak → `≤ 26%`), and the tram's amber warmth dries into dust and ash.
- **Playable watch-out:** Keep the conservatory **100% free of green** — no living ivy, algae, moss, verdigris patina, or cyan-tinted glass. Dormant/dead plants in ochre, ash, and rust make the underground vault feel impossibly alive on reveal.

---

### Scene 4 — Hidden Bioluminescent Seed Vault (Climax) · Intensity `94`
*Coordinated maximum contrast across every visual lever at once: spatial plunge, sharp diagonals, full brightness range, and the first appearance of the withheld hue.*

- **Spatial mode & framing:** **Deep space** (with a brief **Open space** impression on initial descent/entry as radiant verticals and spores spill past the camera edges with no flat horizon line). Switch immediately to crisp two-point / vertical converging lines — vaulted supports, tiered shelving, and foreground floorboard lip looming large against tiny receding racks — creating maximum scale jump and depth separation.
- **Linear motif & shape energy:** **Steep intersecting diagonals + ascending radial shafts** (structural braces, stair/ladder lines, and upward light beams converging toward the seed core). Suspended rounded pods sit inside sharp angular cages for peak shape contrast; dense, uneven rack rhythm amplifies visual energy.
- **Tone & owning lever:** **Non-coincidence snapping instantly into stark coincidence of tone** — the dark vault shell (`V 6%–20%`) frames glowing specimen pods and vessels (`V 90%–99%`) so the layout reads cleanly in half a second. Owned by **lighting** (self-luminous practical sources with crisp falloff and hard rim separation), reinforced by a brief, controlled **exposure** ramp mimicking eye adaptation as the darkness gives way — keeping pod cores tinted rather than blown pure white.
- **Color script (mood & accent pivot — dark obsidian/bronze vs. withheld emerald-mint `149°–154°`):**
  - **65% Dominant ground:** `#17121E` (`265°`, `S 40%`, `V 12%`) deep vault perimeter (corners falling to `V ~6%`); `#2B2533` (`266°`, `S 27%`, `V 20%`) damp masonry catching faint violet fill.
  - **23% Supporting range:** `#4E3D31` (`25°`, `S 37%`, `V 31%`, ~5% area) tarnished bronze/darkened timber framing linking back to Scene 3's boards; `#254F3D` (`154°`, `S 53%`, `V 31%`, ~18% area) restrained indirect green bounce across damp edges.
  - **12% Withheld climax accent:** `#36E58C` (`149°`, `S 76%`, `V 90%`, ~9% area) glowing seed pods and vessels; `#A3FCD0` (`150°`, `S 35%`, `V 99%`, ≤ 3% area) bright inner spore cores (kept visibly mint-tinted, never flat `#FFFFFF`).
  - **Subjective neutral:** `#282E2B` (`150°`, `S 13%`, `V 18%`) — damp moss-slate shadow neutral.
- **Transition delta from Scene 3:** Dynamic range more than doubles (`37` points → `~90` points), focal saturation jumps nearly `3×` (`26% → 76%`), space explodes downward from veiled frontal layers into steep deep perspective, and `149°–154°` enters roughly `115°–125°` away from Scene 3's violet-umber palette.
- **Playable watch-out:** Cap **direct high-chroma glowing green at ~12% screen area** — if bounce lights wash 70% of the walls neon green, contrast collapses and the pods flatten into flat mint soup. Protect deep `#17121E` negative space between racks.

---

### Scene 5 — Rainy Midnight Street · Intensity `34`
*Release back to calm visual affinity, echoing Scene 1's cool city world — permanently deepened by what happened underneath.*

- **Spatial mode & framing:** **Limited space** — return to layered parallel planes (foreground curb/rain sheet, mid-plane streetlights and wet tracks, opposite closed facade) without steep dramatic depth plunge. Vertical poles and roofline horizons close the frame peacefully again.
- **Linear motif & shape energy:** **Balanced horizontals + poised verticals** (wet curb bands, quiet storefronts, upright posts). Fine falling rain streaks lend only a soft, uniform surface diagonal without disturbing the calm structural skeleton.
- **Tone & owning lever:** **Softened coincidence of tone** — wet pavement speculars separate dark-mid silhouettes cleanly without harsh spotlight cuts (`V 12%–68%`). Owned by **lighting** (broad diffuse sky bounce across rain sheen and soft streetlight falloff).
- **Color script (cool midnight indigo-slate wedge `215°–238°` + subdued warm/optional echo):**
  - **65% Dominant ground:** `#212730` (`216°`, `S 31%`, `V 19%`) facades, sky, dark asphalt; `#3B4454` (`218°`, `S 30%`, `V 33%`) sky-lit wet road reflections.
  - **24% Supporting range:** `#5A6370` (`215°`, `S 20%`, `V 44%`) curbs, mist, ironwork, damp stone.
  - **8% Warm holdover accent:** `#AE8764` (`28°`, `S 43%`, `V 68%`) distant sodium lamp smear echoing Scene 2.
  - **0%–3% Optional faint vault echo:** `#4E7E68` (`152.5°`, `S 38%`, `V 49%`) — deploy only if justified by the scene's diegetic state (e.g., a muted green sheen on rain runoff near the grate); otherwise keep at `0%` (folded into `#3B4454`) so the vault remains sealed behind the player.
  - **Subjective neutral:** `#414750` (`216°`, `S 19%`, `V 31%`) — rain-darkened echo of Scene 1's `#B0B6BC` (`210°`).
- **Transition delta from Scene 4:** Luminance ceiling drops `31` points (`99% → 68%`), peak chroma is cut roughly in half (`76% → 38%–43%`), converging diagonals settle back to quiet horizontal/vertical planes, and the living emerald-mint withdraws to a whisper (or vanishes completely).

---

*Assumption:* Camera framing, exact scene runtimes, and UI prompt style are unstated in the brief, so spatial cues assume controlled exploration cameras rather than locked side-scrolling cuts; adjust lens focal lengths accordingly in-engine.
*Key trade-off:* Keeping the abandoned conservatory strictly green-free and Scene 4's high-chroma pods near ~12% screen area demands discipline during environment lighting and post-processing, but protects the perceptual punch of the vault reveal better than boosting bloom or saturation globally.
