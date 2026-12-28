### 1. Recommended Master Canvas & Placement

Because the source photo is a **tight** 4:5 frame (`1600 × 2000 px`), dropping it at 100% height inside a strict `4662 × 1998 px` 21:9 canvas fills `34.3%` of the width and leaves zero top/bottom margin for a header nav or shorter viewports.

**Recommended master: `5600 × 2400 px` (exact `21:9` / `7:3`, divisible by 32)**
This keeps the original `1600 × 2000 px` studio photo at **1:1 native pixels** (zero upscaling loss), adds vertical clearance for the nav bar and bottom fold, places the entire source cleanly inside the right third, and gives a sacrificial right margin for responsive `object-fit: cover` crops.

```text
0 px                                    1867 px             3733 px  3760 px           5360 px  5600 px
|← 0%                                   33.3%               66.7%    67.1%             95.7%    100% →|
+----------------------------------------------------------------------------------------------------+ 0 px
|                        TOP EXTENSION (+200 px / 8.3%): clean plaster (nav zone)                    |
+--------------------------------------------------------------------+- - - - - - - - -+------------+ 200 px
|                                               |                    |  ORIGINAL 4:5   |  RIGHT     |
|        LEFT COPY SAFE ZONE                    |   QUIET BUFFER     |  STUDIO PHOTO   |  MARGIN    |
|        x: 336–2576 px (6%–46%)                |   x: 2576–3733 px  |  1600 × 2000 px |  +240 px   |
|        Headline, subhead & CTA                |   (46%–66.7%)      |  (28.6% width,  |  (4.3%)    |
|        sit strictly on warm plaster           |   No copy / props  |   83.3% height) |  Key light |
|        above the oak table line               |   Cast-shadow zone |  ↖ top-right    |  falloff   |
|                                               |                    |    key light    |            |
| - - - - - - - - - - - - - - - - - - - - - - - + - - - - - - - - - -|                 |            | ~1750 px*
|       Bare matte oak (or flat linen)          |  Linen edge / fade |   [bowls/table] |            |
+--------------------------------------------------------------------+- - - - - - - - -+------------+ 2200 px
|                   BOTTOM EXTENSION (+200 px / 8.3%): linen drape / oak foreground                  |
+----------------------------------------------------------------------------------------------------+ 2400 px
*Align dashed table-back line to the actual y-coordinate of the rear oak edge in the source photo.
```

| Spec | Recommended (`5600 × 2400`) | Compact Alternative (`4662 × 1998`)* |
| :--- | :--- | :--- |
| **Aspect ratio** | Exact `21:9` (`7:3`) | Exact `21:9` (trims 1 px top/bottom from source) |
| **Source anchor** | `x = 3760–5360`, `y = 200–2200` | `x = 2812–4412`, `y = 0–1998` |
| **Extensions needed** | Left `3760` · Right `240` · Top `200` · Bottom `200` | Left `2812` · Right `250` · Top `0` · Bottom `0` |
| **Horizontal share of source** | `28.6%` (fully inside right third) | `34.3%` (left edge nudges to `60.3%`) |
| **When to use** | Default for tight studio shots + nav overlay | Only if spout/bowls already have ≥10% vertical margin |

*Adjustment note:* If the pitcher spout sits much closer to the top edge than the bowls sit to the bottom edge, shift vertically to **`240 px` top / `160 px` bottom**. If the ceramic cluster is off-center inside the 4:5 photo, nudge `x` so the **pitcher + bowls' visual center** sits near **`79%–83%`** (`4425–4650 px`) and the leftmost rim stays right of `x = 3733 px`.

---

### 2. Pre-Flight Source Audit & Core Pitfalls

Set up the working document in **16-bit RGB** (sRGB, or Adobe RGB / Display P3 master converted to sRGB on export) to avoid gradient banding in the plaster wall. Place the original `1600 × 2000 px` image as a **locked Smart Object / untouched top layer** so zero generative pixels ever alter the stoneware speckles, glaze sheen, rim geometry, or adjacent linen folds.

Three failure modes to guard against up front:

1. **The lighting–contrast paradox (top-right key vs. dark-ink copy):** Physical inverse-square falloff from a top-right light naturally darkens the far-left wall into mid-tone taupe/brown—killing contrast for dark-ink typography. Conversely, generating a fake window on the left breaks lighting physics. **Fix:** Imply a large, soft white bounce/V-flat off-camera left so the wall stays high-value and drops by only **~5–10% luminance (0.2–0.3 stops)** across the entire banner—never into heavy shadow.
2. **Table-line clutter behind copy:** If the oak edge or heavy linen creases run through the vertical middle of the left two-thirds, the headline/CTA lose quietness. **Fix:** Keep the copy block anchored above the rear table edge on the plaster wall, and **end the linen cloth softly near the right third** (`x ≈ 2900–3300 px`) so bare matte oak occupies the lower-left edge with far less texture noise. (Alternatively, continue linen flat and uncreased if the cloth fills most of the source foreground.)
3. **Single-shot outpainting drift:** Expanding `3760 px` left in one pass triggers hallucinated props (extra mugs, wheat stems, shadows), bowed table horizons, plaster repetition, and mismatched ISO grain. **Fix:** Stage the extension in overlapping passes (Section 3).

---

### 3. Staged Outpainting & Compositing Plan

**Overlap rule:** Give every pass **`128–256 px` overlap** into the adjacent finished region with a soft `32–64 px` feathered mask, and never expand more than **`~1000–1200 px`** in one pass along a geometric edge (like the table).

| Pass | Target Region (on `5600×2400`) | Purpose & Key Control |
| :--- | :--- | :--- |
| **1. Breathing Room** | Top `0–200`, Bottom `2200–2400`, Right `5360–5600` (each +`120–160 px` overlap) | Extend clean warm plaster up (nav clearance), oak/linen down (grounding), and soft top-right key light falloff right (`240 px` sacrificial margin). Generate 3–4 candidates per edge; keep lowest-detail match. |
| **2. Cast-Shadow Exit** | `x = 2900–3900` (~`860 px` left + `140 px` overlap) | **Highest-risk pass.** Lets the pitcher/bowls' top-right-lit cast shadow terminate naturally down-left across the linen onto the table. Match exact shadow angle, edge penumbra, and rear oak horizon line. |
| **3. Mid-Left Transition** | `x = 1800–3080` (~`1100 px` left + `180 px` overlap) | Transition linen softly off into bare warm oak (or flatten linen creases). Keep rear table edge dead straight via Photoshop perspective guides / ControlNet Lineart or Depth. |
| **4a. Inner-Left Wall & Table** | `x = 900–1980` (~`900 px` left + `180 px` overlap) | Continue straight oak plank grain softly and uninterrupted warm matte plaster. Zero props, zero bright spots, zero cracks. |
| **4b. Far-Left Negative Space** | `x = 0–1080` (~`900 px` left + `180 px` overlap) | Complete the quiet copy canvas. **Pro tip:** For the upper plaster wall across `x = 0–3200 px`, consider replacing/cleaning AI wall output with **frequency-separated, cloned plaster texture** sampled from the source wall—eliminates ghost shapes, blotches, and mottling while preserving authentic trowel grain. |
| **5. Seam, Tone & Optical Unification** | Full `5600 × 2400` frame | (a) Liquify/Transform any >4 px bow in the rear oak line; (b) lock the untouched Smart Object source with a soft feathered edge mask; (c) add a 16-bit masked Curves layer to keep left-wall luminance even and high-value (`|Δa|, |Δb| < 2` across the `x = 3760` seam in Lab); (d) match shallow depth-of-field blur (`~1–3 px` Lens/Gaussian blur on far plaster if source wall is softly out of focus); (e) lay **one unified monochrome fine grain layer** (1–2% Soft Light/Overlay) over the extended area (matched to source ISO noise) to hide AI smoothing and prevent 8-bit WebP/AVIF banding. |

#### Ready-to-Use Prompt Blocks & Tool Settings

- **Pass 1 (Top / Right / Bottom):**
  > *Continuation of a minimalist ceramic studio photograph. Smooth warm matte limewash plaster wall with subtle natural trowel grain and soft warm key light entering from upper right. Below, plain draped natural flax linen over a pale matte oak tabletop. Identical camera height, shallow depth of field, soft natural film grain.*
- **Pass 2–3 (Shadow Exit & Table Transition):**
  > *Seamless leftward extension of a pale oak tabletop and warm plaster studio wall. The soft cast shadow from the stoneware pitcher finishes naturally toward the lower left as the linen runner ends in a soft casual fold, revealing quiet matte oak. Keep rear table edge perfectly straight and horizontal. Soft ambient studio bounce fill from the left.*
- **Pass 4a–4b (Left Copy Negative Space):**
  > *Empty uninterrupted warm pale matte plaster wall above a straight, minimal pale oak table edge in soft even studio bounce light. Very subtle plaster texture, calm uniform mid-high brightness suitable for typography, matching fine photographic grain. No objects.*
- **Negative prompt (all passes):**
  > *props, ceramics, cups, plates, bowls, cutlery, flowers, dried wheat, olive branch, vase, window, sunbeam, lens flare, diagonal shadow, frame, shelf, baseboard, cracking, peeling paint, stain, dark vignette, banding, extra creases, text, watermark*
- **Starting parameters:**
  - *Photoshop Generative Fill:* keep prompts short and noun-based; generate 3–4 variations per selection; never highlight the full `3760 px` left span at once.
  - *Flux Fill / ComfyUI / SDXL inpaint-outpaint:* `mask feather: 32–64 px` at master scale, `guidance/CFG: 3.5–5.5` (prevents harsh contrast/saturation drift), `overlap: 128–256 px`, disable automatic contrast normalization between passes.

---

### 4. UI Integration, Contrast & Safe Zones

#### Contrast Targets for Dark-Ink Copy
Always measure against the **darkest pixel cluster** behind the copy container—not the average plaster tone. Check both headline ink and any muted subhead/eyebrow ink:

| Ink Role (Example) | On Pale Warm Plaster `#E6DDD1` (`L ≈ 0.73`) | On Slightly Shaded Plaster `#C8BAA8` (`L ≈ 0.50`) | On Darker Taupe Shadow `#A3927E` (`L ≈ 0.30`) |
| :--- | :---: | :---: | :---: |
| **Primary ink `#231F1C`** | **12.1:1** (AAA) | **8.6:1** (AAA) | 5.4:1 (AA only) |
| **Secondary ink `#4A423A`** | **7.4:1** (AAA) | **5.2:1** (AA) | **3.3:1 (Fail)** |

- **Target wall luminance floor in `x = 0–2900 px`:** stay at or lighter than roughly **`#C8BAA8` (sRGB relative luminance ≥ 0.50)** with very low local contrast.
- **Invisible CSS scrim safety net** (prevents contrast failure if copy wraps longer or gets localized; match RGB to your sampled plaster hex):
  ```css
  .hero::before {
    content: "";
    position: absolute;
    inset: 0;
    pointer-events: none;
    background: linear-gradient(
      90deg,
      rgba(230, 221, 209, 0.55) 0%,
      rgba(230, 221, 209, 0.22) 44%,
      rgba(230, 221, 209, 0) 64%
    );
  }
  ```
- **Keep all copy live HTML/CSS** (never baked into the raster image) for sharpness, accessibility, SEO, and responsive reflow.

#### Safe-Zone Grid & `16:9` Crop Math
- **Header / nav bar clearance:** top `0%–10%` (`~0–62 px` at `1440×617`, `0–82 px` at `1920×823`).
- **Desktop copy container:** left `6%`, `max-width: min(42vw, 620px)`, vertically centered within `26%–70%` (strictly above the oak table edge line).
- **Recommended `object-position`:** **`85% 50%`**. Check the math when a `16:9` viewport crops a `5600 × 2400` asset (`object-fit: cover` clips `1333 px` horizontally):
  - At **`85% 50%`**: crops `1133 px` left and **`200 px` right**—strictly inside the `240 px` sacrificial margin, so **zero ceramics clip**, while the original photo's left edge lands at **`61.6%`**, still leaving ~`20%` clean gutter past a `42%`-wide copy block.
  - At `50% 50%`: crops `667 px` right, slicing into the studio photo.
  - At `100% 50%`: pushes the ceramics further left (`56.9%`), crowding the CTA button.

#### Art-Directed Responsive Strategy
Do **not** scale one 21:9 crop down to mobile or stretch it onto 32:9 screens:

| Breakpoint / Viewport | Asset Strategy | Framing / CSS Note |
| :--- | :--- | :--- |
| **Ultrawide (`> 1920 px`)** | `2560–3840w` exact `21:9` | Cap hero height softly via `max-width: 2100px; margin: 0 auto;` inside a section whose `background-color` matches the left-edge plaster hex—prevents vertical cropping of the pitcher spout on `32:9` monitors. |
| **Desktop / Laptop (`1024–1920 px`)** | `1280w`, `1920w`, `2560w` exact `21:9` | Ideal container height via `height: clamp(460px, 42.857vw, 760px)` (exact `9/21 = 42.857vw`) or `aspect-ratio: 21 / 9`. If a taller `min-height` is required, use `object-position: 85% 50%`. |
| **Tablet (`768–1023 px`)** | Custom **`16:9` or `3:2` crop** from master | Drop far-left empty wall so ceramics stay legible instead of collapsing to a `329 px`-tall ribbon. |
| **Mobile (`< 768 px`)** | Original **`4:5` photo** (`1600×2000`) | **Stack** headline + CTA on solid matching warm plaster above or below the photo—never overlay dark ink on a cramped vertical crop. |

---

### 5. Export Matrix & Delivery Specs

Keep the layered **16-bit PSD/TIFF (`5600 × 2400 px`)** archived; never ship the master directly.

- **Exact `21:9` desktop `srcset` widths:** `1280 × 549`, `1440 × 617`, `1920 × 823`, `2560 × 1097` *(trim 8–9 px top/bottom if a CMS enforces `2560 × 1080` / `64:27`)*, `3840 × 1646`.
- **Formats & quality:** **AVIF** (q60–72) → **WebP** (q80–85) → progressive **JPEG** fallback (q82–86). Quiet plaster compresses tightly—target **`120–250 KB`** for `1920w–2560w` (hard ceiling `~350 KB` for LCP).
- **HTML loading hints:**
  - Preload the active `<picture>` hero source with `media` queries (`<link rel="preload" as="image" ...>`).
  - On the `<img>`: `fetchpriority="high"`, `loading="eager"`, `decoding="async"`, explicit `width` and `height` (zero CLS), and a descriptive `alt` (e.g., *"Speckled stoneware pitcher and two nesting ceramic bowls on a linen-draped oak table"* — or `alt=""` if marked purely decorative).
  - Set the hero wrapper `background-color` to the exact left-edge plaster hex to eliminate white load flash.

---

### 6. Pre-Handoff QA Checklist

1. **200% seam inspection:** Pan down `x = 3760 px` and every pass boundary—check for double-sharpness cliffs, color shifts, repeated plaster blotches, or speckle halos.
2. **Flip horizontal + 25% thumbnail view:** Exposes bowed table horizons, unintended dark patches, or distracting brightness hotspots behind the text zone immediately.
3. **Worst-case contrast audit:** Eyedropper the darkest plaster spot behind actual headline, subhead, nav link, and CTA button text (including hover/focus states and longest expected translation); verify ≥ 4.5:1 AA (≥ 7:1 AAA target for primary headline).
4. **Cross-viewport crop test:** Inspect at `2560×1440`, `1920×1080`, `1440×900`, `1280×720`, `1024×768`, and `390×844` for spout/bowl clearance, nav overlap, and button-to-shadow spacing.
5. **Banding check on exported AVIF/WebP:** Open the compressed 8-bit files in a dim room; if stair-stepping appears across the plaster gradient, bump subtle monochrome grain by +0.5%–1% before re-exporting.
6. **Product fidelity diff:** Toggle the untouched source Smart Object layer off/on—pitcher speckles, rim profile, bowls, and linen immediately around the ceramics must remain 100% pixel-identical.
