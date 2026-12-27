Both approaches break the graphic for opposite reasons: **scaling down keeps all the content but makes it unreadable**, and **center-cropping keeps the text readable but destroys the comparison**.

---

### What goes wrong with each approach

#### 1. Scaling the 1920×1080 canvas down to fit width
* **Unreadable text—especially on phones:** Fitting `1920px` into `1080px` shrinks everything to **56.25%** (`1080 / 1920`), dropping `14px` body copy to **~7.9px**. On a typical `~390px`-wide phone screen, that `1080px` image renders at `~0.36×`—turning that text into roughly **~2.9 CSS px** tall.
* **Compression ruins thin strokes:** Social platforms re-encode uploads with lossy compression and chroma subsampling. Tiny body text, side annotations, and source-strip links smear into blurry artifacts.
* **Wasted canvas (letterboxing):** A scaled `1920×1080` graphic is only `~608px` tall:
  * On **1080×1350 (4:5)**, **742px (~55%)** of the post height is empty bars.
  * On **1080×1080 (1:1)**, **472px (~44%)** of the post height is empty bars.

#### 2. Center-cropping to fill the frame
* **Breaks the core message:** A **3-column comparison** only works if all three columns are visible together.
  * On **1080×1080**, filling the height cuts **420px off each side (~44% of the width)**—leaving wind intact and slicing solar and battery storage off.
  * On **1080×1350**, scaling up `1.25×` to fill the height makes the graphic `2400×1350`, then cropping cuts **~55% of the original width (~528px per side)**—even worse.
* **Deletes context and attribution:** Both **side annotations** disappear completely, and the **bottom source strip** gets cut mid-line, leaving broken typography and removing credibility.
* **Looks broken in the feed:** Clipped borders and half-visible neighboring columns immediately read as a lazy cross-post.

---

### How to handle the three aspect ratios

Treat the `1920×1080` file as the **landscape master** (decks, articles, desktop embeds)—not as an export template. Build **modular components** (title block, icon/header, metric rows/cards, callouts, source line) with shared colors and fonts, then **recompose each aspect ratio** to fit its frame and viewing distance.

| Format | Best layout strategy | What changes from 1920×1080 |
| :--- | :--- | :--- |
| **1920×1080 (16:9)**<br>Decks, web, embeds | Keep the **3-column** layout with side annotations and bottom source strip. | Keep as master *(note: bump `14px` up to `18–24px` if it will ever be embedded inline in social feeds rather than viewed full-screen).* |
| **1080×1350 (4:5)**<br>Instagram | **Preferred: 5-slide carousel**<br>1. Title + one-chart/stat overview<br>2. Solar deep dive<br>3. Wind deep dive<br>4. Battery storage deep dive<br>5. Side-by-side summary + full sources<br><br>**Single-image fallback: 3 stacked horizontal rows** (Solar → Wind → Battery Storage). | Don't force 3 narrow vertical columns (at `1080px` wide with ~64px margins and gutters, each column is only `~290px` wide). Horizontal rows give each item the full `~950px` width and keep the comparison legible. |
| **1080×1080 (1:1)**<br>LinkedIn | **3 stacked horizontal rows** arranged like a compact comparison matrix (same attributes aligned vertically across all three rows). *(Alternatively, upload the 4:5 carousel as a PDF document post.)* | Only use a 3-column layout here if you strip all prose down to a short title, an icon, and 1–2 headline stats per technology. |

---

### What to do with the extra elements

* **Side annotations:** They have nowhere to sit on narrow canvases. Either merge the essential ones **inline** directly under the stat they explain, replace them with short numbered markers (`¹`, `²`) tied to the footer, or move the nuance into the **post caption**.
* **Bottom source strip:** Keep a short, high-contrast attribution on the graphic (e.g., `Sources: EIA, Lazard (2025)`). Move full URLs, footnotes, and methodology into the post caption or the final carousel slide.
* **Margins:** Leave generous outer padding (~60–80px on a `1080px` canvas) so text never crowds the frame edge or gets clipped by UI overlays/profile-grid crops.

---

### Type sizes & quick pre-export check

Rather than shrinking `14px` from `1920px`, **re-set the typography for a `1080px` canvas** viewed on a phone (`~390px` wide):

* **Headline:** `56–72px` *(renders ~20–26 CSS px on phone)*
* **Section / tech labels:** `34–42px` *(~12–15 CSS px)*
* **Body / comparison text:** `26–32px` *(~9.5–11.5 CSS px)*
* **Source strip (minimum):** `18–22px`, medium/regular weight, high contrast *(~6.5–8 CSS px)*

Hitting those sizes means **editing copy down**—not squeezing text to fit. Before exporting any social graphic, zoom the `1080px` artboard out to **`~360–400px` wide** (or open it on your phone). If you have to pinch-zoom to read a label or source, either cut words or move that detail into a carousel slide or the caption.
