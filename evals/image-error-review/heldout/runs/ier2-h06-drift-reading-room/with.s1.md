**Decision:** Use **Draft 1** as the working master (**Targeted repair**) and reject **Draft 2** as the master (**Do not build from it**). Stop the chained whole-image edit loop immediately.

### Candidate verdicts

| Candidate | Verdict | Change gate (blank wall + terracotta planter) | Preservation gate (everything else intact) |
| --- | --- | --- | --- |
| **Draft 1** (original single generation) | **Targeted repair — use as master** | Fails (2 isolated flaws) | N/A (reference baseline) |
| **Draft 2** (5th chained whole-image edit) | **Reject as master** | Passes | **Fails** (4 widespread regressions across the frame) |

Under the non-compensatory edit rule, Draft 2's completed fixes do not offset damage to untouched regions—especially at full-width **2400×1350 hero** display stakes, where faces, fabric texture, color balance, and framing are heavily scrutinized.

### Findings (worst first)

**Draft 1 — 2 isolated faults on a clean base**
1. **[Blocker] Faint decorative lettering on the right cream wall** *(Axis: Text and graphic fidelity / Brief adherence | Region: Right wall panel)*
   - **Seen:** Faint, illegible Latin-like lettering sits directly on the cream wall reserved for real HTML headline copy.
   - **Why it matters:** Violates the blank-wall brief and creates visual clutter/competing shapes behind overlaid HTML typography at hero size.
   - **Fix:** Remove it deterministically directly on Draft 1 using clean cream wall pixels/cloning or a solid-matched gradient with matching paper/surface noise so it stays seamlessly blank.
2. **[Repairable] Floor planter is cobalt blue instead of terracotta** *(Axis: Brief adherence — attribute binding | Region: Planter beside chair)*
   - **Seen:** Planter color is bright cobalt blue rather than terracotta.
   - **Why it matters:** Directly contradicts a required brief element.
   - **Fix:** Apply a tight masked color adjustment (deterministic HSL/color replacement preserving shading, highlights, and contact shadow) directly on Draft 1—or a single tightly masked local edit branched from Draft 1 only if a pure color shift fails on cobalt-to-terracotta tone.

**Draft 2 — Edit preservation failures (why it cannot be the master)**
1. **[Blocker] Waxy, smoothed faces on both visitors** *(Axis: Edit preservation / Structure and microtexture | Region: Both visitors' faces)* — Conspicuous AI tell at full-width hero viewing size. *(Inferred cause: cumulative resampling drift from five sequential whole-image edits.)*
2. **[Blocker] Global color shift and flattened shadows** *(Axis: Edit preservation | Region: Full frame)* — Entire room shifted cooler and slightly magenta with lost shadow depth, breaking the balanced daylight grade.
3. **[Repairable–Blocker] Far visitor's scarf pattern smeared** *(Axis: Edit preservation / Structure and microtexture | Region: Far visitor's scarf)* — Crisp pattern detail collapsed into a blur.
4. **[Repairable] Center arch cropped slightly tighter at the top** *(Axis: Edit preservation — layout/framing leakage | Region: Top border / center arch)* — Unrequested framing shift reduces headroom and risks misalignment if overlaid carelessly onto Draft 1.

*(Note: Do **not** run a 6th whole-image edit on Draft 2; progressive drift already triggered an early stop past the repair-loop cap.)*

### Keep and protect (from Draft 1)
- Sharp wood grain and crisp window mullions.
- Natural faces and hands on both visitors (plus original scarf pattern detail).
- Balanced daylight tone, shadow depth, and unclipped top arch headroom.

### Exact next step
1. **Branch fresh from original Draft 1** in a non-AI image editor (do **not** use Draft 2 as your base canvas).
2. **Make two tight, local fixes on separate non-destructive layers:**
   - **Right cream wall:** Clear the faint lettering using a clean sample of Draft 1's cream wall tone, soft blending/gradient, and matched grain—leaving it blank for the real HTML headline overlay (never ask an image generator to render headline text).
   - **Floor planter:** Mask strictly around the planter body and recolor cobalt blue to terracotta while keeping Draft 1's original lighting, rim reflections, plant edges, and contact shadow intact. *(If you instead consider borrowing Draft 2's planter patch, composite only the tightly masked planter onto Draft 1 after confirming exact scale/alignment against the framing shift and color-matching away Draft 2's cooler/magenta cast and flattened contrast—a direct local recolor on Draft 1 is usually cleaner.)*
3. **Run a post-repair check against original Draft 1 at 100% zoom:** inspect the blank wall texture and edges, the planter silhouette/seam/shadow, both faces, hands, scarf, wood grain, mullions, top arch margin, and overall daylight warmth. Confirm final export is **2400×1350** (16:9) before overlaying the real HTML copy.

**Assumptions & limits:** Assuming full-width desktop hero display at 2400×1350; this decision rests on your supplied inspection notes, and the image files themselves (including exact export pixel dimensions, format, and color profile) were not directly viewed.
