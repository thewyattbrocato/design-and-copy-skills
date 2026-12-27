# Apartment Kitchen 6-Shot Continuity System

**Assumed defaults (edit once before Gate 2 if your layout differs):** Single-wall counter run facing the camera (`stove` screen left → `prep counter` centered → `sink` screen right), morning window daylight entering from screen left to right, all cameras on the room side of the counter axis, aspect ratio default `16:9` (swap to `9:16` before generating any plates), **6 shots × 3–5s (23s total)**, no intentional jump-cut or lighting waivers.

---

## 1. Decision Sheet (Fill Once Before Gate 2)

Resolve only these missing specifics once—do not guess dimensions, brands, or prices—then copy the finalized anchor text unchanged into every session prompt.

| Slot | Required decision | Notes |
|---|---|---|
| Aspect ratio | `[16:9 / 9:16 / 1:1]` | Lock identical ratio on every plate and video call |
| Layout orientation | `[stove L / prep C / sink R]` or mirror | Update map + `K-LAYOUT` together if changed |
| Backsplash | `[material, pattern, relative scale, finish, grout #hex]` | Keep grout thickness/pattern readable at wide & tight |
| Countertop | `[material, finish, edge profile, base #hex]` | Avoid mirrors/ultra-gloss that shift reflections per call |
| Cabinets & hardware | `[door style, finish, #hex, pull/knob finish]` | Lock exact handle orientation and sheen |
| Sink & faucet | `[basin material, mount style, faucet shape & finish]` | State resting spout position (centered/over basin) |
| Stove (unbranded) | `[fuel type, burner count/grate finish, control panel color]` | Include hood or cabinet directly above it |
| Morning window light | `[window wall/height, shadow softness, Kelvin/tint]` | Lock practical lights (overhead/under-cabinet) `off` or `on` |
| Permanent counter items | `[0–3 fixed objects + side placement]` | Fewer fixed objects = less cross-session drift |
| Cast & hero props | `[hands-only or host]`, `[pan/board/knife/dish + #hex]` | Omit `C-COOK` if shots contain zero people/hands |

---

## 2. Verbatim Anchor Blocks (Paste Unchanged in Every Shot)

Once placeholders are replaced in Gate 2, **remove brackets and paste verbatim** into every generation call across Sessions 1–3. Never shorten to "same kitchen", "similar tile", or "matching light." Record any mid-week intentional change as a dated version note (`v1.0 → v1.1`).

- **`K-LAYOUT` — Fixed Room Geometry (all shots)**
  > `Small apartment kitchen, single-wall counter run along rear wall: [stove type] on screen left under [hood/cabinet type], clear prep counter centered, [sink mount & style] on screen right. Continuous [backsplash material] spans between counter and uppers; [window wall side & height] sits [off-frame left / rear right].`

- **`K-FINISHES` — Backsplash, Counters, Sink, Stove (all shots showing surfaces/fixtures)**
  > `Backsplash: [material, pattern, relative scale, finish], [grout color #hex]. Countertop: [material, finish, edge profile, #hex]. Cabinets: [door style, finish, #hex, hardware finish]. Sink/faucet: [basin material, faucet shape & finish]. Stove: unbranded [fuel type, grate/surface finish, control panel color].`

- **`K-LIGHT` — Morning Lighting Lock (all shots)**
  > `Consistent morning daylight enters from [window side & height], casting [soft/crisp] shadows [left to right] across backsplash and counter. Fixed [cool/neutral/warm] white balance ([Kelvin or tint]); overhead and under-cabinet practical lights stay [off / on at fixed warmth].`

- **`K-PALETTE` — Color Anchors (5 surface-tied anchors, all shots)**
  > `Palette: [backsplash color #hex] rear backsplash, [counter color #hex] work surface, [cabinet color #hex] cabinetry, [hardware color #hex] sink, faucet and stove trim, [accent color #hex] fixed counter prop.`

- **`K-STYLE` — Anti-Drift Look Lock (all shots)**
  > `Photorealistic live-action kitchen footage, natural [matte/satin] surfaces, subtle fine film grain, grounded contact shadows, natural ungraded contrast, straight vertical wall and tile lines, consistent exposure and unbranded hardware realism.`

- **`C-COOK` — Cast / Hands Lock *(include on any shot showing cook or hands)***
  > `[age band/build or hands-only], [skin tone], [stable trait if face shown]; wearing [sleeve/top color #hex, rolled state], [apron material, color #hex, strap/tie style], [watch/rings state or bare hands].`

- **`P-HERO` — Recurring Prop Template *(copy once per recurring pan, board, knife, or dish)***
  > `[item name]: [material & finish], [color #hex], [relative scale, e.g., spans one burner], [handle/lid/rim shape and persistent wear or placement].`

---

## 3. Overhead Axis Map & Hub-and-Spoke Camera Plates

### Fixed 180-Degree Axis (all cameras stay on the room side)

```text
           [BACKSPLASH + UPPER CABINETS — REAR WALL]
   [STOVE]          [PREP COUNTER]            [SINK + FAUCET]
   (Left)             (Center)                   (Right)
================================================================  <-- 180° axis line
  Morning light ---> (assumed window screen left)

        Plate C (45° stove)     Plate B (45° prep)
                \                    /
                 \   Plate D (top)  /
                  \      [v]       /
                   \              /
              [ Plate A: Master Wide Straight-On ]
                     (room side, level)
```

- **Rule:** Never jump behind the counter wall or swap stove/sink left-right. Motion leaving the prep counter toward the stove exits **screen left** and enters the stove frame from **screen right**.

### Stills-First Plate Order (Generate & Approve Before Any Video)

1. **`Plate A` — Master Wide Empty (HUB, approve first):** Straight-on eye-level wide showing stove (L), prep counter (C), sink (R), full backsplash span, upper/lower cabinets, fixed props, and morning light rake. **Zero people, zero food, zero moving props.**
2. **`Plate B` — 45° Prep Medium *(derived from Plate A ref)*:** Angled ~45° from A onto the centered prep counter, retaining rear backsplash pattern and edge of stove/sink context.
3. **`Plate C` — 45° Stove Medium-Tight *(derived from Plate A ref)*:** Angled ~45° toward stove on screen left, retaining hood/upper cabinet, backsplash tile grid, and right edge of prep counter.
4. **`Plate C-tight` — Stove Detail *(derived from Plate C ref)*:** Tighter high-angle close-up on active burner + backsplash lower edge (decisive ≥2× shot-size jump from Plate C).
5. **`Plate D` — Top-Down Prep Insert *(derived from Plate B ref)*:** High-angle/overhead view of prep counter surface showing exact countertop texture/finish and baseboard of backsplash.
6. **Shot Start/End Keyframes *(layered on top of approved plates)*:** Generate the exact starting still for S1–S6 (plus S6's end still) at final aspect ratio.

**Plate side-by-side pass check:** Lay A, B, C, C-tight, and D in one contact sheet before Gate 5. Reject and regenerate any plate that flips stove/sink, alters tile count/grout tone, rotates morning shadows, or changes counter material or faucet shape.

---

## 4. 6-Shot Continuity Table (3 Sessions, 23s Total)

Every shot holds **one primary action**, **one camera move**, **3–5s duration**, and **verbatim anchor refs**.

| ID | Session | Dur | Framing | Camera move | Refs (plate + bible) | Mode | Action (single beat) | Out state → In state | Audio / Foley bridge |
|---|---|---|---|---|---|---|---|---|---|
| **S1** | S1 | 4s | Wide straight-on | Locked tripod | `Plate A` + `K-ALL` | `independent` | Empty morning kitchen calm; light sits across backsplash & counter | Clean empty counter, stove off, faucet off/dry → unchanged baseline | Morning room tone fades in and holds under cut |
| **S2** | S1 | 4s | Medium 45° prep | Locked tripod | `Plate B` + `K-ALL`, `C-COOK`, `P-HERO` | `independent` | Cook completes one calm prep motion on board | Clear dry board, raw ingredient intact, faucet off → ingredient cut, knife held in dominant hand | Prep/knife sound begins 0.3s before S3 cut |
| **S3** | S2 | 3s | Tight top-down insert | Locked tripod | `Plate D` + `K-ALL`, `C-COOK`, `P-HERO` | `independent` | Gather/slide prepped item toward transfer vessel moving screen left | Cut item + residue on board, knife held → item cleared left toward stove; cut residue stays on board | Knife down / bowl tap carries 0.25s over cut |
| **S4** | S2 | 4s | Medium-tight 45° stove | Gentle slow push-in | `Plate C` + `K-ALL`, `C-COOK`, `P-HERO` | `independent` | Transfer item from screen right into heated pan on left burner | Burner lit, pan dry/lid off, bowl enters screen right → item in pan, empty bowl resting right of stove | Subtle sizzle starts 0.3s before S4, runs into S5 |
| **S5** | S3 | 4s | Tight stove/pan detail | Locked tripod | `Plate C-tight` + `K-ALL`, `P-HERO` | `independent`* | One calm cook/finish action inside pan (stir or settle) | Item cooking, burner lit, lid off, utensil enters right → item finished with steam, utensil resting right | Sizzle eases to soft steam + ceramic clink before S6 |
| **S6** | S3 | 4s | Wide return (same axis) | Locked tripod | `Plate A` (start & end stills) + `K-ALL`, `C-COOK`, `P-HERO` | `start/end`† | Cook sets finished dish straight down onto counter mark | Dish held above mark, stove off/cooling, used board at prep edge, faucet off → dish seated flat on mark; resting state held | Ceramic set-down thud + quiet morning room tone tail |

- `*` **S5 chaining rule:** Default `independent` because S5 jumps decisively tighter *and* crosses Session 2 → Session 3. Only switch a continuation to `last-frame` if generated in the same session, exact same camera angle and lighting, capped at 2–3 consecutive clips before re-anchoring on a clean still.
- `†` **S6 chaining rule:** `start/end` requires reviewing the **midpoint frame** for warping or exposure shifts; if mid-clip morphs twice, fall back to `independent` on the settled end-state still.
- **`K-ALL`** = paste `K-LAYOUT` + `K-FINISHES` + `K-LIGHT` + `K-PALETTE` + `K-STYLE` verbatim on every clip.

### Mutable State Ledger (Update Between Sessions)

| Element | S1 (Start) | End of S2 (→ S3) | End of S4 (→ S5) | S6 (Final) |
|---|---|---|---|---|
| **Stove burner / pan** | Off, clear | Off (off-edge) | Lit, item in pan, lid off | Off, pan cooling on stove left |
| **Prep board / counter** | Dry, empty | Active, cut item | Cut residue visible | Used board resting at prep edge |
| **Sink / faucet** | Off, dry | Off, dry (unseen) | Off, dry (unseen) | Off, dry (matches S1) |
| **Towel / apron fasteners** | Fixed position | Same sleeves/ties | Same sleeves/ties | Same sleeves/ties |
| **Morning light** | Baseline rake | Unchanged | Unchanged | Unchanged (same shadow angle) |

---

## 5. Three-Session Weekly Schedule & Cross-Session Check

| Session | When | Goal | Exit artifact |
|---|---|---|---|
| **Session 1** | Day 1 | Pass Gates 1–4 (bible + **Plate A** hub + derived Plates B/C/C-tight/D + contact sheet). Run Gate 5 draft **pilots** on high-risk shots (`S3`, `S5`, `S6`). Generate final `S1` + `S2` if pilots pass. | Frozen `v1.0` bible, contact sheet PNG, approved `S1` + `S2`, recorded tool/model settings |
| **Session 2** | Mid-week | Run Cross-Session Check first (1 test frame vs. Session 1 sheet). Generate `S3` + `S4` (finalizing from approved plates; adjust multipliers from Session 1 hit rate). | Approved `S3` + `S4`, updated state ledger & any retry notes |
| **Session 3** | End of week | Run Cross-Session Check against **both** Session 1 master plates and Session 2 finals. Generate `S5` + `S6`. Check cut edges (0.25–0.5s out/in), upscale winners only, stitch audio bridges. | Complete 6-clip stitched sequence + final version log |

**Cross-Session Verification Checklist (run at start of Sessions 2 and 3 before batch spend):**
- [ ] Open `v1.0` verbatim bible + Session 1 master contact sheet side by side with 1 new test frame.
- [ ] Light direction & shadow softness match `Plate A`.
- [ ] White balance / color temperature matches (no warm-orange vs. cool-blue drift).
- [ ] Backsplash tile scale/grout, counter edge/finish, sink/faucet shape, and stove position agree with `Plate A`.
- [ ] Cast hands/wardrobe fasteners and hero prop color/wear match prior approved clips.
- [ ] No anchor block edited mid-week without a dated version note (`v1.0 → v1.1`).

---

## 6. Spend Gates, Retry Budget & Two-Strike Rule

### Approval Gates (Stop Until Passed)
1. **Gate 1 — Brief & beats:** Confirm 6 single-beat shots (3–5s), aspect ratio, no invented facts.
2. **Gate 2 — Locked bible:** All Decision Sheet placeholders filled; zero shorthand wording left in `K-*` / `C-*` / `P-*`.
3. **Gate 3 — Shot table:** Zero axis flips, accidental jump cuts (<30° same size), lighting shifts, or state contradictions.
4. **Gate 4 — Stills contact sheet:** All plates + start/end keyframes approved side by side at final aspect ratio.
5. **Gate 5 — Risk-weighted pilot:** Test highest-risk shots (`S3`, `S5`, `S6`) at draft/low resolution before running full finals.
6. **Gate 6 — Full batch & stitch:** Render remaining approved winners, verify cut edges, then upscale/export.

### Risk-Weighted Video Call Budget *(starting multipliers — recalibrate after Session 1 pilots)*

| Risk tier | Shots | Typical calls / shot | Subtotal (video calls) | Main drift risk |
|---|---|---|---|---|
| **Low** (1–2 calls) | `S1` | 1–2 | 1–2 | Empty locked establishing frame |
| **Medium** (2–3 calls) | `S2`, `S4` | 2–3 | 4–6 | Single-hand movement, push-in drift |
| **High** (3–5 calls) | `S3`, `S5`, `S6` | 3–5 | 9–15 | Fingers/tool contact (`S3`), steam/heat physics (`S5`), `start/end` midpoint warp (`S6`) |
| **Total estimate** | **6 shots** | — | **14–23 video calls** | Plus lower-cost Gate 4 plate/still generations first |

### Two-Strike Simplification Ladder
If any shot shows the **same drift twice**, stop re-rolling the same prompt and step down one rung:
1. **Shorten duration** (e.g., `4s → 3s`) so less drift accumulates.
2. **Split the beat** (isolate a stray secondary motion into its own trim/cutaway).
3. **Remove camera movement** (swap `S4` push-in to locked tripod).
4. **Anchor tighter** (use approved still crop, pull slightly wider or closer to hide unstable fingers/controls; fall back `S6` from `start/end` to `independent`).
5. **Replace with cutaway/end-state insert** (steam over settled pan, shadow shift, or dish already set on counter with Foley cue).

Log the fix that worked in your session notes so Sessions 2–3 skip the same failure.

---

**Two items to lock before Gate 4:** Fill the Decision Sheet (especially aspect ratio, layout side, backsplash, counter, sink, stove, and morning window side) and approve `Plate A` empty first before generating Plates B, C, C-tight, or D.
