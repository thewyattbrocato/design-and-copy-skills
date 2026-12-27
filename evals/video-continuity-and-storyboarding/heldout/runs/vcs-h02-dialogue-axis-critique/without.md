Here is every visual break that will happen when these 5 clips are cut together, followed by a locked, generation-ready fix for each panel.

---

### Cut-by-Cut Map of What Breaks

| Transition | Current State | Visual Break |
|---|---|---|
| **Panel 1 → 2** | Wide (A left, B right) → OTS behind B looking at A | Axis stays intact **only** if camera sits behind B’s **left** shoulder. However, Panel 1 never establishes the mug, clipboard, background wall, or wardrobe anchors needed for later cuts. |
| **Panel 2 → 3** | Med OTS on A (left, facing right) → Opposite side of bench, A (right, looking right) | **Double spatial break:** crosses the 180° line (A teleports left → right) **and** reverses A’s eyeline (A stares off the right edge *away* from B). Also repeats a Medium shot on A back-to-back (8s straight on A with no reaction shot or clear size jump). |
| **Panel 3 → 4** | A (right, looking right) → “15° slightly closer” on B holding clipboard | **30° rule violation** (glitchy jump-cut feel), **second axis/eyeline conflict** (see below), and the **clipboard pops into existence** without being established in Panel 1. |
| **Panel 4 → 5** | MCU on B holding clipboard → Tight CU on A’s hands with mug (L) + clipboard (R) | **Teleporting clipboard** (jumps B → A with no handoff), **unestablished coffee mug** (appears out of nowhere), **identity confusion** (viewers first read the hands as B’s because B just held that clipboard), and **missing screen-direction/cuff anchors**. |

---

### Every Visual Break in Detail

#### 1. Spatial & Editing Breaks
- **180° line crossing (Panel 2 → 3):** Moving to the opposite side of the bench flips the axis with no on-screen camera move, neutral head-on shot, or character cross. A jumps from **screen-left** to **screen-right** on the cut.
- **Wrong eyeline in Panel 3:** Once the camera crosses to the opposite side of the bench, B is now on screen-left—so A *must* look **screen-left** to face B. Keeping A looking toward the right edge makes A argue at an empty wall behind their own back.
- **Broken eyeline/position into Panel 4 (either way):** Panel 4 doesn’t specify which side of the frame B occupies or where B looks:
  - *If Panel 4 stays on the opposite side:* B sits screen-left looking right—so both A (Panel 3) and B (Panel 4) look **right** (same direction, as if standing in line rather than facing each other).
  - *If Panel 4 snaps back to the original side:* You cross the 180° line a **second** time, and both A (Panel 3) and B (Panel 4) sit on **screen-right**, making it feel like A pops into B in the same spot on screen.
- **30° rule violation / jump-cut feel (Panel 4):** Shifting “15 degrees slightly closer” is half the 30° minimum angle change and barely changes shot size. Cut together, it looks like an unintended reframe/glitch rather than an intentional cut—made worse when AI shifts room geometry slightly between clips.
- **Redundant coverage on A (Panel 2 → 3):** Cutting Medium OTS on A → Medium on A keeps the framing size and subject nearly identical for 8 continuous seconds without showing B or making a decisive push-in.
- **Uniform 4s pacing:** Five identical 4-second clips create a flat rhythm for an argument, and 4 full seconds is long for a tight hands insert. (Keep 4s generations as raw handles if your tool fixes clip length, then trim in the edit.)

#### 2. Prop, Ownership & Action Breaks
- **Clipboard appears in Panel 4:** Never established in Panel 1 (or Panel 2), so it materializes out of nowhere.
- **Clipboard teleports B → A (Panel 4 → 5):** B holds it at the end of Panel 4; A is gesturing with it at the start of Panel 5 with no pass, snatch, set-down, or time jump.
- **Coffee mug appears in Panel 5:** Never shown in A’s hand or on the bench in Panels 1–3, so it pops in during the tight close-up with no pick-up action.
- **Misattributed hands (Panel 5):** Cutting straight from B holding a clipboard to anonymous tight hands holding that same clipboard tricks viewers into reading **A’s hands as B’s** for a beat—especially since A’s gender (“her”) and sleeve details weren’t locked earlier.
- **No handedness/entry orientation (Panel 5):** From the original camera side, A’s forearms must enter from **screen-left**, with her **right hand in the foreground** (closer to camera) and her **left hand slightly further back**. Without that anchor, AI generators routinely mirror hands or cross arms backward.
- **No cut-on-action:** Panel 4 shows B holding passively; Panel 5 cuts directly into A mid-gesture.

#### 3. AI-Generation Continuity Breaks (Between Separate Clips)
- **Background & lighting flip (Panel 3):** Crossing the bench swaps the visible wall, shelves, glassware, and bench edge, and flips which side of A’s face is key-lit vs. shadowed. Even valid angle changes (Panels 2 and 4) will invent mismatched lab backgrounds unless each prompt names the exact same world-space landmarks and light direction.
- **Appearance, wardrobe & prop drift:** Because A’s look/sleeves (“her”), mug color/shape/fill level, and clipboard design/paper/pen aren’t locked in Panel 1, separate clips will drift in sleeve color, jewelry, skin tone, mug handle, and clipboard material.
- **Relative camera phrasing fails standalone models:** Prompting “camera shifts 15 degrees slightly closer” references a previous shot the video generator cannot see. Describe absolute camera position, shot size, and background wall instead.
- **High-risk hand/prop warping (Panel 5):** Holding a mug in one hand while actively gesturing with a rigid flat clipboard in the other frequently causes AI finger merging, bending clipboards, or warping mug handles.

---

### Concrete Fixes (Panel-by-Panel, Keeping All 5 Clips on One Side of the Line)

Lock these **global anchors** before generating (and reuse the exact wording + Panel 1 reference frames across all 5 prompts):
- **Axis:** Stay on **Side 1** (front of the bench) for all 5 shots. A is always **screen-left facing right**; B is always **screen-right facing left**.
- **Character locks:** Distinct, high-contrast sleeves/cuffs so Panel 5 is unmistakably A (e.g., A wears rolled denim cuffs + silver watch on left wrist; B wears crisp white lab coat sleeves).
- **Prop locks:** One exact mug descriptor (e.g., *matte cobalt ceramic mug, half-full*) and one exact clipboard descriptor (e.g., *brown hardboard clipboard with silver clip and single lined white sheet*).
- **World-space lighting & set:** Name one fixed key-light side (e.g., *cool overhead fluorescence + warm window key from screen-left*) and fixed background zones (left wall = shelving/glassware; center = bench with microscope; right wall = whiteboard/door).

| Panel | Fixed Shot Spec (Before Generating) | What It Fixes |
|---|---|---|
| **1 — Wide Establishing** *(generate 4s; trim to 2.5–3s)* | Side 1, straight-on wide across the bench. **A** stands **screen-left**, 3/4 open toward camera looking **right**, holding the locked ceramic mug in her **left hand** (visible near waist/chest height, right hand free). **B** stands **screen-right**, 3/4 open facing **left**, holding the locked clipboard on the camera-facing side in **B’s left hand**. Lock exact lab walls, bench props, wardrobe, and key light from screen-left. | Establishes both props, both hands’ starting ownership, distinct cuffs, background zones, and lighting for every later clip. |
| **2 — Medium OTS on A** *(generate 4s; trim to 3s)* | Side 1, camera **behind B’s left shoulder** (soft-focus foreground **screen-right**). **A** sits **screen-left**, facing **right** toward B. Show the same mug in A’s left hand (or resting directly by her left elbow/hand—stay identical to Panel 1); right hand free to gesture. Background explicitly matches the left-side shelving/glassware wall, lit from screen-left. | Locks B’s foreground shoulder to the *correct* side so the 180° line doesn’t flip, and tracks A’s mug + matching wall. |
| **3 — Clean Medium Close-Up on A** *(generate 4s; trim to 2.5–3s)* | **Do not cross the bench.** Stay on **Side 1**, move **35°–45° toward the front-center of the bench** (dropping B’s shoulder) and tighten to a **MCU** (chest/shoulders up) on **A**. **A stays screen-left, looking off screen-right** at B. Keep same mug visible lower-left (or tucked in her left hand just below chin/chest edge) and same key light from screen-left. *(Optional upgrade: make Panel 3 a reverse OTS on **B** over A’s right shoulder for classic A–B–A–B dialogue rhythm instead of two shots on A in a row.)* | Eliminates the 180° line cross, fixes A’s eyeline to face B, removes the redundant same-size framing, and preserves background/lighting direction. *(If you ever intentionally cross the line, add a neutral head-on shot or on-screen camera arc first **and** flip A’s eyeline to look **screen-left**.)* |
| **4 — Tight MCU / CU on B + Handoff Start** *(generate 4s; trim to 3–3.5s)* | **Side 1**, absolute framing (do not write “shift 15°”): camera **35°–45° off Panel 1’s frontal axis** looking at **B** (clean tight MCU, or reverse OTS past A’s soft-focus right shoulder on screen-left). **B sits screen-right, looking screen-left** toward A, against the locked right-side whiteboard/door background. Hold the locked clipboard in **B’s left hand** (camera side). **Final 1–1.5s:** B pushes/slides the clipboard decisively toward **screen-left** (toward A), cutting mid-push. | Fixes the 30° jump-cut violation, locks B’s screen side and eyeline to face A, replaces relative camera wording, and creates a **cut-on-action** handoff bridge. |
| **5 — Tight CU Insert on A’s Hands + Handoff Catch** *(generate 4s; trim to 1.5–2.5s)* | **Side 1**, overhead-angled 3/4 tight CU of the bench edge and **A’s hands**. **A’s locked forearms/sleeves enter from screen-left** (matching A’s side and Panel 1 cuff/watch). **Left hand** (upper-left / further back) steadily holds the **exact locked ceramic mug** (no slosh). **Right hand** (foreground, closer to screen-right) **catches/takes the clipboard from B’s contrasting lab-coat sleeve receding toward screen-right** (matching Panel 4’s push direction), then performs **one small, firm tap** against the bench instead of waving it wildly. | Eliminates clipboard teleportation, instantly distinguishes A’s hands from B’s (sleeve contrast + screen-left entry), locks realistic left/right hand depth, matches lighting/bench surface, and reduces AI finger/clipboard warping. |

---

### Two Safer Fallbacks If Cross-Clip Handoff Still Breaks in AI Video
Because matching two hands across a cut between two independently generated clips is tough even with perfect prompts:
1. **Add a 6th ~2s bridge shot** between Panel 4 and Panel 5 (Side 1 medium two-shot showing B’s left hand passing the clipboard straight across the foreground into A’s right hand).
2. **Cut the handoff entirely:** Keep the clipboard with **B** (and in Panel 5 show A’s hands holding only the mug, or slamming her empty right hand on the bench) — or give the clipboard to **A** from Panel 1 onward and leave B’s hands free in Panel 4.

If you're generating these via image-to-video, lock a **single Panel 1 master still** first and generate character/prop consistency frames for Panels 2–5 from that same set/lighting before animating.
