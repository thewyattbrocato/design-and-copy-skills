Both export shortcuts break the graphic in different ways—one destroys **readability**, the other destroys **meaning**.

---

### 1. Why scaling down fails
Scaling `1920×1080` to fit a `1080px` width multiplies everything by **56.25%** (`1080 ÷ 1920`), giving a `1080×608px` graphic:

- **Unreadable text on phones:** `14px` body text drops to **~7.9px** (and smaller annotations/source text drop to ~5–6px). Instagram and LinkedIn are largely read on phones (~390px CSS width, or ~0.36× of `1080px`), which turns `7.9px` into **~2.9px rendered**—unreadable without pinch-zooming, and social compression smears thin strokes further.
- **Half the canvas goes unused:** Placed inside `1080×1350`, the graphic fills only **45%** of the height (742px of blank letterboxing). Inside `1080×1080`, it fills **56%** (472px wasted), giving up the vertical feed presence those ratios exist for.
- **Peripheral info becomes noise:** Side annotations and the source strip stop being readable while still cluttering the frame.

*(Note: Even at native `1920×1080`, `14px` is modest for a shareable explainer. Don't simply re-lay out with `14px` text at `1080px` wide—that still renders around `5px` on a phone.)*

---

### 2. Why center-cropping fails
Matching the target height slices away the outer columns before you even consider layout polish:

- **On `1080×1080`:** Keeping the `1080px` height discards **840px** of width (**420px per side — 44% of the canvas**).
- **On `1080×1350`:** Filling `1350px` tall forces a **1.25× upscale** (to `2400×1350`, softening raster assets and text) and discards **1,320px** (**660px per side — 55% of the canvas**).
- **It breaks the core premise:** A comparison of solar, wind, and battery storage only works when all three are visible to compare. Showing wind alone leaves an incomplete story.
- **It severs supporting structure:** The title gets clipped, side annotations vanish or break mid-sentence, and the bottom source strip gets truncated—hurting credibility on technical/energy graphics.

---

### 3. How to handle each aspect ratio

Treat `1920×1080`, `1080×1350`, and `1080×1080` as **three recomposed layouts sharing the same source content and design system** (colors, icons, metrics, copy), not resized exports of one artboard.

#### Set mobile-first type sizes on `1080px`-wide canvases
| Element | Target size (`1080px` canvas) | Approx. size on a ~390px phone |
|---|---|---|
| Headline | `52–68px` | ~19–25px |
| Column / row title | `32–40px` | ~12–14px |
| Body / bullets | `26–32px` | ~9.5–11.5px |
| Source strip | `20–22px` min (high contrast) | ~7–8px |

---

#### Instagram — `1080×1350` (4:5 portrait)
Pick based on how dense the original annotations and bullets are:

- **Option A: Single-frame stacked rows** *(best if each technology boils down to 1 hero metric + 1–2 short lines)*
  - **Reflow 3 columns → 3 full-width horizontal rows** (Solar, Wind, Battery stacked top to bottom). Three `320px` side-by-side columns are too narrow for comfortable `28px` copy; stacked rows give ~`950px` of inner width per item (e.g., icon + label left, metric/copy right).
  - **Rough vertical budget (`1350px`):** `66px` top/bottom margins (`132px`) + headline/subhead (`185px`) + 3 rows at `285px` with `24px` gaps (`903px`) + concise source strip (`80px`) = `1300px`.
  - **Side annotations:** Fold only essential ones into a compact callout/badge inside the relevant row. Cut decorative notes or move deeper nuance into the caption.
  - **Source strip:** Shorten to one clean, readable line at the bottom (`20–22px`).

- **Option B: 5-slide carousel** *(better if you want to keep the full depth and side annotations)*
  - **Slide 1:** Title + quick 3-way snapshot (1 key figure per technology so the comparison reads immediately).
  - **Slides 2–4:** One slide each for Solar, Wind, and Battery—full room for visuals and the original side annotations.
  - **Slide 5:** Compact side-by-side summary table/matrix + full source citations.

---

#### LinkedIn — `1080×1080` (1:1 square)
Because square is **270px shorter** than 4:5, trying to cram all original text and annotations back in will squeeze type sizes right back down.

- **Option A: Single-frame condensed comparison** *(best as a feed teaser linking to the full wide explainer)*
  - Use **3 tighter stacked rows** (rough budget: `56px` top/bottom margins = `112px`, header `150px`, 3 rows at `215px` with `20px` gaps = `685px`, source strip `60px` = `1007px`, leaving ~`73px` of breathing room or a 1-line synthesis bar).
  - Use **3 narrow columns** *only* if you strip each column down to an icon, 1–2 word label, 1 big number, and a 2–4 word descriptor—no prose bullets.
  - **Move side annotations and caveats into the LinkedIn post body** rather than shrinking them onto the image.

- **Option B: Multi-slide PDF document** *(usually stronger for data-heavy explainers)*
  - Same 5-slide structure as the Instagram carousel, exported as a PDF. *(Practical shortcut: LinkedIn feeds also accept `1080×1350` portrait for both single images and PDF documents, so if you aren't locked into `1080×1080`, you can reuse the Instagram layout directly and maintain two masters instead of three.)*

---

### 4. Practical guardrails for the designer
1. **Preserve comparability when stacking:** Keep the same metric order, units/scales, left-aligned row anchors, and consistent color coding across Solar, Wind, and Battery so viewers can scan down as easily as they previously scanned across.
2. **Define a triage rule per asset:**
   - *Always keep:* Title, all 3 technologies, core comparison numbers, brief source credit.
   - *Reflow:* 3 side-by-side columns → 3 stacked horizontal rows (or carousel slides).
   - *Relocate:* Side annotations → inline badges, dedicated slide, or post caption.
3. **Build with reusable components, not duplicated flat artboards:** In Figma (Auto Layout/components) or HTML/SVG templates, link text/metrics/icons to shared components so copy edits don't drift across formats.
4. **Do a real-size legibility check:** Before exporting, zoom the artboard down to **~360–390px wide** on your screen. If you have to lean in or zoom to read the body text or source strip, trim the copy or move to a carousel.
