Every continuity break below is grouped by the cut where viewers will feel it, followed by scene-wide AI-generation risks and a fixed 5-panel shot list that solves them all before you generate.

---

### Visual Breaks When Cut Together

#### Panel 1 → Panel 2 (Mostly valid, with setup gaps)
- **What works:** The camera stays on the same side of the **180° line** (call it **Side 1**). A stays frame-left facing right; B is on the right side in the foreground.
- **Unestablished props & identity:** Neither the **ceramic coffee mug** nor the **clipboard** is established in Panel 1 or 2, so when they appear in Panels 4 and 5 they look spawned out of nowhere. A's and B's wardrobe, sleeves, watches/rings, and A's gender (`"her"` doesn't show up until Panel 5) also aren't locked yet.

#### Panel 2 → Panel 3 (Major spatial & editing breaks)
- **180° line cross (axis reversal):** Moving to the opposite side of the bench crosses the line of action and flips A from **frame-left** (Panels 1–2) to **frame-right** (Panel 3). Viewers lose room geography and read it like A teleported to B's spot.
- **Broken eyeline & short-siding:** From the *opposite* side of the bench, B is now on frame-left — so A should be looking **left** toward B. Keeping A looking toward the **right edge of the frame** aims her gaze *away* from B into empty space and crowds her face against the right frame edge with no lead room.
- **Back-to-back same-subject, same-size cut:** Panel 2 is a **Medium** on A and Panel 3 is still a **Medium** on A. That holds on A for 8 straight seconds without showing B react, and switching camera sides at roughly the same shot scale makes the cut feel jerky rather than motivated.
- **Background & lighting reversal (AI risk):** Moving 180° flips key-light direction and forces an AI generator to invent the opposite lab wall from scratch unless both sides of the room are locked.

#### Panel 3 → Panel 4 (Jump cut & ambiguous geography)
- **30-degree rule violation (jump cut):** `"Shifts 15 degrees slightly closer on B"` is under the ~30° minimum angle change (and pairs a subtle scale bump with a tiny arc). Relative to any matching framing of B, that reads as an accidental twitch/jump cut rather than a deliberate cut.
- **Axis ping-pong / conflicting eyelines:** Panel 4 doesn't specify camera side, screen side, or gaze direction for B:
  - If Panel 4 jumps **back to Side 1** (B frame-right facing left), you cross the 180° line a *second* time, and Panels 3 and 4 pin **both** characters to the right edge of the frame.
  - If Panel 4 stays on **Side 2** (B frame-left facing right), B flips sides relative to Panel 1, and **both** A (Panel 3) and B (Panel 4) now face right instead of at each other.
- **Vague AI prompt anchor:** `"Shifts 15 degrees slightly closer on B"` is written relative to the previous shot, which only showed A. An AI generator has no clear camera position to shift *from* and is likely to guess B's placement against the bench wrong.
- **Pop-in clipboard:** B is suddenly holding a clipboard never shown in Panels 1–3.

#### Panel 4 → Panel 5 (Prop, attribution & hand-geometry breaks)
- **Clipboard teleportation:** B holds the clipboard at the end of Panel 4; A is gesturing with it in Panel 5 with no handoff, snatch, or bench pass between them.
- **Coffee mug pop-in:** A's ceramic coffee mug appears in her left hand without ever appearing in Panels 1–3.
- **Misattribution cut (B → anonymous hands):** Cutting from a medium close-up of **B holding a clipboard** directly to a tight hands-only close-up **holding a clipboard** makes the viewer initially read those hands as **B's**, not A's.
- **Unanchored hand orientation & AI mirroring:** Without stating which edge the forearms enter from and locking sleeves/skin/gender earlier, AI models frequently flip left and right hands or mismatch `"her"` hands against A in Panels 1–3.

#### Across All 5 Clips
- **Uniform 4s timing:** Five straight 4-second holds give the argument flat pacing. That isn't strictly a visual break, though shortening the reaction or hands insert (e.g., 2–3s) usually helps dialogue scenes cut cleaner.
- **Unlocked bench & room anchors:** Without fixed descriptors for bench surface, glassware, key-light side, clipboard color/clip, and mug color/shape, every AI clip will drift on props and background.

---

### Concrete Fixes (Keep It to 5 Panels on One Axis)

Lock one **continuity bible** across every prompt first:
- **Camera axis:** Keep all 5 cameras on **Side 1** of the lab bench. A stays **frame-left facing right**; B stays **frame-right facing left**.
- **Character locks:** Define exact gender, hair, and distinctive sleeve/wrist details (especially A's sleeves/watch/rings so Panel 5's hands are unmistakably A's).
- **Prop locks:** Define one exact **ceramic coffee mug** (color, shape, handle) and one exact **clipboard** (material, clip style, visible papers), plus bench surface and key-light direction (e.g., cool overhead lab light + key from frame-left).

Then replace the 5 panels with these specs:

| Panel | Framing & Camera (All Side 1) | Position & Eyeline | Prop & Action Fix |
| :--- | :--- | :--- | :--- |
| **1 (Wide, 4s)** | Wide two-shot across the bench, camera centered on Side 1, eye level. | **A** on frame-left facing right; **B** on frame-right facing left. Leave clear bench space between them. | **Seed both props immediately:** A holds the ceramic coffee mug in her left hand (upstage/far hand); B holds the clipboard with both hands or against her/his chest. Establish lab background, lighting direction, and both outfits/sleeves. |
| **2 (Medium OTS, 4s)** | Side 1 camera angled past **B's left shoulder** (soft foreground on right edge) onto A. | **A** on frame-left, facing right toward B's shoulder with comfortable lead room on the right. | Keep the same ceramic mug visible in **A's left hand** (resting near chest or bench edge). Lock key light and background wall behind A. |
| **3 (Medium OTS reverse, 4s)** | **Do NOT cross the bench.** Stay on Side 1, swing to the reverse OTS past **A's right shoulder** (soft foreground on left edge) onto B. | **B** on frame-right, facing left toward A's shoulder with lead room on the left. | Fixes the 180° cross, eyeline break, background flip, and A→A repeat cut at once. Show **B clearly holding the clipboard** in front of the chest/bench. |
| **4 (MCU + handoff beat, 4s)** | Side 1 camera moved **35–45°** farther around toward the bench center/front-3/4 angle on B (clearly past the 30° rule, no A shoulder blocking the center). | **B** remains on frame-right, facing left toward A. | **Execute the handoff on camera:** During the final ~1.5s, B shoves/hands the clipboard toward **frame-left** across the bench; **A's right hand** (matching sleeve/watch from Panels 1–2) enters from the left edge and grips it to bridge the cut on action. |
| **5 (Close-up, 2–4s)** | Tight close-up on A's hands from **Side 1** (slight angle looking slightly right-down toward the bench so it matches A's POV/side). | Forearms enter clearly from **frame-left**, matching A's sleeves/wristwear. | **Left hand** (slightly upstage/far side) holds the same ceramic coffee mug steady; **right hand** (closer to camera/foreground) completes the grip from Panel 4 and gestures sharply toward frame-right (at B) with the same clipboard. |

*(3D handedness check: when facing right on Side 1, A's **right** arm is on the camera-facing side, so her clipboard hand sits in the foreground and her left mug hand sits slightly upstage. Conversely, B's **left** shoulder is the camera-facing foreground shoulder in Panel 2, and A's **right** shoulder is the foreground shoulder in Panel 3.)*

---

### Two Optional Alternatives If You Want a Different Beat
- **If you want the clipboard snatch to feel bigger without cramming it into Panel 4:** add a short **2s bridge shot** between Panels 4 and 5 (tight bench-level shot of B sliding/handing the clipboard left into A's waiting right hand), then cut to Panel 5.
- **If you deliberately wanted the crossed-bench angle from Panel 3:** you need a neutral transition first (a straight-down overhead, a bench-end shot directly along the axis, or a continuous camera move orbiting past the bench end) — and once you cross, A flips to frame-right facing **left** and B flips to frame-left facing **right** for every shot until you bridge back.
