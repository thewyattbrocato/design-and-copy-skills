Both shortcuts break the graphic in different ways—one breaks **legibility and feed presence**, the other breaks **meaning and accuracy**. Treat the 1920×1080 version as a desktop/deck master, then **reflow and re-typeset** native layouts for 1:1 and 4:5 from the same shared components and data.

---

### 1. Why both proposed approaches fail

| Metric | Scale down to fit 1080px wide | Center-crop 1:1 (`1080×1080`) | Center-crop 4:5 (`1080×1350`) |
|---|---|---|---|
| **Scale factor** | `0.5625×` (`1080/1920`) | `1.0×` | `1.25×` upscale (`2400×1350` before crop) |
| **Canvas height filled / wasted** | `608px` used → **472px** dead space on 1:1 (**44%**); **742px** dead space on 4:5 (**55%**) | Full height filled | Full height filled (softens rasterized exports) |
| **Original width kept / lost** | 100% kept | **56.25%** kept (`420px` sliced off *each* side) | **45%** kept (`528px` sliced off *each* side) |
| **Body text on 1080px canvas** | `7.9px` | `14px` | `17.5px` (upscaled from `14px`) |
| **Effective text on a ~390px phone** | **~2.8px** (unreadable without zooming) | **~5.1px** (still far too small) | **~6.3px** (still too small) |

**Scaling down**
- **Unreadable text and fragile details:** Even if `7.9px` looks faintly readable on a laptop monitor while exporting, phone feeds shrink a 1080px image by ~`0.36×`—turning `14px` desktop text down to **~2.8px**. Platform JPEG/WebP recompression then smears the glyphs and blurs thin strokes/borders into fuzzy gray lines.
- **Wastes feed real estate:** Letterboxing a 16:9 image inside a 4:5 post forfeits over half the vertical height that makes portrait posts stop the scroll.

**Center-cropping**
- **Destroys the thesis:** The graphic's entire purpose is comparing *three* options. Keeping the center cuts off Solar and Battery Storage (leaving only Wind plus clipped slivers), turning a comparison into a broken single-column excerpt.
- **Cuts off annotations and attribution:** Both side annotations sit squarely inside the discarded `420px` / `528px` outer strips, and the bottom source strip gets truncated mid-citation—hurting both comprehension and credibility.
- **Still misses mobile text size:** Even inside the surviving middle column, `14px` on a `1080px` canvas renders around `5–6px` on a phone.

---

### 2. Target typography & layout baseline for 1080px-wide social feeds

Before reflowing, reset the type scale for **phone-distance reading** (assuming a ~390px viewport):

- **Headline:** `56–72px`
- **Column / card titles:** `34–42px`
- **Body / comparison points:** `28–36px` (~`10–13px` rendered on a phone; don't drop below `26px`)
- **Annotations / source strip:** `20–24px` (~`7.5–8.7px` on a phone—only for short, high-contrast metadata, never dense sentences)
- **Outer margins / safe area:** `60–80px` (keep critical titles and citations off the outer edges so carousel indicators/overlays and profile-grid thumbnail crops don't clip them)
- **Export & contrast:** Export **PNG** (not lossy JPEG) so sharp edges survive social recompression, and keep body/footnote contrast high (≥ 4.5:1) so muted labels don't wash out on dimmer phone screens.

---

### 3. How to adapt each aspect ratio

First pick **single image vs. carousel** based on copy density:
- **Single graphic** works if each technology only needs **1–2 headline stats + a short phrase (<10 words)**.
- **Carousel / PDF document** is the better call if all side annotations, nuances, and caveats actually need to stay readable.

#### LinkedIn Square (`1080×1080`, 1:1)
- **Single-image layout (best default): 3 stacked horizontal rows.**
  - *Top (`~140–160px`):* Title + 1-line takeaway.
  - *Middle (`3 rows × ~240px`):* One full-width horizontal band per technology (Solar / Wind / Battery Storage), using a shared inner grid—e.g., color-coded badge + icon + name on the left, 2–3 aligned metrics/bars on the right. Full width (`~960px` usable) prevents cramped line breaks.
  - *Bottom (`~65–80px`):* Compact source strip.
- **Avoid 3 side-by-side columns *unless* ultra-minimal:** With `60px` outer margins and `24px` gutters, each column is only **`304px` wide**—fine for a big stat + 2–3 word label, too narrow for sentences.
- **Carousel alternative (LinkedIn PDF document):** Upload a 5-slide PDF (1080×1080, or 1080×1350 for extra mobile height):
  1. Cover + ultra-clean 3-way summary matrix
  2. Solar + its full annotation
  3. Wind + its full annotation
  4. Battery storage + its full annotation
  5. Side-by-side verdict/takeaway + full source strip

#### Instagram Portrait (`1080×1350`, 4:5)
You gain **270px of vertical height** over 1:1—use it for breathing room and legibility, not extra clutter.
- **Single-image layout: 3 stacked comparison cards.**
  - *Top (`~180–210px`):* Larger hook headline + 1-line framing subhead.
  - *Middle (`3 cards × ~290–310px`):* Stacked Solar, Wind, and Battery cards with generous internal padding and `30–36px` body text.
  - *Bottom (`~110–130px`):* Compact takeaway or key-note strip + short source line, keeping generous bottom/side clearance so preview crops and UI chrome don't overlap text.
- **Carousel alternative (strongest for dense explainers):** Same 5-slide narrative structure as LinkedIn (cover → Solar → Wind → Battery → summary + sources). Keep a consistent header progress bar or color-coded tab so swipers always know where they are.

---

### 4. What to do with side annotations and the bottom source strip

- **Side annotations → move inline or into the caption.**
  - Side-margin callouts force left-right eye scanning that collapses on narrow screens. Attach each note directly inside the Solar, Wind, or Battery row/card it explains as a short muted callout tag or single line.
  - If an annotation is a paragraph or technical caveat, replace it visually with a superscript (`¹`, `²`) and put the explanation in the **post caption** (and alt text).
- **Bottom source strip → shorten visually, link in caption.**
  - URLs and full bibliographic strings inside static images aren't clickable and shrink to unreadable specks. Keep the footer to `Source: [Org], [Year] · [Scope]` at `20–24px`, and place full citations, methodology, and clickable links in the post caption (or first comment on LinkedIn).

---

### 5. Fast workflow & QA check for the designer

1. **Build reusable components once:** In Figma (or similar), make one component per technology row/card plus shared text styles and color tokens, then arrange three artboards (`1920×1080`, `1080×1080`, `1080×1350`) with auto-layout—never flatten and resize a single canvas.
2. **Tighten copy before shrinking type:** If text overflows a stacked row at `28px`, cut words or move to a carousel—don't nudge the font down.
3. **Run the real-phone check before publishing:** AirDrop/send every draft PNG to a phone and view it at normal scroll distance without zooming. If you have to pinch to read a label, annotation, or source line, revise the layout.
