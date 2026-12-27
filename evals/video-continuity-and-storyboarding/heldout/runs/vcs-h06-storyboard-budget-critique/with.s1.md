**Do not batch-generate all 52 seconds at full resolution tonight.** Every shot is overlong (8–10s), three shots drop required reference locks, and there is no stills-first gate to catch geometry, identity, or color drift before spending full-res video retries.

### What works (keep)
- **Overall sequence arc:** wide opener → character beat → product/room reveal → tactile detail insert → high-energy crowd → static packshot end card.
- **Shot 4 concept:** a tight steaming-mug close-up works well as a sensory insert once trimmed and anchored.
- **Shot 6 concept:** a locked-off static packshot is naturally low-risk once you attach the approved product/brand reference and avoid stretching it to 8s of generated video.

### Ranked risks (highest continuity & credit impact first)

1. **Unapproved full-res batch spend with no stills gate or pilot test (All 6 shots, 52s)**
   - **Why it burns credits:** Jumping from rough notes straight to full-res video forces you to discover bad room layouts, mismatched light, wrong faces, and off-brand colors at full video-call cost instead of cheap static-image cost.
   - **Fix:** Stop at approved stills/plates (contact sheet check at target aspect ratio), run draft-resolution pilots on only the 2–3 highest-risk shots first, and stop blind re-rolling after **2 failed attempts with the same drift** (simplify instead).

2. **Shorthand references and missing visual locks (Shots 2, 4, 6 — plus recurring assets)**
   - **Why it breaks:** Video models have zero memory between calls. `"Same office lady as before"` (Shot 2), `"similar blue mug"` (Shot 4), and `"matching brand colors"` with no reference image attached (Shot 6) guarantee different faces, outfits, mug shapes/glazes, and off-brand packaging. No verbatim anchors exist for cast, wardrobe, props, locations, or a 3–5 color palette (`[hex]`).
   - **Fix:** Replace every shorthand phrase with a 25–40 word verbatim anchor block pasted identically into every shot that contains it, and attach approved reference images (mandatory for Shot 6 and any recurring person/mug/product).

3. **Unmotivated lighting, time, and location breaks without fixed room plates (Shots 1 → 2 → 3)**
   - **Why it breaks:** Shot 2 → Shot 3 cuts straight from **bright white studio** to **cool blue fluorescent lighting in the same room with no time jump**, no visible switch flip, and no logged style waiver. Shot 1 → Shot 2 also jumps from **warm golden sunset** cafe to a bright white studio with no declared transition or shared palette bridge. Without a hub-and-spoke set of room plates derived from one approved master wide empty plate for the studio, walls, fixtures, and shadow direction will shift on the cut.
   - **Fix:** Either add a motivated time/switch cue (e.g., clock jump or hand hitting switch) or explicitly log a brief waiver if the light snap is intentional—while still keeping room geometry, fixtures, and palette anchors locked on approved plates for Shots 2 and 3.

4. **Overlong 8–10s multi-beat shots and stacked camera moves (All shots; worst in 1, 2, 3, 5)**
   - **Why it breaks:** Every shot runs 8–10s (avg 8.7s vs. the 3–5s single-beat default, and above the ~6s ceiling for even one calm unbroken action), multiplying drift, warping, and failed full-length retries:
     - **Shot 1 (9s):** 4 beats in one call (sunset establishing → barista walks in → `"unlocks lights"` [ambiguous: door vs. light switch] → makes espresso).
     - **Shot 2 (8s):** 3 actions (phone check, wave, smile) + a spinning orbit camera (high background/geometry hallucination and face drift).
     - **Shot 3 (9s):** 3 separate layers/beats (laptop closes + animated title card + product spins) with no prior link between laptop and product.
     - **Shot 5 (10s):** longest clip + conflicting camera moves (zoom in + pan left) + cheering crowd + subject running out of frame (no exit direction).
     - **Shots 4 & 6 (8s each):** simple holds stretched to double length; extra seconds only buy drift.
   - **Fix:** Split multi-beat clips into 3–5s single-beat shots with one primary action and one simple camera move (or locked tripod). Extend Shot 6 in the edit from a shorter clip or approved still instead of generating 8s.

5. **High-risk physics and in-video text/logos (Shots 1, 3, 4, 5)**
   - **Why it breaks:** Hands/liquid/espresso (Shot 1), curved-surface steam + logo (`"maybe fix logo in post"` in Shot 4), animated title card (Shot 3), and cheering crowd + running subject (Shot 5) all fall in the highest drift tier. Fixing a warping logo on a steaming, moving mug in post is usually harder than keeping it clean; generating animated title cards in video models garbles letterforms.
   - **Fix:** Build the Shot 3 title card in motion graphics/edit over a clean plate. For Shot 4, either lock the mug completely still from a sharp approved logo keyframe or generate a blank mug and composite the logo cleanly in post.

6. **Missing chaining modes, axis/30-degree checks, and prop state tracking (All cuts)**
   - **Why it breaks:** No transition declares `independent`, `last-frame`, or `start/end`. Blind `last-frame` chaining across hard location, light, or framing cuts produces morphing, not edits. Mutable states and screen direction are untracked: laptop closes in Shot 3 without being shown open; mug appears in Shot 4 with no prior ownership/placement; Shot 5's `"subject"` has no entry/exit direction (L→R vs. R→L); Shot 2 → Shot 3 risks an accidental jump cut without a ≥30° angle change or decisive shot-size step (unless intentionally waived).
   - **Fix:** Default every current hard cut (1→2, 2→3, 3→4, 4→5, 5→6) to `independent` anchored by shared stills and verbatim blocks. Only use `last-frame` if you split one continuous single-angle beat inside identical light and room geometry. Track `Out state → In state` for doors/lights, cup fill, laptop open/closed, mug held/placed, and runner screen direction.

### Shot-by-shot risk & smallest fix

*(Retry tiers are starting call multipliers only, not provider pricing: Low ~1–2 calls, Medium ~2–3, High ~3–5+.)*

| Shot | Current risk | Main break | Smallest fix (before generating) |
|---|---|---|---|
| **1 (9s)** | High (~3–5+) | 4 beats, ambiguous `"unlocks lights"`, hands + espresso liquid | Split into 2–3 clips (3–4s each): sunset wide plate → door/lights cue → close-up espresso or settled cup cut-on-action; lock barista + cafe anchors |
| **2 (8s)** | High (~3–5+) | `"Same office lady"`, 3 actions + spinning camera | Replace shorthand with verbatim cast/wardrobe block + ref still; cut to 4s single beat (e.g., check phone → look up/smile); replace spin with tripod or gentle push |
| **3 (9s)** | High (~3–5+) | Unmotivated cool blue light flip, 3 beats, baked title card | Derive cool-blue room plate from Shot 2 master (or log waiver/time jump); split laptop close vs. product turn (3–4s each); build title card in edit over clean plate |
| **4 (8s)** | Med–High (~2–5+) | `"similar blue mug"`, `"maybe fix logo in post"`, padded 8s | Trim to 3–4s; lock mug `[hex]`, finish, scale & steam level; shoot blank mug for clean post track or locked-off ref still |
| **5 (10s)** | High (~3–5+) | Longest clip, zoom + pan conflict, crowd + runner, no exit side | Trim to 3–5s; pick **one** camera move (or locked wide); declare L→R or R→L direction and identify `"subject"` with verbatim anchor |
| **6 (8s)** | High now → Low (~1–2) once locked | No ref image, `"matching brand colors"`, padded 8s | Attach approved packshot still + brand `[hex]` anchors; generate 3–4s gentle settle/hold (or animate subtle light/hold in edit) |

### What to lock first (strict order tonight)

1. **Brief & beat sheet (Gate 1):** Confirm `[aspect ratio]`, target total runtime after trimming to 3–5s clips, which characters/products are shared across shots, and whether Shot 2 → 3's light flip is a time jump, a switch flip, or a logged intentional waiver.
2. **Verbatim visual bible (Gate 2):** Write 25–40 word paste-verbatim blocks for: cafe exterior/interior, studio room, barista, office lady (confirm if separate from barista), blue mug + logo placement, laptop/product, Shot 5 `"subject"`, and a 3–5 color palette with `[hex]` codes. Zero `"same"` / `"similar"` / `"matching"`.
3. **Minimal shot/continuity table (Gate 3):** Split Shots 1, 2, 3, and 5 into 3–5s single-beat rows with: `Framing | Single camera move | Refs | Mode (independent) | Out state → In state | Audio bridge`. Verify ≥30° angle or decisive shot-size change across Shot 2 → 3 and explicit screen direction in Shot 5.
4. **Approved stills & room plates (Gate 4 — cheapest high-leverage step):** Generate at final aspect ratio and inspect side by side as one contact sheet:
   - Shot 1 sunset wide empty cafe plate + barista ref still.
   - One **master wide empty studio plate** first; derive Shot 2 and Shot 3 plates directly from it so walls/fixtures/light angles agree.
   - Mug close-up still (Shot 4), crowd/runner start still (Shot 5), and approved packshot still (Shot 6).
5. **Draft-resolution pilots before full batch (Gate 5):** Only after stills pass, run low-res pilots on the **2–3 highest-risk clips** (split espresso/hands, studio character/laptop transition, crowd/runner). Keep full-res batch generation for after those pilots stitch cleanly. If any shot shows the same drift twice, stop re-rolling and step down: shorten to 3–4s → split the beat → lock the tripod → anchor tighter → replace with a detail cutaway.

- **Missing facts & assumed default:** Provide `[aspect ratio]`, brand `[hex]` values, Shot 6 packshot/logo asset, what the Shot 3 `"product"` and Shot 5 `"subject"` are, and whether barista (Shot 1) and `"office lady"` (Shot 2) are different people. This review assumes continuous realism and `independent` cuts (no intentional jump-cut/strobe brief stated).
- **Tonight's gate:** Spend credits tonight only on **Gates 4–5 (stills contact sheet + 2–3 draft pilots)**—do not release the full-resolution batch until those pass.
