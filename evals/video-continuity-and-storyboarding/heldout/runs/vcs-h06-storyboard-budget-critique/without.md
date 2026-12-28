**Recommendation: Do not hit generate on all 52 seconds at full resolution tonight.** Without approved reference stills, locked lighting/assets, and single-action shots, batch-generating straight from these notes will almost certainly force expensive rerolls across every clip—and the clips that do render cleanly won’t cut together.

---

### Ranked Risks (Highest Continuity & Credit-Burn Impact First)

1. **No still-approval step + full-res batch with no draft gate (All 6 shots — systemic multiplier)**
   Iterating on composition, identity, wardrobe, lighting, and brand colors inside full-resolution video generation means paying video rates for problems that should be solved in cheap still images and low-res tests. Worse, if an upstream asset drifts, every dependent shot has to be regenerated.

2. **Missing identity, hero-product, and brand anchors (Shots 2, 3, 4, 5, 6)**
   Video models have no memory of vague text references:
   - **Shot 2** asks for `"Same office lady as before"`, but Shot 1 only introduces a **barista**—there is no prior appearance or character sheet in this sequence.
   - **Shot 3** spins an unanchored product (guaranteed geometry/label hallucination on the back and sides).
   - **Shot 4** specifies a `"similar blue mug"`—virtually guaranteeing mismatched shade, finish, handle shape, and proportions against Shots 3 and 6.
   - **Shot 5** says `"subject runs out frame"` without identifying *which* character or which exit direction.
   - **Shot 6** has **no reference image** and relies on `"matching brand colors"` with no hex codes, logo file, or packaging lock.

3. **Unmotivated lighting and location contradictions (Shots 1 → 2 → 3)**
   Three consecutive shots jump between incompatible lighting regimes:
   - **Shot 1:** warm golden sunset
   - **Shot 2:** bright white studio
   - **Shot 3:** cool blue fluorescent *`"in the same room with no time jump"`*
   
   Going from a bright white studio straight to cool blue fluorescent in the *same room* with *no time jump* reads as a broken color grade, not an intentional shift—and neither is reconciled with Shot 1’s sunset café. Without a locked room plate, Shot 2 and Shot 3 will also hallucinate different room geometry.

4. **Multi-beat cramming & bloated durations (Shots 1, 2, 3 — 8–9s each)**
   Six shots across 52 seconds (~8.7s average) is slow for generated video and invites late-clip drift—when second 7 breaks, you lose the entire clip charge.
   - **Shot 1 (9s)** packs **4 distinct beats**: wide establishing → walk in → `"unlocks lights"` (ambiguous: unlocks door + flips lights?) → makes espresso (which won’t even read cleanly in a wide shot, and turning lights on causes mid-clip exposure shifts).
   - **Shot 2 (8s)** stacks **3 actions + a spinning camera** (check phone, wave, smile while orbiting).
   - **Shot 3 (9s)** competes for attention with **3 simultaneous events** (laptop closes + title card animates + product spins).

5. **Highest-artifact physics & conflicting camera moves (Shot 5, Shot 2)**
   - **Shot 5 (10s — single biggest credit sink):** Longest clip + crowd cheering (melted faces, flickering clothes, extra limbs) + **two stacked camera moves** (`zoom in` + `pan left`) + fast subject exit (`runs out frame`). Competing optical flow smears perspective and loses the subject; if the subject exits right while the camera pans left, the move actively fights the action (and if they exit left, they may stay pinned in frame).
   - **Shot 2 (8s):** Orbiting around a seated person *while* she handles a phone and waves stacks two classic failure modes: **hand/finger distortion** and **warped back-of-head/background geometry** inside a feature-poor white studio with little parallax anchor.

6. **Baked-in text, logos, and the `"maybe fix logo in post"` trap (Shots 3, 4, 6)**
   - **Shot 3:** Animating a title card inside video gen produces garbled/uneditable typography—forcing full-clip rerolls over a typo.
   - **Shot 4:** Deferring logo fixes to post on a **close-up with steam crossing the curved mug**, depth of field, specular highlights, and subtle clip jitter turns a quick asset lock into slow, expensive tracking/roto/re-lighting cleanup.
   - **Shot 6:** Unreferenced brand text and packaging will drift in font, spelling, and color.

7. **Burning 8s of full-res video credits on a static packshot (Shot 6)**
   Text-to-video on a static packshot is pure double waste: you pay video rates for a still frame *and* risk unwanted micro-drift, boiling pixels, and text/logo shimmer.

---

### Shot-by-Shot Triage

| Shot | Biggest Failure Mode | Fix Before Generating |
| :--- | :--- | :--- |
| **1 (9s)** | 4 beats, ambiguous `"unlocks lights"`, wide espresso lacks detail, lighting shift | Split into 2–3 shorter single-beat shots (or hold establishing wide and cut to close-up) |
| **2 (8s)** | Undefined `"office lady"`, spin + phone/wave hands, white-studio warp | Lock character sheet + room plate; replace full spin with subtle arc or static medium; simplify hands |
| **3 (9s)** | Unmotivated color jump, baked-in title card, unanchored spinning product | Fix lighting continuity to match Shot 2 (or add motivated time/switch cue); move title card to post; lock product turnaround |
| **4 (8s)** | `"Similar blue mug"`, logo-under-steam post trap | Lock exact mug still (front + logo side); composite logo on a clean surface *before* adding steam (or frame cleanly) |
| **5 (10s)** | 10s crowd + zoom + pan + unnamed runner = max artifact/cost risk | Trim to 3–5s, pick **one** camera move, name the subject + exit direction, test in draft first |
| **6 (8s)** | No reference image, vague colors, paying video cost for a static frame | Build as a locked high-res design still/plate; hold in edit (optional subtle light sweep in post) |

---

### What to Lock First (In Order)

Do **not** move to the next step until the previous one is approved.

1. **Continuity & Story Spec (no credits spent)**
   - **Cast:** Define every character (barista, office lady, and clarify who Shot 5’s `"subject"` is—and whether Shot 2 needs to be introduced earlier or cut in intentionally).
   - **Lighting arc:** Pick *one* motivated time-of-day / color-temperature progression across Shots 1–4. If Shot 2 → 3 stays the same room with no time jump, keep the same lighting (or write an explicit on-screen cue, e.g., flipping a switch or a jump cut).
   - **Exact brand spec:** Replace `"matching brand colors"` with exact hex codes, official logo file, and typography.
   - **Shot breakdown & wording:** Fix `"unlocks lights"`, specify Shot 5 screen direction (exit L/R), and split 8–10s multi-beat shots into shorter single-action clips (3–5s) so rerolls are cheap and cuts actually have rhythm.

2. **Locked Master Assets & Keyframe Stills (cheap image/design pass)**
   Lock in this exact dependency order:
   1. **Hero packshot / brand design plate** (immediately solves Shot 6 *and* anchors colors/logo for Shots 3 & 4).
   2. **Exact hero product / blue mug turnaround** (front, side, back, logo placement — replaces `"similar blue mug"` and stops Shot 3/4 spin drift).
   3. **Character reference sheets** for each person on screen (front, 3/4, profile, wardrobe).
   4. **One locked environment plate** for Shot 2 & Shot 3 (`"same room"`).
   5. **Approved start frames (keyframes)** for every moving shot, then run **image-to-video** instead of text-to-video.

3. **Pull Post-Production Items Out of Video Generation**
   - Remove **Shot 3’s title card** → animate clean typography in post over the clean plate.
   - Remove **Shot 6’s 8s video render** → use the approved static high-res packshot directly in the edit (add subtle push-in or sheen in post if you want movement).
   - Decide **Shot 4’s logo workflow now** → either render cleanly from the locked logo-bearing mug still with minimal occlusion, or generate a logo-free mug + plate steam *after* tracking/compositing the logo.

4. **Draft-Resolution Canary Tests (before any full-res batch)**
   Run low-res / draft tests on your **two highest-risk shots first**:
   - **Shot 5** (crowd + motion + single camera move)
   - **Shot 2** (hands + character lock + gentle camera arc)
   
   Drop the drafts + approved stills into a quick 52s timeline/animatic to verify pacing, screen direction, and lighting continuity. **Only spend full-resolution credits on the locked winners.**

**What to actually run tonight:** Lock Step 1, gather/approve the Step 2 stills (especially the packshot, mug, character sheets, and Shot 2/3 room plate), move Shot 6 and the title card to design/post, and run draft tests on Shots 2 and 5. Hold the full-res batch until those clear.
