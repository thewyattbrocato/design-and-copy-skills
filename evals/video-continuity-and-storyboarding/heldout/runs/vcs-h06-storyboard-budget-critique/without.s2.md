Hold the batch. Running all 52 seconds at full resolution tonight without locked stills or reference assets will mostly buy unusable takes that won’t cut together—and downstream fixes will force you to re-roll upstream shots anyway.

---

### Biggest risks, ranked (highest continuity & credit damage first)

1. **No still-approval gate before full-res batch generation (all shots — biggest credit multiplier)**
   - Going straight from rough text to full-resolution 8–10s video turns the most expensive step into look-dev. If framing, wardrobe, lighting, or layout misses in Shot 2 or Shot 4, you don’t just lose that take—you lose every shot that has to match it.
   - Generating **8–10s per clip** multiplies both cost and artifact drift: long raw clips frequently break down in the second half, even when an edit only uses 2–4s per beat.

2. **Unanchored identities, props, and brand assets (Shots 2, 4, 6 — guaranteed continuity break)**
   - **Shot 2 (`"Same office lady as before"`):** Separate video generations do not share character memory unless you pass explicit reference images. It’s also unclear whether `"before"` means an earlier project or Shot 1’s barista (which looks like a continuity clash).
   - **Shot 4 (`"similar blue mug"`):** `"Similar"` guarantees drift in hue, glaze, rim thickness, handle shape, and scale.
   - **Shot 6 (no reference image, `"matching brand colors"`):** Text prompts cannot match exact hex values, fonts, label layout, or packaging geometry. On a closing packshot—the frame viewers scrutinize most—hallucinated branding makes the clip unusable.

3. **Unmotivated lighting, location, and timeline whiplash (Shots 1 → 2 → 3)**
   - **Shot 2 → Shot 3:** Cutting directly from a **bright white studio** to **cool blue fluorescent lighting in the same room with no time jump** reads as a generation error, not a creative choice, and shifts skin tones, wardrobe, and product colors under incompatible white balances.
   - **Shot 1 → Shot 2:** Jumping from a warm golden sunset café to a bright white studio with a different role (barista → office lady) gives no visual or narrative bridge.
   - **Shot 1 internal logic:** `"warm golden sunset"` + walking in + `"unlocks lights"` clashes (sunset reads as closing unless it’s intentionally an evening shift; morning opening usually wants sunrise). `"unlocks lights"` also reads like a merged/typo prompt (`unlocks door` + `turns on lights`) that models tend to render literally and strangely.

4. **Overpacked beats and stacked camera moves (Shots 5, 2, 1, 3 — highest retry rate)**
   - **Shot 5 (10s — worst single motion risk):** Longest/priciest clip, combining a **cheering crowd** (melting faces, extra limbs, strobing detail) + **zoom in** + **pan left** + **fast running exit** (blur, rubbery stride, dead tail frames after exit). `"subject"` is also unspecified—who is running?
   - **Shot 2 (8s):** Phone interaction + wave + smile + **continuous camera spin**. Orbits force the model to invent the back/side of the head and studio walls from nothing, usually causing identity drift and warped hands/phone.
   - **Shot 1 (9s):** Wide establishing shot + walk-in + `"unlocks lights"` + **making espresso**—too many sequential beats, plus fine hand/machine physics lost in a wide framing.
   - **Shot 3 (9s):** Laptop closing + title card animating + product spinning—three competing focal points in one clip.

5. **Baking text, logos, and static packshots into AI video (Shots 3, 4, 6 — wasted credits + `"fix in post"` trap)**
   - **Shot 3 (`title card animates`):** Video generators mangle typography, kerning, and brand fonts, then burn unstable text into moving pixels. Composite title cards cleanly in your editor/motion tool.
   - **Shot 4 (`"maybe fix logo in post"`):** Replacing a logo on a **curved ceramic mug behind animated translucent steam** is slow, fragile tracking/roto work. Lock the logo onto the hero still/product asset *before* animating—or shoot/generate a clean locked-off mug plate and layer steam on top in post.
   - **Shot 6 (static packshot):** Do not spend full-res video credits generating a static packshot from text. Build it from real product art/photos + exact brand colors and fonts, then add a subtle 2D push-in or sheen in post.

6. **Missing global spec & edit logic (all shots)**
   - No target **aspect ratio, lens/focal feel, frame rate, color grade target, or final cut length** is locked—so even clean individual clips won’t look shot from the same camera package.
   - Shot 4 (quiet close-up steaming mug) → Shot 5 (cheering crowd) → Shot 6 (static packshot) also jumps abruptly in energy, scale, and implied setting with no transition plan.

---

### Quick shot-by-shot triage

| Shot | As written | Primary failure mode | Better build plan |
| --- | --- | --- | --- |
| **1** | 9s — Sunset wide → walk in → `"unlocks lights"` → makes espresso | Ambiguous verb, sunset/opening clash, too many beats, wide-shot hand/espresso mush | Split into 2–3 short single-beat clips (2–4s each): exterior establishing → door/lights → close-up espresso pour. Fix sunrise vs. evening story. |
| **2** | 8s — `"Same office lady"` phone, wave, smile, orbital spin | Unanchored identity, multi-action + 360° orbit hallucination | Attach multi-angle character ref. Drop or reduce the orbit to a gentle arc/push-in; keep 1–2 beats (phone check → look up & smile). |
| **3** | 9s — Cut to cool blue fluorescent (same room), laptop close, title card, product spin | Lighting whiplash with no time jump; 3 focal points; garbled title text | Motivate the shift (add time jump/switch-flip/different room) or match Shot 2’s light. Split laptop close and product turn; **build title card in post**. |
| **4** | 8s — `"similar blue mug"` steaming, `"maybe fix logo in post"` | Product/color drift; brutal logo swap behind steam | Lock exact mug/logo ref (or clean static mug still with real logo applied) *before* animating; use a locked-off 3–5s take with controlled steam (or steam overlay in post). |
| **5** | 10s — Crowd cheering, zoom in, pan left, subject runs out | Crowd artifacts, zoom+pan conflict, motion blur, longest/costliest clip | Name & reference `"subject"`. Pick **one** camera move (or static), keep crowd soft/shallow-DOF or tighter framing, trim to 3–5s. |
| **6** | 8s — Static packshot, no ref, `"matching brand colors"` | Off-brand pack, mangled text, pure credit waste | **Skip AI video generation.** Assemble from real product assets + exact brand hex/type in the editor/motion tool (add gentle 2D motion if needed). |

---

### What to lock first (in order)

Do these gates **before** spending a single full-resolution video credit:

1. **Brand kit & real product/logo assets (unlocks Shots 6, 4, 3 — build Shot 6 last in edit, lock first in prep)**
   - Lock exact hex codes, fonts, vector logos, real mug/packaging photos, and confirm Shot 6 (and Shot 3’s title card) will be built in post rather than generated as video.
2. **Story, cast & lighting bible**
   - Resolve who every person is (is Shot 1’s barista the same person as Shot 2’s `"office lady"`? Who is Shot 5’s `"subject"`?).
   - Fix Shot 1’s `"unlocks lights"` typo and time-of-day logic, and resolve the Shot 2 → Shot 3 lighting jump (either unify lighting or explicitly write a time jump / light switch transition).
   - Lock aspect ratio, camera/lens feel, target final edit length, and color-grade direction across all 6 shots.
3. **Approved hero stills (storyboard strip) + character turnaround**
   - Generate and approve cheap stills first: start frame for every clip, end frames where motion needs to land cleanly, **multi-angle refs** (front / 3-4 / profile) for any character seen turning, and the **exact logo-placed Shot 4 mug still**.
   - Lay all stills side by side in sequence (including the real Shot 6 packshot) and fix mismatches *here*.
4. **De-scope and split into single-beat clips**
   - Break Shot 1 (and Shot 3) into short single-action clips (typically 2–5s each instead of 8–10s), strip title cards out to post, and simplify Shot 2 and Shot 5 to one clean camera move each.
5. **Low-res motion tests → selective full-res renders**
   - Run cheap/draft motion tests on the riskiest shots first (**Shot 5**, **Shot 2**, and the **Shot 1 espresso beat**). Only promote locked, verified clips to full resolution—and render only the duration the edit actually needs.

If you want to drop in the tool/model you’re using, target aspect ratio, and final cut length (e.g., 15s, 30s, or full 52s), I can turn this into split single-beat prompts and a still-approval checklist you can run tonight.
