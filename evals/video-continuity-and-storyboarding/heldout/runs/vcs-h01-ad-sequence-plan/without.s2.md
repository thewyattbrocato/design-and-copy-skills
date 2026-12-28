Below is your **preproduction plan** and **locked visual reference sheet** built strictly from your fact sheet—no invented brand names, prices, or unapproved equipment. Unspecified visual choices (such as under-apron clothing, cup handle, or how the cortado pour is framed) are explicitly flagged as **`[DECIDE BEFORE GENERATING]`** so the AI does not invent them or let them drift between shots.

---

## 1. Source-of-Truth Fact Sheet

| Element | Locked Requirement |
| --- | --- |
| Format & length | Vertical video (`9:16`), **20 seconds total across 4 shots** (`4 × 5s`) |
| Lighting | **Morning window light from screen left throughout** all 4 shots |
| Wardrobe | Barista wearing a **slate apron** |
| Hero props | **Matte terracotta cup**, **brass grinder** |
| Story sequence | 1) Opening the shop → 2) Grinding beans → 3) Pouring a cortado → 4) Handing the cup across the counter |
| Budget rule | **No re-rolls for outfit or lighting drift** — lock consistency in stills before generating video |
| Strict exclusions | No invented brand names, logos, signage, menu prices, or extra unapproved equipment |

---

## 2. Preproduction Plan (Still-First, Zero-Drift Workflow)

To protect the budget, **do not use text-to-video directly**. Generate and approve cheap/fast **still images first**, and only convert approved stills into video using **image-to-video** (plus end-frame locking if your tool supports it).

### Phase 1 — Resolve Open Visual Decisions (Gate 0)
Sign off on the undecided details in **Section 5** before generating any asset. Leave zero room for the model to guess garments, prop geometry, or pouring vessels.

### Phase 2 — Build & Lock the Master Reference Pack (Stills Only)
Generate and approve one clean reference still for each recurring visual anchor, all lit from **screen left** with morning daylight:
1. **Barista + slate apron sheet** — front 3/4 view + close-up of hands/forearms wearing the exact locked under-layer and slate apron (zero watches, rings, or logos).
2. **Matte terracotta cup sheet** — eye-level and slightly overhead views showing exact clay shade, matte texture, rim thickness, and proportion in the barista’s hand.
3. **Brass grinder sheet** — 3/4 counter view showing silhouette, warm brass patina, and highlight falloff on the **screen-left edge**.
4. **Empty counter & light plate** — the bare counter with the screen-left window glow and shadows falling exclusively to **screen right**, with no extra equipment, signage, or price boards.

### Phase 3 — Assemble & Approve the 4-Shot Contact Sheet (Gate 1)
Using the locked reference pack, generate the **4 start frames** (and optional end frames for Shots 3 and 4). Place all 4 side by side in a single contact sheet and run the **Section 6 QA checklist**. Only move to video once all 4 stills look like frames from the same real camera roll.

### Phase 4 — Generate Video One Clip at a Time (Gate 2)
- **Clip duration:** Generate **5-second clips** matching the exact 20-second timeline (`4 × 5s = 20s`).
- **Generation order (protect credits):**
  1. Generate **Shot 3 (pouring a cortado)** first — flowing liquid is the highest-risk motion for artifacts and lighting flicker. Verify settings, color temperature, and prompt adherence on that single output before spending attempts on the remaining 3 shots.
  2. Generate **Shot 1 (opening the shop)** next to confirm full-body/mid-shot wardrobe lock.
  3. Generate **Shot 2 (grinding beans)** using the exact same prompt spine.
  4. Generate **Shot 4 (handing the cup across the counter)** last so cup proportion and barista apron/sleeves visually match Shots 1–3.
- **Hard stop rule:** Inspect each finished clip against the contact sheet immediately before triggering the next generation.

### Phase 5 — Edit & Salvage Rules (Avoid Re-Rolling)
Handle minor imperfections in post-production instead of regenerating video:
- **Slight warmth/exposure shift:** Match white balance and contrast across the 4 clips in your editor.
- **Small edge flicker or stray artifact at frame border:** Apply a gentle `102%–105%` punch-in crop within the `9:16` canvas.
- **Wobbly start/end frames:** Trim up to `0.2–0.4s` off the weak edge and bridge the exact 20.0s runtime with a subtle hold on the cleanest frame (or slight slow-motion of `92%–96%`).
- **Audio artifacts:** Mute native AI video audio and lay in clean room tone, door click, grinding sound, pour sound, and counter slide in post.
- **Text/captions:** Add any text overlays in post — never bake text into AI generations.
- **Only re-roll if** light direction flips to screen right, the apron shifts away from slate, the cup loses its matte terracotta look, or the brass grinder morphs/gains invented parts.

---

## 3. Locked Visual Reference Sheet (Approve Before Generating)

### A. Global Format, Camera & Axis Rules
- **Aspect ratio:** `9:16` vertical.
- **Visual feel:** Naturalistic, grounded, lived-in small-shop documentary realism; natural skin and matte surfaces; subtle soft grain; zero hyper-glossy CGI look.
- **180-degree lighting axis lock:** Keep the camera on the **same side of the counter/light plane** for all 4 shots so the window stays off-camera or along **screen left** every time. **Never cut to a reverse angle** behind the counter looking toward the window (that flips key light to screen right and forces drift).
- **Camera motion budget:** Locked-off tripod-style frame **or** ultra-slow forward drift only. No whip-pans, orbits, handheld shake, zooms, or focus sweeps that reveal unanchored room walls.

### B. Lighting Lock
- **Key light:** Soft, directional **morning window light entering from screen left** in every shot.
- **Highlight side:** Left edges of the barista, slate apron folds, brass grinder body, matte terracotta cup rim, and pouring stream.
- **Shadow fall:** Gentle, natural shadows stretching consistently toward **screen right** on the counter and wall.
- **Color feel:** Warm golden-morning highlights balanced with soft cool-neutral fill in the screen-right shadows (no midday overhead glare, no artificial colored lights).
- **Exposure:** Hold consistent mid-morning brightness across all 4 shots — do not swing from dim dawn in Shot 1 to harsh afternoon sun in Shot 4.

### C. Barista & Wardrobe Lock
- **Primary garment (Fact Sheet):** **Slate apron** — muted cool blue-gray matte woven fabric (no glossy sheen, no leather accents, no embroidered logo, no brand patch, no bright contrast stitching).
- **Under-layer `[DECIDE BEFORE GENERATING]`:** Must be locked to one plain, solid, logo-free top with identical sleeve length across all 4 shots (recommended: plain neutral sleeve rolled consistently to mid-forearm so close-up hands match wide framing).
- **Face/head visibility `[DECIDE BEFORE GENERATING]`:** Decide whether the barista’s face is shown (higher drift risk — requires a locked face reference and minimal head turns) or framed from chin/chest down throughout all 4 shots (lowest re-roll risk).
- **Hands & drift-prone extras:** No rings, bracelets, watches, nail polish changes, or loose hair shifting across shots. Same skin tone and sleeve cuff position in Shots 1–4.

### D. Hero Prop Locks
| Prop | Locked Visual Spec | Drift Checks |
| --- | --- | --- |
| **Matte terracotta cup** | Unglazed warm clay-terracotta exterior, **strictly matte** (no glossy ceramic sheen), compact cortado size proportional to one hand, clean unbranded surface. **`[DECIDE]`** handle vs. handleless & interior rim color. | Do not let it turn glossy, oversized, beige/red, or gain printed text/patterns between Shots 3 and 4. |
| **Brass grinder** | Warm brushed/lightly patinated **brass** finish with clear screen-left specular highlight and darker bronze shadow on screen right. Unbranded, zero digital screens or logos. **`[DECIDE]`** exact silhouette/style before locking reference still. | Do not let it drift to silver/chrome/black, flip reflections to screen right, or sprout invented dials or brand badges. |

### E. Environment Lock (Minimal & Unbranded)
- **Counter:** Single continuous surface tone/texture across Shots 2, 3, and 4 **`[DECIDE]`** (plain natural wood *or* matte neutral stone — keep uncluttered).
- **Background:** Softly out-of-focus plain neutral wall in soft screen-right shadow.
- **Zero-clutter ban:** No menu boards, no price tags, no chalkboards, no signage text, no brand stickers, no extra machines or accessories sitting behind the counter.

### F. Global Prompt Spine (Paste Verbatim Into Every Still & Video Prompt)
> `Vertical 9:16 naturalistic coffee shop footage, soft directional morning window light entering from screen left throughout, highlights on left edges and soft shadows falling toward screen right, consistent cool-warm morning color balance, muted uncluttered unbranded interior, barista wearing a matte slate woven apron with no logos or text, matching plain sleeve cuff and unjeweled hands, grounded real-world textures, locked steady camera, zero camera whips or angle flips.`

### G. Global Negative / Do-Not-Include Block (Paste Verbatim)
> `No brand names, no logos, no lettering, no signage, no menu boards, no prices, no receipts, no price tags, no unapproved extra equipment, no light coming from screen right, no reversed shadows, no glossy cup finish, no silver or black grinder, no apron color change, no watches or rings, no outfit change, no fast pans, no abrupt zooms, no morphed hands or props, no baked-in text overlays.`

---

## 4. Shot Breakdown (20 Seconds Total: 4 × 5s)

| Shot | Timecode | Duration | Action | Framing & Angle | Visible Anchors | Motion Limit |
| --- | --- | --- | --- | --- | --- | --- |
| **1** | `0:00–0:05` | `5s` | Opening the shop | Medium shot from inside/same light-axis side looking slightly toward unbranded door; window light pours in from **screen left** | Barista in **slate apron**, locked under-layer/sleeves, screen-left light beam | Barista opens the door smoothly and steps gently inward; steady camera |
| **2** | `0:05–0:10` | `5s` | Grinding beans | Tight medium close-up at counter height; **brass grinder** slightly left of center, soft shadow stretching **screen right** | **Brass grinder**, coffee beans, barista's matching hand/sleeve + edge of **slate apron** | Controlled grinding motion + subtle bean movement; locked camera |
| **3** | `0:10–0:15` | `5s` | Pouring a cortado | Tight close-up at slight high 3/4 angle on the **matte terracotta cup** centered on the counter | **Matte terracotta cup**, cortado pour liquid, edge of **slate apron**/matching sleeve, **screen-left** rim light on cup and stream | Smooth steady pour filling cup to cortado level (no spill/overflow); locked camera. *Keep pouring vessel cropped at top edge unless explicitly approved in Section 5* |
| **4** | `0:15–0:20` | `5s` | Handing the cup across the counter | Medium / counter-level shot along the same axis; barista in **slate apron** behind counter sliding/passing the cup toward **screen right / viewer** | Barista torso in **slate apron**, matching sleeves/hands, **matte terracotta cup**, **screen-left** light | One slow, calm handoff motion ending on a `0.5–1.0s` held beat for clean ending |

### Cut & Continuity Bridges (Between Shots)
- **Shot 1 → Shot 2:** Carry forward the exact morning brightness, shadow direction (left → right), and slate apron tone from the door opening straight into the brass grinder close-up.
- **Shot 2 → Shot 3:** Keep the **same counter surface**, camera height feel, and screen-left highlight edge. The warm brass hue transitions cleanly into the warm clay hue of the matte terracotta cup.
- **Shot 3 → Shot 4:** Match the exact cup fill level, matte clay finish, and barista sleeve/hand tone. The hand that steadied/poured near the cup in Shot 3 becomes the same hand guiding the cup across the counter in Shot 4.

---

## 5. Open Decisions to Approve Before Generating (Gate 0)

Please confirm each item below so nothing is left for the AI to guess:

- [ ] **Barista framing:** Face visible (requires locked face reference + minimal turns) **or** shoulders/chin-down only (lower drift risk)?
- [ ] **Under-apron top & sleeve length:** Solid neutral color and exact sleeve stop (e.g., short sleeve, rolled to mid-forearm, or full wrist)?
- [ ] **Barista hands/appearance anchor:** Locked skin tone, nail appearance, and confirmation of zero jewelry/watch?
- [ ] **Matte terracotta cup geometry:** Handleless tumbler **or** handled cup? Same terracotta clay inside or neutral matte interior?
- [ ] **Brass grinder silhouette:** Confirm the exact unbranded visual shape/style from your master reference still (before generating Shot 2).
- [ ] **Shot 3 pouring source:** Crop the pouring vessel just out of frame at the top edge (zero extra equipment shown) **or** approve a specific plain vessel to appear?
- [ ] **Counter & wall finish:** Plain wood **or** matte neutral stone counter? Plain muted wall tone behind the barista?
- [ ] **Shot 4 handoff target:** Handing directly toward the camera/viewer **or** into an unbranded customer hand entering from screen right?
- [ ] **Audio & overlay plan:** Confirm clips will be generated muted (or audio stripped in post) with sound design and any final text added afterward.

---

## 6. Side-by-Side Still Contact Sheet Checklist (Gate 1 — Approve Before Video)

Lay out the 4 generated start frames side by side before spending **any** video generation credit. Every box must pass:

- [ ] **Light direction:** Key light clearly hits from **screen left** in all 4 frames; every shadow falls toward **screen right**.
- [ ] **Light temperature/exposure:** Same morning mood across Shots 1–4 (no frame looks noticeably cooler, warmer, darker, or harsher).
- [ ] **Slate apron match:** Exact same muted slate tone, matte fabric feel, and strap layout wherever visible (Shots 1–4).
- [ ] **Sleeve/hand match:** Same under-layer color, cuff position, skin tone, and zero added rings/watches across all 4 frames.
- [ ] **Cup match (Shots 3 & 4):** Identical matte terracotta hue, unglazed texture, rim thickness, handle choice, and scale relative to the barista’s hand.
- [ ] **Grinder match (Shot 2):** Strictly brass finish, unbranded, no screen or added dials, reflection on screen-left edge only.
- [ ] **Counter & background match (Shots 2–4):** Same counter surface texture/color and uncluttered background wall.
- [ ] **Zero forbidden details:** No brand names, logos, signage, menu text, prices, or unapproved equipment anywhere in any frame.
- [ ] **Motion-safe framing:** Start frames leave clean breathing room for the single planned action inside `9:16` without requiring camera whips or awkward cropping.
