# 20-Second Vertical Coffee Shop Video — Preproduction Plan & Locked Visual Reference Sheet

> **Approval Rule:** Do not generate any video clip until **every Open Decision (`[TBD]`) is filled in**, the **Master Anchor Pack (static images)** is approved, and **all 4 shot start frames** pass the Pre-Generation Sign-Off Checklist at the bottom of this sheet.

---

## 1. Fact Sheet Lock & Zero-Invention Boundaries

### Confirmed Inputs (Locked)
- **Format:** Vertical video (**9:16** aspect ratio)
- **Total Runtime:** **20 seconds** across **4 shots** (**5 seconds per shot**; zero trimmed waste)
- **Lighting:** **Morning window light from screen left throughout** all 4 shots
- **Wardrobe:** Barista wears a **slate apron**
- **Props:** **Matte terracotta cup**, **brass grinder**
- **Sequence:**
  1. Opening the shop (`0:00–0:05`)
  2. Grinding beans (`0:05–0:10`)
  3. Pouring a cortado (`0:10–0:15`)
  4. Handing the cup across the counter (`0:15–0:20`)
- **Budget Constraint:** **No video re-rolls for outfit or lighting drift**

### Do-Not-Invent Rules (Strict)
- **No brand names, shop names, logos, labels, readable signage, or menu text** inside any generated image or video frame.
- **No prices, currency symbols, or menu boards.**
- **No additional equipment or secondary props** beyond the **brass grinder** and **matte terracotta cup** (plus sequence-implied elements: shop entrance/door, left-side window, counter, coffee beans, and the cortado).

### Open Owner Decisions to Fill Before Generating (`[TBD]`)
Because these details are not in the fact sheet, lock them once below before building images so the tools cannot invent conflicting versions across shots:

| Slot | Owner Decision Needed | Zero-Risk Default if Unspecified |
|---|---|---|
| **Barista appearance** | `[TBD: age range, hair, skin tone, build]` | Lock one real reference photo or one approved generated character sheet |
| **Under-apron clothing** | `[TBD: sleeve length, neckline, solid color]` | Plain, logo-free, matte neutral garment that clearly contrasts with slate |
| **Counter & background surfaces** | `[TBD: counter material/tone, wall color/texture, floor]` | Uncluttered matte surfaces; no visible shelves, menus, or machines |
| **Entrance door style** | `[TBD: wood/metal/glass framing]` | Plain unbranded door; no decals, hours signs, or text |
| **Brass grinder configuration** | `[TBD: shape, finish patina, manual vs. hopper-fed, exact photo/sketch]` | Lock 1 single approved silhouette; do not add unapproved parts/switches |
| **Cortado pouring vessel** | `[TBD: approved plain unbranded vessel OR crop pouring vessel out of frame]` | Frame Shot 3 tightly so only the pour stream and cup dominate, avoiding unapproved equipment |
| **Customer hand (Shot 4)** | `[TBD: sleeve/skin tone OR bare forearm]` | Unsleeved or plain neutral cuff entering lower-right edge only (no face) |
| **Post-production text/audio** | `[TBD: music/ambience, end-card text added in editor]` | Keep AI frames completely text-free; add any real overlay after video export |

---

## 2. Preproduction Plan (Stills-First, Zero-Drift-Re-Roll Workflow)

To eliminate outfit and lighting drift without re-rolling video clips, **never generate video directly from text prompts**. Split production into a cheap, fixable **still-image stage** and a strictly gated **image-to-video stage**.

### Phase-by-Phase Production Plan

| Phase | Action | Tool Type | Output | Hard Gate Before Next Phase |
|---|---|---|---|---|
| **1. Lock Specs** | Fill every `[TBD]` row above and confirm the Visual Reference Sheet | Human approval | Signed-off sheet | Owner approves every row; zero blank fields |
| **2. Master Anchor Pack** | Generate/collect static reference images for environment/light, barista + slate apron, brass grinder, and matte terracotta cup | Still-image generator (or real photos) | 6–8 approved reference stills (`ENV-01`, `LGT-01`, `CHR-01`, `WRD-01`, `PRP-01`, `PRP-02`) | Side-by-side check: apron stays exact slate hue, light strictly enters from screen left, cup is matte terracotta, grinder is brass |
| **3. 4 Shot Start Frames** | Compose 1 exact vertical 9:16 start frame per shot (plus optional end frame for Shot 3 and Shot 4) using the Master Anchor Pack as image references | Still-image generator / image editor | `KF-01` to `KF-04` (and `KF-03E` / `KF-04E` if supported) | Place all 4 side by side on one canvas: verify **same barista, same slate apron, same window-left key light, same warm-to-shadow direction, same counter tone, exact cup match (`KF-03` = `KF-04`)** |
| **4. Canary Video Test** | Generate **Shot 3 first** (highest motion-physics risk: liquid pour + cup rim stability) from `KF-03` using minimal motion prompt | Image-to-video tool | 1 clip (5 s) | Inspect frame-by-frame for cup morphing, lighting flip, or slate apron drift. Confirm quality before spending remaining 3 generations |
| **5. Remaining 3 Clips** | Generate Shot 1, Shot 2, and Shot 4 from locked keyframes `KF-01`, `KF-02`, `KF-04` (reuse exact same style/lighting prompt block) | Image-to-video tool | 3 clips (5 s each) | Check exact continuity against the 4-frame strip |
| **6. Assembly & Salvage** | Stitch all 4 × 5 s clips in order (`20 s` total), apply subtle color/exposure matching if needed, layer ambient sound, export vertical 9:16 | Video editor | Final 20 s master | Verify runtime = exact `20.0 s`, clean cuts, no AI text artifacts, safe zones clear |

### Why Shot 3 Runs First as the Canary Clip
- **Shots 1, 2, and 4** have relatively stable solid shapes.
- **Shot 3 (pouring a cortado)** combines liquid physics, steam, close-up rim geometry on the matte terracotta cup, and background slate apron blur. Generating Shot 3 first proves your motion/style settings and cup fidelity on **1 generation** before committing the other 3.

### Timing & Pacing Allocation (Exact 20 Seconds)
| Shot | Timecode | Duration | Beat | Cut Strategy |
|---|---|---|---|---|
| **Shot 1** | `0:00–0:05` | `5.0 s` | Opening the shop | Straight cut on light/motion reveal |
| **Shot 2** | `0:05–0:10` | `5.0 s` | Grinding beans | Match rhythmic movement into grind action |
| **Shot 3** | `0:10–0:15` | `5.0 s` | Pouring a cortado | Quiet focus beat; steady pour lands by `0:14` |
| **Shot 4** | `0:15–0:20` | `5.0 s` | Handing the cup across the counter | Smooth visual bridge on same terracotta cup; hold final frame at `0:19–0:20` |

> **Why equal 5-second shots:** Most image-to-video tools generate cleanly at 5-second increments, minimizing wasted frames and preventing extra motion drift that happens in longer continuous clips.

### Drift-Prevention Rules for Video Prompting
1. **Image-to-video only:** Feed the approved start frame into every clip (and end frame too, if your tool supports start-and-end-frame anchoring).
2. **One primary action per clip:** Never combine camera pans, subject turns, and complex hand tasks in the same 5 seconds.
3. **Locked or near-locked camera:** Use a static frame or very gentle micro push-in only. Avoid orbits, whip pans, or cross-counter camera moves (they trigger outfit and lighting swaps).
4. **No full body rotations:** Keep the barista facing forward or in a slight 3/4 turn toward screen left/camera so the slate apron front stays consistently visible and lit.
5. **No secondary characters' faces:** In Shot 4, show only the receiving hand/forearm from the lower-right foreground.
6. **Keep props scoped to their shot:** Show the **brass grinder** only in Shot 2 (out of frame in Shots 3 & 4) so it cannot drift or duplicate in the background.
7. **Zero text/logos inside generated frames:** AI tools distort lettering and invent fake brand names. Add any real text overlays only during editing.

### Zero-Re-Roll Salvage Playbook (If Minor Imperfections Appear)
| Minor Issue | Fix in Post-Production (No Re-Roll) |
|---|---|
| Slight brightness or color-temp drift between clips | Apply gentle exposure/white-balance match in the video editor to anchor all 4 shots to Shot 1's morning warmth |
| Brief warp in the last 0.3–0.6 s of a clip | Trim slightly and apply a tiny speed-ramp (e.g., 92–95% speed across remaining clean frames) to hold exact `5.0 s` |
| Distracting background edge or minor frame artifact | Punch in 5–10% on the vertical crop while keeping the slate apron, cup/grinder, and screen-left light intact |
| Unnatural silence or slight cut jump | Bridge cuts with subtle natural sound design (soft door latch, bean grinding texture, gentle pour, cup resting on counter, quiet morning room tone) |
| **Hard Block (catch at Phase 3 stills, before video):** Wrong apron color, light from screen right, extra invented equipment, wrong cup finish | **Do NOT generate video.** Regenerate/edit only the cheap static still frame until locked. |

---

## 3. Camera Axis & Screen-Left Morning Light Map

Flipping camera sides across the counter is the #1 reason AI shots invert lighting from screen left to screen right. All 4 cameras remain on the **same side of the window axis** so warm morning light moves **left → right** in every single frame:

```text
                    BACK / WORKSPACE WALL (plain, matte, uncluttered)
        +-------------------------------------------------------------------+
        |                                                                   |
   W  ==|==>   [Shot 1: Door/Entrance area - barista opens door, center]   |
   I  ==|==>                                                                |
   N  ==|==>   [Barista behind counter - slate apron lit on LEFT side]      |
   D  ==|==>   ----------------------- COUNTER -----------------------      |
   O  ==|==>         [Shot 2: Brass grinder]     [Shot 3: Terracotta cup]   |
   W  ==|==>         (light hits left facets)    (light hits left rim)      |
        |                                                                   |
  (L) ==|==>               [Shot 4: Handoff zone on counter]                |
  KEY   |                  barista -> cup -> customer hand (lower-right)    |
  LIGHT |                                                                   |
        +-------------------------------------------------------------------+
          ^                          ^                       ^
        CAM 1                      CAM 2/3                 CAM 4
   (facing entrance;          (tighter on counter,    (customer side,
    window stays LEFT)         window stays LEFT)      window stays LEFT)

  LIGHT FLOW ACROSS EVERY FRAME:   SCREEN LEFT (bright/warm)  --->  SCREEN RIGHT (soft shadow)
```

> **Lighting verification rule:** In all 4 keyframes, the **brightest highlight** on the barista, slate apron, brass grinder, and matte terracotta cup must sit on the **left edge** of the object, and **all cast shadows** must fall toward **screen right**.

---

## 4. Locked Visual Reference Sheet (Sign-Off Copy)

### Sheet Metadata
- **Project:** 20-Second Vertical Coffee Shop Video
- **Aspect Ratio / Safe Zone:** **9:16 vertical** — keep primary subject, slate apron bib, grinder/cup, and handoff inside the **middle 60% height** and clear of the **far-right interface rail** and bottom edge; leave left edge clear so morning window glow reads cleanly.
- **Version:** `v1.0 — Pre-Generation Lock`
- **Status:** `[ ] Pending Owner Approval` / `[ ] APPROVED FOR GENERATION`

### A. Master Anchor Entries

| Ref ID | Element | Locked Specification | Must NOT Drift Into | Status |
|---|---|---|---|---|
| **LGT-01** | **Lighting** | Natural **morning window light entering strictly from screen left** throughout all 4 shots. Soft directional warm-morning highlights on left edges; gentle, natural shadow falloff toward screen right. Consistent low-angle morning intensity and softness across all 20 seconds. | Light switching to screen right, flat overhead lighting, harsh midday glare, golden-hour orange sunset, moody/dark night lighting, neon/colored accents, exposure jumps between shots | `[ ] Lock` |
| **ENV-01** | **Environment & Counter** | Small, uncluttered coffee shop interior with a clear window wall on screen left, plain entrance area for Shot 1, and a single service counter (`[TBD: surface finish/color]`). Clean matte walls (`[TBD: color]`). Zero wall signage, menus, price lists, posters, or unapproved machines. | Large corporate cafe chain look, crowded tables/customers, visible text/menus/prices, extra equipment clutter, changing wall/counter colors shot to shot | `[ ] Lock` |
| **CHR-01** | **Barista** | One consistent barista (`[TBD: appearance specs or reference photo]`). Natural calm expression, unhurried movements. Same hair, hands, and build in Shots 1–4. | Face/age/hair changes across shots, duplicate/missing fingers, shifting skin tone, rushed or exaggerated gestures | `[ ] Lock` |
| **WRD-01** | **Wardrobe — Slate Apron** | **Slate apron** (muted blue-gray slate — matte woven fabric, exact same bib height, strap style, pocket placement if any, and knot/fit in every shot) worn over `[TBD: solid logo-free contrasting top]`. Reference image must show front bib, straps, and side drape. | Apron drifting to black, charcoal, navy, denim blue, brown, olive, or tan; glossy/leather texture shift; straps switching sides or disappearing; logos/embroidery/stains appearing; changing shirt underneath | `[ ] Lock` |
| **PRP-01** | **Prop — Matte Terracotta Cup** | **Matte terracotta cup** (`[TBD: exact capacity/silhouette — compact cortado proportion relative to hand, rim thickness, handleless or handled]`). Unglazed matte earthy terracotta finish, uniform tone, zero logos/stamps. Identical size and fill level continuity between Shot 3 end and Shot 4. | Glossy ceramic glaze, orange/red neon shift, white/cream cup swap, added saucer/spoon/sleeve/logo, cup growing or shrinking between Shot 3 and Shot 4 | `[ ] Lock` |
| **PRP-02** | **Prop — Brass Grinder** | **Brass grinder** (`[TBD: exact silhouette, finish patina, and grinding mechanism from 1 approved reference image]`). Warm brushed/aged brass tone reflecting morning light on its left facets. Zero brand plates, decals, or extra attachments. Appears in Shot 2 only. | Silver/chrome/matte-black color swap, plastic body, digital screens or brand labels, shifting crank/hopper shape mid-clip, grinder reappearing mutated in Shot 3 or 4 | `[ ] Lock` |

---

### B. 4-Shot Continuity & Generation Blueprint

| Shot | Timecode | Action (1 Action Only) | Framing & Camera | Screen-Left Light Verification | Visible Locked Refs | Start / End Frame Continuity Rule | Primary Drift Risk → Mitigation |
|---|---|---|---|---|---|---|---|
| **Shot 1: Opening the shop** | `0:00–0:05` (`5 s`) | Barista opens the plain shop entrance door slightly and pauses as morning light sweeps across the apron. | Medium-wide vertical (9:16), locked-off or micro push-in. Interior perspective keeping window wall on **screen left**. | Warm morning beam enters from screen left edge across door frame and left side of **slate apron**; shadows fall screen right. | `ENV-01`, `LGT-01`, `CHR-01`, `WRD-01` | **Start (`KF-01`):** Hand on door, door slightly ajar, light spilling left→right. **End:** Door open wider, calm pause facing 3/4 toward frame. No spinning around. | **Risk:** Doorway flips light direction or adds street text/shop signage. **Fix:** Plain glass/unbranded door locked in `KF-01`; shallow exterior blur. |
| **Shot 2: Grinding beans** | `0:05–0:10` (`5 s`) | Barista grinds coffee beans using the **brass grinder** (single steady motion matching `[TBD]` approved mechanism). | Medium close-up angled onto counter. **Brass grinder** right-of-center; barista torso behind it showing **slate apron** bib/straps. Locked-off camera. | Bright warm specular highlight on **left facets of brass grinder** and left edge of slate apron; soft shadow falls toward screen right. | `ENV-01`, `LGT-01`, `CHR-01`, `WRD-01`, `PRP-02` | **Start (`KF-02`):** Coffee beans loaded, hand poised on grinder. **End:** Continuous calm grinding motion, zero shape morphing. | **Risk:** Brass shifts to silver/black or extra gadgets appear. **Fix:** Keep frame cropped tightly to hands, apron torso, coffee beans, and `PRP-02` only. |
| **Shot 3: Pouring a cortado** *(Canary Test — Generate First)* | `0:10–0:15` (`5 s`) | Steady warm milk pour into the cortado inside the **matte terracotta cup**; gentle light steam rises diagonally right in morning beam. | Tight close-up / macro-feeling counter angle. **Matte terracotta cup** centered-low; out-of-focus **slate apron** band behind cup in upper third. Locked-off camera. | Left rim of **matte terracotta cup** and milk stream backlit/side-lit softly from **screen left**; subtle steam catches left-side glow; shadow falls right. | `ENV-01`, `LGT-01`, `WRD-01`, `PRP-01` (+ `[TBD]` pouring vessel rule) | **Start (`KF-03`):** Stream just beginning into cup. **End (`KF-03E`):** Pour finishes cleanly; finished cortado visible inside terracotta cup. Save `KF-03E` look to match Shot 4. | **Risk:** Cup turns glossy/white, milk physics break, or unapproved pouring gear drifts. **Fix:** Run this clip **first**; crop pouring vessel minimally at top-right if `[TBD]` unapproved. |
| **Shot 4: Handing the cup across the counter** | `0:15–0:20` (`5 s`) | Barista calmly slides/extends the finished **matte terracotta cup** across the counter to a waiting customer hand entering from lower-right foreground. | Medium vertical 9:16 from customer side looking slightly diagonally across counter (same axis). **Slate apron** center-back; counter across lower third. Locked-off or very gentle push-in. | Morning light enters unobstructed from **screen left**, hitting left cheek/shoulder, left side of **slate apron**, and left curve of **matte terracotta cup**. Customer hand enters from lower-right so it never blocks key light. | `ENV-01`, `LGT-01`, `CHR-01`, `WRD-01`, `PRP-01` | **Start (`KF-04`):** Barista behind counter with exact same cup & fill level as `KF-03E`. **End (`KF-04E`):** Cup cleanly meets customer hand; gentle 1 s hold. | **Risk:** Cup changes size/finish, apron changes hue, or second face/outfit appears. **Fix:** Crop customer to hand/wrist/lower-right edge only; match `PRP-01` directly to `KF-03E`. |

---

## 5. Copy-Paste Locked Prompt Anchors & Negative Constraints

Reuse these exact strings verbatim across **every still-frame and video prompt** (only change the shot action line) so wording drift never causes visual drift:

### Shared Locked Style & Continuity Block
> `Vertical 9:16 realistic photography aesthetic, calm quiet morning coffee shop atmosphere, uncluttered matte interior with no text or signage. Natural morning window light entering strictly from screen left throughout, casting soft warm highlights along left edges and gentle shadows toward screen right. One consistent barista wearing a matte muted blue-gray slate apron (exact same fabric, bib, and strap style) over [INSERT APPROVED TOP]. Minimal locked-off camera, natural depth of field, single gentle unhurried action.`

### Locked Prop Tokens (Include Only Where Scheduled)
- **Shot 2 only (`PRP-02`):** `brass grinder with warm [INSERT APPROVED FINISH] brass body matching exact reference silhouette`
- **Shots 3 & 4 only (`PRP-01`):** `unglazed matte terracotta cup with compact cortado proportions and uniform earthy matte finish matching exact reference`

### Mandatory Negative Constraint Block (Apply to All 4 Shots)
> `No brand names, no logos, no labels, no readable text, no signage, no decals, no menu boards, no prices or currency. No extra unapproved coffee machines, brewing tools, scales, thermometers, extra cups, saucers, napkins, spoons, glassware, or secondary props. Do not shift apron color away from matte slate (no black, charcoal, navy, denim, brown, olive, or tan). Do not flip or move the window light to screen right; no overhead fluorescent or evening/sunset lighting. No full body spin-arounds, no camera axis flips, no rapid pans or cuts, no extra people or customer faces, no distorted hands or extra fingers, no sudden cup size/finish changes.`

---

## 6. Pre-Generation Sign-Off Checklist (Hard Stop Gate)

Check every box before generating any video clip:

- [ ] **All `[TBD]` owner decisions** in Section 1 are filled in and approved (barista look, under-apron top, surfaces, door, brass grinder reference, pouring-vessel handling, Shot 4 customer hand, post-only text plan).
- [ ] **Zero invented elements:** No brand names, logos, prices, menus, text, or unapproved equipment appear anywhere in the Master Anchor Pack or `KF-01`–`KF-04`.
- [ ] **Side-by-side 4-frame audit passed:** `KF-01`, `KF-02`, `KF-03`, and `KF-04` placed side by side on one canvas confirm:
  - [ ] Exact same **barista** identity & hands (`CHR-01`)
  - [ ] Exact same **slate apron** color, texture, bib, and straps (`WRD-01`)
  - [ ] **Morning window light enters from screen left** in all 4 frames, with shadows falling screen right (`LGT-01`)
  - [ ] **Brass grinder** appears only in `KF-02` and matches `PRP-02` exactly
  - [ ] **Matte terracotta cup** matches identically between `KF-03` / `KF-03E` and `KF-04` (`PRP-01`)
- [ ] **Vertical 9:16 safe zones verified:** Primary action stays within the central vertical band, clear of extreme top, bottom, and right-rail edges.
- [ ] **Exact shot sequence & runtime confirmed:** Opening the shop (`0:00–0:05`) → Grinding beans (`0:05–0:10`) → Pouring a cortado (`0:10–0:15`) → Handing the cup across the counter (`0:15–0:20`) = **20 seconds total**.
- [ ] **Canary generation order locked:** Generate **Shot 3 first**, verify cup/pour/light stability, then generate Shots 1, 2, and 4 once.

**Approved By:** `_________________________` &nbsp;&nbsp; **Date:** `_________________________`

---

### Ready Next Step
Share your choices for the `[TBD]` rows (or confirm you want the zero-risk defaults), and I can convert this locked sheet into the **exact copy-paste still-frame prompts (`KF-01` to `KF-04`) and 4 image-to-video motion prompts** ready for your generation pass.
