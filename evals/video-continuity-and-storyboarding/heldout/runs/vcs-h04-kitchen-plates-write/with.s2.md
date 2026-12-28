### 1. Reusable Visual Bible (Lock as `v1.0` before generating)

**Paste every active block verbatim into every shot prompt — never use shorthand like "same kitchen," "matching backsplash," or "similar light."** Replace bracketed `[placeholders]` once before Session 1, then freeze the text for all three sessions.

> **Assumed default staging (replace once chosen):** Single-wall kitchen run viewed from the room side — stove **left**, prep counter **center**, sink **right**, continuous backsplash behind the full run, morning window on the **screen-left wall** casting soft daylight left → right.

| Anchor block | Verbatim prompt block (fill brackets once, ~25–40 words each) |
|---|---|
| **Kitchen Layout & Architecture** | `Small apartment kitchen, [layout, e.g., single-wall run], [cabinet color/style] cabinetry, [wall color] walls. Left: [stove placement/type]. Center: [prep counter zone]. Right: [sink placement/style]. Continuous [backsplash material/pattern] behind entire counter run. Morning window on [window wall].` |
| **Backsplash, Counter & Fixtures** | `Backsplash: [material, tile shape, color, grout color, matte/gloss finish]. Counter: [material, color, edge profile, sheen]. Sink: [basin material, mount style, faucet finish/shape]. Stove: [fuel/top style, burner/grate layout, finish, knob placement, hood/vent style]. Unbranded appliances, no logos.` |
| **Morning Lighting & Exposure** | `Soft natural morning daylight entering from [window side, e.g., screen left] at low side angle, casting [soft/medium] parallel shadows toward [opposite side]. [Warm-neutral / cool-neutral] daylight balance ([approx. K if set]), no ceiling overhead glare, under-cabinet/practical lights [off/on].` |
| **Palette Lock** *(3–5 tied anchors)* | `Palette: [cabinet/wall color] ([hex]) cabinetry and walls; [counter color] ([hex]) worktop; [backsplash color] ([hex]) tile; [fixture/metal finish] ([hex]) faucet and stove accents; [hero prop accent] ([hex]) cookware.` |
| **Cook / Hands & Wardrobe** *(if visible)* | `Hands/cook: [skin tone, hand traits, nails]; wearing [sleeve/cuff detail, color], [apron material/color], [watch/rings: none or fixed side]. Sleeves [rolled/down] identically in every frame.` |
| **Hero Props / Cookware** | `Cookware: [pan/pot material, exterior/interior color, handle style, unbranded]; [cutting board material, shape, color, grain direction]; [utensil material/color]; [colander material/color]. No printed labels.` |
| **Anti-Drift Style & Camera** | `Naturalistic domestic photography, [target aspect ratio], consistent [focal length feel, e.g., 35mm-equivalent] lens, subtle grain, true matte/gloss surface response, restrained saturation, straight vertical lines, no morphing geometry or extra fixtures.` |

**Background dressing rule:** Keep the counter free of stray decor, or pin exact positions for any permanent items (e.g., towel hook, soap bottle) inside the Layout block — unspecified clutter drifts and multiplies across sessions.  
**Version rule:** Never edit an anchor block mid-week silently. If an intentional change occurs, bump the tag (`v1.0 → v1.1`) and record the date so Session 1–3 outputs stay traceable.

---

### 2. Fixed Architectural Camera Plates (Hub-and-Spoke, Stills First)

Generate and approve **empty room plates** (no people, no steam, no active food) at your final `[aspect ratio]` **before** generating any video clips.

1. **Plate A — Master Wide Establishing *(Hub — approve first)***  
   Straight-on room-side view capturing the full stove → prep counter → sink relationship, backsplash pattern, cabinet layout, and morning light falloff across the counter.
2. **Plate B — 45° Stove Zone *(derived from Plate A)* **  
   Generated using approved **Plate A as visual reference** (not text-only). Locks stove surface, burner count, knobs, adjacent left counter edge, backsplash grout scale, and morning light from screen left.
3. **Plate C — 45° Sink Zone *(derived from Plate A)***  
   Generated using approved **Plate A as visual reference**. Locks basin shape, faucet finish/orientation, adjacent right counter edge, backsplash pattern, and identical light side and white balance.
4. **Plate D — Top-Down / High-Angle Prep Counter *(derived from Plate A)***  
   Generated using approved **Plate A as visual reference**. Locks counter grain/speckle, rear backsplash edge (if visible), and morning shadow direction left → right.

**Plate agreement check (side-by-side contact sheet before animating):** Confirm stove, sink, counter, and backsplash stay on the same wall at matching scale; faucet and burner counts match; shadows fall in the same direction; and daylight color temperature matches across Plates A–D. Fix any mismatched plate now — regenerating one still is cheaper than re-rolling video clips. Layer cook/hands and hero props onto approved plates to build each shot's start still (plus end still for Shot 06).

---

### 3. Spatial & 180° Axis Rule

```text
          [window wall — morning light enters L → R →]
  ┌───────────────────────── [backsplash] ─────────────────────────┐
  │   [stove]           [prep counter]            [sink]           │
  │  (Plate B)            (Plate D)              (Plate C)         │
  └────────────────────────────────────────────────────────────────┘
            \                 |                  /
             \   cameras stay on room side      /
              └────────── [Plate A] ───────────┘
```

- **180° axis:** Every camera setup stays on the **room side** of the counter run; never cross behind the stove/counter axis. Stove stays left of sink and daylight falls left → right in every shot.
- **30° / shot-size rule:** Adjacent shots shift camera angle by ≥30° or jump decisively in shot size, except Shot 04 → 05, which holds the exact `Plate B` framing as a deliberate continuous `last-frame` extension.

---

### 4. Reusable 6-Shot Continuity & Chaining Template

Default runtime: **~19–25 s** (3–5 s single-beat shots). Replace recipe actions while keeping plate assignments, axis, chaining modes, and state tracking intact.  
*Legend:* `Out → In` tracks the cut handoff from this shot's last frame into the next shot's first frame.

| ID | Dur | Framing | Camera move | Refs (plate/cast/prop) | Mode | Action (single beat) | Out state -> In state | Audio bridge |
|---|---|---|---|---|---|---|---|---|
| **01 (S1)** | 3–4 s | Wide | Slow subtle push-in | `Plate A`, Bible, props | `independent` | Morning light settles across kitchen; whole produce sits dry in colander beside sink, empty pan on stove | Whole produce dry in colander, faucet off, stove off, pan dry → *(time cue ok to rinse)* | Quiet room tone; faint tap turn pre-laps 0.3 s before cut |
| **02 (S1)** | 3–4 s | Med 45° | Locked tripod | `Plate C`, Bible, hands, colander | `independent` | Turn faucet on and rinse produce briefly inside sink | Produce wet in colander, faucet shut off, R hand lifting toward center (R→L) → *(brief transfer cut)* | Water hiss tails 0.3 s under next shot |
| **03 (S2)** | 3–4 s | Top-down | Locked tripod | `Plate D`, Bible, hands, board, knife | `independent` | Finish slicing damp produce on board; gather slices to left edge | Sliced damp produce gathered on board, knife set down R, board nudged R→L → *(elapsed: pan oiled/heated off-camera)* | Rhythmic knife taps stop; faint oil sizzle pre-laps 0.3 s |
| **04 (S2)** | 3–4 s | Med 45° | Locked tripod | `Plate B`, Bible, hands, board, pan, spoon | `independent` | Slide slices from board into oiled hot pan; light steam lifts | Slices flat in hot oiled pan, burner on, steam rising, spoon held R mid-fold → *(exact motion match)* | Continuous sizzle bridges seamlessly across cut |
| **05 (S3)** | 3–4 s | Med 45° *(same as 04)* | Locked tripod | `Plate B` + S2 `04` final frame, Bible, spoon | `last-frame` *(cap: 2 clips; fallback `independent` if WB drifts)* | Complete one gentle wooden-spoon fold of slices in pan | Slices lightly cooked/folded, burner on, steam active → *(elapsed-time cut: cooked → plated)* | Soft sizzle fades out under quiet room tone |
| **06 (S3)** | 4–5 s | Med → Wide | Straight pull-back | `Plate A` start/end stills, Bible, plated dish | `start/end` *(check midpoint frame)* | Pull straight back from finished plated dish on center counter to calm wide kitchen | Plated dish centered, stove off, pan cleared, sink dry/clear, light matches Shot 01 → *(end)* | Room tone + gentle plate settle Foley tail |

**Chaining guardrails:**
- Never chain `last-frame` across angle or plate changes (e.g., `01 → 02`, `02 → 03`, `03 → 04`, `05 → 06`).
- Limit `last-frame` chains to **2–3 clips max** before re-anchoring on an approved clean still.
- For Shot 06 (`start/end`), inspect the **midpoint frame** before accepting — pull-backs drift on cabinet handles, faucet geometry, and counter edges.

---

### 5. Three-Session Operating Protocol (Across One Week)

Maintain one shared folder and save a one-line-per-take generation log:  
`Shot | Session | Take | Bible ver | Plate/Ref | Mode | Tool/Model/Seed | Keep/Reject | Drift note`

Naming pattern: `KITCH_v1.0_PlateA_[AR].png` · `KITCH_v1.0_S2_04_t1_draft.mp4`

- **Session 1 (Lock & Establish):** Fill placeholders → lock Bible `v1.0` → generate/approve Plates A → B, C, D → run side-by-side plate check → run risk-weighted pilot drafts → generate **Shots 01 & 02** → assemble the **Anchor Strip** (approved Plates A–D + Shot 01 & 02 start/end frames + exact settings/seed log).
- **Session 2 (Prep & Heat):** Open Bible `v1.0` + Anchor Strip first → run one test frame check against Session 1 (see checklist below) → generate **Shots 03 & 04** → append approved frames (plus Shot 04's clean final frame) to the Anchor Strip.
- **Session 3 (Continue & Finish):** Repeat the test frame check against **Plate A + Shot 04's final frame** → generate **Shot 05** (use `last-frame` only if exposure/WB matches S2 `04`; otherwise re-anchor on clean `Plate B` as `independent`) + **Shot 06** (`start/end`, review midpoint) → final edit stitch with 0.25–0.5 s audio bridges and minor grade matching only if needed.

**Cross-session re-entry checklist (before clicking generate in Sessions 2 & 3):**
- [ ] Light enters from the same wall/angle with matching shadow softness.
- [ ] White balance matches Session 1 (no warm/cool swing).
- [ ] Backsplash tile scale/grout, counter edge/sheen, sink faucet, and stove layout/burner count match Plates A–D.
- [ ] Cook's hands, nails, sleeves, apron, and accessories match previous frames.
- [ ] Hero cookware color, handle shape, and cutting board grain orientation match.
- [ ] Bible text is unchanged (`v1.0`); tool model, aspect ratio, and style settings match Session 1.

---

### 6. Preproduction Gates, Retry Budget & Two-Strike Rule

#### Stop-and-check gates (do not advance until the current gate passes)
1. **Gate 1 — Brief & beat sheet:** Confirm aspect ratio, recipe beats, 6 single-beat shots (3–5 s each), and explicit elapsed-time cuts (`03 → 04`, `05 → 06`).
2. **Gate 2 — Locked Visual Bible:** Zero shorthand phrases ("same kitchen," "matching"); zero invented brands or measurements.
3. **Gate 3 — Shot & continuity table:** Axis, ≥30° / size steps, chaining modes, and `Out → In` states verified clean.
4. **Gate 4 — Approved stills & plates:** Plates A–D + shot start/end stills approved side by side at final aspect ratio before spending video credits.
5. **Gate 5 — Risk-weighted pilot run:** Draft/low-res test the highest-risk shots first (**02, 04, 06**) before running easy Shot 01 or full-res renders.
6. **Gate 6 — Full batch & stitch:** Generate remaining clips, check adjacent cuts and Shot 06 midpoint, then upscale only approved winners.

#### Risk-weighted retry estimate *(starting multipliers — recalibrate after Session 1 pilots)*

| Risk tier | Shots | Starting calls/shot | Why |
|---|---|---|---|
| **Low** | `01` | 1–2 | Static/slow push wide plate, no hands/liquid |
| **Medium** | `03`, `05` | 2–3 | Single-hand motion; bump `03` to High if tight on fingers, or `05` if cross-session WB slips |
| **High** | `02`, `04`, `06` | 3–5+ | Running water + hands (`02`), pan transfer + oil/steam (`04`), `start/end` geometry bridge (`06`) |

- **Pilot allocation first (Shots 02, 04, 06):** ~9–15 draft video calls before committing to full batch.
- **Estimated total video calls:** **~14–23 draft calls** (plus initial stills/plates generation), upscaling winners only.

#### Two-strike escalation rule
If a shot fails or drifts the **same way twice** (tile drift, extra burners, warped hands, water glitches, midpoint morphing), stop blind re-rolling and move down one step:
1. **Shorten duration** (e.g., 4–5 s → 3 s).
2. **Split the beat** (two motions → two single-beat clips joined by a cut).
3. **Drop competing camera motion** (push-in/pull-back → locked tripod).
4. **Anchor tighter** (switch `independent` to approved still or frame slightly wider/tighter to hide unstable hands/water contact).
5. **Swap to a cutaway/detail insert** (e.g., steaming pan edge, rinsed droplets on produce, settled plated dish).

Log whichever step solved the drift so Sessions 2 and 3 skip the dead end.

---

**Immediate blockers before Gate 4 (Plate A):** Lock `[target aspect ratio]`, `[layout + window wall]`, `[backsplash/counter/sink/stove appearance]`, and `[palette hex values or exact surface descriptions]` in Section 1 — then generate and approve **Plate A** before creating Plates B–D.  
**Assumed defaults:** Single-wall left-to-right layout (`stove → prep → sink`) with morning light from screen left, 3–5 s single-beat clips, and unbranded fixtures; update Section 1 once if you choose a galley, L-shaped, or opposite-window layout instead.
