The biggest trap in a 54-generation budget (18 clips × 3 full-res retries) isn’t the retry count—it’s **debugging cheap mistakes at full-res prices**. Broken framing, mismatched lighting, wrong wardrobe, and pacing issues should be solved in text and still images before you ever press generate on a video clip.

One quick math check before Gate 0: **18 clips × 5s = 90s with zero edit headroom.** Real pacing usually uses ~3–4s per shot, and some product-story beats (app UI, pricing, logo end cards, sharp packaging text) shouldn’t be AI video at all—they look cleaner and cost almost nothing as real stills, screen captures, or 2.5D push-ins.

---

## The Gated Workflow (Overview)

| Gate | Deliverable | Cost Tier | Catches | Hard Stop Rule |
| :--- | :--- | :--- | :--- | :--- |
| **0. Lock** | Beat sheet, shot list, scratch audio, visual bible | Free | Bad pacing, vague specs, unnecessary AI shots | Don’t generate images until audio timing & continuity rules are written |
| **1. Anchor** | Master refs + 1 approved keyframe per shot (end frames where needed) | Pennies / cheap | Bad framing, wrong angle, inconsistent product/character | Don’t generate video until all stills read cleanly side-by-side |
| **2. Cut** | Timed still-image animatic on scratch VO/music | Free | Weak flow, too many/too few clips, jump cuts | Don’t pay for motion on a shot that gets cut or shortened |
| **3. Draft** | 2–3 canary shots, then draft/low-res video batch | Low | Motion drift, bad physics, morphing, entry/exit speed | Max **2 tries** per shot before redesigning (never roll blind #3) |
| **4. Final** | Upscale winning drafts *or* targeted full-res batch | Full | Micro-shimmer, final grade/post polish | Only promote shots already locked in the Gate 3 edit |

---

## Step-by-Step Gates

### Gate 0 — Brief, Audio & Continuity Bible (Free)
1. **Lock scratch audio first.** Record a rough voiceover on your phone and drop in temp music. Audio dictates cut length; generating 5-second clips blind guarantees wasted seconds and awkward holds.
2. **Tag every shot in an 18-row sheet by risk and need:**
   - **Replace with non-AI (0 video gens):** UI screens, crisp typography, legal/CTA end cards, exact hero label shots that just need a subtle scale move. (Often removes 3–5 clips right away.)
   - **B-roll / forgiving:** Bokeh, textures, wide silhouettes, over-the-shoulder, environment.
   - **Hero / high-risk:** Hands touching the product, faces/expressions, rotating packaging, multi-step state changes.
3. **Write a 1-page Continuity Bible** so every shot inherits identical rules:
   - Delivery spec: aspect ratio, fps, lens family (e.g., 24mm wide / 50mm standard / 85mm close-up).
   - Lighting & palette: key light side (e.g., warm sun from camera left), contrast level, color temperature.
   - Subject lock: character details (age, hair, exact clothing, accessories—no vague words like *“stylish”*) and product lock (exact color, material, proportions, logo side).
   - **180° axis & screen direction:** If the subject looks or moves left→right in Shot 4, keep that direction in Shot 5 unless you deliberately cross via a neutral/overhead shot.
   - **Motion budget:** Cap every shot at **1 primary subject action + 1 simple camera move**. Never stack orbiting camera + hand interaction + facial reaction in one 5-second clip.

### Gate 1 — Still Anchor Pack (Image-First, Not Text-to-Video)
Never run a multi-shot product story from text-to-video. Build **image-to-video (I2V) anchors** first—iterating on stills costs a tiny fraction of a video retry.
1. **Create master references first:**
   - **Product turnaround / clean plates:** Use real product photos if you have them (cleaned/masked onto generated scenes), or lock a front / 3/4 / close-up reference sheet before placing the product in scenes.
   - **Character & location anchor:** 1–2 approved reference frames for the environment and talent.
2. **Generate 1 start frame per shot** (plus **end frames** only when a shot changes state critically—e.g., box closed → open, hand reaching → holding).
3. **Run the Contact-Sheet Check:** Place all stills in a single grid in story order and verify:
   - **Match:** Does the product look identical (shape, cap, color, label layout) in every shot?
   - **Lighting:** Does the shadow direction jump randomly from shot to shot?
   - **Shot variety:** Avoid 3+ medium shots in a row—alternate wide, medium, tight insert, and angle.
   - **Safe zones:** Leave breathing room for captions, UI bars, or end-card text.
   - **Clean inputs:** Fix mangled fingers, warped edges, or weird perspective *here*—video models amplify still flaws instead of fixing them.

*Gate 1 passes only when the contact sheet already tells the story with zero glaring jumps.*

### Gate 2 — Still-Image Animatic (Free)
Drop the approved Gate 1 stills onto your actual editing timeline over the scratch VO and music.
- Add rough keyframe zooms/pans to fake camera movement.
- Watch the full 90 seconds straight through.
- **Cut ruthlessly now:** You’ll almost always spot 2–4 clips that feel redundant, need a different duration (e.g., 2.5s instead of 5s), or work better as a slow parallax push-in on the high-res still.
- Note the **exact usable duration** required per clip (plus ~0.5s handle on each side for trimming).

### Gate 3 — Canary Pilot, Then Draft-Tier Motion Pass
1. **Run a 2–3 shot Canary Batch first** (pick your hardest shots: usually product-in-hand, a close-up face, and the biggest motion beat). Validate that your model, reference setup, and prompt style actually hold together before queuing the other 15 clips.
2. **Prompt only the delta.** Because the Gate 1 image already defines appearance, lighting, and wardrobe, don’t re-describe the whole scene in dense text—conflicting nouns invite drift. Specify only:
   - What moves (and how fast)
   - Camera path (or explicitly *locked tripod*)
   - Physical behavior (weight, fabric, liquid, shadow)
   - What stays rigid (*“packaging label, logo, and proportions remain unchanged”*)
3. **Generate the remaining slate at Draft / Fast / Low-Res tier** (480p–720p or fast/turbo mode, at the shortest duration that covers the Gate 2 edit window plus handles).
4. **Enforce one variable per retry.** If a draft fails, change *one* thing (e.g., simplify camera move, tighten motion verb, add end frame)—not prompt + seed + framing + model all at once.
5. **Drop all drafts into the Gate 2 timeline and watch with sound:**
   - Check entry/exit motion across cuts (a fast push-in cutting into a jittery pullback feels jarring unless intentional).
   - Check *usable window*: if a 5-second clip melts at second 3.8 but your edit only needs 3.0 seconds, **mark it a pass** and trim around the glitch.

### Gate 4 — Selective Final-Res Promotion & Post Unification
Only clips approved in the Gate 3 motion edit reach full resolution.
- **Best option (if your platform supports it): Upscale / refine the winning draft takes.** You keep the exact motion and framing you already approved—almost zero lottery waste.
- **Fallback (if full-res requires re-generation):** Batch-run only the locked keyframes + locked prompts (+ same seed if the model is repeatable). Keep **one spare full-res take** only for the 3–5 hero shots—not a blanket 3× buffer on all 18 clips.
- **Unify in post (where the story starts looking real):**
  - Composite **real logos, UI screens, and text** over AI plates rather than trusting video models to spell them.
  - Apply one consistent **color grade/LUT, subtle film grain, and slight lens consistency pass** across all clips to mask small model/clip variations.
  - Build **sound design (foley, room tone, whooshes, product click/pour)**. Credible audio hides minor visual imperfections dramatically better than re-rolling video.

### How the Budget Shifts (Illustrative Math)
Exact pricing varies by tool, so count generation tiers instead of guessing dollar rates:
- **Un-gated:** 18 clips × 3 retries = **54 full-res gens** (plus surprise reshoots when cuts don’t connect).
- **Gated:**
  - Gates 0–2 drop ~3–5 clips that work better as stills/UI plates and remove nearly all framing/continuity retries from video.
  - Gate 3 absorbs motion trial-and-error at cheap draft/low-res cost.
  - Gate 4 runs ~13–15 keepers + ~3–5 hero spares = **~16–20 full-res gens** (roughly a **60–70% drop** in full-res renders, with higher continuity).

---

## When a Single Shot Keeps Drifting After 2 Tries

Treat **2 failed drafts as a structural shot problem, not bad seed luck.** Stop hitting regenerate on the same setup and run this ladder in order:

### 1. Diagnose *which* drift it is (30 seconds)
- **Identity / product drift:** Logo melts, bottle proportions shift, face morphs into someone else.
- **Action / physics drift:** Fingers fuse, objects float or clip through each other.
- **Camera / framing drift:** Unwanted zoom/orbit, tilted horizon, subject leaves frame.
- **Lighting / style drift:** Turns overly glossy/CGI, shadow side flips, contrast shifts.
- **Temporal collapse:** Looks great for 1.5–2 seconds, then warps in seconds 3–5.

### 2. Apply the smallest structural fix (do not gamble on Retry #3)

1. **Pin both ends (Start + End keyframes).** If the shot drifts mid-clip, supply an approved destination frame. Make sure the start and end frames aren’t drastically different in angle, pose, or distance—big jumps force ugly morphs.
2. **Cut the motion budget in half.** Strip competing moves down to one verb. If the hand moves, lock the camera on a tripod. If the camera pushes in, hold the subject nearly still.
3. **Use the clean seconds and split the beat.** If it holds for 2.2s and collapses at 3s, *keep the 2.2s* and split one complex 5s shot into two simple cuts (e.g., *wide reach → tight insert of the product landing on the table*). Editing solves what prompting fights.
4. **Re-stage or hide the failure point.** Most product drift happens when small printed text rotates in 3D or fingers manipulate intricate packaging. Change the angle: face-on label, silhouette, over-the-shoulder, crop above the fingertips, or cut away to a reaction shot.
5. **Fix the Gate 1 still, not the video prompt.** Check for awkward starting hand poses, ambiguous shadows, or busy backgrounds competing for motion. Clean up/regenerate the still first, then test once.
6. **Swap to a hybrid / non-AI fallback:**
   - **High-res still + 2.5D parallax/push-in** + subtle atmosphere (light sweep, dust, depth blur) + strong foley.
   - **Real product PNG/footage composited** onto a clean, locked-off AI background (best move for exact logos and labels).
   - **Real screen recording / motion graphic** for UI or text-heavy moments.
7. **Targeted model swap (last resort).** Only if the shot truly needs a capability your primary model handles poorly (e.g., tight start→end interpolation or subtle hand contact), test *one* draft on an alternate model suited to that weakness, then match color/grain in post.

### The Circuit Breaker Rule
- **Tries 1–2 (Draft tier):** Same shot idea, **one** changed variable.
- **After Try 2 fails:** Stop rolling seeds. Pick one structural fix above and allow **1 validation draft** of the redesigned shot.
- **If that validation draft fails:** Switch it to a still-motion move, composite, or alternate cutaway and move on—don’t let one stubborn 4-second beat stall the whole 90-second story or eat the remaining batch budget.
