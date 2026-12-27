### What works

- **Shot 6 (static packshot)** is structurally low motion risk once anchored to an approved product still.
- **Shot 4 (blue mug close-up)** is the only single-beat visual insert; it just needs to be shortened and have its logo/reference decision locked before rendering.
- **52s total runtime** works cleanly as an edited sequence once broken into 3–5s single-beat clips rather than six 8–10s generations.

---

### Ranked risks (highest credit burn & continuity damage first)

1. **No stills-first gate + full-res 52s batch tonight (Critical — budget burn)**
   - Launching straight from rough notes to full-resolution video across all 6 clips means every bad plate, identity mismatch, or broken beat gets discovered at full video credit cost.
   - Five of the six shots carry **High-risk** drivers (hands/liquid, phone/wave + orbiting camera, animated text + closing object, cheering crowd + stacked moves, unanchored brand logo). As a starting retry estimate: Low risk `~1–2` calls, Medium `~2–3`, High `~3–5+` calls — running 52s blind at full res will burn multiples of the planned credits and still produce unusable seams.
   - There is no draft/pilot pass on the riskiest shots and no two-strike stop rule.

2. **Shorthand references, broken back-reference, and missing product stills (Critical — guaranteed drift)**
   - Video models have zero memory between calls, so shorthand guarantees drift:
     - **Shot 2 (`"Same office lady as before"`):** no verbatim block, and **no office lady appears in Shot 1** (Shot 1 has a *barista*). Either a scene is missing or the barista/office lady link is unstated.
     - **Shot 4 (`"similar blue mug"`, `"maybe fix logo in post"`):** no material, finish, scale, handle, or `[mug hex]` anchor. Leaving a logo to *"maybe fix in post"* on a curved, steaming mug usually forces either a full reshoot or expensive tracking/paint-out.
     - **Shot 6 (`"matching brand colors"`, no reference image):** unanchored static packshot is almost guaranteed to miss exact brand hues, packaging geometry, and label copy on the hero shot.

3. **Unmotivated lighting/time/location jumps & no fixed room plates (Critical — breaks edit)**
   - **Shot 2 → Shot 3:** hard cut from a **bright white studio** to **cool blue fluorescent lighting in the same room with no time jump** and no visible trigger (e.g., switch flip). Without a hub-and-spoke master room plate, fixtures, wall layout, and white balance will jump randomly. *(If a deliberate beat-synced snap is intended, log an explicit lighting waiver—still locking room geometry, wardrobe, and the exact two alternating light colors.)*
   - **Shot 1 → Shot 2:** jumps from **warm golden sunset** (barista/espresso) to **bright white studio** (office lady) with no declared location/time transition. If chained carelessly via `last-frame`, this produces hallucinatory morphing instead of a cut.

4. **Overlong multi-beat clips (8–10s) & stacked camera moves (High — motion & identity collapse)**
   - Every clip exceeds the **3–5s** default (one main action + one simple camera move), giving drift twice as long to accumulate:
     - **Shot 1 (9s):** 4 beats in one call (wide sunset → walk-in → ambiguous *"unlocks lights"* → espresso pull with hands + liquid/steam).
     - **Shot 2 (8s):** 4 actions (sit, check phone, wave, smile) **plus** an orbiting camera spin around her—high face/hand warp risk.
     - **Shot 3 (9s):** 3 competing beats (laptop closes + **animated title card** + spinning product). Readable title cards in motion are high-risk inside video generation; build text/title cards in the edit/motion-graphics layer instead.
     - **Shot 5 (10s):** highest-risk clip in the board—cheering crowd (many faces/hands) + **two stacked moves** (zoom in *and* pan left) + subject running out of frame.
     - **Shot 4 (8s) & Shot 6 (8s):** single-beat shots padded to 8s; Shot 6 doesn't need 8s of full-res video generation at all (an approved still held in the edit costs 0 video credits, or keep any motion clip to 3–4s).

5. **Missing chaining modes, axis/direction, 30-degree separation & state tracking (Medium–High — edit seams)**
   - **No chaining mode declared** per cut (`independent`, `last-frame`, `start/end`) — high risk someone runs blind `last-frame` across Shot 1→2 or Shot 2→3.
   - **Untracked prop/body states (`Out state -> In state`):**
     - Shot 3 closes a **laptop** that was never established as open in Shot 2, and introduces a spinning **product** with no placement cue.
     - Shot 1 makes **espresso**, Shot 4 shows a steaming **blue mug**, with no link confirming it is the same drink/vessel or a different scene.
     - Shot 2 phone/hand occupancy is not carried into her wave or into Shot 3.
     - Shot 1 phrase `"unlocks lights"` is ambiguous (unlocks door + flips lights? keypad?).
   - **Axis / 30-degree / direction gaps:** Shot 2→3 stays *"in the same room"* with no declared ≥30° angle or shot-size step (jump-cut risk). Shot 5 doesn't identify who `"subject"` is or lock travel direction (left-to-right vs. right-to-left).

---

### What to lock first (ordered pre-generation gates)

Do **not** hit generate tonight. Clear these in order:

1. **Gate 1 — Freeze the batch & resolve brief gaps.** Confirm target `[aspect ratio]`, clarify Shot 1→2 cast (same person or separate?), clarify `"unlocks lights"`, and decide whether Shot 2→3 is a time jump or a deliberate beat-synced light-flip waiver.
2. **Gate 2 — Write verbatim visual bible blocks (~25–40 words each, paste unchanged into every shot).** Replace every `"same"`, `"similar"`, and `"matching"` with fixed blocks for: cast + wardrobe, blue mug + hero product (material, finish, scale, `[mug hex]`, logo placement), palette (3–5 object-tied `[brand hex]` anchors), cafe location, and studio location (fixed left/right fixtures + light direction/color temp).
3. **Gate 3 — Generate & approve static stills/plates side by side (Gate 4 contact sheet).** Lock in this order:
   - **Hero packshot still (Shot 6)** with exact brand colors & packaging → approve first so Shot 4's mug/brand matches it.
   - **Empty master room plates (hub-and-spoke):** one empty studio wide plate (derive Shot 2/3 angles from it; confirm identical fixture placement) and one empty cafe plate (Shot 1). Verify light direction and color temperature side by side.
   - **Cast neutral stills + blue mug close-up still** at final `[aspect ratio]`. Decide Shot 4's logo **now**: lock exact artwork on the approved still, or keep the mug angled/unbranded for clean post compositing.
4. **Gate 4 — Re-slice to 3–5s single-beat clips, tag chaining mode & risk.**
   *(Assumed default below: keeping ~52s total in the edit with `independent` cuts unless noted.)*

| Shot | Proposed split (edit slot) | Chaining mode | Key fix | Risk tier |
|---|---|---|---|---|
| 1 (9s) | **1a** Wide sunset cafe (3s) · **1b** Walk-in + light switch (3s) · **1c** Tight espresso pull/steam (3s) | `independent` (cut-on-action if 1b→1c matches) | Clarify `"unlocks lights"`; isolate hands/espresso in tight 3s insert | 1a Low · 1b Med · 1c High |
| 2 (8s) | **2a** Check phone + open laptop visible (4s) · **2b** Put phone down, wave & smile (4s) | `independent` or short `last-frame` (2a→2b only) | Drop camera spin (use locked tripod or gentle push); track phone/laptop state | Med |
| 3 (9s) | **3a** Cool blue room: laptop closes (3s) · **3b** Product reveal/turn (3s) · **3c** Title card **in edit** (3s) | `independent` (≥30° angle or shot-size step from 2b) | Log light-flip waiver *or* add time-jump cue; keep title card out of video gen | 3a Med · 3b Low–Med · 3c Graphics |
| 4 (8s) | **4a** Blue mug steaming close-up (4s) *(trim 4s, or add 4s matching detail cutaway only if 8s is locked)* | `independent` | Anchor to approved mug still; commit logo on still or composite in post | Med (High if logo baked in motion) |
| 5 (10s) | **5a** Wide crowd cheering (5s) · **5b** Named `[subject]` exits `[L→R / R→L]` (5s) | `independent` | One camera move max per clip (drop zoom+pan stack); lock exit direction | High |
| 6 (8s) | **6a** Approved packshot still held 8s in edit *(or 3–4s minimal clip + hold)* | `independent` | Attach approved hero still; **0 video-gen credits** if held directly in edit | Low (0 gen calls if still hold) |

5. **Gate 5 — Low-res pilot + two-strike rule before full batch.** Draft/pilot the riskiest clips first (**1c, 2a/2b, 5a/5b**), verify identity and cuts at draft cost, and budget High-risk shots separately (`~3–5+` calls) instead of a flat multiplier. If any clip fails the same drift twice, **stop re-rolling** and simplify (shorten → split → lock camera → tighter still anchor → cutaway/detail insert).

---

- **Immediate gate:** approve the contact sheet of static plates (starting with Shot 6's hero packshot and the studio master plate) before running any pilot video clip.
- **Missing facts to confirm before writing prompts:** `[aspect ratio]`, whether Shot 1's barista and Shot 2's office lady are the same character, exact `[brand hex]` / logo asset for Shots 4 & 6, and whether Shot 2→3's light flip is a deliberate waiver or a time jump.
