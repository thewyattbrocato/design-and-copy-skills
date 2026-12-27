# Open Graph Card Production Brief — `pgdiff` v1.0 Launch

## 1. Canvas & Export Specs
- **Master:** **1200 × 630 px** (1.91:1), **PNG**, **sRGB**, solid opaque background (no alpha/transparency).
- **Target file size:** **200–350 KB** (hard cap ~1 MB for fast mobile link previews).
- **Do not bake in:** rounded corners, drop shadows outside the frame, or transparent edges.

## 2. Title–Image Pairing (No Duplication)
- **Card text (2 items max):** `pgdiff` + `v1.0`. Nothing else — no taglines, feature bullets, or "free open-source CLI" copy on the graphic.
- **Paired title & description (outside the image):** carry the framing and promise — that `pgdiff` is a free, open-source CLI for previewing Postgres schema diffs before you deploy (introducing v1.0).

## 3. Composition & Element Budget
Hold the frame to **2–3 elements** on a quiet, flat ground:
1. **Dominant focal mark (40–60% of frame):** one bold, simplified geometric diff symbol (two stacked or split abstract bands/rows suggesting removed vs. added structure — **not** readable SQL, real table names, or fabricated CLI flags).
2. **Short identity lockup:** `pgdiff` in a heavy, high-x-height sans or clean geometric monospace paired with a crisp `v1.0` tag. Keep both centered inside the safe square core (below) so cropping never separates them.
3. **Value & accent:** design in **grayscale first** (high-contrast light elements on a dark ground, or dark on light) with **one** restrained accent color to distinguish the diff cue. Avoid mid-tone-on-mid-tone contrast.

**Keep off the card:** 40-line terminal dumps, tiny code screenshots, neon database/padlock clichés, invented schema examples, star/download counts, benchmarks, dates, or quotes.

## 4. Safe Zones & Multi-Platform Crops

| Surface | Expected framing | Constraint |
| :--- | :--- | :--- |
| **LinkedIn** | 1200 × 627 px (~3 px vertical trim) | Safe inside central 1080 × 600 px |
| **X (`summary_large_image`)** | Closer to 16:9 / 2:1 (trims ~15–22 px top/bottom or sides) | Safe inside central 1080 × 600 px |
| **Slack** | Compact link embed; can downscale or crop toward **1:1** / 3:2 | `pgdiff`, `v1.0`, and core diff mark must sit inside the **central 630 × 630 px** square |
| **Newsletter archive** | Grid thumbnail, often **3:2** or compact **1:1** | Same central 630 × 630 px square keeps identity intact |

- **Light & dark feed separation:** verify the outer card perimeter stays distinct on both light and dark UI backgrounds (if using a dark canvas, ensure clear separation against dark Slack/X themes — e.g., a crisp thin inset edge or lifted ground value — without risking edge-clipping of content).

## 5. Required Metadata & Pre-Launch QA
- **HTML tags:**
  - `og:image` (absolute HTTPS URL to the 1200 × 630 PNG)
  - `og:image:width` = `1200`
  - `og:image:height` = `630`
  - `og:image:alt` = concise visual description (e.g., `"pgdiff v1.0 wordmark with a simplified schema diff icon"`)
  - `twitter:card` = `summary_large_image`
- **Visual checks before shipping:**
  1. Shrink preview to **~120–160 px wide** (mobile/chat card scale) and confirm `pgdiff`, `v1.0`, and the diff mark read in under a second.
  2. Convert to **grayscale and squint** — confirm figure/ground separation holds and edges stay legible on both light and dark feeds.
  3. Overlay **3:2** and **center-square (630 × 630 px)** crop boxes — confirm nothing critical touches or crosses the trim.
- **Crawler cache checks:** test the final live URL in **LinkedIn Post Inspector**, **X preview**, **Meta Sharing Debugger** (optional baseline for 1.91:1), a **test Slack paste**, and the **newsletter archive grid** (crawlers cache old previews aggressively).

*Notes:* (1) Because no brand palette or exact launch post title was supplied, treat the color direction as open to your existing brand system and confirm the final paired post title doesn't collapse to just "pgdiff v1.0." (2) Platform crop ratios and file limits change occasionally — confirm live preview behavior during the crawler checks above before publishing.
