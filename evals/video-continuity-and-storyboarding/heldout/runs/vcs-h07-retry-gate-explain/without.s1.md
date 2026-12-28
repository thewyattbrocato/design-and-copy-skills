Treat full-resolution video generation as **printing**, not **prototyping**. A solo creator burning 54 full-res generations on 18 clips (~3 retries each) is usually paying full price to catch script, framing, and continuity bugs that could have been killed for free in text or pennies in stills.

Shift risk left through six hard gates. Nothing enters the next cost tier until it passes the exit check on the current one.

---

### The Gated Workflow (Brief → Final Batch)

| Gate | Cost Tier | Deliverable | What It Catches |
| :--- | :--- | :--- | :--- |
| **0. Shot Contract** | $0 (text) | 18-row beat & shot ledger | Overstuffed actions, missing transitions, shots that shouldn't be AI video |
| **1. Continuity Bible** | Pennies (stills) | Master product/character/lighting anchors | Drifting geometry, colors, wardrobe, light direction |
| **2. Keyframes** | Low (stills) | Locked start (and end) frame per clip | Bad framing, warped hands/labels, jump cuts |
| **3. Timed Animatic** | $0 (NLE) | 90s edit of stills over scratch VO/music | Bad pacing, monotonous angles, cuttable shots |
| **4. Draft Motion Test** | Low (fast/low-res) | Draft video of risky shots, then the rest | Warping, physics bugs, camera fighting the cut |
| **5. Staged Final Batch** | Full-res | Wave 1 canary → Wave 2 remaining clips | Only micro-artifacts at final resolution |

#### Gate 0: Beat Sheet & Shot Contract ($0)
Break the 90-second story into an 18-row table (avg. ~5s usable per clip, leaving trim handles where possible) and **classify every row before touching a generator**:
- **Non-AI / deterministic shots** (UI demos, legible text, logo end-cards, spec callouts): **pull these out of the AI video batch entirely.** Build them in an editor or screen-record them. Even pulling 2–4 shots cuts wasted risk immediately.
- **Standard B-roll / atmosphere** (wide establishing, texture, subtle motion): low risk.
- **Hero / continuity-locked shots** (product close-ups, hands interacting with product, recurring talent/locations): high risk—flag these for extra gating below.

Every AI row locks 7 fields before moving on:
```text
ID | Time/Dur | Shot & Lens | Single Action | Single Camera Move | Entry -> Exit State | Invariants & VO Cue
04 | 0:15–20  | MCU, 50mm   | Hand sets mug | Slow push-in       | Hand enters R -> settles C | Matte navy glaze, logo faces cam; key light L; "built for mornings"
```
- **Pass/Fail Gate:** Read the 18 rows against a 90-second timer. Every clip must have **one subject action, one camera move, and explicit entry/exit screen states** that respect the 180° rule and eyelines. If a clip says "picks up, turns toward light, smiles, and camera orbits," split it or simplify it now.

#### Gate 1: Canonical Continuity Bible (Pennies)
Generate (or photograph/render) your shared visual anchors *once*, before building shot frames:
- **Product sheet:** 3–5 clean reference views (front, 3/4, side, macro texture, in-hand scale). If it's a real physical product, use clean real photos or 3D renders—never let the AI invent product geometry from text.
- **Talent/wardrobe sheet** (if applicable): front + 3/4, exact clothing, hair, props.
- **Environment/lighting plate:** 1–2 master frames fixing location, key-light side, color temperature, and lens feel.
- **Global style snippet:** short locked prefix/suffix for camera/lighting/palette tokens so clips belong to the same shoot.

- **Pass/Fail Gate:** View all anchor stills side by side. Product silhouette, material finish, proportions, and key-light direction must match cleanly.

#### Gate 2: Keyframe Storyboard & Start/End Lock (Low Cost)
Generate **still images** for every AI clip—anchored to Gate 1 via image editing/reference conditioning, not blank text-to-image prompts.
- Simple B-roll/atmosphere shots: **1 locked start frame**.
- High-risk shots (hands, object reveals, camera travel, state transitions): **both a start frame and an end frame** (first/last-frame conditioning) so the video model interpolates between two verified compositions instead of improvising the destination.
- Check **adjacent pairs** (`Clip N end` next to `Clip N+1 start`): screen direction, prop state, horizon line, lighting side, and enough shot-size/angle contrast to avoid accidental jump cuts.

- **Pass/Fail Gate:** Inspect every still at 100–200% zoom. Zero bad framing, zero warped product/logo geometry, zero extra fingers. **Never expect video generation to fix a broken still**—motion almost always amplifies still defects.

#### Gate 3: Timed Still Animatic ($0)
Drop the 18 locked keyframes (plus any UI/title cards) onto a **90-second editing timeline** over scratch voiceover, music, or timed captions. Watch once with sound and once muted.
- Catch pacing flaws, dead beats, and repetitive shot sizes *before* spending a cent on video.
- Flag 2–3s shots that work just as well as **2.5D animated stills** (subtle push-in + parallax) and move them out of the paid video queue.

- **Pass/Fail Gate:** The 90-second story already reads clearly, hits its product beats, and cuts smoothly using stills alone. Only clips that survive this edit earn video generation budget.

#### Gate 4: Draft-Tier Motion Smoke Test (Fraction of Full-Res)
Use your tool's **low-res / draft / fast tier** (or shorter duration) to validate *motion only*.
- **Canary first:** Test the 4–6 highest-risk shots (hands, product rotation, occlusions, talent faces) before drafting the easy ones.
- Inspect each draft for: warping/melting edges, hand/prop drift, sliding shadows or feet, camera moving opposite the planned cut, and texture flicker.
- Record the **exact winning prompt, model version, reference strength, motion setting, and seed** (if exposed) directly in the Shot Contract ledger.

- **Pass/Fail Gate:** Identity holds from first frame to last *usable* frame and lands its exit state cleanly. Never promote a drifting draft to full-res hoping extra pixels will stabilize it—higher resolution usually just makes broken physics sharper.

#### Gate 5: Staged Full-Res Batch + Contingency Reserve
Don't fire all 18 clips blindly at once:
1. **Wave 1 (Canary pair — 3 to 4 hero shots):** Render at final resolution and verify that motion amplitude, detail, and color match your Gate 4 drafts and Gate 2 stills. (Some models shift slightly in motion weight or sharpness at higher resolution.)
2. **Wave 2 (Remaining clips — batches of 4–6):** Render **1 pass per clip** and drop each straight onto the Gate 3 timeline against its neighbors as it finishes.

**Budget reality check:**
- *Ungated batch:* `18 clips × 3 retries = 54 full-res gens` (mostly fixing preventable mistakes).
- *Gated batch:* `18 full-res passes + 4–6 targeted contingency reruns ≈ 22–24 full-res gens` (fewer if UI/graphic or 2.5D shots left the queue), reserving reruns strictly for logged technical flaws—not creative brainstorming.

Apply **one light global grade + subtle grain/sharpen pass** at the end, and use **J/L cuts and motion trims** to unify clips cleanly.

---

### The "Two-Strike" Rule: When a Shot Keeps Drifting After Two Tries

If a single shot drifts twice in the same way, **stop re-rolling.** Tweak-and-pray on try #3 usually burns credits confirming the same model weakness. Freeze full-res spend on that clip, diagnose *what* drifted, and step down this ladder from cheapest fix to structural rewrite:

1. **Name the drift type first**
   - *Identity/geometry drift* (product, logo, or face warps) → anchor is weak, angle is extreme, or rotation is too big.
   - *Action/physics drift* (fingers multiply, props teleport, pour looks wrong) → compound action or tricky contact point.
   - *Camera/composition drift* (drifts off-target, zooms the wrong way) → conflicting camera cues or unconstrained end frame.
   - *Lighting/style drift* (exposure flickers, palette shifts) → prompt contradicts the input image or motion is dialed too high.

2. **Tier 1 — Tighten controls & strip the prompt (re-test at draft tier)**
   - Cut to **one verb + one camera move** (e.g., replace "turns bottle toward camera while smiling as lens orbits" with "hand holds bottle steady, tilts 10° toward light; camera locked").
   - In image-to-video, **stop re-describing static details already in the start frame**—describe *only what moves or changes*. Redundant wording frequently disagrees with the image and pulls the subject away from it.
   - Lower motion intensity/strength and swap dynamic camera verbs ("sweeping/orbit") for restrained ones ("subtle/slow/locked-off").
   - **Add a matching end frame** (first/last-frame lock) to bound where the shot is allowed to travel.

3. **Tier 2 — Fix the anchor still, not the video prompt**
   - Return to Gate 2 and inspect the start frame at 200% zoom. Small products, oblique labels, cluttered backgrounds, and half-occluded hands force the model to guess.
   - Re-shoot the still with a cleaner 3/4 view, simpler background contrast, and **skip the risky transition state** (start with the hand *already holding* the product rather than reaching for it).

4. **Tier 3 — Change the duration or shot grammar**
   - **Trim the tail:** Drift typically worsens in seconds 3–6. If you can live with a crisp 2.5s beat, generate shorter or harvest the clean front half and cut on motion.
   - **Split one hard 5s clip into two easy 2.5s clips:** e.g., wide approach (too far for delicate geometry to matter) → cut on action → locked macro insert of the settled product with subtle light sweep or shallow focus pull.
   - **Use natural cover:** Hide tricky hand/product contact behind an off-frame entry, shallow depth of field, silhouette, or an over-the-shoulder angle.

5. **Tier 4 — Swap the execution method**
   - Stop forcing a video model to handle what another tool nails deterministically:
     - **Accurate label/geometry:** Keep the camera on the verified still/photo and build **2.5D parallax, animated lighting sweep, subtle push-in, or particles** in your editor.
     - **Crisp product over dynamic scene:** Run the environment as AI video and **composite a tracked cutout** of the real product with matched shadow and grain.
     - **Real object turn/reveal:** Shoot a quick 5-second phone turntable clip in matching light and grade it in—or test a *different* model family suited to start/end interpolation rather than burning a third try in the same one.

6. **Tier 5 — Rewrite the beat**
   - Re-check the Gate 0 Shot Contract: does the story actually fail without that specific move? If not, replace it with a simpler proof shot that holds on try 1. **A restrained shot that looks real always outperforms an ambitious shot that melts.**
