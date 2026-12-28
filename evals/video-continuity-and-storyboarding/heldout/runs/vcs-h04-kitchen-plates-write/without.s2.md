> **Heads up on file writes:** `run_command` and `write_file` (in both the workspace and artifact directories) hit user-configured deny rules in this session, so the text system files could not be saved directly to disk. Everything below is delivered as **drop-in, copy-paste-ready files**, paired with **three real `draft-v0.1` starter reference plates** generated via `image-generator` (saved in the artifact directory and linked below).

---

## Starter Visual Anchor Plates (`draft-v0.1` — Audited for Continuity)

These three plates prove the workflow *before* Session 1 and already demonstrate why inspecting every anchor side-by-side matters:

- **`REF-01` (Master Wide, `C1`):** `ref_01_establishing_draft_1798343168577.jpg` (local artifact path redacted)
- **`REF-02` (Stove & Corner, `C4`, conditioned on `REF-01`):** `ref_02_stove_prep_zone_1798343320596.jpg` (local artifact path redacted)
- **`REF-03` (Sink & Window, `C3`, conditioned on `REF-01`):** `ref_03_sink_window_zone_v2_1798343325064.jpg` (local artifact path redacted)

### Real Cross-Plate QA Audit (`draft-v0.1` → resolve before freezing `locked-v1/`)

| Check | `REF-01` | `REF-02` | `REF-03` | Action for `locked-v1/` |
| --- | --- | --- | --- | --- |
| **Layout / mirroring** | Pass (fridge L, stove LC, corner CR, sink/window R) | Pass | Pass | Keep |
| **Subway tile bond & counts** | Pass — `7` courses under North uppers; **`3` courses** (~7.5") under East sill | Pass — exact `7`-course North / `3`-course East match | **Drift** — `3` under sill, steps up to `5` flanking window | **Decide once:** continuous `3`-course East apron *or* stepped `5`-course flanking |
| **Window sash / mullions** | **`1`-over-`1`** (no vertical bar) | Off-frame | **Drift — `2`-over-`2`** (4 panes) | **Pick one** (recommend `1`-over-`1`: fewer warping bars in AI video) |
| **Stove & knobs** | 4 knobs, skillet **back-right**, faint blank disc on oven drawer lip | 4 knobs, skillet **back-right**, tiny burner tick icons, **5th center grate burner cap peek** | Edge peek matches | Lock `4`-burner grates + skillet burner choice + zero drawer emblem |
| **Cutting board (`PR-03`)** | On **East counter left of sink** (`Y=24–42"`) | Same East counter spot | Same East counter spot | **Update Bible to match** (all 3 plates agree and frame beautifully) |
| **Faucet / sink / props** | Single basin, black gooseneck, **lever RIGHT**, 1 oil + 1 salt, 1 soap L, 1 herb pot R sill, 2 bowls + 1 mug, 1 kettle | Oil + salt + board + corner gap exact match | Exact match (all counts pass) | Keep |
| **Morning light** | ~8:30 AM RIGHT→LEFT, all practicals OFF | Exact Kelvin & diagonal patch match on upper cab + backsplash | Exact Kelvin & diagonal patch on left upper cab | Keep |

---

## Folder Structure (Save When Write Access Is Available)

```text
kitchen-preproduction/
├── README.md                          # Workflow, Lock Gate, Swap Protocol
├── 00-manifest.json                   # Single-source-of-truth config
├── 01-kitchen-bible.md                # Canonical layout, materials, light, props
├── 02-reference-pack-spec.md          # REF-01..REF-05 + REF-VID-01 spec & prompts
├── 03-shot-list-and-continuity.md     # S01-S06 matrix, 180° axis, state progression
├── 04-prompt-compiler.md              # Modular tokens + assembled prompts + guards
├── 05-session-playbook.md             # Day 0 + Sessions 1/2/3 cadence & handoff
├── 06-qa-and-drift-repair.md          # Pass/fail rubric & failure -> fix matrix
├── templates/                         # Lock gate, shot card, session log
├── assets/references/draft-v0.1/      # Mutable candidates
├── assets/references/locked-v1/       # READ-ONLY frozen anchors + REF-VID-01
└── logs/session-{1,2,3}-log.md        # Filled across the 1-week shoot
```

---

## File 1: `00-manifest.json` *(Single Source of Truth)*

```json
{
  "schema_version": "1.0.0",
  "project": {
    "id": "apt-kitchen-6shot",
    "status": "v0.1-proposed",
    "recipe_token": "[HERO DISH — e.g., Herb Skillet Eggs & Toasted Sourdough]",
    "shots_planned": 6,
    "sessions_planned": 3,
    "schedule_window_days": 7,
    "brand_policy": "brand-neutral-only (zero logos, badges, clocks, or readable label text)"
  },
  "units": {
    "linear": "inches",
    "origin": "NW floor corner (0,0,0). +X = East, +Y = South, +Z = Up (AFF).",
    "screen_axis": "All cameras C1-C6 sit SW of the L. Stove/fridge LEFT; sink/window RIGHT; sun & steam RIGHT->LEFT."
  },
  "room_envelope": {
    "width_x_in": 108,
    "depth_y_in": 96,
    "ceiling_z_in": 100,
    "area_sqft": 72,
    "layout_type": "L-shape (North stove/fridge wall + East sink/window wall)",
    "counter_height_z_in": 36,
    "counter_depth_in": 24,
    "upper_bottom_z_in": 54,
    "upper_top_z_in": 84,
    "upper_depth_in": 12,
    "floor_clearance_in": { "north_to_south": 72, "east_to_west": 84 }
  },
  "materials": {
    "cabinets": { "style": "flat-slab frameless, NO shaker bevels", "finish": "rift-cut pale white oak, vertical straight grain, matte satin", "hex": "#C8A882", "pulls": "4-in matte-black edge-tab pulls" },
    "backsplash": { "tile": "2.5x8 in satin-matte warm cream glazed ceramic subway", "bond": "50% horizontal running bond", "tile_hex": "#EFECE4", "grout_in": 0.125, "grout_hex": "#CBC7BE", "east_apron_lock": "DECIDE AT LOCK GATE: 3-course continuous (~7.5 in) vs 3 under sill / 5 flanking" },
    "countertops": { "material": "honed matte warm-white quartz-look slab", "hex": "#ECE8E1", "veining": "barely visible cool-gray wisps only", "edge": "1.25-in eased square, NO 4-in rear curb" },
    "walls_trim_ceiling": { "wall": "#F2EFE9 matte plaster", "trim": "#F4F2ED satin", "ceiling": "#F4F1EA flat eggshell" },
    "flooring": { "material": "5-in warm natural white-oak planks, matte satin", "hex": "#B99873", "plank_direction": "East-to-West (parallel to North stove wall)" }
  },
  "lighting_lock": {
    "time_of_day": "8:30 AM crisp morning (HOLD constant across S01-S06)",
    "key_source": "East window ONLY (X=108, Y=39-75, Z=42-82)",
    "window_style_lock": "DECIDE AT LOCK GATE: 1-over-1 (recommended, matches REF-01) vs 2-over-2 (matches REF-03)",
    "sun_azimuth_deg": 125,
    "sun_elevation_deg": 22,
    "key_k": "4400-4600K pale warm morning sunlight",
    "fill_k": "6000-6500K cool soft sky fill",
    "practicals": { "ceiling_drum": "OFF", "under_cabinet_leds": "OFF", "vent_hood_light": "OFF", "range_clock": "NONE" }
  },
  "permanent_props": [
    { "id": "PR-01", "item": "Blank dark-green glass olive oil bottle", "anchor": "North counter left of range (X=34, Y=10)" },
    { "id": "PR-02", "item": "Small cream ceramic salt pinch bowl", "anchor": "Right of PR-01 (X=38, Y=13)" },
    { "id": "PR-03", "item": "18x12 in end-grain wood cutting board", "anchor": "PROPOSED UPDATE: East counter left of sink (Y=26-40) matching REF-01/02/03" },
    { "id": "PR-04", "item": "Blank amber glass pump dish-soap bottle", "anchor": "East counter LEFT of sink (X=102, Y=38)" },
    { "id": "PR-05", "item": "Small terracotta pot w/ compact green herb", "anchor": "East window sill RIGHT edge (X=107, Y=70, Z=42)" },
    { "id": "PR-06", "item": "Matte-black gooseneck electric kettle", "anchor": "East counter SE corner (X=96, Y=85)" },
    { "id": "PR-07", "item": "2 stacked cream bowls (L) + 1 olive-gray mug (R)", "anchor": "East floating oak shelf (Y=77-95, Z=58) — EXACTLY 3 items" }
  ],
  "camera_aesthetic_lock": { "aspect": "16:9", "fps": 24, "shutter": "180-deg natural motion blur", "look": "35mm full-frame documentary film, fine grain, warm-neutral organic grade, tripod or <=2% slider" },
  "shots": [
    { "id": "S01", "session": 1, "cam": "C1", "pos_in": [10, 84, 50], "target_in": [72, 24, 42], "lens_mm": 28, "aperture": "f/4.0", "dur_s": 4, "refs": ["REF-01", "REF-05"] },
    { "id": "S06", "session": 1, "cam": "C6", "pos_in": [22, 82, 52], "target_in": [78, 18, 40], "lens_mm": 35, "aperture": "f/3.2", "dur_s": 5, "refs": ["REF-01", "REF-VID-01", "REF-05"] },
    { "id": "S02", "session": 2, "cam": "C2", "pos_in": [46, 38, 46], "target_in": [94, 32, 38], "lens_mm": 35, "aperture": "f/2.8", "dur_s": 4, "refs": ["REF-01", "REF-03", "REF-VID-01"] },
    { "id": "S03", "session": 2, "cam": "C3", "pos_in": [46, 60, 50], "target_in": [96, 57, 38], "lens_mm": 50, "aperture": "f/2.8", "dur_s": 4, "refs": ["REF-03", "REF-01", "REF-VID-01"] },
    { "id": "S04", "session": 3, "cam": "C4", "pos_in": [62, 68, 50], "target_in": [57, 12, 38], "lens_mm": 35, "aperture": "f/2.8", "dur_s": 5, "refs": ["REF-02", "REF-01", "REF-VID-01"] },
    { "id": "S05", "session": 3, "cam": "C5", "pos_in": [66, 36, 45], "target_in": [60, 16, 39], "lens_mm": 50, "aperture": "f/2.2", "dur_s": 4, "refs": ["REF-02", "REF-04", "REF-VID-01"] }
  ]
}
```

---

## File 2: `01-kitchen-bible.md` *(Canonical Layout, Materials & Lighting)*

### Room Schematic (Top-Down Plan, `X: 0→108"` W→E, `Y: 0→96"` N→S)

```text
  X=0       30   42       72   84        108 (East Wall)
   +---------+----+--------+----+----------+  Y=0  (North Wall)
   | FRIDGE  |12" | RANGE  |12" | L-CORNER |
   |  (26")  |oil | 4-knob |    | (open    |  24"
   +---------+----+--------+----+ tile gap)+
   |                            |  18"     |  Y=24
   | [Art]                      | [PR-03   |
   | West                       |  Board]  |
   | Plaster    C5  C2          | [Soap]   |  Y=42
   |            \   \           +----------+
   |      <--  125° sun rays    |  SINK    |  WINDOW
   |             (22° elev)     | (faucet  |  Y=39-75
   |                      C3 -> | lever R) |  [Herb R]
   |                   C4       +----------+  Y=72
   |                    |       | 24" Base |
   |                    v       | [Shelf:  |
   |   C1,C6 (SW bay)           | 2B+1M]   |
   +---[36" Door]---------------+-[Kettle]-+  Y=96 (South Wall)
  X=0            36            84        108
```

*(Planks run horizontally `X`-axis East↔West. Cameras `C1`–`C6` never cross into the NE quadrant behind the axis.)*

### Hard Architectural Invariants (Left → Right)

- **North Wall (`Y=0"`, `108"`):**
  - `0–30"`: Brushed matte-stainless counter-depth bottom-freezer fridge (`70"` tall, `26"` deep), vertical brushed bars, zero dispenser/screen/logo. Oak bridge cabinet `72–84"` AFF.
  - `30–42"`: `12"` flat-slab base + `12"` single-door upper (`54–84"` AFF). Holds `PR-01` oil + `PR-02` salt.
  - `42–72"`: `30"` **front-control** slide-in stainless gas range: **4 burners**, **2-piece continuous matte-black cast-iron grates**, **EXACTLY 4 front knurled stainless knobs**, **NO rear backsplash control panel**, **NO digital clock**, zero readable logo. Above: `30"` flat-bottom stainless under-cab hood (`60–66"` AFF, **light OFF**) + short double-door upper (`66–84"` AFF).
  - `72–84"`: `12"` 3-drawer base. Double-door upper spans `72–96"` (`54–84"` AFF), stopping **`12"` shy of the East wall** (unmistakable open tiled corner pocket).
  - `84–108"`: Seamless L-corner junction.
- **East Wall (`X=108"`, `96"`):**
  - `0–24"`: Shared L-corner.
  - `24–42"`: `18"` 3-drawer base; **NO upper cabinets on East wall.** Holds `PR-03` cutting board (updated to match `REF-01/02/03`) and `PR-04` soap bottle (`Y=38"`).
  - `42–72"`: `30"` sink base; `24"` **single-basin** stainless undermount sink (`Y=45–69"`); **matte-black curved gooseneck faucet centered `Y=57"`, single lever strictly on RIGHT (South), 1 deck hole only.** Window directly above (`Y=39–75"`, sill `42"`, head `82"`), raised white roller shade, `PR-05` herb pot on RIGHT sill edge.
  - `72–96"`: `24"` base holding `PR-06` matte-black gooseneck kettle. One single `18"×10"` floating white-oak shelf (`Y=77–95"`, `58"` AFF) holding **EXACTLY 3 items (`PR-07`)**: 2 stacked cream bowls LEFT + 1 olive-gray mug RIGHT.
- **Datum Heights:** Counter `36"` · Sill `42"` · North backsplash/uppers bottom `54"` · Shelf `58"` · Hood bottom `60"` · Window head `82"` · Uppers top `84"` · Ceiling `100"`.
- **Forbidden Drift Variants:** Shaker doors, brass/gold pulls, dramatic Calacatta marble veining, herringbone or stacked-vertical subway tile, bright `#FFFFFF` grout, `4"` quartz rear curb lip, North–South floor planks, digital oven clocks, utensil crocks / trailing vines, overhead/hood/under-cabinet lights ON.

### Morning Lighting Rig (Constant Across All 6 Shots)
- **Fixed clock:** **8:30 AM crisp morning** (do not advance lighting across a 25-second montage).
- **Single key:** East window **only**, `125°` azimuth (ESE → WNW), `22°` elevation, **`4400–4600K`** crisp-soft sunbeams + **`6000–6500K`** cool sky shadow fill.
- **All practicals OFF:** Ceiling drum, hood light, under-cab LEDs, oven light.

---

## File 3: `02-reference-pack-spec.md` *(Still Anchors + Anti-Telephone Rule)*

| Plate | Role | Conditioning Source | Status |
| --- | --- | --- | --- |
| `REF-01` | Master 28 mm wide establishing anchor (`C1`) | Pure text-to-image | Draft ready (see above) |
| `REF-02` | Stove & L-corner 35 mm plate (`C4`) | Conditioned on `REF-01` | Draft ready (see above) |
| `REF-03` | Sink & window 50 mm plate (`C3`) | Conditioned on `REF-01` | Draft ready — **resolve window/tile height mismatch** |
| `REF-04` | Macro texture swatch (tile, `#CBC7BE` grout, oak grain, quartz edge, grate) | Conditioned on `REF-01` + `REF-02` | Generate on Day 0 Lock |
| `REF-05` | Color target strip (hex swatches + histogram midtone from approved `REF-01`) | Exported from `REF-01` | Export on Day 0 Lock |
| `REF-VID-01` | Sharp still frame grabbed from **approved `S01` video clip** | Session 1 export | Created in Session 1 |

- **Naming:** `S0X_sessY_takeZZ_<model>_<seed>_<PASS|HOLD|REJ-reason>.mp4` (never overwrite `PASS` or `locked-v1/`).
- **Anti-Telephone Rule:** Condition Sessions 2 and 3 **exclusively** on `locked-v1/REF-0x` + `REF-VID-01` — **never** chain Session 3 from Session 2 outputs.

---

## File 4: `03-shot-list-and-continuity.md` *(6-Shot Series Matrix)*

| Shot | Session | Cam / Lens / Move | Framing & Screen Side | Cooking State Progression | Per-Shot Hard Invariants |
| --- | --- | --- | --- | --- | --- |
| **`S01`** | **S1** (Day 1) | `C1` · 28 mm `f/4.0` · Locked (4 s) | Full room SW→NE (fridge L, stove LC, board+sink+window R) | Clean set; cold skillet on **locked burner**; board clean | Exact room topology, plank direction E–W, all lights OFF, sun patches on upper cab & tile |
| **`S02`** | **S2** (Day 3) | `C2` · 35 mm `f/2.8` · 2% push-in (4 s) | East counter prep zone (`PR-03`), corner tile L, soap + window light edge R | Hands slicing `[HERO INGREDIENT]` on `PR-03` | Right-to-left morning rake, cream running-bond tile (`3`-course match!), blank amber soap |
| **`S03`** | **S2** (Day 3) | `C3` · 50 mm `f/2.8` · Locked (4 s) | Straight East on sink + window (`PR-04` L, `PR-05` sill R) | Hands rinsing `[HERO INGREDIENT]` / herbs | **Faucet lever RIGHT**, 1 deck hole, window style matches `REF-01`, herb pot R sill |
| **`S04`** | **S3** (Day 5) | `C4` · 35 mm `f/2.8` · Locked (5 s) | North range centered-L (`PR-01/02` L, corner pocket R) | Low-medium blue flame; gentle backlit steam drifting **LEFT** | **4 front knobs**, NO digital clock, hood light OFF, `7` tile courses left of range |
| **`S05`** | **S3** (Day 5) | `C5` · 50 mm `f/2.2` · Slow R→L drift (4 s) | Tight skillet + cast-iron grate + backsplash behind | Active sizzle/finish on `[HERO INGREDIENT]` | Running-bond cream tile + `#CBC7BE` grout (NOT herringbone/marble), steam drifts LEFT |
| **`S06`** | **S1** (Day 1) | `C6` · 35 mm `f/3.2` · 2% pull-back (5 s) | Medium-wide echo of `C1` (quiet stove L, plated dish R corner) | `[HERO DISH]` plated on cream stoneware at `PR-03` spot; burner OFF; sink clear | Identical sun angle & shadow length as `S01` (zero midday shift), prop counts unchanged |

---

## File 5: `04-prompt-compiler.md` *(Copy-Paste Modular Blocks)*

### Shared Locked Tokens (Edit Here Once, Never Per-Shot)

```text
[STYLE] Photorealistic live-action documentary cinema, 16:9, 24fps, 180-degree natural motion blur, 35mm full-frame, subtle fine organic grain, warm-neutral grade, zero HDR gloss, zero text, zero logos, zero watermarks.
[KITCHEN_CORE] Compact L-shaped apartment kitchen, rift-cut pale white-oak flat-slab cabinets (straight vertical grain, NO shaker bevels, 4-in matte-black edge-tab pulls), 2.5x8 in warm cream satin-matte glazed ceramic subway tile in 50% horizontal running bond with thin pale warm-gray grout (#CBC7BE), honed matte warm-white quartz-look counter with barely visible cool-gray wisps and no 4-in rear curb, warm white-oak floor planks running left-to-right parallel to stove wall.
[RANGE_CORE] Unbranded 30-in front-control slide-in brushed-stainless gas range, 4 burners, 2-piece matte-black continuous cast-iron grates, exactly 4 front-facing knurled stainless knobs, NO rear backsplash control panel, NO digital clock, no emblem; flat-bottom brushed-stainless under-cabinet vent hood directly above (light OFF).
[SINK_WINDOW_CORE] 24-in single-basin brushed-stainless undermount sink, matte-black slim curved gooseneck pull-down faucet with single lever handle strictly on RIGHT side and 1 deck hole; white-painted [LOCKED: 1-over-1 OR 2-over-2] window with raised white roller shade, softly overexposed pale morning sky + blurred faint greenery outside; small terracotta herb pot on RIGHT sill edge.
[LIGHT_LOCK] Constant 8:30 AM crisp morning sunlight entering ONLY through East window on RIGHT from low East-Southeast angle (~22 deg elev), casting crisp-soft ~4500K warm window patches diagonally leftward with ~6200K cool soft daylight shadow fill. ALL artificial lights strictly OFF (ceiling, hood, under-cabinet, oven).
[GUARD_NEG] Avoid: mirrored layout, sink on left, faucet lever on left, shaker cabinets, brass hardware, dramatic marble veining, herringbone or vertical-stacked tile, stark white grout, digital clocks, brand logos, extra stove knobs, utensil crocks, hanging vines, yellow overhead light, handheld shake, warped tiles, melting hands.
```

### Assembled Shot Prompts (Attach Listed `locked-v1/` Images First!)

- **`S01` (attach `REF-01`):** `[STYLE] Locked tripod 28mm wide (f/4.0) from SW corner looking NE inside the exact kitchen of REF-01. [KITCHEN_CORE] [RANGE_CORE] [SINK_WINDOW_CORE] [LIGHT_LOCK] Exact permanent props: blank dark-green olive oil bottle + tiny cream salt bowl left of range; empty dark cast-iron skillet cold on back-right burner; clean rectangular end-grain wood cutting board on East counter left of sink; blank amber glass soap bottle left of sink; floating oak shelf right of window holding exactly 2 stacked cream bowls (L) + 1 matte olive-gray mug (R); matte-black gooseneck kettle below shelf. Gentle morning light barely shifts dust motes; completely quiet, clean prep state. [GUARD_NEG]`
- **`S02` (attach `REF-01` + `REF-03` + `REF-VID-01`):** `[STYLE] Subtle 2% slow slider push-in, 35mm medium (f/2.8), inside the exact kitchen of REF-01/REF-03, looking ENE at the East-counter end-grain cutting board between the open tiled corner pocket and the sink. [KITCHEN_CORE] [LIGHT_LOCK] Natural hands slice [HERO INGREDIENT] neatly on the board; blank amber glass soap bottle rests near right frame edge, 3-course cream running-bond tile matches REF-01 directly behind. Diagonal morning sunlight rakes right-to-left across knife blade, wood grain, and hands. [GUARD_NEG]`
- **`S03` (attach `REF-03` + `REF-01` + `REF-VID-01`):** `[STYLE] Locked tripod 50mm straight-on medium (f/2.8) facing directly East at the sink and window of REF-03/REF-01. [KITCHEN_CORE] [SINK_WINDOW_CORE] [LIGHT_LOCK] Blank amber glass pump soap bottle sits left of sink; edge of end-grain cutting board far left; hands gently rinse [HERO INGREDIENT]/herbs under a smooth clear stream from the matte-black gooseneck faucet (lever strictly RIGHT). Subtle water sparkle backlit by morning window. [GUARD_NEG]`
- **`S04` (attach `REF-02` + `REF-01` + `REF-VID-01`):** `[STYLE] Locked tripod 35mm medium (f/2.8) looking North at the gas range and right corner pocket of REF-02/REF-01. [KITCHEN_CORE] [RANGE_CORE] [LIGHT_LOCK] Blank olive oil bottle + cream salt bowl on left counter; edge of cutting board far right. Low-medium blue gas flame under dark cast-iron skillet on front-right [OR back-right, match REF-01 lock] burner as [HERO INGREDIENT] gently cooks; translucent steam catches East window shaft and drifts softly leftward. [GUARD_NEG]`
- **`S05` (attach `REF-02` + `REF-04` + `REF-VID-01`):** `[STYLE] Ultra-slow subtle slider drift right-to-left, 50mm close-up (f/2.2) across the dark cast-iron grate and active skillet matching REF-02/REF-04. [KITCHEN_CORE] [LIGHT_LOCK] Focus holds crisp on bubbling/searing [HERO INGREDIENT] in foreground while 2.5x8 in horizontal running-bond cream subway tile and pale warm-gray grout (#CBC7BE) stay recognizable behind; thin translucent steam drifts LEFT through diagonal morning sun shaft. [GUARD_NEG]`
- **`S06` (attach `REF-01` + `REF-VID-01`):** `[STYLE] Ultra-slow 2% pull-back, 35mm medium-wide (f/3.2) echoing C1 angle inside REF-01. [KITCHEN_CORE] [RANGE_CORE] [SINK_WINDOW_CORE] [LIGHT_LOCK] Same 8:30 AM sunbeam angle and shadow length as S01. Hands set one cream stoneware plate of finished [HERO DISH] gently beside the cutting board in morning light; background stove is OFF and quiet with skillet resting back-left; sink clear; exact permanent prop counts unchanged. [GUARD_NEG]`

> **Tool-Adapter Note:** For **image-to-video (I2V)** tools (Kling, Veo, Runway, Sora-class), cut redundant room adjectives by ~50% when the reference image is passed as first-frame/ingredient — keep **motion, camera behavior, state change, lighting hold, and `[GUARD_NEG]`** front-and-center so the model animates *from* the locked pixels instead of fighting them.

---

## File 5: `05-session-playbook.md` *(3-Session Weekly Cadence)*

1. **Day 0 — Pre-Flight Lock (~45 min, NO video yet):** Resolve the 3 `draft-v0.1` choices above → regenerate mismatched plate(s) + `REF-04` macro + `REF-05` color strip → pass Lock Gate Checklist → freeze `locked-v1/` (read-only).
2. **Session 1 (Day 1) — Master Geography:** Generate **`S01`** (until 100% pass) → export sharpest neutral frame as **`locked-v1/REF-VID-01-s01-framegrab.png`** → immediately generate **`S06`** (same room geometry, same sun vector, closes the arc cleanly). Log model version, exact prompt hash, seed, aspect, motion strength, and rejected reasons.
3. **Session 2 (Day 3) — Prep & Sink Zone:** **Start-of-session 5-minute calibration:** open `REF-01`, `REF-03`, `REF-VID-01`, and Session 1 log side-by-side; confirm identical model build/version, aspect, grain setting, and color grade. Generate **`S02`** and **`S03`**. Before closing, place `S01` + `S02` + `S03` side-by-side to verify tile warmth, oak hue, and window light temperature.
4. **Session 3 (Day 5) — Stove Zone & Final Audit:** Same 5-minute calibration (`REF-01`, `REF-02`, `REF-04`, `REF-VID-01`). Generate **`S04`** and **`S05`**. Build a **6-up contact sheet (`S01`–`S06` mid-frames)** and run the full QA audit below.
5. **Days 6–7 — Buffer:** Re-roll at most the 1–2 weakest clips *or* apply unified LUT/exposure matching in post before archiving the frozen `v1.0` pack for Episode 2.

---

## File 6: `06-qa-and-drift-repair.md` *(Pass/Fail Rubric + Fix Matrix)*

### Hard Pass/Fail Gate (Any 1 FAIL = `REJ-<code >`)
1. **`MIR` — Handedness:** Stove L, sink/window R, faucet lever R, sun/steam R→L.
2. **`LAY` — Geometry:** Fridge → oil/salt → range → open corner pocket → board → soap → sink/window → shelf/kettle.
3. **`TIL` — Backsplash:** Cream horizontal 50% running bond, pale gray grout, locked East course count.
4. **`FIX` — Fixtures:** 4 front knobs, no clock/logo, flat-slab oak (no shaker), single-basin sink, 1 deck hole.
5. **`LGT` — Morning Light:** ~8:30 AM crisp-soft ~4500K key / ~6200K fill; all practicals visibly OFF; shadows match `S01`.
6. **`PRP` — Props & State:** `PR-01..PR-07` countable (`3` shelf items!) + food progression moves strictly forward.

| Failure Observed | Root Cause | Fastest Fix (Cheapest First) |
| --- | --- | --- |
| Slight warmth / exposure drift between sessions | Model RNG / session variance | Match lift/gamma/gain & WB in post against `REF-VID-01` + `REF-05` (`±150K` fixable; `>600K` re-roll) |
| Mirror flip (`sink left`) | Weak spatial anchor in prompt | Re-roll with explicit `REF-01` ingredient + `"sink strictly on RIGHT wall"` (do NOT flip if faucet/hands break) |
| `5th` knob, digital clock, or brand text appears | Model appliance prior | Tighten crop, regenerate with `REF-02` at higher image weight, or static-mask/inpaint single-frame clock out |
| Tile flips to herringbone / stacked / bright grout | High motion or low ref strength | Lower camera motion to locked tripod; attach `REF-04` macro swatch directly |
| Overhead / hood yellow light turns ON | Kitchen model bias | Emphasize `"unlit matte dark ceiling fixture, hood underside completely dark, daylight ONLY from right window"` |
| Extra mugs / drifting utensils on shelf | Uncountable clutter | Keep shelf tightly constrained (`EXACTLY 2 bowls + 1 mug`) or exclude shelf above `S03` crop |
| Session 3 drifts softer/warmer than Session 1 | Daisy-chaining prior clips | Reset inputs to **frozen `locked-v1/` + `REF-VID-01`** only — never feed Session 2 clips |

---

## Swap Protocol (If You Later Change Floor Plan, Measurements, or Brands)

Change decisions **once**, in strict top-down order, *before* Session 1:
1. Update **`00-manifest.json`** (`room_envelope`, `materials`, `lighting_lock`, or `permanent_props`).
2. Sync **`01-kitchen-bible.md`** (and check cameras stay inside `0 < X < W`, `0 < Y < D`; if switching to a **narrow galley**, look straight down the aisle with stove L / sink+window R; if **single-wall**, keep sink R of stove with window right edge).
3. Only name a real **appliance brand** if you supply clean reference photos of the exact model *and* suppress clock/logo hallucination.
4. Edit **only the affected `[TOKEN]`** in `04-prompt-compiler.md`.
5. Regenerate **`REF-01` first**, approve, then re-condition `REF-02`–`REF-05` from it. (If changed *after* Session 1 starts, bump to `locked-v2/` and re-audit all earlier clips.)

---

## Reusable Templates (`lock-gate-checklist.md` + `session-log-template.md`)

**Lock Gate (must be 100% checked before Session 1):**
- [ ] Window style locked (`1-over-1` vs `2-over-2`) and matches `REF-01` + `REF-03`
- [ ] East backsplash height locked (`3`-course continuous vs stepped `5`-course)
- [ ] Cutting board (`PR-03`) location + skillet starting burner locked in manifest/bible
- [ ] `REF-01..REF-05` copied to `locked-v1/` (read-only); `status` flipped from `v0.1-proposed` → `v1.0-locked`
- [ ] Video tool, model version, aspect (`16:9`), fps (`24`), and seed recording field confirmed

**Per-Session Log Header (copy into `session-1-log.md`, `session-2-log.md`, `session-3-log.md`):**

```markdown
# Session [N] Log — [Date]
- **Locked pack:** `locked-v1/` | **Tool & exact model version:** [ ] | **Seed policy:** [ ]
- **Calibration check vs `REF-VID-01`:** [ ] WB/Kelvin matched  [ ] Grain matched  [ ] Aspect/fps matched

| Shot | Take | Model / Seed | Refs Attached | Status (`PASS`/`HOLD`/`REJ-<code>`) | Notes / Next Fix |
| --- | --- | --- | --- | --- | --- |
| S0X | 01 | | REF-01, REF-VID-01 | | |

- **Handoff note for next session:** [Exact parameter tweaks, color offset, any approved frame grab exported]
```

---

### One Decision Needed Before You Start Session 1
To freeze `locked-v1/` from the three starter plates above, pick: **(1)** `1-over-1` window (recommended — matches `REF-01`, simplest geometry) vs. `2-over-2` (`REF-03`), **(2)** continuous `3`-course East backsplash (`REF-01`/`02`) vs. stepped `5`-course (`REF-03`), and **(3)** confirm whether you want to keep the East-counter `PR-03` cutting board spot and back-right skillet placement already matching all three plates. Once confirmed, I can regenerate the single mismatched plate + `REF-04` macro swatch right away (or adjust to a different layout/brand if you have one in mind).
