**Verdict: Do not export either version.** Both scaling down and center-cropping break the explainer—they turn readable data into illegible or incomplete graphics. Treat `1920x1080`, `1080x1350`, and `1080x1080` as **three separate layouts** built from the same verified facts, headline takeaway, and attribution.

---

### 1. What’s wrong with both shortcuts

#### Scaling the `1920x1080` canvas down to `1080px` wide
- **Unreadable text at feed size:** Fitting `1920px` into `1080px` scales everything to **56.25%** (`1080 / 1920`). Your `14px` body text drops to **~7.9px** on the exported file itself—and smaller once displayed inside a `~540px` feed column (**~4px** equivalent) or on a phone screen (**~3px**).
- **Source attribution effectively disappears:** An `11–12px` bottom source strip shrinks to **~6–7px**, leaving source, period, and units unreadable.
- **Dead vertical space (letterboxing):** A scaled `16:9` graphic is only `1080x608`. Padded inside `1080x1350`, **~55%** of the post (`742px`) is empty bars; inside `1080x1080`, **~44%** (`472px`) is wasted.

#### Center-cropping to fill the frame
- **Destroys the comparison spine:** Filling `1080x1080` at full `1080px` height slices off **`840px` horizontally (`420px` per side — 43.75%)**. Filling `1080x1350` is worse: scaling height up `1.25×` (`2400x1350`) and cropping to `1080px` slices off **`1,320px` (`660px` per side — 55%)**. A 3-way comparison only works when readers see Solar, Wind, and Battery storage against the **same attributes in the same order with aligned units**. Showing only the middle column breaks the headline premise and silently drops two categories.
- **Clips essential caveats and attribution:** Cropping both sides removes the **side annotations** (estimates, scope notes, assumptions) and chops the left and right ends off both the headline and the **bottom source strip**.
- **Still misses social text floors:** Even the surviving middle column keeps `14px` text (`~17.5px` if upscaled `1.25×` for `4:5`), which is still below the comfortable floor for mobile feeds.

---

### 2. How to handle `1080x1350` and `1080x1080`

Recompose each ratio around shared rules first, then pick the grid that fits its height and content density.

#### Shared rules for every `1080px`-wide export
- **Type floors (at `1080px` artboard width):** Set body and label text to **24–30px** (~12–15px at a `540px` display width; push toward the upper end for phone-heavy feeds) and minimum footnote/source text to **18–20px**. Keep all text horizontal and use `tabular-nums` so figures line up cleanly.
- **Safe margins:** Keep **60–90px** of clear outer margin (slightly more top/bottom on `4:5` portrait where feed captions or preview crops intrude). That leaves **`900–960px`** of usable content width.
- **Fold side annotations in:** Dedicated side-margin notes won’t fit beside narrow mobile layouts. Move essential qualifiers/estimates inline right under the item they modify, or consolidate them into a tight note line above the source strip. Cut decorative filler.
- **Keep parity and standalone attribution:** Every exported card must carry the **source name, date/period, units, and estimate/basis qualifier**—readers scrolling a feed will never see the `1920x1080` original. Never silently drop Solar, Wind, Battery storage, or any caveat. If meeting the text floor forces overflow, **cut words or split into a carousel**, never shrink the type.
- **Keep identical row/attribute order:** Compare the exact same traits in the exact same order across all three technologies, using restrained color (neutrals plus one accent; never color alone to distinguish technologies).

#### Ratio-by-ratio plan

| Canvas | Layout direction | Best pattern | What to watch |
| --- | --- | --- | --- |
| **`1920x1080` (16:9 wide)** | Keep as-is (assuming full-screen briefing use) | 3 side-by-side columns; headline across top; side annotations; full bottom source strip (`13–16px` body, `11–12px` source floor). | Fine for desktop decks/web briefings—just don't recycle this artboard directly for social feeds. |
| **`1080x1350` (4:5 portrait, Instagram)** | Reflow top-to-bottom | **Single card** (if concise): headline + scope subtitle -> **3 stacked horizontal bands** (Solar, Wind, Battery storage) *or* **attribute-by-attribute comparison rows** -> inline/bottom notes -> full source strip.<br>**Carousel** (if dense): Slide 1 overview snapshot showing all 3 categories; Slides 2–4 one technology per slide using identical row order; optional Slide 5 summary/notes. | Avoid 3 side-by-side columns: inside `900–960px` minus gutters, each column is only `~285–305px` wide (~18–23 chars per line at `24px`). Put the source/period/units strip and slide counter (`1/4`) on **every** carousel slide. |
| **`1080x1080` (1:1 square, LinkedIn)** | Compress vertically or paginate | **Single card** (short facts only): compact headline -> **3 stacked horizontal rows** (full `900–960px` width) with trimmed annotations -> bottom source strip. Only use a 3-column matrix if cells are ultra-short numbers/labels (`≥24px`), or a `2×2` grid if a genuine 4th summary block exists (never filler).<br>**Multi-slide carousel/PDF document** (dense facts): same structure as Instagram—overview with all 3 intact, then one focused slide per technology. | Square loses `270px` of height compared to `4:5`. If your side annotations or attribute count force you under `24px`, switch to a LinkedIn PDF carousel rather than deleting caveats or a technology column. |

**Practical handoff for your designer:** Keep one source sheet of approved facts, units, annotations, and citations, then build **three explicit artboards** (`1920x1080`, `1080x1350`, `1080x1080`—plus matching carousel templates if dense) and inspect the final PNGs/PDFs shrunk to phone width before publishing. If you share the actual content/attributes from the graphic, I can map out the exact row layout or carousel split for both ratios.
