**What works already:** All 5 clips are **4s** (inside the 3–5s single-beat sweet spot, 20s total), **Panel 1 → Panel 2** holds the 180-degree axis with a decisive shot-size change (Wide → Medium OTS), and **Panel 4 → Panel 5** changes shot size and subject decisively (MCU on B → tight CU on A's hands) so framing alone does not jump-cut.

---

### Visual breaks ranked by continuity and AI-generation impact

1. **Missing verbatim bible locks, room plates, and lighting anchor (Panels 1–5 — highest drift risk)**
   - Nothing locks A's or B's appearance, wardrobe/sleeves, bench layout, opposite-wall background, light direction, color temperature, aspect ratio, or prop design. Every AI video call starts blank, so faces, coats, bench surfaces, and lighting will shift on every cut.
   - Panel 5 introduces a detail absent from Panels 1–4 (A uses "her" and wears sleeves/hands that must match Panels 1–3), and Panel 3 exposes the **opposite wall** of the lab—without a reverse plate derived from Panel 1's master plate, the generator will invent a different room and flip shadow direction.

2. **Prop teleport + unestablished props (Cut 4 → 5, plus Cuts 1–3 → 4 & 5 — blocking)**
   - **Clipboard teleport:** B holds the clipboard in Panel 4; A gestures with it in Panel 5 with **no handoff** and no elapsed-time cue. It jumps across the bench between frames.
   - **Unestablished props popping in:** Neither the **clipboard** (first named in Panel 4) nor the **ceramic coffee mug** (first named in Panel 5) appears or is placed in Panels 1–3. Viewers see both appear out of nowhere.
   - **Untracked mutable state:** Mug fill level/steam/handle angle, clipboard paper orientation/clip/text, and which hand holds what are unlocked across clips—AI models routinely reset fill levels, swap handles, or smear clipboard text.

3. **180-degree axis flip, broken eyeline, and redundant A coverage (Cut 2 → 3, cascading to Cut 3 → 4 — blocking)**
   - **Axis flip:** Panel 3 moves to the opposite side of the bench with no neutral bridge (no head-on shot, unoriented cutaway, or visible line-cross). A jumps from **screen left** (Panels 1–2) to **screen right** (Panel 3).
   - **Eyeline contradiction:** From the opposite side, B is on screen left—so A on screen right **must look screen left** to face B. Keeping A *"still looking toward the right edge of the frame"* turns A **away from B**, arguing into empty off-frame space.
   - **Cascading conflict into Panel 4:** After A looks right in Panel 3, any Panel 4 shot of B either puts B on the original screen-right side facing left (now looking into the back of A's head / misaligned axis) or flips B to screen left without crossing back.
   - **Same-subject, same-size repetition:** Cutting straight from Panel 2 (Medium OTS on **A**) to Panel 3 (Medium on **A**) repeats A at the same shot size without showing B's reaction.
   - **Background/lighting reversal risk:** Moving across the bench flips key light and background geometry; trying to render that move as an actual 180° orbit *inside* one 4s clip also risks severe geometry warping and identity swaps.

4. **30-degree rule / jump-cut risk and ambiguous camera origin (Panel 4)**
   - *"Shifts 15 degrees slightly closer on B"* is **under ~30°** and not a decisive shot-size step against a prior B framing, which reads as an accidental jump cut.
   - Panel 4 also never states **which shot it shifts 15° from** or B's screen position/eyeline:
     - From **Panel 1** (wide): a 15° / "slightly closer" cue under-separates the angle and leaves framing vague.
     - From **Panel 2** (behind B): a 15° shift still sits behind B's back, hiding B's face and clipboard.
     - From **Panel 3** (opposite side): a 15° shift keeps the camera trapped across the flipped 180° line.

5. **Close-up orientation flip, two-hand dual-prop risk, and chaining trap (Panel 5 + all transitions)**
   - **Mirror/orientation risk:** A tight CU on A's hands lacks body/room landmarks. If unanchored, AI can mirror left/right hands or reverse forearms so A appears to stand on screen right instead of screen left. (From Side 1 with A on screen left facing right, A's **right hand** is camera-near/foreground and her **left hand** is farther back.)
   - **High-risk hand/prop physics:** Holding a ceramic mug in one hand while gesturing with a clipboard in the other inside a 4s CU is a top failure case (extra fingers, melting mug handle, clipboard warping into mug, smeared text).
   - **Blind chaining trap:** No transition specifies `independent`, `last-frame`, or `start/end`. Using `last-frame` chaining across hard angle or subject cuts (1 → 2 → 3 → 4 → 5) will cause hallucinatory morphing instead of crisp edits.

---

### Concrete fix for each panel (4s each, 20s total)

*Assumed default: keep all 5 cameras on **Side 1** of the lab bench facing `[rear lab wall]` (A on screen left looking right; B on screen right looking left). Fixed-angle plates are derived from Panel 1's empty room plate so light direction, color temperature, and bench landmarks hold. Paste verbatim anchor blocks for A, B, `[mug]`, `[clipboard]`, `[bench/lab]`, and `[palette/light]` into every shot containing them.*

| Panel | Dur | Framing & Camera Move | Side / Eyeline | Single-Beat Action | Chaining Mode | Out State → In State & Audio Bridge |
|---|---|---|---|---|---|---|
| **1** | 4s | **Wide establishing**, locked tripod (Side 1) | A screen left → faces right; B screen right → faces left | Tense exchange across bench; establish **mug** in A's left hand (or resting on bench beside A's left hand) and **clipboard** held by B | `independent` (master plate + cast/prop stills) | **Out:** A has mug (left hand, `[fill level]`); B holds clipboard (camera-near left hand, blank/fixed sheet facing B); bench clear between them. Room tone + argument dialogue starts. |
| **2** | 4s | **Medium OTS** behind B's screen-right shoulder, locked (Side 1) | A screen left → looks right toward B; B's blurred shoulder on screen right | A leans slightly forward arguing, keeping mug steady in left hand; slight pause on last beat | `independent` (plate derived from Panel 1) | **In:** Matches Panel 1 positions, light direction, A's mug state. **Out:** A upright/leaning in, right hand open/empty, left hand holds mug. Carry dialogue line ~0.25–0.5s across cut. |
| **3** | 4s | **Reverse Medium OTS** behind A's screen-left shoulder, locked (Side 1 — **do not cross the bench**) | B screen right → looks left toward A; A's blurred shoulder on screen left | B counters while tightening grip on the clipboard (fixes axis flip, wrong eyeline, repeated A Medium, and establishes clipboard before Panel 4) | `independent` (plate derived from Panel 1) | **In:** B holds clipboard matching Panel 1; A's shoulder/left-side position matches Panel 2. **Out:** B holds clipboard chest-high, angled toward bench. Carry B's dialogue tail into Panel 4. |
| **4** | 4s | **Clean MCU on B**, camera shifted **≥ 30–45°** from Panel 3's axis toward bench front, slow subtle push or locked (Side 1) | B screen right → looks left toward A | B finishes line and **extends/thrusts clipboard across bench toward screen left** (cut-on-action handoff), releasing grip as it crosses frame left | `independent` from Panel 3 (new ≥30° plate) | **In:** Clipboard at chest height in B's left hand (or both hands). **Out (mid-motion):** Clipboard moving steadily right→left across bench edge at `[bench height]`. Paper/edge swoosh + B's closing word bridges cut. |
| **5** | 4s | **Tight CU on A's hands** at bench edge, locked (Side 1 looking down/across) | Forearms enter from **screen left** → angled right (A's right hand foreground/near camera; left hand farther back) | **Catch/settle beat only:** A's right hand catches/grips the incoming clipboard from screen right while A's left hand holds the mug steady (one main motion, mug stays still) | `independent` anchored by matched bench-edge start still (or `start/end` keyframe if handoff spans tightly—avoid blind `last-frame` from B's MCU) | **In (mid-motion):** Right hand meets clipboard moving right→left at matching speed/height; left hand holds `[mug]` at same fill level. **Out:** Clipboard gripped firmly in A's right hand (no unreadable text); mug intact in left hand. Clipboard snap/tap Foley lands ~0.25s post-cut. |

**Two targeted alternatives if you want a different staging:**
- **If crossing the bench in Panel 3 is intentional** (e.g., to jolt the viewer when the argument escalates): insert a **neutral bridge** first (head-on shot down the bench centerline or a tight unoriented prop cutaway), generate an approved **opposite-wall plate** with inverted key-light direction, put A on **screen right looking screen LEFT** toward B in Panel 3, and flip B to **screen left looking right** in Panel 4. Note it as an intentional axis-cross waiver so reviewers don't treat it as drift.
- **If Panel 4 → 5 mid-air handoff drifts in AI generation (two-strike fallback):** have B **slide or slap the clipboard flat onto the bench** at the end of Panel 4 instead of passing hand-to-hand, then start Panel 5 with A's right hand pinning/lifting it from the bench beside her mug (far fewer fused-finger/teleport artifacts than a mid-air pass).

---

**Notes before generating:**
1. **Missing-fact anchors to fill once and paste verbatim:** `[aspect ratio]`, `[A appearance & sleeve wardrobe]`, `[B appearance & sleeve wardrobe]`, `[mug color/shape/fill level]`, `[clipboard color/material, blank or fixed page]`, `[rear lab wall & bench surface]`, `[light direction & color temp]`, and 3–5 palette hex anchors.
2. **Stills-first gate & pilot priority:** Approve empty room plates (Side 1 master + derived reverse/MCU/CU plates) and character/prop reference stills side by side *before* running any video. Pilot **Panel 4 and Panel 5** first at draft resolution (hands + dual props + handoff are high-risk); if the same finger, handle, or prop drift fails **twice**, stop re-rolling and switch to the bench-slide fallback above.
