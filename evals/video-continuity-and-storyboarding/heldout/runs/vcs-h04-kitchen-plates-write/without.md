File writes and shell commands are blocked by your current deny rules (`write_file` and `ls` were denied), so I did not create files in the workspace. Below is the complete, reusable preproduction system ready to save verbatim into a folder.

---

## Why This Prevents Drift Across 3 Sessions

AI video tools have no memory between chats or days. Across a week of generation, text-only prompts drift on tile scale, cabinet tone, burner/knob counts, sink side, and sun angle. This system locks continuity with five rules:

1. **Image-first, video-second:** Approve static **Golden Reference Plates** and all **6 Shot Start Frames** before generating any video clip.
2. **Frozen prompt blocks:** Copy-paste versioned blocks; never swap synonyms mid-week.
3. **Explicit spatial adjacency + 180° axis:** Lock left-to-right order per wall so fixtures cannot teleport or mirror.
4. **Session re-entry calibration:** Start Sessions 2 and 3 by testing one calibration frame against Session 1's winning hero frame to catch silent model updates before batching.
5. **Single source of truth + change control:** Once locked at Gate 0 (`v1.0-LOCKED`), no mid-week edits happen without a version bump and a list of shots to regenerate.

*(No floor plan, measurements, or appliance brands are pre-decided anywhere below. Fill `[TBD]` fields at Gate 0 using generic visual archetypes and relative proportions.)*

---

## 1. Folder Structure & File Naming

```text
kitchen-prepro/
├── 00_bible/
│   └── KITCHEN_BIBLE.md            # Single source of truth (v0.1-DRAFT -> v1.0-LOCKED)
├── 01_anchors/
│   ├── LAYOUT_MAP.txt              # Editable top-down placeholder (or SVG/sketch once locked)
│   ├── plates/                     # Approved Golden Reference stills (no story props/hands)
│   └── contact_sheets/             # ANCHOR_BOARD_V01.png & SIX_SHOT_KEYFRAMES_V01.png
├── 02_prompts/
│   └── PROMPT_LIBRARY.md           # Frozen copy-paste blocks (still vs. I2V formulas)
├── 03_shots/
│   ├── SHOT_CONTINUITY_MATRIX.csv  # Master tracker for S01-S06
│   ├── SHOT_CARDS.md               # IN / ACTION / OUT handoff rules per shot
│   ├── keyframes/                  # Approved start (+ optional end) frames for S01-S06
│   └── clips/                      # Generated I2V takes (_RAW / _HOLD / _SEL / _REJ)
├── 04_sessions/
│   ├── THREE_SESSION_RUNBOOK.md
│   └── logs/                       # SESS01_LOG.md, SESS02_LOG.md, SESS03_LOG.md + UI screenshots
├── 05_qa/
│   └── CONTINUITY_QA_RUBRIC.md     # Gates 0-4, PASS/PATCH/REROLL, drift recovery playbook
└── 06_exports/                     # Grade-matched selects, rough cut, archival prompt snapshot
```

**Naming convention** (uppercase tokens, no spaces or `"final"`):

```text
[SERIES]_[STAGE]_[ID]_[CAM]_[VER]_[YYYYMMDD]_[TOOL]_[SEED]_[STATUS].[ext]
```

- `SERIES`: e.g. `KITCH01` (change per new series)
- `STAGE`: `ANC` (anchor), `KF` (keyframe still), `VID` (video clip), `CAL` (session calibration), `CS` (contact sheet), `LUT` (grade ref)
- `ID`: `HERO`, `34`, `STOVE`, `SINK`, `PREP`, `REV`, `SWATCH`, or `S01`..`S06`
- `CAM`: `C01`..`C06`, `TOP`, `DTL`
- `VER`: `V01`, `V02`… (increment every regeneration)
- `TOOL`: short tool tag (`RUNWAY`, `VEO`, `KLING`, `SORA`, `FLUX`, `TBD`) — exact model version goes in the session log
- `SEED`: `S482910` or `NA`
- `STATUS`: `RAW`, `HOLD`, `SEL` *(only one `_SEL` per shot)*, `REJ`

---

## 2. `00_bible/KITCHEN_BIBLE.md` (Template)

```markdown
# Kitchen Continuity Bible
Version: v0.1-DRAFT   (Flip to v1.0-LOCKED after Gate 0)
Series ID: [TBD]   Approver: [TBD]   Date Locked: [TBD]
Rule: Leave [TBD] blank until decided. No brand names or invented dimensions.

## A. Gate 0 Archetype Picker (Pick 1 per row; zero brands)
- Room layout:     [ ] Single-wall  [ ] Galley (2 parallel)  [ ] L-shape  [ ] Compact U-shape  -> [TBD]
- Window location: [ ] Above sink   [ ] End wall             [ ] Corner   [ ] Bounced adjacent -> [TBD]
- Backsplash:      [ ] Matte subway [ ] Glossy square        [ ] Uneven handmade-style  [ ] Painted + upstand -> [TBD]
- Countertop:      [ ] Light subtle-vein  [ ] Matte solid light  [ ] Warm wood block  [ ] Dark honed  -> [TBD]
- Sink & faucet:   [ ] Single stainless undermount + gooseneck  [ ] Single white + bridge  [ ] Double stainless + pull-down -> [TBD]
- Stove / range:   [ ] 4-burner gas  [ ] 4-burner coil  [ ] 4-burner smooth glass  [ ] Slide-in front-knob -> [TBD]
- Cabinets:        [ ] Flat slab  [ ] Shaker  [ ] Two-tone  [ ] Beadboard -> [TBD]
- Morning light:   [ ] Crisp low-angle side sun  [ ] Soft overcast daylight  [ ] Warm bounce + cool shadow fill -> [TBD]

## B. Room Layout & Relative Proportions (No hard inches needed yet)
- Topology & ceiling feel: [TBD — e.g., low flat matte-white apartment ceiling]
- Clearance ratio: [TBD — e.g., narrow ~1 arm-span aisle; stove & sink separated by 1 prep counter zone]
- Flooring: [TBD — material, pattern, plank/tile direction relative to Wall A, sheen]
- Non-tiled wall paint: [TBD — color family + undertone + sheen]
- Upper storage / soffit: [TBD — cabinets to ceiling / soffit / open shelf side]
- Under-cabinet light strip: [TBD — state: ALWAYS OFF unless locked ON]

### Wall-by-Wall Left-to-Right Order (Viewer Facing Each Wall)
| Wall | Role | Exact Left-to-Right Order | Seen In |
|---|---|---|---|
| Wall A | Primary run | [TBD — e.g., left landing -> STOVE -> PREP -> SINK -> end] | [TBD] |
| Wall B | Left adjacent | [TBD — window / fridge / doorway / blank] | [TBD] |
| Wall C | Right adjacent / opposite | [TBD — galley counter / pass-through / blank] | [TBD] |
| Wall D | Camera-back bounce wall | [TBD — color/opening driving fill light] | N/A |

### 5 Fixed Architectural Landmarks (Drift Anchors)
1. [TBD — window-to-sink-to-corner alignment]
2. [TBD — tile row count between counter and upper cabinets/hood]
3. [TBD — outlet plate style, color, and exact placement on Wall A]
4. [TBD — cabinet pull shape, finish, and horizontal/vertical orientation]
5. [TBD — visible counter seam or stove-to-wall gap]

## C. Backsplash Spec
- Tile shape & aspect ratio: [TBD]
- Lay pattern (running bond 50% / stacked / vertical): [TBD]
- Relative scale vs. outlet or knob: [TBD — e.g., "1 tile width ≈ 2 outlet plates"]
- Color, undertone & piece-to-piece variation: [TBD]
- Surface sheen (matte / satin / glossy / lightly rippled): [TBD]
- Grout color & joint width: [TBD]
- Termination edge & side returns: [TBD]
- Outlets/switches (count, position, plate finish): [TBD]

## D. Countertops & Cabinetry Spec
- Counter material archetype & base color: [TBD]
- Veining / grain / speckle (scale, contrast, direction, or "none"): [TBD]
- Finish & glare behavior (matte / honed / satin / semi-gloss): [TBD]
- Edge profile (square eased / bullnose / thin bevel) & thickness feel: [TBD]
- Backsplash caulk seam color: [TBD]
- Permanent counter residents (MAX 2-4 tiny fixed items, or NONE): [TBD]
- Cabinet door profile | Upper color | Lower color | Toe-kick: [TBD]
- Pull/knob type, finish & exact mount position: [TBD]

## E. Sink & Faucet Spec (Generic silhouette — no brands)
- Location & window alignment: [TBD]
- Basin count (single / double) & mount (undermount / drop-in / apron): [TBD]
- Basin material & finish | Drain position: [TBD]
- Faucet silhouette (high-arc / low-arc) & finish: [TBD]
- Handle count & EXACT side (e.g., single lever on RIGHT): [TBD]
- Extra deck fixtures (soap dispenser / sprayer / NONE): [TBD]
- Dry/wet baseline & dish rack/cloth state: [TBD]

## F. Stove / Range & Hood Spec (Generic geometry — no brands)
- Location relative to sink/corner: [TBD]
- Form factor & body finish (stainless / matte black / white / cream): [TBD]
- Surface/fuel type (gas grates / electric coils / smooth glass): [TBD]
- Exact burner count & layout (e.g., 4 burners: 2 front, 2 back): [TBD]
- Grate/ring geometry (e.g., 2 continuous matte-black grates): [TBD]
- EXACT knob count, finish & panel position (front vs. rear): [TBD]
- Control display (blank / dim clock color / no rear panel): [TBD]
- Oven door/handle style & finish: [TBD]
- Hood / ventilation type & hood light state (RECOMMEND: ALWAYS OFF): [TBD]
- Surface directly behind stove (continuous tile / metal riser / panel): [TBD]

## G. Morning Lighting Bible (Single Tight Window)
- Target morning time window (e.g., 7:30-8:00 AM OR 9:00-9:30 AM): [TBD]
- Progression rule across S01-S06: [ ] STRICTLY FROZEN  [ ] Subtle ~10-min drift -> [TBD]
- Key light wall + screen side (relative to C01): [TBD]
- Sun quality (direct soft-edged patch / sheer-diffused glow / overcast): [TBD]
- Shadow length & edge softness + fall direction: [TBD]
- Key color feel vs. cooler shadow bounce fill: [TBD]
- Window dressing state (bare / sheer X% open / blinds angle — FIXED): [TBD]
- Practical lights: Ceiling [OFF] | Pendant [OFF] | Under-cab [OFF] | Hood [OFF]
- Specular highlight rule (faucet, backsplash, counter reflections): [TBD]
- Exposure anchor (retained window detail, airy midtones, lifted shadows): [TBD]
- Post-Session-1 Grade/LUT reference file path: [TBD]

## H. Camera Grammar & 180° Axis
- Aspect ratio (lock BEFORE Gate 1): [TBD — e.g., 16:9 / 9:16 / 4:5]
- FPS & motion feel: [TBD — e.g., 24 fps natural blur]
- Capture look: [TBD — e.g., natural clean mirrorless/smartphone, subtle grain, no HDR/AI-gloss]
- Lens bands: Wide [~24-28mm eq] | Medium [~35-40mm eq] | Tight [~50-65mm eq] (no fisheye)
- 180° Screen-Direction Rule: Looking at Wall A, STOVE stays on the [LEFT / RIGHT] of SINK.
  NEVER horizontally flip a clip to fix framing (flips knobs, faucet handle, light side).
- Motion discipline: Max 1 slow move per shot; no whip pans into unanchored walls.

## I. Three Continuity Layers
- Layer 1 — Fixed (NEVER changes): layout, walls, floor, backsplash, counter, cabinets, hardware, sink, faucet, stove, hood, outlets, window.
- Layer 2 — Semi-Fixed (Morning lock): blind angle, practical lights OFF, key sun direction/temp, permanent tiny clutter.
- Layer 3 — Dynamic (Story state): ingredients, pan on burner #, steam, knife/board state, towel placement, faucet ON/OFF -> tracked per shot in SHOT_CARDS.md.

## J. Change Control Log (After v1.0-LOCKED, never edit silently)
| Version | Date | Requested By | Change | Impacted Anchors / Shots | Re-Run? |
|---|---|---|---|---|---|
| v0.1-DRAFT | [DATE] | Init | Blank reusable template | None | N/A |
| v1.0-LOCKED | [TBD] | [TBD] | Gate 0 lock | All ANC + S01-S06 | Baseline |
```

### Editable Top-Down Placeholder Map (`01_anchors/LAYOUT_MAP.txt`)

```text
PLACEHOLDER ONLY — NOT TO SCALE — REARRANGE AT GATE 0 (NO LAYOUT LOCKED YET)

                  WALL A (PRIMARY RUN — BACKSPLASH FULL LENGTH)
    +------------------------------------------------------------------+
    | [LANDING]  [   STOVE ZONE   ]  [  PREP COUNTER  ]  [ SINK ZONE ] |
    |   [TBD]    [o  o / o  o  TBD]  [  seam/vein TBD ]  [  [  .  ]  ] |
    +------------------------------------------------------------------+
   W                                                                    W
   A  [WINDOW?]  ~~> ~~> morning key vector [MOVE TO TRUE WALL]         A
   L             ~~>                                                    L
   L   (open walking aisle — relative width TBD)                        L
   B     [C04 Stove]        [C03 Prep]        [C05 Sink]                C
                                                                   [TBD]
   --- --- --- --- 180° AXIS LINE (KEEP CAMERAS THIS SIDE) --- --- ---
          [C02 3/4 Run]            [C06 Final]          [C01 Hero Wide]
                        WALL D (CAMERA-BACK / BOUNCE WALL)
```

---

## 3. `01_anchors/ANCHOR_ASSET_CHECKLIST.md`

Generate **`ANC_HERO` first**, then derive every other plate from `ANC_HERO` via image edit / multi-reference / inpainting (never unrelated fresh text-to-image rooms).

| Anchor ID | Framing & Purpose | Must Show Clearly |
|---|---|---|
| `ANC_MAP` | Top-down schematic (`LAYOUT_MAP.txt` / SVG) | Wall A–D order, window arrow, `C01–C06`, 180° axis |
| `ANC_HERO` | Establishing wide (empty, locked morning light) | Full Wall A run, stove↔prep↔sink order, backsplash, cabinets, counter, floor hint, sun angle |
| `ANC_34` | 3/4 counter angle | Parallax, backsplash thickness/returns, pulls, side faucet silhouette, counter edge |
| `ANC_STOVE` | Medium-tight stove zone | Burner count/layout, grates/coils/glass, exact knob count/panel, hood, backsplash behind stove |
| `ANC_SINK` | Medium-tight sink/window zone | Basin count/mount, faucet curve + handle side, deck fixtures (or none), window/blinds |
| `ANC_PREP` | Tight ~30° down prep counter | Counter veining/sheen, front edge, caulk seam, tile scale vs. outlet, shadow edge softness |
| `ANC_REV` *(if needed)* | Opposite/adjacent wall *(skip if all shots face Wall A)* | Adjacent paint, doorway/fridge/window driving bounce fill |
| `ANC_SWATCH` | Composite sheet from *approved* crops | Backsplash, counter, cabinet+pull, faucet, stove finish, floor, sunlit shadow patch |
| `ANC_GREYBOX` / `ANC_DEPTH` *(optional)* | Simple 3D blockout or depth/line guide | Locks camera frustums & parallax without needing final measurements |

**Anchor Lock Rules:**
- Generate at the **exact target aspect ratio** (`[TBD]`). Do not crop square stills into wide video.
- **Zero recipe props and zero hands** in master plates (keeps them reusable across episodes).
- Place all plates side-by-side on a **neutral mid-gray (`#808080`) canvas** (`ANCHOR_BOARD_V01.png`) so white/black borders don't bias exposure/warmth.
- Inspect at **200% zoom**: burner count, knob count, faucet handle side, tile row count behind stove vs. sink, pull orientation, and all practical lights `OFF`.
- **Gate 2 contact sheet:** Build `SIX_SHOT_KEYFRAMES_V01.png` (`3×2` grid on `#808080`) showing all 6 approved Start Frames in story order. Fix outliers as cheap stills before generating video.

**Tool-Agnostic Slot Mapping:**

| Tool Capability | Input Strategy | Drift Risk |
|---|---|---|
| Start (+ optional End) Frame I2V | Feed approved `S0X` start frame; prompt drives **motion/camera only** | Lowest |
| Multi-Reference / Elements | Slot 1: `ANC_HERO` · Slot 2: zone plate (`STOVE`/`SINK`/`PREP`) · Slot 3: `S0X` or `ANC_SWATCH` | Low–Medium |
| Single Image Reference | Pre-generate exact-angle `S0X` start frame still first, then animate it | Medium |
| Depth / Control + Keyframe | Add `ANC_GREYBOX` depth/line guide + `S0X` start frame | Very Low |
| Text-to-Video Only | Restrict to tight texture/steam cutaways with walls out of frame; avoid for wide continuity | High |

---

## 4. `02_prompts/PROMPT_LIBRARY.md` (Frozen Blocks)

Replace `[TBD]` values **once** at Gate 0 using concrete, observable words (shape, count, sheen, position) — avoid vague words like *"cozy," "modern," "sunny,"* or *"luxury."*

```text
[BLOCK_01_CAMERA_REALISM]
Natural candid cooking video frame, [ASPECT_RATIO], [FPS], shot on [LENS_BAND e.g., 35mm eq.]
from [CAMERA_HEIGHT_BAND], realistic natural lens perspective with zero fisheye distortion,
subtle organic film/sensor grain, natural dynamic range retaining window highlight detail,
clean matte-to-satin real-world textures, unpolished authentic apartment kitchen look.

[BLOCK_02_ROOM_SHELL]
Small apartment kitchen, [LAYOUT_TOPOLOGY], ceiling [CEILING_FEEL], flooring [FLOOR_DESC &
DIRECTION]. Wall A seen straight-on/3-quarter contains, strictly left-to-right:
[EXACT_WALL_A_ORDER]. Adjacent Wall B [WALL_B_DESC]. Opposite/visible edge [WALL_C_DESC].
Fixed landmarks visible when in frame: [LANDMARKS_1_TO_5].

[BLOCK_03_BACKSPLASH_AND_COUNTERS]
Backsplash: [TILE_SHAPE_RATIO], [LAY_PATTERN], [SCALE_VS_OUTLET], [COLOR_UNDERTONE_VARIATION],
[SURFACE_SHEEN], [GROUT_COLOR_AND_WIDTH], [TERMINATION_EDGE], outlets: [OUTLET_DESC].
Countertop: [MATERIAL_ARCHETYPE_AND_COLOR], [VEIN_GRAIN_SPEC], [FINISH_AND_GLARE],
[EDGE_PROFILE], [THICKNESS_FEEL], clean caulk bead at tile seam. Cabinets: [DOOR_PROFILE],
upper [UPPER_COLOR], lower [LOWER_COLOR], [HARDWARE_TYPE_FINISH_ORIENTATION].
Permanent fixed items only: [MAX_2_TO_4_ITEMS_OR_NONE].

[BLOCK_04_SINK_AND_STOVE]
Sink (at [LOCATION] relative to stove/window): [BASIN_COUNT], [MOUNT_STYLE], [BASIN_MATERIAL],
[FAUCET_SILHOUETTE_FINISH], [HANDLE_COUNT_AND_EXACT_SIDE], extra deck fixtures: [LIST_OR_NONE].
Stove (at [LOCATION]): generic unbranded [FORM_FACTOR], [BODY_FINISH], [FUEL_SURFACE_TYPE],
EXACTLY [BURNER_COUNT] burners ([LAYOUT]), [GRATE_COIL_GLASS_DESC], EXACTLY [KNOB_COUNT]
[KNOB_FINISH] knobs on [FRONT_OR_REAR] panel, [DISPLAY_DESC], [HOOD_TYPE] overhead.

[BLOCK_05_MORNING_LIGHT]
[TARGET_MORNING_WINDOW] natural daylight from window on [WINDOW_WALL / SCREEN_SIDE],
[SUN_QUALITY], throwing [SHADOW_LENGTH_SOFTNESS] toward [DIRECTION]. Key light is
[KEY_COLOR_TEMP_FEEL]; shadow fill is soft slightly cooler opposite-wall bounce.
Window dressing fixed at [BLINDS_OR_CURTAIN_STATE]. All practical interior lights
(ceiling, pendant, under-cabinet, range hood) are strictly OFF.

[BLOCK_06_NEGATIVES_DRIFT_KILLERS]
No extra/missing stove burners or knobs, no brand logos or legible text, no swapping gas/electric/
induction, no tile pattern/size/grout drift, no marble or countertop swap, no sink basin or faucet
handle switching sides, no window moving walls, no overhead or warm artificial lights turning on,
no sunset/midday harsh light shift, no horizontal mirroring, no AI-glossy waxy CGI look, no
warped cabinetry lines or melting utensils, no spontaneous clutter appearing or disappearing.
```

**Assembly Formulas:**
- **Formula A — Still Plate / Shot Start Frame:**
  `[BLOCK_01]` + Shot Framing (`CAM`, distance, angle, lens) + `[BLOCK_02]` + `[BLOCK_03]` + `[BLOCK_04]` + `[BLOCK_05]` + Shot `IN` Story State (props/food only) + `[BLOCK_06]`
- **Formula B — Image-to-Video (I2V) Motion Prompt** *(keep brief so text does not fight the approved start frame!)*:
  ```text
  Maintain exact room layout, backsplash tiles, counters, sink, stove, knob count, fixed props,
  and morning light direction/color from the input start frame. Do not alter architecture or
  turn on interior lights.
  Camera: [SINGLE_SLOW_MOVE_OR_LOCKED_TRIPOD].
  Action: [EXACT_COOKING_ACTION_AND_PHYSICS — e.g., steam rising, oil shimmering, hand movement].
  Lighting lock: shadows, window brightness, and morning white balance remain steady.
  Avoid: [SHORT_SUBSET_OF_BLOCK_06_MOST_RELEVANT_TO_SHOT].
  ```

---

## 5. `03_shots/SHOT_CONTINUITY_MATRIX.csv` & Shot Cards

```csv
shot_id,session,shot_archetype,cam_id,lens_band,visible_wall_order,fixed_landmarks_visible,light_vector_screen,anchor_refs,kf_start_file,kf_end_file,dynamic_in_state,action,dynamic_out_state,bible_ver,prompt_ver,tool_model_ver,seed_cfg,qa_status,notes
S01,SESS01,[TBD: Establish/Wide],C01,Wide,[TBD],[TBD],[TBD],ANC_HERO,[TBD],[NA],[TBD],[TBD],[TBD],v1.0,v1.0,[TBD],[TBD],DRAFT,
S02,SESS01,[TBD: 3/4 Transition/Prep],C02,Medium,[TBD],[TBD],[TBD],ANC_HERO;ANC_34,[TBD],[NA],[TBD],[TBD],[TBD],v1.0,v1.0,[TBD],[TBD],DRAFT,
S03,SESS02,[TBD: Prep Tight],C03,Tight,[TBD],[TBD],[TBD],ANC_PREP;ANC_SWATCH,[TBD],[NA],[TBD],[TBD],[TBD],v1.0,v1.0,[TBD],[TBD],DRAFT,
S04,SESS02,[TBD: Stove Action],C04,Medium-Tight,[TBD],[TBD],[TBD],ANC_STOVE;ANC_HERO,[TBD],[NA],[TBD],[TBD],[TBD],v1.0,v1.0,[TBD],[TBD],DRAFT,
S05,SESS03,[TBD: Sink/Wash or Detail],C05,Medium-Tight,[TBD],[TBD],[TBD],ANC_SINK;ANC_HERO,[TBD],[NA],[TBD],[TBD],[TBD],v1.0,v1.0,[TBD],[TBD],DRAFT,
S06,SESS03,[TBD: Final Reveal/Payoff],C06,Medium,[TBD],[TBD],[TBD],ANC_HERO;ANC_PREP,[TBD],[NA],[TBD],[TBD],[TBD],v1.0,v1.0,[TBD],[TBD],DRAFT,
```

*(Note: Shot archetypes and session assignments are placeholders—swap freely once the recipe/storyboard is written.)*

**Reusable Shot Card Template (`03_shots/SHOT_CARDS.md` — repeat for `S01`–`S06`):**

```markdown
### Shot [S0X] — [TBD Title] | Session: [SESS01/02/03] | Cam: [C0X]
- **Handoff IN** (must match previous shot OUT): [ingredients, pan location/burner #, utensil state, towel side, steam/wetness]
- **Action** (single beat, max duration [TBD]s): [TBD]
- **Handoff OUT** (next shot inherits): [TBD]
- **Fixed Landmarks Forced Visible:** [at least 2 from Bible B]
- **Morning Light Check:** Key from screen-[LEFT/RIGHT/BACK-LEFT] | Practicals: OFF | Blinds: [FIXED]
- **Start Frame Approved:** `[filename]` | **Selected Clip:** `[filename]` | **QA:** `DRAFT / PASS / PATCH / REROLL`
```

---

## 6. `04_sessions/THREE_SESSION_RUNBOOK.md`

| Window | Focus | Deliverables / Exit Gate |
|---|---|---|
| **Day 0 (Pre-Session)** | Lock Bible (`v1.0-LOCKED`), generate Anchor Pack (`Gate 1`), generate & approve all 6 Start Frames side-by-side (`Gate 2`) | `ANCHOR_BOARD_V01.png`, `SIX_SHOT_KEYFRAMES_V01.png` |
| **Session 1 (Day 1–2)** | **Baseline & Hero Clips** (`S01`, `S02`) — proves morning light, texture stability, motion strength | 2 `_SEL` clips + **UI Settings Screenshot** + **Baseline Hero Frame Still** (locked WB/exposure/grade reference for S2 & S3) |
| **Session 2 (Day 3–4)** | **Re-Entry Calibration** + Mid/Tight Work-Zone Clips (`S03`, `S04`) | Calibration check PASS + 2 `_SEL` clips matching S1 side-by-side |
| **Session 3 (Day 5–6)** | **Re-Entry Calibration** + Final/Reverse/Payoff Clips (`S05`, `S06`) + **Reroll Buffer** (~30% time reserved for fixes) | Calibration check PASS + 2 `_SEL` clips + any `REROLL` pickups |
| **Day 7 (Gate 4 Audit)** | Scrub all 6 `_SEL` clips cut-to-cut in sequence; match WB/exposure/grain/black levels; lock archival prompt snapshot | Final rough cut in `06_exports/` + closed `SHOT_CONTINUITY_MATRIX.csv` |

### 5-Step Session Re-Entry Drift Calibration (Run at Start of Sessions 2 & 3 — ~5 Min)

1. Load the exact same tool/model endpoint, aspect ratio, FPS, and Bible `v1.0-LOCKED` prompt blocks — **confirm UI version/date against Session 1's screenshot** (if the provider updated the model, record it as a controlled event before batching).
2. Re-attach `ANC_HERO` + Session 1's winning baseline clip reference frame side-by-side.
3. Generate **1 cheap test output (`CAL_TEST`)** using Session 1's exact winning still/settings.
4. Compare `CAL_TEST` vs. Session 1 `_SEL`: check backsplash pattern/scale, stove/sink geometry, shadow softness, and WB tint.
5. **Go / No-Go:** If identical → proceed to batch. If shifted → diagnose prompt/slot/model-update delta **before** burning generations on `S03–S06`.

### `04_sessions/logs/SESSION_LOG_TEMPLATE.md` *(Duplicate as `SESS01_LOG.md`, `SESS02_LOG.md`, `SESS03_LOG.md`)*

```markdown
# Session Log — [SESS0X] | Date: [YYYY-MM-DD] | Operator: [TBD]
- Bible Version: [v1.0-LOCKED] | Prompt Library Version: [v1.0]
- Tool & Exact Model/Build String: [TBD]  (Attach UI settings screenshot: `[filename]`)
- Aspect / FPS / Duration / Motion Slider / Guidance / Audio Toggle: [TBD]
- Model Update Since Last Session? [ ] No  [ ] Yes -> Notes: [TBD]
- Re-Entry Calibration File & Result (N/A for SESS01): `[CAL_filename]` -> [PASS / ADJUSTED]

| Shot | Take File | Input KF + Anchors | Prompt Delta From Library | Seed | Verdict (PASS/PATCH/REROLL) | Defect / Next Action |
|---|---|---|---|---|---|---|
| [S0X] | [file] | [refs] | [none / exact words] | [seed/NA] | [TBD] | [TBD] |

## End-of-Session Handover Notes
- Winning parameter discoveries (do NOT change unlogged): [TBD]
- Open rerolls pushed to Session 3 buffer: [TBD]
```

---

## 7. `05_qa/CONTINUITY_QA_RUBRIC.md`

### Pass / Patch / Reroll Tolerance Tiers

- **`PASS`:** Looks like the same kitchen in normal playback; no jarring geometry, tile, fixture, or light jump.
- **`PATCH` (post-fixable):** Subtle WB/tint shift, minor exposure/contrast drift, slight edge flicker (small crop), or tiny sharpness/grain mismatch.
- **`REROLL` (never try to grade away):** Wrong layout order, mirrored room, wrong tile pattern/scale, missing/extra stove burners or knobs, faucet switching sides/style, window changing walls, practical lights flipping ON, or sun angle reversing.

### Checklist Across All 6 Core Elements (Gates 1–4)

| Area | Must Pass (Check Frozen Frames AND Motion Playback) |
|---|---|
| **Room Layout** | Left-to-right Wall A order unchanged; aisle/ceiling/floor direction consistent; no mirrored flip; landmarks match `ANC_HERO` |
| **Backsplash** | Tile shape, offset/stack pattern, grout color/width, sheen, outlet placement, and row count behind stove vs. sink match |
| **Counters** | Material/base color, veining/grain scale, matte/gloss glare, edge profile, caulk seam, and max 2–4 fixed items match |
| **Sink** | Exact basin count, mount style, material, faucet arc/finish, handle count **and side**, deck fixture count match |
| **Stove** | Exact burner count & type (gas/coil/glass), grate shape, exact knob count & panel side, hood silhouette & light state match |
| **Morning Light** | Window side, key vector, shadow length/softness, warm-vs-cool contrast, blinds state, practical lights OFF, window highlights intact |
| **Motion & Story** | No flickering tile/wood grain during camera moves; dynamic `IN` matches prior shot's `OUT` (food, pans, towel, steam) |

### Drift Diagnosis & Recovery Playbook

| Symptom | Likely Cause | Exact Fix (In Order) |
|---|---|---|
| Backsplash turns different shape/scale in tight shot | Tight shot generated without `ANC_PREP`/`ANC_SWATCH` ref | Regenerate `S0X` start frame by editing/inpainting `ANC_HERO` crop (not fresh T2I); tighten `[BLOCK_03]` tile scale vs. outlet |
| Stove adds extra knobs or flips gas ↔ electric | Over-long I2V text or low ref adherence | Cut room re-description from I2V prompt; re-lock exact knob/burner count on the **start frame still** first; lower motion strength |
| Session 2/3 feels warmer/cooler or glossier than Session 1 | Silent model update or unanchored WB | Run `CAL_TEST` vs. S1 hero frame; fix WB/exposure via `LUT` grade if geometry holds (`PATCH`), else add S1 frame as style/color ref |
| Fixtures swap sides (sink left vs. right) | 180° axis violation or horizontal flip | **Do not flip clip**; regenerate start frame explicitly stating wall order and anchor to `ANC_HERO` |
| Practical lights randomly switch ON | Vague lighting wording ("warm cozy morning") | Remove adjectives; keep `all ceiling/under-cabinet/hood lights strictly OFF` in both Formula A & B |
| Background walls morph during camera move | Pan/pull-back moves too far into unanchored wall | Switch to locked tripod or subtle slow push-in toward already-visible Wall A anchor; reduce motion strength |

---

## Reusing This System

- **New recipe, same kitchen:** Duplicate folder, change `SERIES`, keep `00_bible/` and `01_anchors/plates/` untouched, clear `keyframes/`, `clips/`, and `logs/`, and update only **Layer 3 Dynamic State** in `SHOT_CARDS.md` and `SHOT_CONTINUITY_MATRIX.csv`.
- **New kitchen/room:** Duplicate folder, change `SERIES`, reset Bible to `v0.1-DRAFT`, clear anchors/shots/logs, and start at **Gate 0**.

If you want me to fill in `v1.0` next, share your chosen layout archetype, rough visual palette (backsplash, counter, cabinets, stove/sink type), morning light feel, aspect ratio, and the 6 cooking shot beats (plus whichever AI tools you plan to use).
