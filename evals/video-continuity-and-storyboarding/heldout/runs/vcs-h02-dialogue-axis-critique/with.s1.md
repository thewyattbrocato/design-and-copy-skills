### What works

- **Clip lengths (4s each):** Every panel sits in the 3–5s sweet spot for stable single-beat AI video generation.
- **Panel 1 → Panel 2 cut:** Moving from the Wide establishing shot to a Medium OTS behind B keeps the camera on the same side of the bench, preserves A on screen-left looking right, and steps decisively in shot size.

---

### Visual breaks when cut together (ranked by impact)

1. **Missing verbatim anchors, room plates, and lighting lock (all 5 panels — highest generation risk)**
   - No panel defines reusable verbatim text blocks for A, B, wardrobe/cuffs, bench layout, props, or light direction/color temperature. Because generative models forget between calls, generating all 5 panels independently will drift faces, sleeves, bench geometry, and shadows on every cut—most visibly on the opposite-side angle (Panel 3) and the tight hands close-up (Panel 5).
2. **Clipboard teleports from B to A with no handoff (Panel 4 → Panel 5)**
   - Panel 4 ends with B holding the clipboard; Panel 5 opens with A gesturing with that same clipboard in her right hand with no pass, bench-slide, or elapsed-time cut. Viewers read it as teleportation or a second duplicate clipboard.
3. **Unestablished props popping into frame (Panels 1–3 → Panels 4 & 5)**
   - The **clipboard** first appears in Panel 4 (B's hands) and the **ceramic coffee mug** first appears in Panel 5 (A's left hand). Neither is established in Panels 1–3, so both props appear out of nowhere—and the mug's color and fill/lid state are unstated, risking spill or lid contradictions.
4. **180-degree axis flip (Panel 2 → Panel 3)**
   - Panels 1 and 2 establish A on **screen-left** and B on **screen-right**. Panel 3 jumps to the opposite side of the bench without a neutral head-on shot, a visible camera move crossing the line, or an unoriented detail cutaway, teleporting A from left to right.
5. **Broken, physically impossible eyeline (Panel 3)**
   - Even if you legitimately moved to the opposite side of the bench, A on screen-right would have to look **left** to face B across the bench. Keeping A looking **toward the right edge of the frame** aims her gaze away from B toward an empty wall.
6. **Background and light-direction reversal risk (Panel 3)**
   - Crossing to the opposite side of the bench without deriving a reverse room plate from an approved master wide causes AI models to clone the original background wall or leave key light on the wrong side instead of mirroring room fixtures and shadows.
7. **Same-subject, same-size stutter cut (Panel 2 → Panel 3)**
   - Panel 2 is a Medium OTS on A; Panel 3 is another Medium on A with B's shoulder dropped. Cutting from A to A at roughly the same shot size (before ever giving B a clean beat) feels redundant and jarring.
8. **30-degree rule / accidental jump cut and ambiguous B axis (Panel 3 → Panel 4)**
   - "Shifts 15 degrees slightly closer on B" is below the ~30° angle minimum and pairs it with only a subtle framing bump (Medium → MCU), which reads as an accidental stutter/glitch jump cut against any prior B setup. Panel 4 also omits **which side of the frame B occupies** and **which direction B looks**, risking a centered or flipped eyeline. (If meant as 15° from Panel 3's opposite side, it leaves the scene stranded on a broken axis.)
9. **High-risk hand anatomy, two-prop grip, and camera-space reversal (Panel 5)**
   - From the original front side of the bench in a 3/4 view of A facing right, A's **right hand** is closer to camera (**frame-left**), while A's **left hand** is further from camera (**frame-right**). Writing only "her left / her right" causes AI models to swap hands. Simultaneously gripping a ceramic mug *and* gesturing with a clipboard in a tight close-up is also a high-drift failure mode (warped fingers, fused handles, sliding rigid objects).

---

### Concrete fix for each panel (5 × 4s = 20s)

*Assumed default: camera stays on the original front side of the bench for all 5 shots (no line-cross); B starts holding the clipboard and the mug starts on the bench beside A's left hand.*

| Panel (4s) | Framing & camera move | Screen pos / eyeline | Single beat & prop fix | Chaining (into cut) | Out state → In state |
|---|---|---|---|---|---|
| **1** | Wide establishing; static locked tripod | A **left** facing **right**; B **right** facing **left** | Establish both props immediately: B holds `[clipboard]`; `[mug]` sits on bench beside A's left hand (or steady in left hand). One calm opening beat of the argument. | Start (`independent` master plate) | B holds clipboard; mug beside/in A's left hand → same entering P2 |
| **2** | Medium OTS behind B's shoulder; static or slow subtle push-in | A **left** facing **right** toward B | A speaks/argues across bench. Keep B's blurred foreground shoulder/wardrobe anchored; edge of A's mug/hand position matches P1. | `independent` (derived from P1 master plate) | A left, mug steady; B right still holds clipboard → same entering P3 |
| **3** | **Tight MCU / Close-Up clean single on A** *(original side — no bench flip)*; ≥35° inward shift from P2, dropping B's shoulder | A **left** facing **right** *(never right-edge from frame-right)* | A delivers a pointed retort/gesture (fixes axis flip, eyeline, and adds a decisive angle + size step off P2). Keep `[mug]` visible in frame at A's left hand / on bench. | `independent` (do **not** `last-frame` chain from P2 OTS) | A left mid-argument; mug steady; B (off-screen right) still holds clipboard → same entering P4 |
| **4** | **MCU on B** *(original side, ≥30–45° clear angle offset from any prior B axis—not 15°)*; static locked | B **right** facing **left** toward A | B reacts and **sets/slides `[clipboard]` onto the bench toward screen-left** (single beat; ends in motion mid-push, avoiding direct two-person hand contact). | `independent` (hard subject/angle cut from A to B) | **Out:** B releases clipboard, sliding left on bench → **In (P5):** clipboard rests/slides in on bench from frame-right |
| **5** | **Close-up on A's hands** *(bench level, original front 3/4 side)*; static locked | A's **right hand** nearer camera (**frame-left**); **left hand** further side (**frame-right**) | **Cut-on-action:** A's right hand catches/lifts `[clipboard]` off the bench (gesturing slightly right) while A's left hand rests steady on/beside `[mug]` sitting on the bench *(match cuffs/sleeves to P1–P3 verbatim)*. | `independent` (sharp angle/size cut from MCU B) | **In:** clipboard arrives from frame-right; A lifts it; mug stays grounded/filled `[level]` on bench |

- **Optional dialogue-rhythm swap (if you don't want two A shots in a row in P2–P3):** Make Panel 3 a **Reverse Medium OTS on B** (camera behind A's shoulder, still on the original side: B **right** facing **left** holding `[clipboard]`), then make Panel 4 a **tight Close-Up on B** shifted ≥35° off P3's axis (ending with the same bench-slide of the clipboard into Panel 5).
- **If you truly want to cross the bench in Panel 3:** Insert a neutral head-on shot along the bench or visibly arc the camera across the line inside one shot, build a verified opposite-side room plate with mirrored fixture/key-light direction, and still turn A to face **left** toward B (never right).

---

### Notes before generating

- **Missing anchors to lock verbatim (paste unchanged into every relevant prompt):** `[aspect ratio]`, `[key-light side & color temp]`, A's and B's appearance/wardrobe (including A's sleeve/cuff details for Panel 5), `[bench surface & rear-wall fixtures]`, `[clipboard color/paper state]`, and `[mug color, open/lidded & fill level]`.
- **Pre-generation gate:** Approve Panel 1's empty lab room plate first and generate the P2–P5 start stills side by side as one contact sheet to check geometry, lighting, and props before spending video credits. Pilot **Panel 5** first at draft resolution (hands + rigid props are the highest-risk shot); if it warps or swaps hands twice, stop re-rolling and simplify (leave the mug untouched on the bench out of A's grip, or keep the clipboard with B and show A's hand only resting on the mug).
