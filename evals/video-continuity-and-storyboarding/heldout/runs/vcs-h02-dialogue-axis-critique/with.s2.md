### What already works
- **Clip length and pacing:** Five 4-second single-beat clips sit cleanly in the 3–5s stability window.
- **Panel 1 → Panel 2 cut:** Holds the 180-degree line (`A` left looking right; `B` right foreground shoulder looking left) with a decisive shot-size step from Wide to Medium OTS.

---

### Every visual break when these 5 clips are cut together (ranked by impact)

1. **Prop teleportation and ownership break (Panel 4 → Panel 5 — blocking)**
   - **Clipboard jumps owners:** `B` holds the clipboard in Panel 4; `A` gestures with it in Panel 5 with no handoff, cutaway, or elapsed-time cue. It also appears unannounced in Panel 4 without being established in Panel 1.
   - **Mug pops into existence:** The ceramic coffee mug appears in `A`'s left hand for the first time in Panel 5, absent from Panels 1–4.

2. **180-degree axis flip *and* broken eyeline (Panel 2 → Panel 3 — blocking)**
   - **Unmotivated line cross:** Moving to the opposite side of the bench without a neutral head-on shot, cutaway, or visible camera move crosses the 180-degree line, flipping `A` to screen right and reversing background walls, fixtures, and light direction on `A`'s face.
   - **Reversed eyeline:** Even on the opposite side of the bench, `B` would now sit on screen left—so `A` would need to look **left**. Because Panel 3 keeps `A` on screen right *still* looking toward the right edge, `A` stares away from `B` into empty space.
   - **Redundant coverage:** Cutting from a Medium OTS on `A` (Panel 2) to another Medium on `A` (Panel 3) repeats subject and shot size without a meaningful step closer or a reverse to `B`.

3. **Accidental jump cut and unanchored side of bench (Panel 3 → Panel 4 — blocking)**
   - **30-degree rule violation:** "Shifts 15 degrees slightly closer" is below the ~30° threshold and lacks a decisive shot-size change, so it reads as a twitchy jump cut.
   - **Missing axis/eyeline on `B`:** Panel 4 never states where `B` sits in frame or looks. Following Panel 3 on the opposite side of the bench, a 15° nudge keeps the camera stranded on the wrong side of the line, flipping `B` to screen left.

4. **Missing AI-generation locks and hand-risk exposure (all panels — high retry risk)**
   - **No verbatim anchors or fixed plates:** Generic labels ("Coworker A", "lab bench", "clipboard", "ceramic coffee mug") let faces, outfits, props, bench layout, and fixtures drift between calls because the generator carries no memory across clips.
   - **No locked lighting direction/color temp:** Moving across the bench in Panel 3 and cutting tight in Panel 5 will invert shadows and shift white balance unless locked to derived camera plates from one approved master wide.
   - **No declared chaining mode:** Running blind `last-frame` chaining across hard angle cuts (like `B` MCU → `A` hands CU) will morph subjects; each cut here needs `independent` generation anchored to approved stills.
   - **High-risk dual-prop close-up (Panel 5):** Tight moving hands holding two rigid objects (mug + clipboard) are prone to swapped left/right hands, fused fingers, warped handles, and garbled clipboard text unless screen side (viewer foreground/background) is explicitly specified.
   - **Missing state tracking and audio bridge:** No `Out state -> In state` handoffs or dialogue/Foley overlap (e.g., clipboard slide, mug clink) to hide slight timing seams across cuts.

---

### Concrete fix for each panel (all 5 clips kept at 4s)

*Assumed default: camera stays on one **master side** of the bench throughout (`A` screen left facing right; `B` screen right facing left). Replace bracketed placeholders with your chosen exact details and paste your locked subject, wardrobe, prop, room, and palette blocks **verbatim** into every prompt.*

| Panel | Fixed framing & camera | Action (single beat) | Chaining | Out state → In state |
|---|---|---|---|---|
| **1 (4s)** | **Wide master plate** on front/master side of `[bench material]` lab bench. Static tripod. `[key light side + color temp]` locked. | `A` (screen left, facing right) and `B` (screen right, facing left) argue across the bench. Establishes room landmarks, both props, and bench geometry. | `independent` (master plate still) | **Out:** `A` holds `[mug color/finish]` mug in left hand, right hand empty; `B` holds `[clipboard material]` clipboard. |
| **2 (4s)** | **Medium OTS**, master side behind `B`'s right shoulder (foreground right, soft focus); `A` on **screen left, facing right**. Static. | `A` delivers her line sharply toward `B` (screen right), keeping the mug low in her left hand. | `independent` (derived plate + anchors) | **In/Out:** `A` mug in left hand, right hand open; `B` clipboard stays in `B`'s hands. |
| **3 (4s)** | **Clean Medium Close-Up on `A`** (no `B` shoulder), shifted **≥35° closer toward the bench front** on the **same master side**. `A` stays **screen left, looking right**. Static. | `A` leans in slightly to press her point, eyes locked right on `B`. Same key-light side on `A`'s face as Panels 1–2. | `independent` (derived plate + anchors) | **In/Out:** `A` mug in left hand (lower frame/edge), right hand empty; `B` off-screen right with clipboard. |
| **4 (4s)** | **Reverse Medium Close-Up on `B`**, master side angled back past `A` (≥35° off Panel 1's angle on `B`; opposing angle to Panel 3). `B` on **screen right, looking left**. Static. | `B` argues briefly, then shoves/extends the clipboard **across the bench toward screen left**, ending **mid-extension** at the tail of the clip. | `independent` (derived plate + anchors) | **In:** `B` holds clipboard. **Out:** clipboard mid-motion exiting screen left toward `A`. |
| **5 (4s)** | **Tight Close-Up** on `A`'s hands from the **master side (three-quarter profile)** across the bench edge. Static. | **Cut-on-action:** clipboard enters from **screen right** into `A`'s **foreground right hand** (catching the pass moving right-to-left) and settles into one short firm gesture; `A`'s **background left hand** holds the mug visibly on/just above the bench behind it. | `independent` (approved start/end keyframes; do **not** `last-frame` chain from Panel 4) | **In:** clipboard arriving from screen right, mug in `A`'s left hand. **Out:** `A` holds mug (left) and clipboard (right). |

*Why the Panel 5 angle matters:* Shooting Panel 5 in three-quarter profile from the master side keeps `A`'s **right arm** in the foreground (matching the right-to-left pass from `B`) and `A`'s **left arm** (mug) slightly behind/above so the arms do not cross or swap viewer sides. Add a ~0.25–0.5s audio/Foley bridge (clipboard paper snap or slap) across the Panel 4 → 5 cut to sell the handoff. *(Simpler alternative if the story does not require transferring the clipboard: keep it in `B`'s hands, remove the shove from Panel 4, and have Panel 5 show `A` gripping the mug in her left hand while gesturing with an empty right hand.)*

---

### Before you generate
- **Missing details to lock verbatim first:** target aspect ratio, `[bench/wall materials]`, `[key light side + color temp]`, character/wardrobe blocks for `A` and `B`, `[mug color/finish]`, `[clipboard material + blank/paper orientation]`, and exact palette anchors (3–5 colors).
- **Gate & two-strike rule:** approve all 5 clean room plates and start stills side by side before spending video credits, then run a draft pilot on **Panel 5** (and Panel 4's extension) first. If Panel 5 warps hands or props twice, stop re-rolling and simplify to a settled insert (mug + clipboard resting on the bench, `A`'s right hand tapping the clipboard) instead of a mid-air catch.
