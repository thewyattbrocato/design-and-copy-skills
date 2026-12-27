### What works (keep)
- **Shot 1 opener:** Starting wide establishes space and mood before moving closer to action.
- **Shot 4 scale instinct:** Cutting to a close-up mug insert gives a natural cutaway beat to hide timing mismatches between wider shots.
- **Shot 6 framing:** A static packshot is the lowest-risk camera choice for readable packaging once properly anchored.
- **Runtime math:** The listed durations add cleanly to **52s** (`9 + 8 + 9 + 8 + 10 + 8`).

---

### Ranked risks (highest credit-burn and continuity impact first)

1. **Full-resolution batch run with zero stills gate or pilot (Highest credit risk — Blocker)**
   - **Where:** Entire 52s run tonight.
   - **Why it breaks/burns credits:** Launching full-res video with no approved stills/plates and no draft pilot multiplies every broken prompt below at peak cost. Calling flat 1× or 2× retries hides the real spread (starting risk multipliers, adjust to your engine's hit rate):
     - **High risk (~3–5+ calls each):** Shot 1 (hands + espresso physics), Shot 2 (orbit + waving hand), Shot 3 (laptop close + animated title card + spinning product), Shot 4 (steam + logo/curvature), Shot 5 (cheering crowd + zoom/pan + running exit).
     - **Low risk (~1–2 calls):** Shot 6 — *only* once a packshot reference image is attached.
   - **Impact:** Running all 5 high-risk clips blind tonight could easily burn 15–25+ full-res generations before discovering structural defects that would cost pennies to catch on a contact sheet of stills.

2. **Shorthand identity, prop, and brand references — no verbatim anchors (Guaranteed drift — Blocker)**
   - **Where:** Shot 2 (`"Same office lady as before"`), Shot 4 (`"similar blue mug"`), Shot 6 (`"matching brand colors"`, no reference image).
   - **Why it breaks:** Video generators carry **zero memory** across calls. Shorthand drops face/hair/wardrobe, ceramic finish/handle/scale, and brand packaging geometry. Worse, Shot 1 introduces a **barista**, not an **office lady** — Shot 2 references a character who never existed in Shot 1.
   - **Impact:** Face, outfit, mug shape/shade, and final packshot logo/colors will not match across clips.

3. **Overlong 8–10s multi-beat clips and stacked camera moves (Severe mid-clip drift — Blocker)**
   - **Where:** All 6 shots exceed the **3–5s single-beat default** (and even the ~6s cap for one calm unbroken action):
     - **Shot 1 (9s):** 4 beats in one call (wide establishing -> walk in -> switch lights on -> make espresso).
     - **Shot 2 (8s):** 4 actions (sit, check phone, wave, smile) **plus** a spinning/orbiting camera around the subject (high distortion risk on face, fingers, and background geometry).
     - **Shot 3 (9s):** 3 competing beats (laptop closes, animated title card, spinning product).
     - **Shot 5 (10s):** Worst offender — longest clip, multi-person cheering crowd, **two stacked camera moves** (zoom in + pan left), and a subject running out of frame.
   - **Impact:** Drift, rubbery limb/face warping, and ignored final beats accumulate fast past 5s.

4. **Unmotivated lighting, location, and time jumps (Broken visual continuity — High)**
   - **Where:**
     - **Shot 1 -> Shot 2:** Warm golden sunset cafe jumps to a bright white studio with no stated time skip or transition cue; Shot 1 also shifts lighting mid-clip (`sunset` -> lights switched on).
     - **Shot 2 -> Shot 3:** Hard cut from bright white studio to **cool blue fluorescent lighting in the same room with no time jump** and no visible light-switch action.
     - **Shot 4 -> Shot 5 -> Shot 6:** Unexplained room/lighting jumps across close-up -> crowd -> packshot.
   - **Impact:** Unless Shot 2 -> 3 is an **explicit intentional-break waiver** (e.g., beat-synced lighting snap), it reads as a broken render error — and even under a waiver, room geometry, fixtures, wardrobe, and palette must stay locked.

5. **Logo, text-in-motion, and "fix in post" traps (Rework & VFX debt — High)**
   - **Where:** Shot 3 (`"title card animates"`), Shot 4 (`"maybe fix logo in post"` over steam + curved mug), Shot 6 (no product reference image).
   - **Why it breaks:** Baked AI text and moving logos warp and trigger extra retries. Replacing a logo in post on a **steaming, curved close-up** requires tracking, curved surface warping, and steam rotoscoping — far more work than locking a clean reference still upfront.

6. **Missing chaining modes, screen direction, and prop-state tracking (Edit mismatches — Medium–High)**
   - **Where:** Every cut lacks a declared mode (`independent`, `last-frame`, or `start/end`) and `Out state -> In state` tracking:
     - **Chaining trap:** Blindly using `last-frame` across hard location/time cuts (e.g., Shot 1 -> 2, 2 -> 3, 4 -> 5 -> 6) produces hallucinatory morphs instead of clean edits.
     - **Axis & direction (Shot 5):** Running out of frame has no declared direction (`[L→R or R→L]`); panning left while zooming in can clash with the exit path or cross the 180-degree axis if cut against adjacent coverage.
     - **Prop-state gaps:** Shot 1 (lights off -> on, empty cup -> espresso made); Shot 2 -> 3 (phone disappears, laptop appears from nowhere and closes with no prior open state); Shot 4 (mug fill/steam state disconnected from Shot 1's espresso and Shot 3's product).
     - **Jump-cut risk:** Any split done inside the same room must change camera angle by **≥30°** or step shot size decisively (e.g., wide to medium-close).

---

### What to lock first (required sequence before generating full-res video)

Do **not** hit generate on the 52s batch tonight. Work through these gates in order:

1. **Gate 1 — Brief & missing-fact locks**
   - Fill placeholders once (do not guess): `[aspect ratio]`, `[brand hex codes]`, `[logo file/placement]`, `[room wall/fixture layout]`, and `[exit screen direction]`.
   - Confirm two creative calls:
     - Is the Shot 1 **barista** the same person as the Shot 2 **office lady**, or are Shots 1–6 an unrelated montage?
     - Is the Shot 2 -> Shot 3 cool-blue light snap an intentional creative waiver? If yes, log it in one line and keep unchanging anchors locked (room layout, furniture, subject, palette).

2. **Gate 2 — Verbatim visual bible (paste unchanged into every relevant shot)**
   - Write **25–40 word** concrete blocks (zero `"same as before"`, `"similar"`, or `"matching colors"`):
     - **Cast/wardrobe:** separate blocks for barista and office lady (age band, build, hair, face, distinctive trait, exact garments/fasteners).
     - **Hero mug / packshot product:** material, matte/gloss finish, shape, relative scale, exact `[blue hex]`, wear/label side, and logo orientation.
     - **Locations:** fixed spatial layout (left/right/rear wall, immovable fixtures, window side, light direction, color temperature).
     - **Palette + style lock:** 3–5 `[hex]` anchors tied to specific objects/surfaces + consistent lens/realism feel (grain, matte vs. glossy, shadow softness).

3. **Gate 3 — Slice into 3–5s single-beat clips, assign chaining, and track state**
   Keep the 52s total while removing multi-beat instability and stacked moves:

| Orig (s) | Tightened single-beat split (totals = 52s) | Chaining / Cut rule | Key state / risk fix |
|---|---|---|---|
| **1 (9s)** | 3s wide sunset plate -> 3s barista enters & flips switch -> 3s espresso close-up | `independent` (or `last-frame` only if same angle/light continues; step ≥30° or shot size) | Track `lights off -> on`, `cup empty -> filled`; frame wider/tighter to hide delicate finger contact |
| **2 (8s)** | 4s seated, checks phone -> 4s looks up, waves & smiles (locked tripod or 1 gentle push-in; drop spin) | `independent` from Shot 1; `last-frame` OK between 2a->2b (max 2–3 clips) | Hold phone/desk layout (`phone held -> set down`); replace `"same office lady"` with verbatim block |
| **3 (9s)** | 4s laptop closes (open laptop established in Shot 2 plate) -> 5s product spin on clean quiet zone | `independent` if lighting flip waived; `start/end` *only* for 1 clean laptop open->closed arc | **Move title card animation to post-edit overlay** over reserved quiet space; keep room plate fixed |
| **4 (8s)** | 4s close-up blue mug w/ approved logo still + light steam -> 4s hold/cutaway (or reassign 4s to end card) | `independent` detail cut | Attach approved mug plate with baked logo orientation; **drop "fix logo in post"** |
| **5 (10s)** | 4s crowd cheering (locked or 1 slow push) -> 3s reaction/beat -> 3s subject runs out `[L→R or R→L]` | `independent` cuts; preserve 180° axis and exit direction | Drop zoom+pan combo (1 simple move max per clip) |
| **6 (8s)** | 4s static packshot (locked ref still) -> 4s hold/end-card in edit | `independent` | **Attach exact product/packshot reference image** + anchored `[brand hex]` palette |

4. **Gate 4 — Approved stills & fixed room plates (run *this* tonight instead of video)**
   - Generate and approve **one empty master wide plate** per recurring room first; derive secondary angles **hub-and-spoke** from that master plate so doors, windows, fixtures, and light side never swap.
   - Generate subject neutral/turnaround stills, the exact blue mug close-up (logo oriented right), and the Shot 6 packshot at final `[aspect ratio]`.
   - Put all stills on **one contact sheet** side by side: verify light direction, color temperature, room geometry, wardrobe, mug scale/logo, and text safe zones before animating a single frame.

5. **Gate 5 — Draft pilot & two-strike escalation**
   - Test only the **2–3 highest-risk clips** first at lower/draft resolution (Shot 1 espresso hands/liquid, Shot 4 steaming mug/logo, Shot 5 crowd or run-out).
   - **Two-strike rule:** if a shot drifts the same way **twice**, stop blind re-rolling and step down the simplification ladder: **shorten to 3–4s -> split the beat -> remove camera move (lock tripod) -> anchor tighter with a plate/closer crop -> replace with a cutaway or settled end-state insert.** Only after pilots stitch cleanly should you run the remaining shots and upscale approved winners (**Gate 6**).

**Immediate gate:** Hold tonight's 52s full-res video batch — spend tonight locking the bible, contact-sheet stills, and room plates (**Gate 4**). **Missing fact to answer first:** Are the Shot 1 barista and Shot 2 office lady one character or two, and is the Shot 2 -> 3 cool-blue lighting shift intentional?
