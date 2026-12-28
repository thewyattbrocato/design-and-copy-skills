File writes and shell commands are blocked by deny rules in this workspace, so I could not write files directly to disk. Below is the complete, copy-paste-ready reusable preproduction system organized by file so you can drop each section into its own file inside one series folder.

> **Core rule:** Do not generate any cooking video clip while the Location Bible is `DRAFT`. Lock the *kitchen* once in **Session 0** as derived visual anchor images, then generate the *action* across **Sessions 1–3**.

---

## 0. System Architecture & Weekly Workflow

### Folder Layout (clone this folder to reuse on future series)
```text
kitchen-series-01/
├── 01-location-bible.md              # Single source of truth (DRAFT -> v1.0 LOCKED)
├── 02-reference-pack-plan.md         # Session 0 asset chain, naming & Freeze Gate
├── 03-prompt-architecture.md         # Verbatim immutable blocks + tool adapters
├── 04-shot-list-and-continuity.md    # 6-shot matrix, 180° axis & IN->OUT state ledger
├── 05-session-runbook.md             # Cold-start checklist + Day 1 / 3–4 / 6–7 run cards
├── 06-qc-rubric-and-recovery.md      # 8-point PASS/PATCH/REJECT rubric & recovery tree
├── templates/
│   ├── series-config.yaml            # Machine/human-readable master config
│   └── session-log-and-manifest.md   # Append-only manifest, handoff & change control
└── assets/
    ├── refs-candidates/              # Exploration stills only (never use in S1–S3)
    ├── refs-locked/                  # READ-ONLY once v1.0 LOCKED (REF-01..REF-09)
    ├── session-01/{raw,qc-frames,approved}/
    ├── session-02/{raw,qc-frames,approved}/
    ├── session-03/{raw,qc-frames,approved}/
    └── final-selects/                # 6 approved clips + 2×3 contact sheet PNG
```

### Weekly Flow
```text
BEFORE DAY 1  → Session 0: Lock decisions → approve ONE hero wide (REF-02) → derive REF-03..08 → Freeze Gate
DAY 1         → Session 1: S01 (Wide) + S03 (Sink/Window)  → export XREF frame grabs for S2/S3
DAY 3–4       → Session 2: S02 (Prep) + S04 (Overhead)     → 2×2 mid-week audit vs S01/S03
DAY 6–7       → Session 3: S05 (Stove) + S06 (Final Plate) → patch/reshoot buffer + 6-shot sign-off
```

### Five Non-Negotiable Rules
1. **Freeze before filming:** Never start Session 1 with any `[PICK]` or `DRAFT` decision open.
2. **Hub-and-spoke images:** Generate **one** empty hero wide still (`REF-02`); derive every other angle from it via edit/re-angle/crop — never prompt each wall from scratch.
3. **Verbatim set blocks:** Copy `STYLE_GRADE`, `KITCHEN_CORE`, `LIGHTING_MORNING`, and `NEGATIVE_LOCK` word-for-word every session.
4. **Unbranded archetypes only:** Describe geometry, burner/knob count, and finishes — no logos, brand badges, or glowing digital clock digits (AI garbles them and mutates models).
5. **Small-fix-first QC:** Trim, color-match, crop, or retouch the first frame before blind rerolls.

---

## 1. `01-location-bible.md`

```yaml
series_id: KITCH01      # Replace per series
bible_version: v0.1
status: DRAFT           # DRAFT -> CANDIDATE -> LOCKED
owner: TBD
lock_date: TBD
```

*No floor plan, measurements, or appliance brands are locked yet. Ranges in italics are typical small-apartment reference bands only — not finalized specs.*

### Quick-Pick Starter Presets (optional shortcuts — delete unused once chosen)

| Dimension | Option A — Bright Galley | Option B — Warm L-Shape *(diagram example)* | Option C — One-Wall Studio |
| :--- | :--- | :--- | :--- |
| **Layout** | Two parallel runs, window at far end | L-shaped corner run, window on left wall | Single straight run, window off-right/left |
| **Palette** | Matte off-white + pale oak | Cream/sage + walnut accents | Soft greige + brushed steel |
| **Backsplash** | Stacked matte off-white rectangle tile | Glossy cream square handmade-look tile | Vertical matte warm-white skinny tile |
| **Counters** | Light honed quartz, minimal veining | Warm honed terrazzo / light beige matte stone | Pale concrete-look matte composite |
| **Sink / Stove** | Sink under window or left; stove opposite | Sink under Wall D window; stove on Wall A | Sink left end; stove right end |
| **Stove Class** | 24" 4-burner gas slide-in, unbranded stainless | 30" 4-burner gas freestanding, unbranded stainless | 24" flat glass electric/induction |
| **Morning Light** | Raking backlight/sidelight down aisle | Soft angled sidelight from left (Wall D) | Broad side-fill across full wall |

### Pre-Lock Decision Matrix (`D-01`–`D-13`)

| ID | Category | Decision to Lock | Reference Band *(not locked)* | Chosen Value | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `D-01` | Layout | Room archetype (Galley / L-Shape / One-Wall / U-Shape) | *55–110 sq ft / 5–10 m²* | `[PICK]` | `DRAFT` |
| `D-02` | Dimensions | Footprint (W × D) & ceiling height | *8–10 ft × 6–8 ft; ceiling 8–9 ft* | `[PICK]` | `DRAFT` |
| `D-03` | Clearances | Counter height / depth & aisle width | *36 in high / 24 in deep; 36–42 in aisle* | `[PICK]` | `DRAFT` |
| `D-04` | Floor | Material, plank/tile size, tone, plank direction | *Narrow oak / matte grey tile* | `[PICK]` | `DRAFT` |
| `D-05` | Backsplash | Material, tile size, pattern, sheen, grout, outlets | *See table below* | `[PICK]` | `DRAFT` |
| `D-06` | Counters | Material, hue, pattern density, edge, thickness | *1.25–1.5 in eased square edge* | `[PICK]` | `DRAFT` |
| `D-07` | Sink | Mount, basin, material, faucet shape, handle side | *Single deep basin, gooseneck pull-down* | `[PICK]` | `DRAFT` |
| `D-08` | Stove | Fuel, width class, burner/knob count, hood, finish | *24" or 30", 4 burners, unbranded* | `[PICK]` | `DRAFT` |
| `D-09` | Cabinets | Profile, upper/lower color, hardware shape & finish | *Flat-panel / slim shaker; 18" cab gap* | `[PICK]` | `DRAFT` |
| `D-10` | Window | Wall ID, frame/sill depth, covering state | *Sheer linen / raised blinds / bare* | `[PICK]` | `DRAFT` |
| `D-11` | Lighting | Time feel, sun azimuth/elevation, Kelvin, practicals | *07:30–09:00; 4800–5200K; fixtures OFF* | `[PICK]` | `DRAFT` |
| `D-12` | Fixed Props | 4–6 permanently parked items (never move) | *See Fixed Set Dressing below* | `[PICK]` | `DRAFT` |
| `D-13` | Framing | Aspect ratio, fps feel, lens band | *16:9 or 9:16; 24fps; 24–50mm equiv.* | `[PICK]` | `DRAFT` |

### Wall Coordinate Map *(TEMPLATE EXAMPLE: Option B L-Shape — overwrite after `D-01`)*

Assign fixed wall IDs (`Wall A`–`Wall D`) independent of camera position so shots never mirror-flip.

```text
                WALL A  (NORTH — Main Cooking Wall)
      +---------------------------------------------------+
      | [Corner]  [Prep Counter]   [Stove/Hood]  [Fridge] |
      |           (Hero Zone)       4-burner     (edge)   |
      |   ^                                               |
      |   |  backsplash spans Wall A & Wall D             |
  W   |                                                   |   W
  A   |  [Sink]                                           |   A
  L   |  (under                                           |   L
  L   |  window)      [Floor: narrow matte planks]        |   L
      |                                                   |
  D   |=====[WINDOW]===>>>  Morning Sun Vector            |   B
      |    (~25-30° elevation angled toward Wall A right) |
      |                                                   |
      |                (C2) <-- angle toward sink         |
      |   [Open Doorway / Living Edge]       (C1) Wide    |
      +---------------------------------------------------+
                WALL C  (SOUTH — Camera-Back Wall)

  Camera Stations:
    C1 = Corner wide establishing (Wall A + D junction)
    C2 = 3/4 side-angle sink/window (faces Wall D)
    C3 = Prep medium (faces Wall A hero counter)
    C4 = 60–80° high-angle / overhead (above Wall A prep zone)
    C5 = 3/4 stove view (faces Wall A stove + backsplash + hood edge)
    C6 = Hero finish / plating (faces Wall A corner glancing toward Wall D glow)
```

**Small-Apartment Scale Anchors (prevents mansion inflation):**
- Keep ceiling visually compact (`[PICK: e.g., 8 ft / 2.4 m]`); upper cabinets close to ceiling or tight soffit.
- No kitchen island, double oven, 48" commercial range, or butler's pantry.
- Keep one apartment boundary cue visible in `C1` (doorway trim edge, tight fridge clearance, or narrow window sill).

### Six-Pillar Immutable Lock Spec

| Pillar | Exact Traits to Lock Before Session 0 |
| :--- | :--- |
| **Backsplash** | `[Material & hue]` · `[Tile size e.g. 3×6" or 4×4"]` · `[Pattern: running bond / stacked]` · `[Sheen: matte / satin / subtle ripple gloss]` · `[Grout color & width]` · `[Start/end trim & behind-stove continuity]` · `[Exact outlet count, placement & cover color]` |
| **Counters** | `[Material & matte/honed finish]` · `[Base color & low/medium vein/speckle density]` · `[Thickness & edge profile]` · `[Corner seam placement]` · `[Backsplash junction: thin silicone bead vs lip — pick one]` · `[Clear hero prep span width & location]` |
| **Sink & Window** | `[Undermount / drop-in; single deep basin]` · `[Material: brushed steel / matte white]` · `[Faucet silhouette & finish]` · `[CRITICAL flip check: single lever handle LEFT or RIGHT]` · `[Window frame/sill depth]` · `[Covering state locked across all 6 shots]` · `[Fixed soap/sponge position]` |
| **Stove & Hood** | `[24" slide-in OR 30" freestanding]` · `[4-burner gas + grate shape OR flat glass electric]` · `[Burner layout]` · `[Knob count & FRONT vs REAR panel — never mix]` · `[Oven glass & straight bar handle]` · `[Body finish]` · `[Hood OR over-range microwave — pick one]` · `[Hood light OFF]` · `[Zero logos / blank dark panel — no clock digits]` |
| **Morning Lighting** | `[Single primary key window wall]` · `[Time/sky feel]` · `[Sun elevation & azimuth]` · `[Kelvin target e.g. 4800–5200K warm-neutral, NOT 3000K golden hour]` · `[Key:fill ~3:1 bounce off opposite wall/ceiling]` · `[In-frame shadow direction]` · `[Ceiling light OFF, under-cabinet LEDs OFF, hood light OFF]` · `[Locked constant across all 6 shots]` · `[Neutral backsplash tile = white balance anchor]` |
| **Fixed Set Dressing** | 4–6 permanently parked items (e.g., `[utensil crock back-right of stove]`, `[soap pump left of faucet]`, `[oil cruet + salt cellar left of stove]`, `[dish towel folded/hung in ONE locked spot]`, `[optional sill herb]`). **Exclude:** wall clocks, open cookbooks, labeled spice walls, mirror-chrome toasters. |

---

## 2. `02-reference-pack-plan.md` (Session 0 Anchor Pack)

### Hub-and-Spoke Derivation Chain
Never prompt angles independently from text. Build `REF-02` first, freeze it, then derive every other angle **directly from `REF-02`** using edit/re-angle/outpaint/crop tools:

```text
01-location-bible.md → REF-01 (Top-down diagram)
                     → REF-02 (Master Hero Wide, empty set, morning light)  ◄── SINGLE SOURCE OF TRUTH
                         ├─→ REF-03 (Reverse / side wide, C2)
                         ├─→ REF-04 (Sink & window plate)
                         ├─→ REF-05 (Stove, hood & backsplash plate)
                         ├─→ REF-06 (Prep counter & overhead plate, C3/C4)
                         ├─→ REF-07 (Morning light & neutral-tile WB target crop)
                         ├─→ REF-08 (2×2 swatch sheet cropped from REF-02/04/05)
                         └─→ REF-09 (Annotated copy of REF-02: ceiling, gaps, outlets, fixed props)
```

- **Aspect-ratio rule:** Generate `REF-02`–`REF-06` in the **exact final video aspect ratio** (`16:9` or `9:16`). Never crop/outpaint mid-week during Session 2. *(Exceptions: `REF-01` and `REF-08`.)*
- **File naming convention (zero spaces):** `[SERIES]_[KIND]_[ID]_[DESCRIPTOR]_[SESSION]_[TAKE]_[STATUS].[ext]`
  - Example: `KITCH01_REF_02_hero-wide-empty_S0_v01_LOCKED.png`
  - Example: `KITCH01_CLIP_S03_sink-rinse_S1_t02_PASS.mp4`
  - Example: `KITCH01_XREF_S01_color-anchor_S1_t03_LOCKED.png`
  - Allowed statuses: `CANDIDATE` · `LOCKED` · `RAW` · `PASS` · `PATCH` · `REJECT` · `SUPERSEDED`

### Session 0 Freeze Gate (all must pass before Session 1)
- [ ] `REF-02` reads unmistakably as a **small apartment** kitchen (compact ceiling, short runs, no island).
- [ ] Zero brand logos, readable LED digits, or garbled text in `REF-02`–`REF-06`.
- [ ] Tile shape, layout, sheen, and grout match at 100% zoom across `REF-02`, `REF-04`, `REF-05`, `REF-06`.
- [ ] Counter hue & vein/speckle density match across `REF-02`, `REF-04`, `REF-05`, `REF-06`.
- [ ] Faucet silhouette and **handle side** match between `REF-02` and `REF-04`.
- [ ] Burner count, grates, knob placement/count, and hood match between `REF-02` and `REF-05`.
- [ ] Morning shadow direction & Kelvin match across `REF-02`–`REF-07`; ceiling & hood lights are OFF.
- [ ] Locked plates copied into read-only `assets/refs-locked/` and logged in `session-log-and-manifest.md`.

---

## 3. `03-prompt-architecture.md` (Verbatim Blocks + Tool Adapters)

Compile every shot prompt in this fixed 6-block order. Blocks 1, 2, 3, and 6 are **immutable** once locked — paste verbatim from `series-config.yaml`.

### 1. `[STYLE_GRADE]` — Immutable
```text
Naturalistic editorial cooking video captured on a real compact camera, [ASPECT_RATIO],
24fps cinematic motion cadence, locked-off tripod or subtle natural breathing per shot,
realistic small-apartment depth of field, gentle highlight roll-off, fine organic grain,
no hyper-glossy CGI sheen, no oversaturated commercial glow, no dramatic lens flares.
```

### 2. `[KITCHEN_CORE]` — Immutable
```text
Small compact [LAYOUT_TYPE] apartment kitchen, [CEILING_HEIGHT_FEEL], [FLOOR_SPEC].
Cabinets: [CABINET_STYLE_AND_COLOR], [HARDWARE_STYLE_AND_FINISH], tight clearances, no island.
Backsplash: [TILE_COLOR_MATERIAL], [TILE_SIZE_AND_LAYOUT], [SHEEN], [GROUT_COLOR_WIDTH],
counter to underside of upper cabinets, [OUTLET_RULE].
Countertops: [COUNTER_MATERIAL_COLOR_PATTERN_DENSITY], [THICKNESS_EDGE_PROFILE], no upstand lip.
Sink zone ([SINK_WALL]): [SINK_MOUNT_BASIN_MATERIAL], [FAUCET_SHAPE_FINISH], single lever handle on [LEFT/RIGHT] side,
under [WINDOW_SPEC_AND_COVERING_STATE].
Stove zone ([STOVE_WALL]): unbranded [WIDTH_CLASS] [COOKTOP_TYPE], [BURNER_COUNT] burners, [KNOB_COUNT_AND_POSITION],
[OVEN_DOOR_HANDLE_SPEC], under unbranded [HOOD_TYPE], zero logos or clock digits.
Permanent fixed items: [ITEM_1], [ITEM_2], [ITEM_3], [ITEM_4].
```

### 3. `[LIGHTING_MORNING]` — Immutable
```text
Consistent natural morning daylight entering solely from the [WINDOW_WALL] window,
[TIME_SKY_FEEL], color temperature ~[KELVIN] warm-neutral daylight (not golden-hour orange, not cool overcast blue),
soft open bounce fill off ceiling and opposite matte wall, key-to-fill ~3:1,
shadows cast consistently [SHADOW_VECTOR], ceiling light OFF, hood light OFF, under-cabinet LEDs OFF,
neutral backsplash tile reads neutral-warm.
```

### 4. `[SHOT_ACTION]` & 5. `[CONTINUITY_STATE]` — Mutable (only part edited per clip)
```text
Shot [S0X] — Station [C#], positioned near [ORIGIN], facing [TARGET_WALL].
Screen landmarks L→R: [LEFT] → [CENTER] → [RIGHT].
Framing & move: [SHOT_SIZE], [LENS_EQUIV], [HEIGHT], [MOVE — hold steady 1s head/tail].
Action beat: [ONE simple 4–8s action — never chain multiple station moves].

State IN→OUT: [FOOD_STAGE], [PAN/BOARD_STATE], [BURNER_STATE], [STEAM/WATER],
[HANDS/WARDROBE: exact sleeve color/length, wrist/ring rule], [TOWEL_STATE], [LIGHT: exact match to REF-07].
```

### 6. `[NEGATIVE_LOCK]` — Immutable (negative-prompt field or short "Avoid:" clause)
```text
kitchen island, waterfall marble island, mansion kitchen, vaulted ceiling, double oven, extra burners,
changed tile size, herringbone tile, dark contrast grout, mirror-gloss backsplash, heavy counter veining,
shifted faucet handle side, relocated sink or stove, mirror-flipped room, brand logos, readable appliance text,
glowing digital clock digits, wall clock, spice jar text labels, tungsten ceiling light, under-cabinet LEDs on,
hood light on, orange sunset cast, cool blue cast, reversed shadows, flickering tile lines, warping verticals,
melting hands or utensils, morphing food, sudden camera jump.
```

### Tool-Agnostic Workflow Adapters

| Profile | Inputs | Text Strategy | Use For | Mitigation |
| :--- | :--- | :--- | :--- | :--- |
| **A. Image-to-Video (First Frame)** *(Recommended)* | Action-staged edit of locked `REF-xx` | Compact `[STYLE_GRADE]` + key `[KITCHEN_CORE]` reminders + full `[SHOT_ACTION]`/`[CONTINUITY_STATE]` + `[NEGATIVE_LOCK]` | Default for `S01`–`S06` | Keep camera move subtle (<10% shift) so unseen walls aren't invented |
| **B. First + Last Frame** | `START_FRAME` + `END_FRAME` (derived by editing `START_FRAME`) | Minimal anchor reminders + action/state | `S03` rinse, `S05` heat/steam, `S06` reveal | Never generate start and end separately |
| **C. Multi-Reference / Elements** | `REF-02` + `REF-04/05/06` + `REF-08` + `XREF` | Full 6 blocks, explicitly mapping each ref image's role | Cross-wall or late-session shots | Only mix same-version `_LOCKED` refs with identical light direction |
| **D. Text-to-Video Fallback** *(Avoid)* | Text only | Full verbatim 6 blocks | Ideation only | Too much drift for final 3-session production |

**15-second prompt lint:** Before generating, verify no stray adjectives like *"cozy," "warm glow," "sun-drenched,"* or *"moody"* crept into `[SHOT_ACTION]` — they silently override `[LIGHTING_MORNING]`.

---

## 4. `04-shot-list-and-continuity.md` (6-Shot Matrix & State Ledger)

*Shots are grouped by **risk & anchor dependency**, not edit order. Screen landmarks use the Option B L-Shape example — update Wall IDs after locking `D-01`.*

| Shot | Edit Purpose | Session | Station & Facing | Size / Lens / Move | Screen L → R Landmarks | Shadow Direction | Primary Refs |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`S01`** | Establishing wide: calm morning kitchen wakes up | **S1** *(Day 1)* | `C1` → `Wall A+D` | Wide · `24–28mm` · eye level · locked | `Window/Sink` → `Prep corner` → `Stove/Hood` → `Fridge edge` | From **left** → fall **right / back-right** | `REF-02`, `REF-01`, `REF-07`, `REF-08` |
| **`S02`** | Prep medium: chop/mix on hero counter | **S2** *(Day 3–4)* | `C3` → `Wall A` | Medium · `35mm` · counter+chest · locked | `Left corner/soap edge` → `Board & ingredients` → `Stove left edge` | From **left** (~30°) → fall **right** | `REF-06`, `REF-02`, `REF-08` + `S1 XREF` |
| **`S03`** | Sink & window: rinse produce / fill pot | **S1** *(Day 1)* | `C2` → `Wall D` | Med-Close · `35mm` · above rim · locked | `Sill/plant` → `Faucet + basin (handle [L/R])` → `Prep corner` | **Back/side key** from window; clean water rim | `REF-04`, `REF-03`, `REF-07`, `REF-08` |
| **`S04`** | Overhead / high-angle detail: season / drizzle | **S2** *(Day 3–4)* | `C4` → `Wall A` prep | Detail · `40–50mm` · 60–80° down · locked | `Counter edge/tile base` → `Cutting board` → `Pinch bowl / knife` | Raking **left/top-left** → fall **right/down-right** | `REF-06`, `REF-08` + `S1/S2 XREF` |
| **`S05`** | Stove & backsplash: heat/sauté/light steam | **S3** *(Day 6–7)* | `C5` → `Wall A` stove | Med-Close · `35–50mm` · above grates · locked or tiny push | `Prep right edge` → `Pan + locked burner/knobs` → `Crock / right wall` | Soft **left** key catching thin steam; fall **right** | `REF-05`, `REF-02`, `REF-08` + `S1/S2 XREF` |
| **`S06`** | Hero plate & morning payoff (loops back to `S01`) | **S3** *(Day 6–7)* | `C6` → `Wall A` toward `D` | Medium · `35mm` · counter+20° · locked/settle | `Bright window edge (soft)` → `Finished plate` → `Soft stove edge` | **Left/back-left shaft**; exact Kelvin match to `S01` | `REF-02`, `REF-06`, `REF-07` + `S1/S2/S5 XREF` |

### 180° Axis Check
- `S01 → S02`: Keeps Sink LEFT, Prep CENTER, Stove RIGHT. Safe.
- `S02 → S03`: Rotates toward `Wall D` sink (already established left in `S01`) without crossing behind `Wall A`. Check faucet handle side.
- `S03 → S04`: ≥30° angle change to tight prep surface; verify counter color/vein density matches `S02`.
- `S04 → S05`: Shifts right to stove; verify burner/knob count matches `REF-05` and hood light stays OFF.
- `S05 → S06`: Returns left to hero prep corner/window glow; directly frame-compare against `S01`.

### Mutable Cooking Continuity Ledger (`IN → OUT`)
| Shot | Props In-Frame | Food State `IN → OUT` | Fixture State | Steam / Moisture | Wardrobe / Hands & Towel |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`S01`** | Clean board, fixed props | Unprepped / calm start | Sink dry; stove OFF | None | No hands (or 1 entrance); towel `[LOCKED pos]` |
| **`S02`** | Knife, same board, prep bowl | Whole → chopped | Off-frame | Light scraps | Locked sleeve/wrist/no rings; same towel |
| **`S03`** | Colander/pot, fixed soap | Unwashed → rinsed | Faucet gentle steady stream | Droplets on produce/rim | Same sleeve; same towel (dry/note change) |
| **`S04`** | Same board, oil cruet/dish | Chopped → seasoned/drizzled | Off-frame | Light oil sheen | Same sleeve; towel out of frame |
| **`S05`** | Exact pan, wooden utensil | Prepped → sizzling/simmering | **1 locked burner ON**; 3 OFF | Thin steam (don't fog tile) | Same sleeve; towel clear of flame |
| **`S06`** | Hero ceramic plate, garnish | Finished dish placed → hold | Stove OFF (if visible) | Delicate wisp; clean counter | Same sleeve sets plate & exits; same towel |

---

## 5. `05-session-runbook.md` (3-Session Weekly Execution)

### Universal 5-Minute Cold-Start Re-Hydration (start of S1, S2 & S3)
- [ ] Open `01-location-bible.md` (`v1.0 LOCKED`) and `series-config.yaml` (`locked: true`) only — close old drafts.
- [ ] Pull references **only** from `assets/refs-locked/` and logged `_PASS` / `XREF` files.
- [ ] Record exact tool name, **model version ID**, aspect ratio, resolution, fps, duration, and motion setting; compare to Session 1.
- [ ] Start a clean generation thread/workspace (don't inherit failed takes from earlier days).
- [ ] Paste immutable blocks verbatim from `series-config.yaml`.
- [ ] *(Sessions 2 & 3)* Run **1 quick Calibration Anchor Check** and visually compare Kelvin/contrast/tile crispness against `REF-07` + Session 1 `XREF` before batch generating.

### Session Run Cards
- **Session 1 (Day 1) — `S01` + `S03`:** Stage action `START_FRAME`s from `REF-02` and `REF-04`. Generate 2–4 takes each. Extract `FIRST`/`MID`/`LAST` PNGs. Save cleanest crisp `S01` frame as `KITCH01_XREF_S01_color-anchor_S1_tXX_LOCKED.png`. Fill Handoff Packet.
- **Session 2 (Day 3–4) — `S02` + `S04`:** Cold-start + calibration check vs `S01 XREF`. Stage `START_FRAME`s from `REF-06`. Generate 2–4 takes each. **Mid-week audit:** view `S01`–`S04` `MID` frames in a 2×2 grid; check grout tint, counter tone, wood tone, and shadow warmth now while Session 3 still holds reshoot buffer. Save `S02 XREF`. Fill Handoff Packet.
- **Session 3 (Day 6–7) — `S05` + `S06` + Buffer:** Cold-start + calibration check vs `S01` & `S02 XREF`s. Stage `S05` from `REF-05` (verify burner/knob count, hood light OFF, no logo); generate 2–5 takes. Stage `S06` from `REF-02`/`REF-06` (check window glow matches `S01`, not afternoon amber); generate 2–4 takes. Execute any Session 1–2 reshoots/patches, then run full **2×3 6-shot contact sheet sign-off**.

### Take Cap & Silent Model-Update Contingency
- **Stop rule:** Cap at **4 takes/shot** (**5 for `S05`**). If 3 consecutive takes fail the *same* pillar, **stop rerolling** — fix the `START_FRAME` still or conflicting wording in `[SHOT_ACTION]`/`[NEGATIVE_LOCK]`.
- **If the platform silently updates mid-week:** (1) Pin back to Session 1's model ID if available. (2) If retired, keep `REF-xx` first frames & verbatim blocks untouched and add a logged **WB/LUT match** `PATCH` step for affected session clips. (3) Only regenerate Session 1's two clips if geometry/tile physics visibly split across versions (file Change Request first).

---

## 6. `06-qc-rubric-and-recovery.md`

### Review Method (every clip before locking)
1. Extract `FIRST`, `MID`, and `LAST` PNG frames.
2. View side-by-side against (a) the shot's locked `REF-xx` and (b) the adjacent shot's head/tail frame — **both at thumbnail size** (light/color jump check) **and at 100% zoom** (tile/grout/logo/hand check).
3. Run a quick **white-balance eyedropper check** on the neutral backsplash tile + **greyscale check** for shadow ratio consistency across all 6 shots.

### 8-Point `PASS / PATCH / REJECT` Rubric
| # | Pillar | `PASS` | `PATCH` (fix in post / first-frame tweak) | `REJECT` (auto-regenerate) |
| :--- | :--- | :--- | :--- | :--- |
| 1 | **Room Layout** | Exact wall order, landmark L→R, fixed props unmoved | Tiny edge crop hides minor doorway shift | Sink/stove swap, mirror flip, invented island |
| 2 | **Backsplash** | Same tile size, orientation, sheen, grout, outlets | Slight micro-contrast/sharpness match | Changed pattern/size, flickering lines, new outlets |
| 3 | **Counters** | Same base hue, vein/speckle density, thickness, edge | Slight WB/saturation shift (<10%) | Busy marble drift, color jump, added lip/seam |
| 4 | **Sink** | Same basin, faucet silhouette, **handle side**, window | Minor droplet shimmer | Handle flips sides, faucet morphs, wrong sill/curtain |
| 5 | **Stove** | Exact burners, grates, knobs, hood OFF, no logo | Tiny reflection tint match | Extra/missing burners, hood LED turns ON, text/digits |
| 6 | **Morning Light** | Same window key, ~Kelvin, shadow direction, practicals OFF | Slight exposure/WB drift (matches via LUT) | Orange sunset / blue overcast / reversed shadow |
| 7 | **Scale & Geometry** | Realistic small-apt scale, straight verticals, stable frames | Trim 0.5–1s bad head/tail | Mansion bloat, warping walls, camera jump |
| 8 | **Cooking Continuity** | `IN→OUT`, hands/sleeve, towel match ledger | Trim edge frame before tiny flicker | Wrong food stage, sleeve/watch change, melting fingers |

### Smallest-Fix-First Recovery Tree
```text
Defect found
 ├─ Only first/last 0.5–1.5s bad?     → TRIM handles (PATCH)
 ├─ Lighting/tile tint slightly off?  → WB / exposure / LUT match vs REF-07 (PATCH)
 ├─ Edge artifact / rogue prop edge?  → Slight crop/reframe ≤10% (PATCH)
 ├─ Frame 0 is fine, drift starts t+1s → Shorten duration / reduce camera motion / retouch START_FRAME & re-run I2V
 ├─ Same pillar breaks 3× in a row?   → Fix REF/START_FRAME still or remove conflicting prompt word, then regenerate
 └─ Intentional spec change needed?   → File Change Request (CR-##) & re-check all downstream shots
```

### Printable 6-Shot Sign-Off Matrix
| Shot | Take | Session | Layout | Tile | Counter | Sink | Stove | Light | Scale | State | Verdict | Notes / Patch |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| `S01` | `t__` | S1 | ☐ | ☐ | ☐ | ☐ | ☐ | ☐ | ☐ | ☐ | `PASS/PATCH/REJ` | |
| `S02` | `t__` | S2 | ☐ | ☐ | ☐ | — | — | ☐ | ☐ | ☐ | `PASS/PATCH/REJ` | |
| `S03` | `t__` | S1 | ☐ | ☐ | ☐ | ☐ | — | ☐ | ☐ | ☐ | `PASS/PATCH/REJ` | |
| `S04` | `t__` | S2 | — | ☐ | ☐ | — | — | ☐ | ☐ | ☐ | `PASS/PATCH/REJ` | |
| `S05` | `t__` | S3 | ☐ | ☐ | ☐ | — | ☐ | ☐ | ☐ | ☐ | `PASS/PATCH/REJ` | |
| `S06` | `t__` | S3 | ☐ | ☐ | ☐ | ☐ | ☐ | ☐ | ☐ | ☐ | `PASS/PATCH/REJ` | Loop check vs `S01` |

---

## 7. Templates (`series-config.yaml` & `session-log-and-manifest.md`)

### `templates/series-config.yaml`
```yaml
series_id: KITCH01
bible_version: v0.1
locked: false                    # Flip to true ONLY after Session 0 Freeze Gate

meta:
  dish_concept: TBD
  aspect_ratio: TBD              # e.g., "16:9" or "9:16"
  target_fps: 24
  wardrobe_hands_lock: TBD
  tool_primary: TBD
  model_version_pin: TBD         # Record exact ID in Session 1

kitchen:
  layout_archetype: TBD          # gallery | l-shape | one-wall | u-shape
  footprint_and_ceiling: TBD     # e.g., "TBD (small apt 8 ft ceiling ref)"
  floor: TBD
  cabinets_and_hardware: TBD
  backsplash:
    material_and_color: TBD
    tile_size_and_pattern: TBD
    sheen: TBD
    grout_color_and_width: TBD
    outlets_rule: TBD
  counters:
    material_and_finish: TBD
    hue_and_pattern_density: TBD
    thickness_and_edge: TBD
    backsplash_junction: TBD
  sink_and_window:
    basin_mount_material: TBD
    faucet_silhouette_finish: TBD
    faucet_handle_side: TBD      # LEFT | RIGHT (flip check)
    window_wall_and_covering: TBD
  stove_and_hood:
    width_and_cooktop: TBD       # unbranded archetype only
    burner_and_knob_spec: TBD
    hood_type: TBD
    hood_light_state: "OFF"
    logos_and_clocks: "NONE"
  fixed_props: []                # 4-6 permanent landmarks

lighting:
  key_window_wall: TBD
  time_and_sky_feel: TBD
  sun_elevation_azimuth: TBD
  kelvin_target: TBD             # e.g., 4800-5200K
  key_fill_ratio: "3:1"
  shadow_vector: TBD
  ceiling_and_under_cab_lights: "OFF"
  progression_rule: "CONSTANT"

immutable_blocks:                # Paste verbatim once locked
  STYLE_GRADE: ""
  KITCHEN_CORE: ""
  LIGHTING_MORNING: ""
  NEGATIVE_LOCK: ""

sessions:
  session_1: [S01, S03]
  session_2: [S02, S04]
  session_3: [S05, S06]
```

### `templates/session-log-and-manifest.md` (append-only)
```markdown
## End-of-Session Handoff Packet — Session [1/2/3]
- **Date / Operator:** YYYY-MM-DD / Name
- **Bible & Prompt Version:** v1.0 LOCKED (no edits | CR-## filed)
- **Tool / Model ID / Settings:** [tool], [model-tag], [AR], [res], [fps], [motion], [cfg]
- **Shots PASS:** [e.g., S01 (t03), S03 (t02)]
- **Shots PATCH / REJECT:** [e.g., S03 trim last 1.0s]
- **Exported XREF Files:** [exact filenames in assets/session-0X/approved/]
- **Observed Drift Quirks:** [note any bias to watch next session]
- **Wardrobe / Towel Confirmed:** [exact state]
- **Do NOT Touch Next Session:** [locked params/assets]

## Mid-Week Change Request (CR) Form
- **CR ID / Date:** CR-01 / YYYY-MM-DD
- **Field Changed:** [e.g., D-11 Kelvin or model pin]
- **Old → New Value:** [exact diff]
- **Reason:** [why necessary]
- **Downstream Shots Impacted:** [S01–S06 checklist]
- **Re-lock Needed?** [Y/N — bump bible version to v1.1]
```

### Cloning This Kit for Your Next Series
1. Duplicate the folder (e.g., `kitchen-series-02/`), assign a new `series_id`, and reset `locked: false` / `DRAFT`.
2. Replace only `01-location-bible.md`, `series-config.yaml`, the 4 immutable blocks in `03-prompt-architecture.md`, and the 6-shot table in `04-shot-list-and-continuity.md`; clear `session-log-and-manifest.md` and `assets/refs-locked/`.
3. Run Session 0 from scratch before Session 1.

---

## Suggested Next Step

To turn this from `DRAFT` to `v1.0 LOCKED` ready for Session 0, reply with:
1. Preferred starter layout (**Option A Galley**, **B L-Shape**, **C One-Wall**, or custom),
2. Aspect ratio (**16:9** or **9:16**),
3. Dish concept & wardrobe/hands cue (even rough).

I can immediately return the filled `v1.0` Location Bible, `series-config.yaml`, and all six compiled verbatim prompts.
