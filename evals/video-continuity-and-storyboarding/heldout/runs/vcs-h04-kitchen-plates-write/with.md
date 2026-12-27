## Kitchen Continuity Preproduction System (6-Shot / 3-Session Series)

**Assumed staging default** (swap left/right before locking Plate A): single-wall small apartment kitchen, window on the far left wall, sink left-of-center, main prep counter center, stove right, camera always on the open room side facing the wall; target aspect ratio `[16:9 or 9:16 — lock one before Gate 4]`; 4s per shot (24s total).

---

### 1. Visual Bible — Verbatim Anchor Blocks

Replace bracketed items once at Gate 2, assign version `v1.0 (YYYY-MM-DD)`, and **paste verbatim in every shot** that contains the element. Never shorten to "same kitchen", "similar backsplash", or "matching lighting."

- **Location & layout (`paste verbatim in every shot`):**
  > Small single-wall apartment kitchen: window on the far left wall, sink left-of-center, open prep counter center, stove on the right, continuous backsplash behind all three, [cabinet color] upper and lower cabinets, [floor material] floor.

- **Backsplash & counters (`paste verbatim in every shot`):**
  > Backsplash and counters: [backsplash material/color] ([hex]) with uniform [grout color] joints running behind sink, counter, and stove; continuous [counter material/color] ([hex]) surface with subtle natural grain, [matte/satin] sheen, and a straight front edge.

- **Sink & stove (`paste verbatim in every shot`):**
  > Fixtures: unbranded [sink type/finish] sink with [faucet style/finish] faucet left-of-center; unbranded [stove type] range on the right in [stove finish] with [burner count] burners and [front/top] controls.

- **Morning lighting (`paste verbatim in every shot`):**
  > Morning lighting: low-angle natural sunlight entering the far-left window, raking left to right across backsplash, counter, sink, and stove; soft elongated rightward shadows, consistent morning white balance ([Kelvin or ref]), overhead kitchen lights off.

- **Palette lock (`paste verbatim in every shot`):**
  > Palette: [cabinet color] ([hex]) cabinetry, [backsplash color] ([hex]) backsplash wall, [counter color] ([hex]) prep surface, [fixture finish] ([hex]) sink and stove accents, warm morning daylight highlight ([hex]) along upper backsplash edges.

- **Anti-drift render lock (`paste verbatim in every shot`):**
  > Visual render lock: grounded photographic realism, natural subtle film grain, fixed lens perspective per plate, true straight grout and cabinet verticals, consistent matte-versus-metallic reflections, no warped hardware, no sudden exposure shifts, no added decor.

- **Optional fill-once slots (only if visible on screen; paste verbatim once locked):**
  - **Cook / hands:** `Cook hands: [age band/skin tone], [nails/jewelry detail], wearing [garment color] ([hex]) sleeves rolled to [wrist/forearm], consistent left-hand/right-hand roles across cuts.`
  - **Hero vessel / prop (one block per recurring item):** `Hero [vessel]: unbranded [material] [item] in [color] ([hex]), [handle/lid detail], scale relative to [burner/hand], persistent [wear/fill state].`

**Version log:** `v1.0 — [date]: initial kitchen lock.` Record any intentional mid-series change here as `v1.1` with date so earlier and later clips stay distinguishable.

---

### 2. Fixed Axis Map & Hub-and-Spoke Camera Plates

```text
                    NORTH WALL (continuous backsplash behind all 3 zones)
  [Window]  |  [Sink + Faucet]  |  [Main Prep Counter]  |  [Stove / Range]  |
  far left      left-center              center                 right
    ---> low morning sunlight enters screen left -> shadows fall rightward --->
  ---------------------------------------------------------------------------- 180° axis
                      Camera zone (stay on this side for all 6 shots)

     Plate B (45° left)          Plate A (straight-on)        Plate C / C2 (45° right)
   [sink FG, counter/stove R]     [empty master wide]        [stove FG-R, counter L]
                      Plate D (high 45° / overhead, south side)
```

| Plate ID | Angle & coverage | Used by | Build method (hub-and-spoke) | Light check |
|---|---|---|---|---|
| **Plate A** | Straight-on master wide, entire kitchen wall (sink -> counter -> stove + window edge) | S01, S06 (MW crop) | **Generate and approve FIRST — empty room, no people/moving props** | Morning key from far-left window, shadows fall rightward |
| **Plate B** | ~45° left near window side, medium view of sink FG, counter/backsplash mid, stove rear-right | S02 | Derive from **approved Plate A** as visual reference (never text-only) | Key from screen left/behind-left, shadows rightward |
| **Plate C** | ~45° right of stove looking left-center across stove FG-right and prep counter mid-left | S04 | Derive from **approved Plate A** as visual reference | 3/4 side-backlight from screen left — do **not** flip light to right |
| **Plate C2** | Tight close-up crop of front stove burner + backsplash tile directly behind it | S05 | Derive from **approved Plate C** (keeps exact tile joints + rim light) | Morning rim light enters left edge; steam drifts rightward |
| **Plate D** | High-45° / near-overhead from south side over center prep counter; backsplash strip at top edge | S03 | Derive from **approved Plate A** as visual reference | Light rakes left-to-right across board and counter |

**Stills-first rule:** Lock one final aspect ratio on **all five plates** before building start stills or animating a single frame. Place Plates A–D side by side on one contact sheet; reject and regenerate any plate that swaps sink/stove order, alters grout scale/pattern, shifts window height, or flips shadow direction.

---

### 3. Six-Shot Reusable Continuity & Preproduction Table

Default editable cooking arc showing every required kitchen element (layout, backsplash, counters, sink, stove, morning lighting). Every shot is **4s**, **one primary action**, and **one simple camera move**. All transitions default to `independent` (see rule below) to avoid morphing across angle changes and multi-day sessions.

| ID | Dur | Framing | Camera move | Refs (cast/room/prop) | Mode | Action (single beat) | Out state -> In state | Audio bridge |
|---|---|---|---|---|---|---|---|---|
| **S01** | 4s | Wide establishing (straight-on) | Locked tripod | Kitchen bible; Plate A (empty room + optional parked hero vessel) | `independent` | Morning sunbeam rests across empty sink, counter, backsplash, and stove | **Out:** dry empty counter, faucet off, burner off, hero vessel parked center -> **In (S02):** morning light unchanged; zone shifts to sink | Soft morning room tone carries 0.5s into faucet handle click |
| **S02** | 4s | Medium, ~45° left (sink FG, backsplash behind) | Gentle slow push-in | Bible + hands; Plate B; hero ingredient | `independent` | Hands rinse ingredient under running faucet stream, then close faucet | **Out:** faucet off, wet hands lifting rinsed ingredient up-right -> **In (S03):** wet ingredient rests on damp center board, knife ready | Running water shuts off; 0.25s water drip overlaps into board tap |
| **S03** | 4s | Tight CU, high-45° (center counter, backsplash top) | Locked tripod | Bible + hands; Plate D; cutting board, knife, hero ingredient | `independent` | One clean downward knife slice moving left-to-right across wet ingredient | **Out:** sliced ingredient separated on damp board, hand steadies board/knife toward right -> **In (S04):** hands enter left carrying prepped pieces toward stove | Crisp knife-to-board tap bridges 0.25s into faint pan warmth/sizzle cue |
| **S04** | 4s | Medium, ~45° right (counter mid-L, stove FG-R) | Locked tripod | Bible + hands; Plate C; board, preheated pan on front burner | `independent` | Hands slide sliced ingredient left-to-right from counter into stove pan | **Out:** sliced ingredient settled in active pan, utensil in hand right -> **In (S05):** same pan tight CU, cooking started, soft steam rising | Soft sizzle fades up under slide motion and holds directly across cut |
| **S05** | 4s | Tight CU (front stove burner + backsplash) | Locked tripod | Bible + hands; Plate C2; pan, wooden spoon | `independent` | One slow wooden-spoon stir in pan while light steam drifts rightward | **Out:** cooked ingredient glistening, spoon raised right, burner active -> **In (S06):** explicit elapsed-time plating jump; burner off, pan idle right | Gentle pan sizzle softens under 0.5s ceramic plate set-down cue |
| **S06** | 4s | Medium-Wide hero (Plate A closer crop, counter center) | Gentle slow pull-back | Bible + hands; Plate A (MW crop); finished plate, used pan + damp board | `independent` | Hand sets utensil beside plated dish on center counter and exits right | **Out:** dish plated center, used pan rests on stove right (burner off), damp board tucked left, morning light matches S01 | Utensil clink settles into warm quiet morning room tone (~0.5s tail) |

**Axis, 30° & cut-on-action check:**
- **Axis:** camera stays south of the wall line across S01–S06; sink stays left, counter center, stove right; motion flows left-to-right (S02 -> S03 -> S04) and exits right (S06).
- **Angle / size separation:** S01 Wide -> S02 ~45° Medium -> S03 High-45° Tight CU -> S04 ~45° Right Medium -> S05 Tight CU (decisive size jump on stove) -> S06 Straight-on Medium-Wide. Zero accidental jump cuts.
- **When to switch chaining mode (per transition, never globally):**
  - Keep **`independent`** across every cut above (different angles, zones, or time skips across 3 sessions).
  - Switch to **`last-frame`** *only* if you later split one shot on the exact same locked camera plate, angle, and lighting (e.g., S05a -> S05b on Plate C2). Cap at 2–3 consecutive clips before re-anchoring on a clean still.
  - Switch to **`start/end`** *only* if one short 3–4s shot must bridge two approved compositions on one plate (e.g., empty pan -> food-in-pan inside S04). Review the midpoint frame for warping or exposure shift.

---

### 4. Three-Session Schedule & Cross-Session Verification

| Session | Timing | Work done | Exit check before closing session |
|---|---|---|---|
| **Session 1** | Day 1 | Finalize bible `v1.0`; generate/approve Plate A -> derive B, C, C2, D; build shot start stills; run **draft pilot** on High-Risk shots (`S02`, `S03`, `S05`); generate final **S01** & **S02** once pilots pass | Archive approved Plate A–D contact sheet + bible `v1.0` + S01/S02 approved end frames in one dated folder |
| **Session 2** | Day 3–4 | Run cross-session calibration frame vs. Session 1 master plates; generate **S03** & **S04** | Check S03 board moisture/hand side and S04 counter->stove left-to-right flow against S02 end frame |
| **Session 3** | Day 6–7 | Run cross-session calibration frame vs. Session 1 plates + Session 2 clips; generate **S05** & **S06**; stitch all 6 + match white balance/exposure | Verify S06 retains used pan right + damp board left (no spotless reset) and matches S01 morning key |

**Mandatory 5-point check at the start of Sessions 2 and 3** (open master plate sheet + bible `v1.0` before writing prompts; inspect one test frame side by side against Session 1):
1. Light direction and shadow softness (left-to-right rake, overhead lights still off).
2. Color temperature / white balance (warm-cool morning match, no overcast blue or orange drift).
3. Room geometry and relative scale (window, sink, counter, stove order; backsplash grout spacing; cabinet verticals).
4. Hands, sleeves, and fasteners (same skin tone, rolled sleeve height, left/right role).
5. Prop material, color, and mutable state (wet/dry, pan cleanliness, burner on/off, ingredient progress).

---

### 5. Preproduction Gates, Risk-Weighted Retry Budget & Escalation

**Stop-and-check gates (do not advance until the current gate passes):**
1. **Gate 1 — Brief & beat sheet:** Confirm aspect ratio, 6 single-beat 3–5s slots, recipe/dish, cook on/off screen, and intentional time jump (S05 -> S06). *Pass:* every slot holds one main action; zero unprovided specs invented.
2. **Gate 2 — Locked bible `v1.0`:** Fill all bracketed placeholders; confirm zero shorthand phrases. *Pass:* verbatim blocks copy-paste ready.
3. **Gate 3 — Shot & continuity table:** Confirm left-to-right axis, 30°/size steps, chaining mode per cut, and `Out -> In` states. *Pass:* zero teleporting props or flipped lighting.
4. **Gate 4 — Approved stills & plates:** Plate A empty master approved -> Plates B, C, C2, D derived -> contact sheet check -> shot start/end stills generated at final aspect ratio. *Pass:* all plates agree on layout, grout, sink/stove order, and morning light before spending video credits.
5. **Gate 5 — Risk-weighted pilot run:** Render draft/low-res pilots for `S02`, `S03`, and `S05` first (highest drift risk). *Pass:* hands, water/steam, and identity hold from frame 0 to end.
6. **Gate 6 — Full batch & stitch:** Render remaining shots across Sessions 2–3 from approved stills; compare adjacent clips before upscaling.

**Risk-weighted retry budget** (starting multipliers only — recalibrate from your chosen tool's hit rate):

| Shot | Risk tier | Why | Estimated final calls |
|---|---|---|---|
| **S01** | Low | Locked empty establishing plate | 1–2 calls |
| **S02** | High *(Pilot)* | Hands + running water physics | 3–5+ calls |
| **S03** | High *(Pilot)* | Fingers + knife contact on board | 3–5+ calls |
| **S04** | Medium | Single-hand slide + cut-on-action | 2–3 calls |
| **S05** | High *(Pilot)* | Steam/food motion + wooden spoon hand | 3–5+ calls |
| **S06** | Medium | Utensil set-down + hand exit + slow pull-back | 2–3 calls |

- **Separate budget buckets:** **5–10+ static image calls** (Plate A -> B/C/C2/D + start stills) + **3–6 draft pilot calls** (`S02`, `S03`, `S05` at 1–2 low-res probes each) + **14–23+ batch/final video calls** (Low 1–2 + Medium 4–6 + High 9–15+). Direct upscaling of winning pilot clips reduces final spend.

**Two-strike simplification ladder:** If a shot fails or drifts the same way **twice**, stop re-rolling the same prompt and step down one rung (log which fix worked):
1. Shorten the shot (4s -> 3s) so less drift accumulates.
2. Split a creeping two-action beat into two single-beat clips.
3. Remove camera movement (switch push/pull to locked tripod).
4. Anchor tighter (swap text-only/loose start for an approved Plate + still, or reframe to hide complex fingers/faucet contact).
5. Replace with a cutaway or settled end-state insert (e.g., glistening sliced ingredient on board, steaming pan resting on burner).

---

**Notes:**
1. **Blocking facts still missing before Gate 2 / Gate 4:** target aspect ratio (`16:9` or `9:16`), final layout order if different from the assumed single-wall window-left default, chosen backsplash/counter/cabinet/fixture finishes and `[hex]` values, stove type and burner count, whether cook hands appear, and the hero dish/cookware.
2. **Immediate next step:** Lock the aspect ratio and fill the bracketed bible slots, then generate and approve the empty **Plate A** master wide still before creating secondary plates or spending any video credits.
