### Visual breaks when cut together

Assume the camera starts on **Side 1** of the bench (A at screen-left facing right toward B; B at screen-right facing left toward A).

- **Panel 1 → Panel 2 (axis OK, missing prop setup)**
  - **Geometry holds:** Moving from Wide to OTS behind B stays on Side 1 and keeps A on screen-left looking right.
  - **Delayed prop pop-ins:** Neither Panel 1 nor Panel 2 mentions a **clipboard** or a **coffee mug**, so both props will materialize out of nowhere in Panels 4 and 5.

- **Panel 2 → Panel 3 (3 breaks stacked on one cut)**
  - **180-degree rule violation:** Moving to the opposite side of the bench without a bridging camera move or neutral shot flips the scene axis. A jumps from screen-left to screen-right, and the background wall/bench orientation reverses 180°.
  - **Broken eyeline match / screen direction:** From the opposite side, A is on screen-right, so B is now off-screen to the **left**. Keeping A looking toward the **right** edge points A *away* from B—as if A spun around mid-argument or B teleported behind A.
  - **Repetitive subject & weak scale change (jump-cut feel):** Cutting directly from a **Medium OTS on A** to a **Medium on A** stays on the same speaker at nearly the same size instead of reversing to B or making a decisive framing jump.

- **Panel 3 → Panel 4 (3 breaks)**
  - **30-degree rule violation:** A **15° shift** and "slightly closer" push-in (Medium → MCU) is too small an angle and scale change to read as a clean, deliberate cut. Even when shifting emphasis toward B, a 15° nudge barely rotates the background and feels like a twitchy jump cut (and invites AI bench/wall geometry drift).
  - **Unanchored / double-crossed axis & missing eyeline:** Panel 4 doesn't say which side of the bench the camera is on, where B stands in frame, or where B looks. If it only shifts 15° from Panel 3's crossed position, **B flips to screen-left facing right** (contradicting Panel 1). If it snaps back to Side 1, you cross the 180° line a **second** time.
  - **Clipboard pop-in:** The clipboard suddenly appears in B's hands in Panel 4 with no prior setup in Panels 1–3.

- **Panel 4 → Panel 5 (4 breaks)**
  - **Clipboard teleportation:** B holds the clipboard in Panel 4, then A gestures with it in Panel 5 with **no handoff, slide, or snatch** shown.
  - **Coffee mug pop-in:** A's ceramic coffee mug in her left hand appears for the first time in Panel 5.
  - **Unmotivated insert cut:** Cutting straight from B's MCU to A's hands already holding and waving the clipboard skips the physical action linking the two beats (no match-on-action).
  - **Unspecified camera side & hand mapping (mirroring risk):** Panel 5 doesn't lock the camera side or frame-left/frame-right placement. Without it, AI video models routinely mirror left/right hands, swap sleeves, or merge props.

- **Across all 5 clips (pacing & AI-generation breaks)**
  - **Flat metronomic pacing (4s × 5 = 20s):** Holding every shot for an identical 4 seconds drains urgency from an argument—especially Panel 5, where a 4-second insert of hands drags unless a full handoff happens inside it.
  - **No speaker vs. listener beats:** None of the panels specifies who is talking/reacting on which beat, risking cut-off mouths or wrong reactions across cuts.
  - **Missing lock anchors (drift risk):** Only Panel 5 identifies A's gender ("her"), and none lock wardrobe, fixed key-light direction, exact prop appearance (mug color/shape, clipboard style), or background landmarks behind A vs. B. Each AI clip will drift in lighting, lab layout, and styling if left unstated.
  - **Dual-prop AI hand-morph risk:** Asking an AI model to hold a ceramic mug in one hand while actively gesturing with a clipboard in the other in a tight close-up frequently warps fingers or fuses the objects.

---

### Concrete fix for each panel (keeping 5 panels)

Keep the camera on **Side 1** for the entire sequence (A always screen-left looking right; B always screen-right looking left), establish both props in Panel 1, and solve the teleportation with a **match-on-action handoff** across Panels 4 → 5.

- **Panel 1 — Wide establishing (keep 3–4s in edit)**
  - **Camera:** Side 1, straight-on wide across the lab bench.
  - **Framing & eyelines:** A on **screen-left** facing right; B on **screen-right** facing left.
  - **Props established:** A holds the **ceramic coffee mug in her left hand** (resting at waist/chest height or on the bench right beside her); B holds the **clipboard** (specify exact color/material and mug color/material).
  - **Shared lock to repeat in all 5 prompts:** Specify both characters' wardrobe/appearance/pronouns, fixed key-light direction (e.g., overhead fluorescent + cool window light from frame-left), and distinct lab landmarks behind A vs. B.

- **Panel 2 — Medium OTS on A (keep 3–4s in edit)**
  - **Camera:** Side 1, positioned behind B's **left shoulder** (foreground soft-focus blur on frame-right), angled ≥ 30° off Panel 1's straight-on axis toward A.
  - **Framing & eyeline:** A on **screen-left**, looking toward **frame-right** (B).
  - **Props:** Mug stays visible in A's left hand (on the **frame-right** side of A's body from this camera angle) or held lower at chest/bench level; keep the corner of the clipboard faintly visible in B's hand if B's forearm enters frame.
  - **Action:** A delivers her line/argument beat.

- **Panel 3 — Reverse Medium OTS on B (keep 2.5–3.5s in edit)** *(fixes axis, eyeline, and Panel 2 → 3 stall)*
  - **Camera:** **Stay on Side 1**—move behind A's **right shoulder** (soft foreground blur on frame-left) looking across the bench at B. Do **not** cross to the opposite side of the bench.
  - **Framing & eyeline:** B on **screen-right**, looking **frame-left** toward A. *(If you genuinely want to cross the line later, insert a neutral/on-axis shot first and flip A to screen-right looking **left**.)*
  - **Props:** B holds the clipboard visibly at chest height.
  - **Action:** B reacts/pushes back, giving you true shot/reverse-shot dialogue rhythm.

- **Panel 4 — Medium close-up on B + start of handoff (keep 2.5–3s in edit)** *(fixes 30° rule, axis, and clipboard teleport)*
  - **Camera:** Stay on **Side 1**, swing **at least 35–45°** closer to a clean **three-quarter MCU on B** (no foreground shoulder blur from A), creating a clear angle and size step from Panel 3 (or make Panel 3 a wider Medium/OTS and Panel 4 a tighter MCU/CU).
  - **Framing & eyeline:** B on **screen-right**, looking **frame-left** toward A.
  - **Action (out-point bridge):** Near the end of the shot, B **shoves/extends the clipboard toward frame-left** across the bench at A, starting the handoff motion out of frame. *(If you don't want B giving up the clipboard, keep it in B's hands here and drop the clipboard from Panel 5 instead—or add a Panel 4B medium two-shot showing the snatch.)*

- **Panel 5 — Close-up on A's hands + finish of handoff (generate 4s, trim to 1.5–2.5s in edit)** *(fixes teleportation, mug pop-in, and hand-mirroring)*
  - **Camera:** Stay on **Side 1**, angled three-quarter from B's side slightly downward onto A's torso/hands above the bench edge (clear visual continuation of B's push from frame-right toward frame-left).
  - **Exact frame-side hand mapping (prevents mirroring):** From B's side looking toward A:
    - **Frame-right:** A's **left hand** holds the ceramic coffee mug steady against the bench edge or torso (keeping one hand still lowers AI hand-morph errors).
    - **Frame-left / center:** A's **right hand** enters from frame-left to **catch/snatch the clipboard coming in from frame-right** (matching the motion from Panel 4), then gives one short, sharp gesture toward frame-right.
  - **Alternative if the dual-prop shot glitches:** Have A set or keep the mug resting on the bench next to her left hand while her right hand catches and taps the clipboard—cleaner geometry and far fewer finger artifacts.

If you want to keep Panels 1–4 as a pure verbal back-and-forth without a handoff inside Panel 4, the cleanest swap is simply: **keep the clipboard with B** and make Panel 5 a tight **1.5–2s insert** of A setting down/gripping only her coffee mug (or gesturing with an empty right hand).
