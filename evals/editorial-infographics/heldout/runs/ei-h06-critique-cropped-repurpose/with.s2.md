**Verdict: neither approach is publish-ready.** Both sacrifice either legibility or the core comparison. Treat `1080x1350` and `1080x1080` as separate artboards recomposed from the same verified facts, headline takeaway, and source strip.

---

### 1. Why both shortcuts fail

#### Scaling down `1920x1080` to fit `1080px` wide
- **Unreadable text:** Scaling width by `1080 / 1920` (`0.5625×`) shrinks `14px` body text to **`~7.9px`** on the artboard (and any `11–12px` source line to `~6.2–6.8px`). On a phone feed displaying the image around `~390–540px` wide, that renders at roughly **`~3–4px`** effective size—illegible without pinch-zooming.
- **Wasted vertical space:** A scaled `16:9` graphic (`1080x608`) leaves **`742px`** of empty height in `1080x1350` (~55% blank) and **`472px`** in `1080x1080` (~44% blank), shrinking the explainer into a narrow horizontal band.

#### Center-cropping to fill height (`1080px` tall)
- **Breaks the comparison:** Keeping `1080px` height slices width down from `1920px` to **`1080px`** for `1:1` (losing **44%** of width) or **`864px`** for `4:5` (losing **55%** of width). Removing solar and battery storage turns a 3-way comparison into a wind-only fragment.
- **Silently drops context and attribution:** Side annotations (often holding units, assumptions, denominators, or estimate qualifiers) and the left/right edges of the bottom source strip get clipped. Feed readers never see the desktop original, so every standalone export must carry its own caveats and source.
- **Still misses mobile text floors:** An unscaled `1:1` crop keeps `14px` text, and upscaling an `864x1080` crop to `1080x1350` (`1.25×`) only reaches `~17.5px` (while softening raster exports). Both stay well below the `24–30px` social body floor.

---

### 2. Recomposition rules shared by both social sizes

Rebuild each ratio inside its own layout while preserving parity across all three:
- **Typography floors at `1080px` artboard width:** `24–30px` body/label text (reads like `~13–15px` at `540px` display width) and **`18–20px` minimum** for source/footnote text. Keep all text horizontal with clear headline-to-body hierarchy.
- **Safe margins:** Keep **`60–90px`** outer margin on `1080px`-wide canvases (slightly more top and bottom on `1080x1350` so platform UI overlays and captions don't clip the headline or footer).
- **Content parity:** Show the **exact same attributes in the exact same order** with aligned units (`font-variant-numeric: tabular-nums` for stacked/tabular figures). Never silently drop a technology, caveat, or "estimate" label to make text fit—tighten phrasing or split into a carousel instead.
- **Standalone attribution:** Keep the source name, period/date, units, and basis on **every** exported card (and every data slide in a carousel).
- **Restrained visual coding:** Neutrals plus one primary accent (or quiet paired tones), flat shapes, strong text contrast (`4.5:1+` for body/captions), and never distinguish solar, wind, and battery by color alone—always label each explicitly.

---

### 3. How to build each aspect ratio

| Target | Spine & layout | What to do with side annotations | Overflow rule |
| --- | --- | --- | --- |
| **`1920x1080`** (16:9 landscape, keep) | Headline + scope subtitle across top → 3 side-by-side columns → bottom source strip (`13–16px` body, `11–12px` floor for footer). | Keep beside their matching column/row. | Baseline master layout. |
| **`1080x1350`** (Instagram 4:5 portrait) | **Vertical stack:** headline + takeaway at top → **3 stacked horizontal cards** (Solar → Wind → Battery storage) or **attribute-by-attribute rows** in the middle → source strip anchored in the bottom safe margin. | Fold each annotation inline directly beneath or inside the card/row it qualifies (tightened to essentials). | If 3 cards + annotations won't fit at `24–30px` body text, split into a **4:5 swipeable carousel** (below). |
| **`1080x1080`** (LinkedIn 1:1 square) | **Compact 3-row horizontal summary:** `1080x1080` is `270px` shorter than `4:5`, so stack Solar, Wind, and Battery as 3 tight horizontal rows showing the core shared attributes only—avoid inventing a fake 4th card just to fill a `2x2` grid. | Condense verbose side notes into brief inline qualifiers without deleting caveats or units. | If the original is annotation-heavy, publish as a **1:1 multi-slide carousel** (e.g., LinkedIn PDF/document post) instead of cramming one square. |

#### Multi-slide carousel structure (when single-card text would drop below `24px`)
1. **Slide 1 (Overview):** One takeaway headline + compact 3-way snapshot showing only the headline comparison metric per technology, with a subtle `1/4` indicator and swipe cue so readers know details follow.
2. **Slides 2–4 (Solar, Wind, Battery storage):** One dedicated card per technology using the **identical row order, labels, units, and footer attribution**, with its side annotations folded in cleanly at `24–30px`.
3. **Optional Slide 5 (Summary):** Distilled side-by-side takeaway table and key caveat/methodology note.

---

### 4. Pre-export check
- Export from vector artboards per ratio (not cropped/scaled rasters of the `1920x1080` PNG).
- Confirm body text is **`≥ 24px`** and footnotes **`≥ 18px`** on every `1080px`-wide export (preview at ~`400px` wide on a phone before posting).
- Confirm all 3 technologies (or explicit `1/N` carousel continuity) and all caveats/estimate flags remain visible.
- Confirm source name, date/period, and units appear inside safe margins on every standalone card.
- Confirm horizontal text, `tabular-nums`, zero overlaps, and grayscale readability.
