**Decision:** Build from **Draft 1** (`Targeted repair`). Reject **Draft 2** as a working master (do not continue its edit chain—discard it as a base rather than running a sixth pass).

| Candidate | Verdict | Change gate | Preservation gate | Key driver |
| --- | --- | --- | --- | --- |
| **Draft 1** (original) | **Targeted repair** | Needs 2 isolated fixes | Clean untouched master | Strong base; two easily masked flaws (wall lettering, planter color) |
| **Draft 2** (5th chained edit) | **Regenerate / discard as master** | Passed (blank wall, terracotta planter) | **Failed** | Waxy faces, smeared scarf, global cool/magenta shift, flattened shadows, tighter arch crop |

### Findings (worst first)

**Draft 1 — clean master to repair**
1. **[Blocker] Unrequested faint Latin-like lettering on the right cream wall** *(Axis: Text and graphic fidelity / Brief adherence | Region: Right wall panel)*
   - **Supplied:** Faint illegible decorative lettering appears across the cream wall panel.
   - **Why it matters:** The brief explicitly reserves that panel for real HTML headline copy; leftover faux text competes with the live headline and breaks the clean negative-space requirement at full-width hero display.
   - **Next step:** Remove it cleanly with a tight mask or deterministic fill/clone/heal matching Draft 1's daylight gradient and subtle wall texture. Keep the headline strictly in HTML—never generate text into the raster image.
2. **[Repairable] Floor planter is bright cobalt blue instead of terracotta** *(Axis: Brief and prompt adherence | Region: Planter beside the chair)*
   - **Supplied:** Planter color contradicts the required terracotta.
   - **Why it matters:** Clearly visible at hero width and misses an explicit brief attribute, though completely isolated from the rest of the room.
   - **Next step:** Recolor strictly inside a tight planter mask so Draft 1's original shading, contact shadow, and surrounding floor/chair stay untouched.

**Draft 2 — why it must not be used as the master**
1. **[Blocker] Smoothed, waxy faces on both visitors** *(Axis: Edit preservation / Structure and microtexture | Region: Both visitors' faces)*
   - **Supplied:** Both faces lost natural detail and turned smoothed and waxy.
   - **Inferred:** Multi-turn global resampling drift from five sequential whole-image edits.
   - **Why it matters:** Fails the preservation gate outright on a full-width hero; fixing the wall and planter does not offset damaged subjects.
2. **[Blocker] Global color shift and flattened shadows** *(Axis: Edit preservation | Region: Full frame)*
   - **Supplied:** The room shifted cooler and slightly magenta with flattened shadows compared to Draft 1's balanced daylight.
   - **Inferred:** Cumulative drift across the five chained whole-image passes.
   - **Why it matters:** Degrades the entire hero composition and lighting rather than just the edited zones.
3. **[Repairable] Smeared scarf pattern on the far visitor** *(Axis: Edit preservation / Structure and microtexture | Region: Far visitor's scarf)*
   - **Supplied:** The pattern degraded into a blurry smear.
   - **Inferred:** Same multi-turn resampling softening noted above.
4. **[Repairable] Tighter crop at the top of the center arch** *(Axis: Edit preservation | Region: Top frame border / center arch)*
   - **Supplied:** Framing drifted tighter along the top edge.
   - **Why it matters:** Unrequested layout/crop leakage outside the edit zones and a sign that pixel geometry no longer cleanly matches Draft 1.

### Keep and protect (from Draft 1)
- Sharp wood grain and crisp window mullions.
- Natural faces, hands, and scarf pattern on both visitors.
- Balanced daylight grade and full center-arch headroom.

### Exact next step
Branch directly from **Draft 1** and repair only the two isolated flaws—**stop** chaining whole-image generative edits (Draft 2 is already at pass 5, well past the 2–3 targeted-pass cap where drifting chains should halt):

1. **Right cream wall (deterministic first):** Open Draft 1 in an image editor and clear the faint lettering inside the right panel using healing/cloning or a soft sampled-wall fill matched to Draft 1's existing light gradient and subtle grain. Avoid sending the whole image back to a generator; leave the panel clean for the live HTML overlay.
2. **Terracotta planter (tight local mask):** Recolor the cobalt planter inside a tight selection/mask in the image editor (preserving Draft 1's highlights, shadows, and floor contact shadow). If using generative inpainting instead, mask *only* the planter on Draft 1 with a single targeted pass—do not touch the rest of the frame, and stop if any surrounding texture or color shifts.
   - *Why not blindly paste Draft 2's fixes onto Draft 1?* Because Draft 2 shifted cooler/magenta, flattened shadows, and altered the top arch crop (**inferred:** its pixels are likely slightly misaligned and mismatched in tone/contrast), so deterministic local editing directly on Draft 1 is faster and cleaner than aligning and color-matching Draft 2 patches.
3. **Post-repair check against Draft 1:** Inspect both edited regions and their mask edges at 100% zoom, confirm everything outside those two masks matches Draft 1 unchanged (faces, hands, scarf, wood grain, mullions, daylight, arch headroom), and test the blank right panel behind the real HTML headline. If a masked generative pass on the planter still breaks edges or fails within 2–3 attempts, finish the color shift deterministically in the editor rather than continuing the loop.

**Assumptions:** Full-width desktop hero display at `2400×1350` (exact 16:9), judged at normal display width and 100% zoom.
**Not checked:** This verdict relies on the supplied inspection notes; neither image file was directly viewed, so file format, color profile, compression artifacts, and exact Draft 1-to-Draft 2 pixel alignment remain unverified.
