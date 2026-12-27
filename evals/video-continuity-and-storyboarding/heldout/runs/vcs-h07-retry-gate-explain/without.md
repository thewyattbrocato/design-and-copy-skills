Treat the 18 clips like a film shoot, not a single batch run: **push framing, continuity, and pacing errors left** into free or cheap stages (text → stills → animatic → low-res drafts) so full-resolution video credits only buy shots that already work.

That flips a blind **~54 full-res video generations** (18 × 3 retries) into a typical target of **~18–22 full-res generations** (or **~13–18** if 3–5 logo, UI, or static insert shots stay as animated stills or real graphics), with retries absorbed at still-image and draft-video tiers.

---

### The Gated Workflow (Rough Brief → Final Batch)

| Gate | Deliverable | Cost Tier | Exit Criteria (Hard Stop Before Next Gate) | Errors Caught Early |
|---|---|---|---|---|
| **0. Story & Timing Lock** | Scratch VO/music + 18-row shot sheet | Free | Every shot matches a timed beat totaling ~90s, has **one** core action, and has a Tier tag (A/B/C) | Wrong clip lengths, duplicate angles, overloaded prompts |
| **1. Visual Bible** | Product, character, and location anchor stills | Low (stills) | All anchors look like one shoot: same product geometry/finish, wardrobe, palette, light direction | Identity/product/world drift across the 90s arc |
| **2. Keyframe Sheet** | 18 start frames (+ end frames for reveals/match-cuts) | Low (stills) | Side-by-side contact sheet passes framing, aspect ratio, safe zones, hands, and label accuracy | Bad framing, wrong lens/crop, warped logos or hands |
| **3. Timed Animatic** | Stills cut onto scratch audio at 90s | Free | The story *already plays and cuts cleanly* at real speed with temp pans/zooms | Broken screen direction, pacing drag, unnecessary video clips |
| **4. Canary + Draft Waves** | Low-res image-to-video tests in waves of 4–6 | Draft (low-res) | Approved drafts sit in the timeline and pass motion, speed, and cross-cut continuity checks | Physics glitches, uncanny motion, camera wobble |
| **5. Full-Res Batch & Polish** | Upscaled or wave-rendered finals + unified post pass | Full-res | Approved shots rendered cleanly, color-matched, and finished with real UI/text/SFX | Minor high-res artifacts; cross-shot grade seams |

---

#### Gate 0 — Lock Script, Audio Timing, and the Shot Sheet (Free)
- **Audio first.** Lay down a rough phone scratch VO and temp music bed for the 90 seconds before generating visuals. Average clip length is ~5s (`90 ÷ 18`), so note exact edit durations plus **~0.5–1s head/tail trim handles** (AI wobble usually lives at the first/last frames).
- **Build an 18-row shot sheet:** Shot #, duration, framing/angle, **one** subject action + camera move, start state → end state, continuity links (matches Shot X), and Tier:
  - **Tier A (4–6 shots):** Hero product close-ups, reveals, complex motion.
  - **Tier B (6–8 shots):** Character/environment connectors.
  - **Tier C (4–6 shots):** Static inserts, UI screens, logos, end cards—plan these as **still + slow push-in, screen recordings, or motion graphics** (zero video credits, 100% crisp text).
- **One-verb rule:** Never combine two beats in one 5s clip (e.g., *"walks in, picks up bottle, turns label"*). Split or simplify before spending credits.

#### Gate 1 — Build the Visual Bible (Low-Cost Stills)
- Lock shared references once:
  - **Product:** Real photos (front, ¾, side, label macro) or approved renders—never ask a video model to invent packaging text from text alone.
  - **Character:** Neutral-lit front, ¾, and profile turnaround with locked wardrobe and accessories.
  - **Sets/Lighting:** 2–4 plates establishing palette, key light side, and lens mood.
  - **Prompt spine:** A short reusable block (lighting, lens range, film look) pasted unchanged into every shot prompt.

#### Gate 2 — Approve Keyframes on a Contact Sheet (Low-Cost Stills)
- Generate **start frames** for all 18 shots using Gate 1 references (image-to-image, reference tags, or simple compositing). Add **end frames** wherever a shot reveals something, moves significantly, or needs a tight match-cut.
- **Real-product shortcut:** Composite a clean real product cutout onto the AI-generated background still and match shadow/light *before* animating. Fixing labels and framing in stills takes seconds; fixing them in video burns batches.
- **Contact sheet check:** View all 18 frames in one grid and verify aspect ratio, caption/UI safe zones, screen direction (left-to-right consistency), lighting direction, hand anatomy, and product silhouette.

#### Gate 3 — Build a Timed Still Animatic (Free)
- Drop all 18 approved stills into your editor synced to the Gate 0 scratch track. Add basic scale/pan keyframes and watch the full 90 seconds straight through.
- Cut redundant shots, adjust durations, and downgrade any atmospheric shot that **already reads better as a subtle push-in/parallax still** instead of spending video credits on it.

#### Gate 4 — Run a Canary Batch, Then Dependency Waves (Draft Video)
- **Never fire all 18 clips in one go.** Run a **3–4 shot canary batch** of your hardest Tier A shots first at the cheapest/fastest draft resolution using image-to-video from Gate 2 frames. Confirm your prompt structure, motion intensity, and model choice before touching the remaining shots.
- **Generate the rest in waves of 4–6 shots**, ordered by dependency (establishing anchors first).
- **Avoid daisy-chain drift:** Pulling Shot N's last frame to seed Shot N+1 works for **one** seamless continuation, but chaining 5+ clips compounds softness and hallucination. At every hard cut—or every 2–3 clips—re-anchor back to your master Gate 1/2 reference.
- **Log every run** in the shot sheet (`shot | model | seed | motion setting | prompt | pass/fail reason`) and keep a strict **2-attempt cap** per shot at draft stage. Drop passing drafts over the animatic stills to verify motion *in context* before paying full price.

#### Gate 5 — Full-Res Batch & Hybrid Post Finish
- **If your tool supports deterministic draft→HD (seed-locked re-render or native upscaler):** Promote *only* the passing Gate 4 takes (~1× full-res cost, minimal variance—still spot-check for subtle detail shifts).
- **If your tool must regenerate fresh at full-res:** Run waves of 4–6 using the proven Gate 4 prompts/keyframes, keeping a small reserve (2–4 full-res gens) strictly for Tier A edge artifacts. Inspect each wave before launching the next.
- **Finish in the editor, not in the prompt:** Apply a unified color grade + subtle film grain + vignette across all 18 clips (this glues minor cross-shot tone differences), trim head/tail wobble, and lay in real logos, product callouts, UI overlays, captions, and sound design in post.

---

### The Two-Strike Drift Protocol (Stop Rolling on Try 3)

**Rule:** Two drifting outputs from the same setup means the *constraints* are broken, not your luck. Do **not** buy a third identical roll. Pause and run this sequence:

#### 1. Name the Drift Type First
| Drift Symptom | Most Likely Cause | Immediate Structural Fix |
|---|---|---|
| **Identity / Product warps** (logo melts, face or bottle shifts) | Prompt fights the start frame, object is too small/obscured, or camera orbits too far | Composite/enlarge product in start frame; lower camera motion; strip appearance adjectives from the video prompt |
| **Temporal / Endpoint drift** (morphs into a new scene by second 3–5) | Unconstrained end state or clip longer than the model holds coherence | Pin an **end frame** edited directly from the start frame, or shorten the clip / plan a cut at ~2.5–3s |
| **Motion / Physics drift** (extra limbs, rubbery hands, backwards motion) | Too many actions in one shot or weak camera priors for that move | Remove stacked verbs; simplify to one micro-motion or static lock-off with subtle subject movement |
| **Style / Continuity drift** (color temp, contrast, or layout flips vs prior shot) | Daisy-chained from a soft frame or inconsistent prompt spine | Re-anchor to the Gate 1/2 master image with the exact shared lighting/lens block; fix mild exposure/tint in post |

#### 2. Escalate Up the Fix Ladder (Cheapest First)
1. **Strip the prompt (Free).** In image-to-video, let the *frame* describe appearance and let the *prompt* describe **only what moves and how the camera moves**. Remove conflicting style buzzwords and stacked negatives.
2. **Pin both ends or shorten the shot (Low / Still cost).** Generate or edit a locked end frame from the same base plate so the background stays fixed—or trim the shot down to the clean first 2–3 seconds, since drift clusters heavily near the tail.
3. **Fix the input and lower degrees of freedom (Draft cost).** Reduce motion strength and camera speed (skip wide orbits around logos/hands). If fingers cover a label or the subject is backlit/tiny, fix the start frame angle first, confirm clean aspect-ratio match (no forced crop), then re-test **once** at draft res.
4. **Split one complex shot into two simple cuts.** Replace *"hand grabs bottle and twists label to camera"* with Cut A (2s reach/grab insert) + Cut B (2.5s locked macro hero). Cutting on action hides the seam and halves the motion burden.
5. **Switch model or method—not seed (1 draft test).** Different models handle hard-surface products, human micro-expressions, and start/end interpolation differently. After structural fixes fail once in your primary model, test the same locked frame(s) in **one alternate model** or camera-preset tool at draft resolution.
6. **Take the Solo-Creator Escape Hatch (after 3 draft fixes or 2 full-res fails).** Stop paying the slot machine and ship a cleaner shot:
   - **Still + 2.5D parallax / slow push-in** (depth map + subtle light/dust overlay—tack-sharp product, zero drift).
   - **Planar-tracked composite or clean trim** (pin a sharp real product cutout/logo plate over an animated background, or cut before the drift frame and bridge with B-roll/speed-ramp).
   - **Angle swap / cutaway** (cover the beat with a macro texture shot, over-the-shoulder reaction, or clean UI card).
   - **5-minute practical phone shot** (for a physical product, one quick tabletop clip under a matching key light, graded into the batch, routinely beats 10 failed AI rerolls).
