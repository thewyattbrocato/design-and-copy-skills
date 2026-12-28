Below is your ready-to-approve **Preproduction Plan** and **Locked Visual Reference Sheet** built strictly from your fact sheet. Nothing outside the fact sheet is assumed as final—every visual detail not specified in your brief is flagged **`[CONFIRM BEFORE LOCK]`** so you make one deliberate decision now rather than paying for drift and re-rolls later.

> **Fact-Sheet Scope Guardrail:** This plan adds **no** brand names, **no** prices, and **no** extra equipment beyond the listed shop entrance/counter context, morning window light, slate apron, brass grinder, coffee beans, cortado, and matte terracotta cup.

---

# Part 1: Preproduction Plan (Zero-Drift, Still-First Workflow)

## 1. Production Specs & Master Timeline
- **Format:** Vertical `9:16` video
- **Total Runtime:** **20 seconds exact** across **4 shots** (`5.0s` each)
- **Consistency Rule:** Use the **same** image generator, **same** image-to-video tool, **same** resolution, **same** frame rate, and **same** aspect ratio preset across all 4 clips so grain, sharpness, and motion character match.
- **Audio Approach:** **`[CONFIRM BEFORE LOCK]`** — Recommended: generate all 4 clips **silent** with **no spoken dialogue** (avoids lip-sync drift and wasted re-rolls). Add any gentle room sound or music separately during editing.
- **Text & Branding:** Generate **zero** on-screen text, window lettering, apron embroidery, or cup logos inside the AI tools. Add your shop name or end-card manually during editing if desired.

| Shot | Timecode | Duration | Beat | Camera Framing | Primary Elements in Frame | Single Allowed Action |
|---|---|---|---|---|---|---|
| **1** | `00:00–00:05` | 5.0 s | Opening the shop | Vertical medium shot (waist-up), static camera | Barista, **slate apron**, unlettered entrance door/window, morning window light from **screen left** | Barista calmly opens the entrance door inward/outward, welcoming morning light into the room |
| **2** | `00:05–00:10` | 5.0 s | Grinding beans | Vertical medium close-up (counter height), static camera | **Brass grinder**, whole coffee beans, barista's hands/lower torso in **slate apron** (face cropped out or softly blurred) | Steady, calm grinding motion on the brass grinder |
| **3** | `00:10–00:15` | 5.0 s | Pouring a cortado | Vertical tight close-up (3/4 counter angle), static camera | **Matte terracotta cup** (stationary), cortado pour, faint soft blur of **slate apron** behind | Slow, continuous pour fills the matte terracotta cup; gentle steam drifts slightly right |
| **4** | `00:15–00:20` | 5.0 s | Handing the cup across the counter | Vertical medium / medium-close counter shot, static camera | Barista in **slate apron**, **matte terracotta cup** with finished cortado, counter edge, receiving hand | Barista slides/places the cup forward across the counter; customer hand enters cleanly to take it; brief `~1 s` hold on final frame |

*Pacing note:* If a generator outputs slightly longer clips, trim cleanly inside editing so the final edit totals **exactly 20.0 seconds** (`5.0s` per shot, or adjust `±0.5s` between Shots 2 and 3 only if trimming around an end-of-clip flaw).

---

## 2. Gated Approval Workflow (Do Not Skip Gates)

Generate **zero video clips** until Gates 1–3 are signed off. Fixing drift in static images is far less costly than re-rolling video clips.

```text
Gate 1: Approve Reference Sheet & [CONFIRM BEFORE LOCK] slots
   ↓
Gate 2: Generate & lock 4 Master Reference Stills (Anchors A–D)
   ↓
Gate 3: Build 4-Shot Start Keyframes (+ Shot 3 End Keyframe) & pass Contact-Sheet Check
   ↓
Gate 4: Pilot ONE video clip first (Shot 4 — highest continuity risk)
   ↓
Gate 5: Generate Shots 1, 2, 3 via Image-to-Video ONLY (never text-to-video)
   ↓
Gate 6: Single-Pass Edit, Continuity Rescue & Final 20s Export
```

### Gate Details
1. **Gate 1 — Lock the Paper Sheet:** Fill every `[CONFIRM BEFORE LOCK]` decision in Part 2 before writing any generation prompt.
2. **Gate 2 — Master Reference Anchor Pack (Stills Only):** Generate and approve four standalone reference images before composing shots:
   - **Anchor A — Barista & Slate Apron:** Front and 3/4 waist-up views under soft screen-left morning light. Locks face (if shown in Shot 1/4), hair, skin tone, under-apron top, exact slate apron color/fabric/straps/tie/pockets, and bare hands (no rings/watches unless locked).
   - **Anchor B — Matte Terracotta Cup:** Side 3/4 and high 3/4 views, empty and holding a finished cortado. Locks exact size, silhouette, rim thickness, matte glaze texture, and interior tone.
   - **Anchor C — Brass Grinder:** 3/4 counter-height view under screen-left morning light. Locks exact silhouette, operating mechanism, brass tone/finish, and completely blank unbranded exterior.
   - **Anchor D — Shop Environment & Light Map:** Minimal, unbranded counter and front entrance/window with **morning window light entering from screen left** and soft shadows falling toward **screen right**. Contains no unapproved background equipment.
3. **Gate 3 — Shot Keyframes + Side-by-Side Contact Sheet:** Compose the exact **Start Keyframe** for Shots 1, 2, 3, and 4 using Anchors A–D as direct visual references. Also compose an **End Keyframe for Shot 3** showing the full finished cortado in the matte terracotta cup so it directly matches the **Start Keyframe of Shot 4**. Place all 5 images side-by-side on one screen and audit lighting direction, slate tone, terracotta tone, brass tone, counter finish, and zero extra objects. *Do not move to video until all 5 stills look like frames from the same continuous morning.*
4. **Gate 4 — Single Pilot Clip (Shot 4 First):** Generate **Shot 4** first, because it combines the most continuity elements at once (barista, slate apron, matte terracotta cup, finished cortado, counter, screen-left light, and hand-off). Review it against the Pass/Fail Checklist below before spending generations on Shots 1–3.
5. **Gate 5 — Remaining Video Clips (Image-to-Video Only):**
   - Anchor every clip to its approved Start Keyframe (and use Shot 3's End Keyframe if your tool supports start-and-end frame anchoring).
   - **Never** generate from text alone.
   - Paste the **exact verbatim locked descriptor blocks** from Part 2 into every prompt—never paraphrase adjectives across shots.
   - Keep camera motion **locked/static** and **one slow physical action** per clip to prevent background morphing, reflection flicker, and clothing drift.
6. **Gate 6 — Edit & Rescue Before Ever Re-rolling:** Apply these no-cost fixes before considering a re-roll:
   - **Trim drift tails:** If minor morphing appears in the final `0.5–1.0s`, trim it off and absorb `0.5s` on a clean adjacent shot (keeping 20s total).
   - **Match color/exposure:** Subtle exposure, contrast, or warmth tweaks in the editor can align two clips whose daylight shifted slightly.
   - **Micro-crop edge glitches:** Zoom slightly (`5–8%`) if an artifact appears only along the frame edge.
   - **Never horizontally flip a clip:** Mirroring instantly breaks the rule that morning window light comes from **screen left** and swaps apron asymmetry and handedness.

---

## 3. Built-In Drift Prevention Rules

| Common Drift Failure | How This Plan Prevents It |
|---|---|
| Barista's face changes between shots | Only show face clearly in **Shot 1** and **Shot 4** (both anchored to Anchor A). Crop face out or keep it softly blurred in **Shot 2** and **Shot 3**. |
| Slate apron shade, strap style, or shirt changes | Lock apron + under-apron top in Anchor A, show the apron in every shot, and reuse the exact verbatim wardrobe token block. |
| Lighting flips side or warms up mid-video | Hard-lock **screen-left morning window light** in all 4 keyframes, forbid dramatic shadows/overhead glow, and ban horizontal flips in editing. |
| Extra unapproved equipment or signage appears | Keep tight framings, minimal empty backgrounds, blank glass/surfaces, and include explicit negative constraints in every prompt. |
| Fingers fuse or cup morphs during hand-off (Shot 4) | Stage a **place-and-slide release** rather than two hands simultaneously gripping a small cup; barista keeps the lit left side of the cup unblocked by their arm. |
| AI invents garbled labels, badges, or text | Specify unbranded, blank surfaces on glass, apron, brass grinder, and matte terracotta cup. |
| Pouring shot exposes unapproved machinery | Frame **Shot 3** tightly on the matte terracotta cup and keep the pouring source minimal/cropped at the upper-right edge. |

---

## 4. Video QC Pass / Fail Checklist (Gate 4 & Gate 5)

Accept a clip immediately if **all** Pass items hold. **Only** re-roll when a Hard Fail cannot be solved by trimming or light color-matching.

**Pass (Accept & Move On)**
- [ ] Morning window light clearly enters from **screen left**; highlights sit on left-facing surfaces, soft shadows fall to **screen right**.
- [ ] Slate apron hue, fabric matte finish, and strap placement match Anchor A.
- [ ] Under-apron shirt matches Anchor A with no sudden collar, sleeve, or color change.
- [ ] Brass grinder (Shot 2) and matte terracotta cup (Shots 3–4) keep consistent shape, matte/brass finish, and unbranded surfaces.
- [ ] No invented equipment, signage, logos, or garbled text distract in the frame.
- [ ] Motion stays physically plausible during the usable `5.0s` (or trimmable cleanly within the 20s edit).

**Hard Fail (Only Valid Reasons to Re-roll)**
- Light source flips to screen right, top-down, or flat evening darkness.
- Apron turns blue-gray/black/green, disappears, or morphs straps mid-clip.
- Cup switches from matte terracotta to glossy, white, oversized, or changes handle state between Shots 3 and 4.
- Brass grinder morphs mechanism or turns chrome/plastic mid-clip.
- Severe hand/finger fusion or impossible liquid behavior dominates the middle of the clip and cannot be trimmed out.

---

# Part 2: Locked Visual Reference Sheet

> **Status:** `DRAFT — AWAITING OWNER APPROVAL`
> Fill every **`[CONFIRM BEFORE LOCK]`** cell before generating Anchor Stills.

## 1. Confirmed Fact-Sheet Locks (Non-Negotiable)

| Lock ID | Element | Locked Value (Verbatim) |
|---|---|---|
| **F-01** | Runtime & Shot Count | `20 seconds total, 4 shots (5.0 s each), vertical 9:16` |
| **F-02** | Shot Sequence | `1) Opening the shop → 2) Grinding beans → 3) Pouring a cortado → 4) Handing the cup across the counter` |
| **F-03** | Light Direction | `Morning window light coming from screen left throughout all 4 shots` |
| **F-04** | Barista Wardrobe Anchor | `Slate apron` |
| **F-05** | Hero Prop 1 | `Matte terracotta cup` |
| **F-06** | Hero Prop 2 | `Brass grinder` |
| **F-07** | Exclusion Rule | `No invented brand names, prices, logos, signage, or extra equipment` |

---

## 2. Decisions Required Before Generation (`[CONFIRM BEFORE LOCK]`)

Complete these 8 quick selections so the visual anchors leave zero guesswork for the generator:

| ID | Decision Slot | Options / Guidance | Approved Choice |
|---|---|---|---|
| **D-01** | **Barista identity & hands** | Specify concise consistent description (presentation, approximate age band, hair pulled back/short, skin tone, clean bare hands, no rings/nail polish/watch recommended) | `[CONFIRM BEFORE LOCK]` |
| **D-02** | **Under-apron top** | One plain solid, matte, logo-free top worn beneath the slate apron (e.g., muted off-white vs. charcoal vs. warm cream; long-sleeve rolled to forearm vs. short-sleeve) | `[CONFIRM BEFORE LOCK]` |
| **D-03** | **Slate apron construction** | Neck-loop vs. cross-back straps; matte woven fabric; exact slate tone (mid slate gray-blue, matte); plain front vs. one stitched waist pocket; tie visible at back/side | `[CONFIRM BEFORE LOCK]` |
| **D-04** | **Brass grinder mechanism & finish** | **Manual hand-crank vs. countertop powered** (critical—do not let AI guess), plus **brushed/aged satin brass vs. bright polished brass** (satin/aged reduces specular flicker) | `[CONFIRM BEFORE LOCK]` |
| **D-05** | **Matte terracotta cup form** | **Handleless compact tumbler vs. handled cup**; compact cortado proportion; interior finish (matching terracotta vs. smooth neutral); **no saucer** recommended to cut prop drift | `[CONFIRM BEFORE LOCK]` |
| **D-06** | **Shot 3 pouring source** | Keep **pouring vessel cropped above the upper-right edge** (zero extra equipment shown) OR approve one plain unbranded pouring spout at frame edge | `[CONFIRM BEFORE LOCK]` |
| **D-07** | **Minimal environment palette** | Lock exact matte, unbranded tone/material for **(a) counter surface**, **(b) back wall**, and **(c) entrance door/window frame** (keep neutral and understated so slate, brass, and terracotta lead) | `[CONFIRM BEFORE LOCK]` |
| **D-08** | **Audio & Shot 4 receiver hand** | Confirm **silent generation** (no speech) and **simple receiving hand** in Shot 4 (e.g., neutral bare hand/plain sleeve, no watch/jewelry, entering from foreground-right) | `[CONFIRM BEFORE LOCK]` |

---

## 3. Global Lighting, Camera & Color Lock

- **Key Light:** Soft, directional **morning window light entering from screen left** (`~left 90°–45°` across frame). Soft diffused natural brightness on the left-facing side of the barista, slate apron, brass grinder, and matte terracotta cup.
- **Shadow Side:** Gentle, readable shadows falling strictly toward **screen right**. No hard pitch-black shadows, no sudden moving sunbeams, no warm artificial overhead lamps competing with the daylight.
- **Color Temperature & Mood:** Natural, gently warm early-morning daylight; restrained, calm, earthy palette built around **slate** (apron), **warm brass** (grinder), **matte terracotta** (cup), and the approved neutral counter/wall tones from `D-07`.
- **Camera Behavior:** Natural eye-level/counter-level perspective matching a small shop interior; **static locked camera** in every shot; gentle natural depth of field (never extreme blur that erases shape continuity); zero whip-pans, zero zooms, zero handheld shake, zero dramatic slow-motion ramps.
- **Frame Axis Rule:** Keep the front window strictly to **screen left** relative to the camera in Shots 1–4.

---

## 4. Continuity Matrix (Verify Side-by-Side at Gate 3)

| Continuity Check | Shot 1: Opening | Shot 2: Grinding | Shot 3: Pouring | Shot 4: Hand-Off |
|---|---|---|---|---|
| **Morning window light from screen left** | YES (left highlight / right shadow) | YES (left brass highlight / right shadow) | YES (left terracotta highlight / right shadow) | YES (left barista & cup highlight / right shadow) |
| **Barista in slate apron** | YES (waist-up, face visible) | YES (torso/forearms behind grinder; face cropped/soft) | Soft blur in upper background only | YES (waist-up behind counter, face matches Shot 1) |
| **Under-apron top (D-02)** | Matches Anchor A | Sleeves/cuff match Anchor A | Out of focus / edge only | Matches Anchor A |
| **Brass grinder (D-04)** | Not required in frame (avoid clutter) | **HERO** — crisp focus, blank body | Out of frame (prevents background morph) | Out of frame (prevents background morph) |
| **Matte terracotta cup (D-05)** | Out of frame | Out of frame | **HERO** — fills with cortado, matches End Keyframe | **HERO** — exact cup & finished cortado from Shot 3 end |
| **Counter surface (D-07)** | Soft edge if visible | Locked surface under grinder | Locked surface under cup | Locked surface in foreground for slide/hand-off |
| **Extra equipment / text / logos** | NONE | NONE | NONE | NONE |

---

## 5. Exact Reusable Prompt Token Blocks (Copy Verbatim Into All 4 Prompts)

Once `[CONFIRM BEFORE LOCK]` items are approved, replace each bracketed placeholder **once** and copy the resulting blocks **word-for-word** into every keyframe and video prompt:

```text
[LIGHTING_LOCK]
Soft, diffused natural morning window light entering from screen left throughout,
casting gentle highlights on left-facing surfaces and soft shadows falling toward
screen right. Consistent calm early-morning color temperature. No overhead lamp
glare, no backlighting shift, no moving sunbeams.

[BARISTA_WARDROBE_LOCK]
Same barista [INSERT D-01]. Wearing the same matte slate apron [INSERT D-03]
over the same plain solid unbranded top [INSERT D-02]. Bare hands, no watch,
no rings, no logos, no embroidery.

[BRASS_GRINDER_LOCK]
Single unbranded brass grinder [INSERT D-04], clean blank exterior with no text,
badges, or dials added beyond the locked reference image.

[TERRACOTTA_CUP_LOCK]
Single compact matte terracotta cup [INSERT D-05], unglazed matte texture with
no glossy shine, no logo, no saucer, holding a freshly poured cortado (Shot 3 end
and Shot 4).

[ENVIRONMENT_LOCK]
Minimal, unbranded small coffee shop interior. Countertop [INSERT D-07a], plain
wall [INSERT D-07b], unlettered door/window frame [INSERT D-07c]. Clean, calm,
uncluttered background with no extra equipment.

[STYLE_CAMERA_LOCK]
Vertical 9:16 realistic photography aesthetic, static locked camera, natural
morning depth of field, true-to-life texture, subtle natural motion only.

[NEGATIVE_CONSTRAINTS]
No logos, no brand names, no text, no window lettering, no signs, no menus,
no prices, no extra machines or unapproved tools, no glossy ceramic cup, no
chrome/plastic grinder, no aprons changing color or straps, no light from screen
right, no horizontal flip, no talking, no fast camera movement, no extra fingers.
```

### Shot-Specific Composition Notes (Pair With the Locked Blocks Above)
- **Shot 1 (`00:00–00:05`, Opening):** Camera inside parallel to the entrance wall so morning window light pours from **screen left** to screen right. Barista (`[BARISTA_WARDROBE_LOCK]`) stands right-of-center, reaches calmly left toward the unlettered front door, and opens it slightly to let soft morning air and light settle. Single steady motion; no signage on glass.
- **Shot 2 (`00:05–00:10`, Grinding):** Counter-height medium close-up. `[BRASS_GRINDER_LOCK]` rests slightly off-center on `[ENVIRONMENT_LOCK]` counter so its left side catches crisp morning light from **screen left**. Barista's slate apron and hands operate the locked mechanism (`D-04`) steadily with whole coffee beans; face cropped above frame edge or softly blurred.
- **Shot 3 (`00:10–00:15`, Pouring):** Tight 3/4 counter close-up. `[TERRACOTTA_CUP_LOCK]` sits completely stationary in morning window light from **screen left**, soft blurred slate apron hint behind. Smooth, slow cortado pour enters from upper edge per `D-06` and fills the cup cleanly with faint rising steam drifting gently toward screen right. Lock **End Keyframe** cleanly for Shot 4 match.
- **Shot 4 (`00:15–00:20`, Hand-Off):** Counter-height medium shot matching Shot 1's barista identity and slate apron (`[BARISTA_WARDROBE_LOCK]`). Barista stands behind the counter with `[TERRACOTTA_CUP_LOCK]` filled to the **exact level and surface look of Shot 3's End Keyframe**. Barista calmly slides/places the cup forward without their arm blocking the lit left side; a single simple receiving hand (`D-08`) enters from foreground-right, rests on/lifts the cup cleanly without tangled fingers, and holds for `~1 second`.

---

## 6. Pre-Generation Sign-Off Gate

Generate Anchor Stills **only after** all boxes are checked:

- [ ] Fact-sheet items confirmed: `20s / 4 shots / vertical`, screen-left morning window light, slate apron, matte terracotta cup, brass grinder, exact 4-beat sequence.
- [ ] All 8 `[CONFIRM BEFORE LOCK]` decisions (`D-01` through `D-08`) filled and frozen.
- [ ] Zero brand names, prices, signage, or extra equipment introduced anywhere in prompts or reference images.
- [ ] Still-first workflow accepted: Anchors A–D → 5-image Contact Sheet approval → Pilot Shot 4 → Shots 1–3 → Edit/Rescue pass.
- [ ] Approved by: ______________________ &nbsp;&nbsp; Date: ______________

---

If you want to reply with your quick picks for **`D-01` through `D-08`**, I can fill in the locked token blocks and return the final copy-paste prompts for Anchors A–D and all 4 shots.
