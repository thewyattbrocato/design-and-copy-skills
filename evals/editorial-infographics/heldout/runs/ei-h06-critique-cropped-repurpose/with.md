**Verdict: Neither approach is publish-ready.** Scaling breaks legibility and wastes roughly half the frame; center-cropping destroys the comparison, caveats, and source attribution. Recompose each aspect ratio as its own layout sharing the same verified facts, takeaway headline, and source line.

---

### 1. What's wrong with scaling down the `1920×1080` canvas

To fit a `1920px` width inside a `1080px` social canvas, you scale everything to **`0.5625×`** (`1080 / 1920`):

- **Unreadable type:** Your `14px` body text shrinks to **`~7.9px`** on the `1080px` export file — and down to **`~3–4px`** when displayed inside a `390–540px`-wide phone feed. Any side annotations or source text already smaller than `14px` drop even lower and turn into smudges.
- **Massive dead space:** At `0.5625×`, the graphic is only **`607.5px` tall**, leaving:
  - **`~742px` (55%)** empty vertical space in Instagram `1080×1350`
  - **`~472px` (~44%)** empty vertical space in LinkedIn `1080×1080`

*(Note: `14px` body text is fine on a `1920×1080` desktop/briefing view, where `13–16px` is readable near 1:1 — that pixel size just does not transfer to `1080px`-wide mobile feeds.)*

---

### 2. What's wrong with center-cropping

- **Severe horizontal loss:**
  - **`1080×1080` (at native `1080px` height):** Keeps `56.25%` of the width and chops **`420px` off each side (~44% gone)** — slicing off Solar and Battery Storage and leaving mostly Wind.
  - **`1080×1350` (scaled up `1.25×` to `2400×1350` to fill height):** Keeps only **`45%`** of the width (the middle **`864px`** of the original `1920px` canvas, losing **`528px` per side / 55% total**). If exported from a raster master instead of vector, that `1.25×` upscale also softens edges.
- **Breaks the core story:** Your structural spine is a **3-way parallel comparison**. Showing only the middle column turns it into an incomplete single-technology fragment with no comparison baseline.
- **Clips caveats and attribution:** Side annotations (often holding qualifiers, scopes, or "estimate" notes) get removed completely, and the ends of the spanning headline and bottom source strip (source name, period, units) get sheared off.

---

### 3. How to handle `1080×1350` and `1080×1080`

Reflow the layout for each canvas rather than shrinking or cropping it.

#### Shared baseline for both `1080px`-wide exports
- **Text floors (at `1080px` artboard width):** Body/label text **`24–30px`** (`~12–15px` at a `540px` display width; lean toward `28–30px` for comfortable phone reading), source/footnote minimum **`18–20px`**. Keep all text horizontal and use `tabular-nums` for aligned figures.
- **Safe margins:** Keep **`60–90px`** clear outer margin (slightly taller top/bottom padding on portrait feeds where platform overlays or captions intrude).
- **Content and evidence parity:** Every standalone card must keep:
  1. The takeaway headline (matching what the data supports)
  2. **All three categories** (Solar, Wind, Battery Storage) with the **same attributes in the same order and matching units**
  3. Any qualifier or caveat from the side annotations (never silently drop an "estimate" or scope note)
  4. The **full source name, date/period, and basis** inside the footer — feed readers will not see the original wide graphic
- **Overflow rule:** If everything won't fit above the text floor, tighten wording or split into a **swipeable multi-card carousel** rather than shrinking text below the floor.

#### Instagram `1080×1350` (4:5 portrait) — vertical stack
Reflow left-to-right columns into a top-to-bottom stack:
1. **Top band:** Headline takeaway + short scope/unit subtitle.
2. **Middle spine:** Either **3 stacked parallel cards** (Solar → Wind → Battery Storage) or **attribute-by-attribute rows** (better if readers compare one metric at a time across all three). Keep attribute order, units, and numeral weight identical across all three.
3. **Annotations:** Fold each side note directly beneath or beside the item it qualifies, or place them in one compact notes band directly under the stack.
4. **Bottom band:** Full source/period/basis strip inside the bottom safe margin.
- **If it overflows at `24–30px`:** Convert to a **4-slide carousel** (Slide 1: compact 3-way headline comparison; Slides 2–4: one slide per technology with full metrics and annotations; repeat source/period/unit footer on every slide).

#### LinkedIn `1080×1080` (1:1 square) — compact summary or carousel
Pick based on how dense your 3 columns and side annotations are:
- **Single card (when copy is concise):** Headline takeaway at top, then either **3 compact stacked horizontal rows** (Solar, Wind, Battery Storage) or a **2×2 grid** (three technology tiles + one tile for the key takeaway/caveat/legend), trimming verbose side prose while keeping caveats and the source strip intact.
- **Multi-card carousel / PDF document post (when full side notes matter):** Better fit on LinkedIn if a single square can't hold all detail at `24–30px`. Put the distilled 3-way summary on Slide 1 (explicitly noting that details/annotations continue on Slides 2–4), give each technology its own breathable slide, and repeat the source/period/unit footer on every slide.

---

### Side-by-side export plan

| Ratio / target | Layout spine | Body / footer floor | Side annotations | If content overflows |
| --- | --- | --- | --- | --- |
| **`1920×1080`** (16:9 landscape) | 3 side-by-side columns | `13–16px` / `11–12px` | Side rail next to columns | Trim copy or widen column rhythm |
| **`1080×1350`** (4:5 portrait) | Vertical stack (3 stacked cards or attribute rows) | `24–30px` / `18–20px` | Inline with each item or compact notes band | 4-slide carousel with footer on each slide |
| **`1080×1080`** (1:1 square) | 3 compact horizontal rows or 2×2 grid (3 items + takeaway/notes) | `24–30px` / `18–20px` | Distilled inline qualifiers; no orphaned prose | Multi-slide carousel / PDF doc with footer on each slide |

If your designer has the graphic in editable vector/SVG/HTML layers rather than a flattened image, build the three artboards from the same source-verified content block (separate canvas dimensions and grid rules per ratio, keeping all copy, units, and attribution locked in sync) so nothing gets dropped or drifted across platforms. If you want to share the actual column text, numbers, and annotations, I can map out the exact wireframe/band heights or code standalone SVG/HTML versions for all three ratios.
