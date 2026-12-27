# Severity, decision ladder, and report templates

Load this when writing a full audit, comparing multiple candidates, triaging a batch, or resolving a disagreement over whether to ship, fix, or scrap an image.

## Severity tiers (calibrated by use)

The same pixel flaw changes tier depending on viewing size, zoomability, and stakes:

- **Blocker:** prevents publishing or delivery as-is.
  - Hard file failure (missing image, wrong aspect ratio, far below required resolution, missing alpha on a required cutout).
  - Identity or preservation damage on a real person or exact product SKU after an edit.
  - Misspelled, warped, or unreadable required text; broken brand mark; broken machine-readable code; inaccurate regulated or safety copy.
  - Unrequested text covering an area explicitly reserved for real overlay graphics or clean space.
  - Prominent anatomy, topology, or lighting conflict visible at normal display size (especially in print, full-width heroes, or zoomable views).
  - Conspicuous alpha halo or clipped baked shadow visible on a supported UI theme.
- **Repairable (major):** noticeable at normal viewing size, weakens trust or breaks the brief, and can be fixed without discarding a strong base (for example, one wrong prop color, a single isolated hand defect, one broken fence rail, or a swapped count when the surrounding scene is coherent). Note: if you are deciding whether to ship *right now*, a Repairable item still blocks shipping unless the user accepts a temporary draft.
- **Minor (acceptable):** negligible at actual final display size or explicitly allowed by the brief (for example, a tiny indistinct shadow merge at a far edge visible only under heavy magnification, softly illegible distant blurred signage when no text was requested, or deliberate print-offset texture). Do not block shipping on minor items alone.

### Stakes quick check

| Use context | Typical viewing | Threshold |
| --- | --- | --- |
| Print, packaging, out-of-home | Large or held close; irreversible | Strictest: verify real dimensions, aspect, bleed, color space; zero tolerance for warped text, codes, or marks. |
| Zoomable product / full-width hero / public portrait | Large, scrutinized, 100% zoom | Strict: check faces, hands, reflections, shadows, labels, and edit preservation at 100%. |
| Standard inline web / editorial | Medium, single screen | Moderate: fix anything distracting at normal viewing width; ignore invisible 300% far-edge noise. |
| Small thumbnail / email spot / internal concept | Small or temporary | Relaxed: judge at rendered display size; accept cleanly if core silhouette, focal text, and mood hold up. |

## Four-route decision matrix

All numeric counts below are starting points, not rigid laws—weigh how tightly faults interact.

| Route | When to pick it | Typical next step |
| --- | --- | --- |
| **Accept** | Zero blockers; only minor or invisible quirks at final display size. | Ship as-is. Optionally note one non-blocking sanity check (for example, previewing on target theme) without turning it into rework. |
| **Targeted repair** | Strong overall base; roughly 1–2 isolated faults that do not share broken global lighting or layout; or an edit whose only flaw is localized leakage/seaming while the clean original exists. | Branch from the **untouched clean master** (never a drifting edit chain). Apply a tight masked edit, deterministic clone/defringe, or composite only the clean changed patch onto the master. Re-check seams and untouched regions. |
| **Regenerate** | Broken global lighting, conflicting shadow directions across the scene, warped perspective, wrong subject/framing/aspect, or roughly 3+ interacting faults across multiple axes. | Step back and generate a fresh base from a cleaner brief or different model/control (or use real photography / 3D). List the exact elements from the failed take worth carrying forward. |
| **Hand off to a non-AI tool** | Exact deterministic output is required: dense copy, regulated or numeric tables, machine-readable codes, crisp small typography, exact vector logos/marks, or clean alpha masking/edge extraction. | Switch to vector, page-layout, code/SVG overlay, or image-editing software. Keep only verified usable raster artwork as a background layer after checking its pixel dimensions, bleed, and margins. |
| **Cannot inspect (blocked)** | Neither an image file nor usable visual inspection notes were supplied (for example, only a filename, dimensions, or a vague worry), or the preview is corrupt/unreadable. (When the user supplies concrete inspection notes, commit to the route above and put a one-line caveat at the end instead.) | Do not clear or invent pixel errors. Report any known objective technical blockers (size, ratio, format) and list the exact inputs needed before a review can run. |

### Non-compensatory rule for edits and composites

Check two gates independently:

1. **Change gate:** Did the requested edit happen accurately?
2. **Preservation gate:** Did everything else stay intact (identity, texture, accessories, background, color grade, framing)?

An edit passes only when **both** gates pass. A stunning change paired with smoothed skin, removed traits, or a shifted palette fails the preservation gate—do not average them into a passing score.

### Repair-loop cap and candidate selection

- **Cap:** Stop generative repair retries after roughly **2–3 targeted attempts** (starting point) on the same fault.
- **Early stop:** Stop after even 1 attempt if the pass softens untouched faces, shifts overall color/contrast, adds a mask halo, or shifts adjacent text.
- **Comparing an original master against a chained edit:** If Candidate A is crisp with 1–2 isolated flaws and Candidate B fixed those flaws only after several chained whole-image passes that softened or shifted the rest of the frame, **pick Candidate A** as the master. Branch tight local edits directly from A (or composite only the isolated fixed patches from B onto A).

## Report templates

### Compact template (short asks or gut checks)

Honor any explicit line or word cap strictly—each line must be **short** (one crisp sentence or clause, not a dense multi-sentence paragraph). Drop the last line and omit `Axis:` / `Not checked:` labels whenever a tight cap applies.

```text
Fix — <one short reason: two isolated faults on a sound base>.
- <Fault 1 + crisp fix>.
- <Fault 2 + crisp fix>.
Keep <what already works>.
```

### Clean-accept shape (no real defects)

Skip the 4-axis breakdown when nothing needs fixing:

1. **Accept — ready to ship** (1 crisp sentence naming the viewing context).
2. **Why it works** (3–4 short bullets drawn from supplied facts).
3. **Why the minor quirk stands** (1–2 short lines calibrating it to display size or stated style).
4. Optional single-line note if only written inspection notes were supplied (do not list every unreported zone).

### Full audit template

```markdown
**Decision:** <Accept | Targeted repair | Regenerate | Hand off | Cannot inspect> — <1–2 sentence reason naming the main driver and viewing stakes>.

### Findings (worst first)
1. **[Blocker] <Short title>** *(Axis: <...> | Region: <...>)*
   - **Seen:** <exact observable detail from the file or supplied check>.
   - **Why it matters:** <effect at actual viewing size/stakes, or brief violation>.
   - **Next step:** <cheapest exact action: local mask, composite onto master, deterministic tool, or regenerate>.
2. **[Repairable] ...**

### Not defects (optional — include when rebutting style complaints or pressure)
- <Brief-mandated element or negligible far-edge quirk and why it stands.>

### Keep and protect
- <2–3 specific things that already work and must remain unchanged.>

### Recommended action
- <Ordered 1–3 steps, noting the master file to branch from and what to verify afterward.>

**Assumptions:** <one line, if any.>
**Not checked:** <one line listing what could not be verified.>
```

### Batch or multi-asset table

When reviewing 3 or more assets (for example, a cutout set), put a per-asset summary right under the opening line, and give every passing asset a plain `Accept` (never hedge it as provisional because sibling assets failed or because you read a written report):

```markdown
| Asset | Decision | Key issue(s) | Next step |
| --- | --- | --- | --- |
| `item-a.png` | Accept | None | Bundle as-is |
| `item-b.png` | Targeted repair | White edge fringe on dark surface; clipped shadow | Defringe and remove shadow; re-check on light and dark |
```

## Worked mini-examples (invented)

- **Anodized thermos (ecommerce hero):** Clean metal finish, wrong strap color, and a stray mark on the table—1–2 isolated faults on a crisp base → **Targeted repair** (tight mask on strap, clone-out table mark, keep finish untouched).
- **Trailhead pamphlet panel:** Crisp illustrated pine border, but two dozen lines of elevation statistics and a scannable ticket code warped after repeated inpaint tries → **Hand off to a non-AI tool** (typeset table and generate the real code in layout software; keep pine border only after confirming print resolution and bleed).
- **Architect studio portrait edit (shirt recolor):** New navy shirt matches light cleanly, but the subject's watchband shifted and forehead texture turned waxy → **Targeted repair from original master** (reject edited file as master; composite only the navy shirt patch onto the original photo and inspect collar seam).
