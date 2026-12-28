**Hold the batch.** Running all 52 seconds straight to full resolution with no still-approval gate is almost guaranteed to fail continuity and multiply your credit burn on re-rolls.

---

### Ranked Risks (Highest Blast Radius → Lowest)

1. **No still-approval gate + full-res batching (All 6 clips / 52s) — *#1 credit incinerator***
   - Going straight from rough text bullets to full-res video means paying top-dollar to discover framing, identity, lighting, and prompt-interpretation bugs you could catch in cheap stills.
   - Any upstream change (e.g., wardrobe, mug color, room layout) invalidates downstream clips and forces full-res re-rolls across the batch.

2. **Missing locked visual references for cast, props, and brand (Shots 2, 3, 4, 5, 6) — *breaks continuity everywhere***
   - Generative video clips do **not** share memory across independent prompts. Phrases like *"Same office lady as before"* (Shot 2), unspecified *"product"* (Shot 3), *"similar blue mug"* (Shot 4), unspecified *"subject"* (Shot 5), and *"matching brand colors"* with **no reference image** (Shot 6) guarantee different faces, clothes, rooms, mug shapes, and off-brand hues every shot.
   - The narrative bridge is also unclear: is the barista (Shot 1) supposed to be the office lady (Shot 2) and the runner (Shot 5)? Are Shots 3, 4, and 6 the exact same hero product?

3. **Unmotivated lighting, palette, and environment whiplash (Shots 1 → 2 → 3 → 5) — *won't cut together***
   - **Shot 1 (warm golden sunset café) → Shot 2 (bright white studio) → Shot 3 (cool blue fluorescent *"in the same room with no time jump"*) → Shot 5 (crowd venue).**
   - Even if every clip looked clean individually, Shot 2 → Shot 3 breaks basic continuity because the same room changes color temperature with zero motivated cause (no switch flip, window shift, or time jump).

4. **Overloaded multi-beat actions & compound camera motion (Shots 5, 1, 2, 3) — *biggest per-shot re-roll drivers***
   - **Shot 5 (10s) — worst single-shot cost bomb:** longest clip + crowd faces/hands cheering + **two simultaneous camera moves** (zoom in + pan left) + fast subject exiting frame. Expect distorted faces/limbs, rubbery parallax warping, and lost subject identity.
   - **Shot 1 (9s):** 4 beats crammed into one take (wide sunset → walk in → ambiguous *"unlocks lights"* → make espresso). High odds of teleporting props, garbled espresso-machine hands, or skipped beats.
   - **Shot 2 (8s):** phone check + wave + smile + **full camera spin** invites hand/face morphing and hallucinated backdrop geometry as the white studio wraps around.
   - **Shot 3 (9s):** laptop closing + unreferenced spinning product + animated title card all fighting for control; spinning an unreferenced product invents its unseen sides arbitrarily.

5. **Generating packshots, typography, and "fix-it-in-post" logos inside AI video (Shots 6, 3, 4) — *guaranteed rework***
   - **Shot 6 (8s):** Paying full-res video credits for a **static** packshot with no reference wastes the clip and actively hurts quality (shimmering text, exposure breathing, wrong packaging/colors).
   - **Shot 3:** Baking an animated title card into the video ruins spelling/brand fonts and forces trashing the whole 9s take over a single warped letter.
   - **Shot 4:** *"Maybe fix logo in post"* on a curved, **steaming**, moving close-up is *not* a quick drop-in—it requires curved mesh tracking, reflection matching, steam rotoscoping over the logo, and painting out any fake logo the model hallucinates first.

6. **Oversized clip durations & missing exit/entry planning (All 6 clips)**
   - Every clip is 8–10s even where you only need a short insert (e.g., 8s steaming mug close-up) or where splitting beats gives cleaner takes and lower re-roll cost. Longer takes also accumulate more drift in the final seconds.
   - No specified screen direction, eyeline, or end frame for transitions (especially Shot 5 running out of frame straight into Shot 6's static packshot).

---

### Shot-by-Shot Snapshot

| Shot | Len | Risk | Primary Failure Mode | Immediate Fix |
|---|---:|---|---|---|
| **1** | 9s | High | 4 beats in one clip + vague *"unlocks lights"* + sunset palette clash | Split into 3–4 short single-beat cuts; clarify door vs. light switch |
| **2** | 8s | High | *"Same office lady"* has no ref + full spin + two hand actions | Lock character still; drop spin to subtle push/arc; pick one gesture |
| **3** | 9s | High | Hard white→blue lighting jump + baked title card + unref product spin | Match Shot 2 lighting or motivate the shift; strip title card to post; lock product ref |
| **4** | 8s | Med-High | *"Similar blue mug"* drifts + *"maybe fix logo in post"* under steam | Lock hero mug still; decide blank-mug+post-steam vs. baked keyframe logo now; trim to ~3–5s |
| **5** | 10s | **Critical** | Crowd + zoom + pan + running exit = worst defect & credit sink | One camera move only; shallow DoF on crowd; define subject & exit direction; shorten |
| **6** | 8s | High | Zero ref + *"matching brand colors"* + paying video credits for static frame | Do **not** generate as video — build as a static composited/design still in post |

---

### What to Lock First (In Order, Before Any Full-Res Generation)

1. **Gate the workflow tonight:** `Lock refs → Approve stills → Low-res draft clips/animatic → Full-res finals only on approved takes`. Even on a tight deadline, this finishes faster than re-rolling broken 8–10s full-res clips.
2. **Pull non-video assets out of the queue immediately:**
   - **Shot 6 packshot:** Build in design/3D/compositing with real logo, packaging, and exact brand hex values. Add a subtle push or light sweep in the NLE—zero video credits burned.
   - **Shot 3 title card:** Generate a **clean plate only** and animate typography in post.
   - **Shot 4 logo plan:** Commit now—either lock a **clean blank hero mug** and keep steam light (or overlay steam in post) for a clean logo track, *or* put the real logo onto the approved keyframe still and test that it stays sharp. Drop *"maybe fix in post."*
3. **Lock a single visual bible (3 asset sets):**
   - **Cast sheet:** Confirm who the barista, office lady, and Shot 5 subject are; generate front/¾/profile stills with locked wardrobe and hair.
   - **Product / prop sheet:** Exact hero mug/product silhouette, color hex, finish, and logo placement (eliminates *"similar"* and unnamed *"product"*).
   - **Lighting & palette rule:** Either unify Shots 1–5 into one coherent lighting arc, or explicitly rewrite Shot 3's transition (e.g., lights flick off / time jump / deliberate hard cut between clearly different scenes) so the white→blue jump reads as intentional.
4. **Approve one start-frame contact sheet across all clips:** Put the approved keyframe for Shots 1–5 next to the Shot 6 design packshot side-by-side. Verify face/wardrobe match, mug/product match, lighting continuity, framing, and screen direction before running *any* motion.
5. **Simplify & split the shot list** (target ~2–5s per beat instead of 8–10s multi-beat chains) using the fixes in the table above—especially clarifying Shot 1's *"unlocks lights"*, dropping Shot 2's full spin, separating Shot 3's laptop close from product spin, and cutting Shot 5 down to one camera move + shallow DoF.
6. **Draft-test the riskiest shots first:** Run cheap/low-res previews on **Shot 5**, then **Shots 1 & 2**, cut them together with Shot 6's still and placeholder Shot 3 titles as an animatic, and promote **only approved prompts/seeds/frames** to full resolution.
