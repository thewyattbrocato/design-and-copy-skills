**Use Draft 1 as the working master — Targeted repair. Reject Draft 2 as the master — stop editing that chain.** Assuming full-width desktop hero display at `2400x1350` (16:9), two isolated flaws on a clean original are cheaper and safer to fix than repairing global degradation across a five-pass edit chain.

### Candidate verdicts
- **Draft 1 — Targeted repair:** Passes the preservation baseline with strong global quality, but two localized faults block shipping as-is (faint lettering on the reserved HTML overlay panel and the wrong planter color). Do not regenerate.
- **Draft 2 — Reject as master:** Passes the **change gate** (blank wall, terracotta planter) but fails the **preservation gate** on four untouched elements. Because five sequential whole-image edits have already pushed past the normal 2–3 pass retry cap, do **not** run a sixth pass on Draft 2.

### Findings (worst first)

#### Draft 1 (working master)
1. **[Blocker] Faint lettering on the right cream wall** *(Axis: Text and graphic fidelity / Brief adherence | Region: Right wall panel)*
   - **Supplied:** Faint, illegible decorative Latin-like lettering appears on the cream panel reserved for real HTML headline copy.
   - **Why it matters:** Unrequested text interferes directly with the brief's reserved overlay zone and breaks clean hero legibility.
   - **Fix:** Remove deterministically in an image editor (color-matched fill, clone/heal, or subtle matched plaster texture) strictly inside the wall panel—no generative pass needed.
2. **[Repairable] Cobalt blue floor planter** *(Axis: Brief adherence | Region: Planter beside chair)*
   - **Supplied:** Floor planter is bright cobalt blue instead of terracotta.
   - **Why it matters:** Contradicts a named prop requirement in the brief, though isolated to one object.
   - **Fix:** Tightly mask only the planter body and recolor deterministically (or run one tightly masked local edit directly on Draft 1).

#### Draft 2 (rejected as master)
1. **[Blocker] Waxy, smoothed faces on both visitors** *(Axis: Edit preservation / Structure | Region: Both visitors' faces)*
   - **Supplied:** Both visitors' faces look smoothed and waxy compared to Draft 1.
   - **Why it matters:** Conspicuous texture loss and AI-tell degradation at full-width hero scale; fails the preservation gate regardless of the fixed wall and planter.
2. **[Blocker] Global color cast and flattened shadows** *(Axis: Edit preservation | Region: Full frame)*
   - **Supplied:** The room shifted cooler and slightly magenta, with flattened shadows.
   - **Why it matters:** Breaks the balanced daylight and contrast already achieved in Draft 1 across the entire hero.
3. **[Repairable] Smeared scarf pattern** *(Axis: Edit preservation / Structure | Region: Far visitor's scarf)*
   - **Supplied:** The far visitor's scarf pattern degraded into a blurry smear.
   - **Why it matters:** Unintended detail loss in an untouched region, visible on a large hero frame.
4. **[Repairable] Tighter top crop on center arch** *(Axis: Edit preservation | Region: Top edge / center arch)*
   - **Supplied:** Top edge of the center arch is cropped slightly tighter than Draft 1.
   - **Why it matters:** Unrequested framing drift outside the edited regions (also complicates direct pixel-for-pixel compositing from Draft 2 without realignment).

*Inferred cause:* Draft 2's smoothing, color/shadow shift, texture smear, and framing drift are consistent with cumulative multi-turn resampling drift from five chained whole-image edits rather than a flaw in Draft 1 itself.

### Keep and protect (Draft 1)
- Natural faces and hands on both visitors, plus the far visitor's intact scarf pattern.
- Sharp wood grain, crisp window mullions, and the full center-arch top clearance.
- Balanced daylight and shadow contrast across the room.

### Exact next step
1. **Park Draft 2** and branch a layered working file directly from **Draft 1**.
2. **Patch only the two masked regions in Draft 1:**
   - **Right cream wall:** Paint/clone out the faint lettering deterministically inside the wall panel so it reads cleanly beneath the real HTML headline overlay.
   - **Floor planter:** Mask strictly around the planter body (excluding foliage, chair edge, and floor contact shadow) and apply a **deterministic hue/color replacement** to terracotta—or **one tightly masked local generative recolor** on Draft 1. (Only borrow Draft 2's planter patch if you realign it to Draft 1's uncropped geometry and color-match it to Draft 1's warmer daylight and shadow contrast.)
3. **Verify before export:** Inspect both patches and their seams at 100% zoom (foliage edge, chair edge, floor contact shadow, and any adjacent cobalt bounce light to confirm whether it needs desaturation). Confirm untouched pixels match Draft 1 verbatim (faces, hands, scarf, wood grain, mullions, daylight, arch framing), verify exact `2400x1350` export dimensions/format/color profile, and test the live HTML headline overlay for contrast.

**Assumptions:** Full-width desktop hero display at `2400x1350` (16:9).
**Not checked:** This decision rests solely on the supplied inspection notes; neither image file was directly viewed, so pixel-level hands/contact shadows, exact file format/color mode, and any blue bounce light near the planter were not verified.
