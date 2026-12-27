### Open Graph Card Production Brief — `pgdiff` v1.0 Launch

#### 1. Canvas & Export
- **Master dimensions:** `1200 × 630 px` (`1.91:1`).
- **Format & color:** PNG (sharp vector/type edges), **sRGB**, opaque background (**no alpha/transparency**).
- **File weight:** Target `200–350 KB` (`< 1 MB` hard cap) for fast mobile previews.

#### 2. Cross-Platform Crops & Safe Zones
| Surface | Expected behavior | Safe-zone rule |
| --- | --- | --- |
| **LinkedIn** | `1200 × 627 px` (~3 px vertical trim) | Keep all edges free of thin borders that look uneven if trimmed. |
| **X (`summary_large_image`)** | Closer to `16:9`–`2:1` (trims ~15–22 px top/bottom, or sides by card type) | Keep copy and mark inside the central **`1080 × 600 px`** safe core, avoiding outer 10% margins (~inner 80% box). |
| **Slack & newsletter archive** | Compact thumbnails; may crop to **`3:2`** or **`1:1` center-square** | Stack or center the primary `pgdiff v1.0` + diff mark inside the central **`630 × 630 px`** square so cropped sides never break recognition. |

#### 3. Visual Concept & Job Split
- **Divide work with the post title:** Let the paired title/description carry the context (`free, open-source CLI`, `preview Postgres schema diffs before you deploy`). Keep the card focused on instant tool recognition and one visual cue — do **not** repeat the post headline inside the image.
- **Suggested paired post title (example only):** *"Introducing pgdiff v1.0: Preview Postgres Schema Diffs Before You Deploy"*
- **3-element ceiling & 2-word budget:**
  1. **Focal anchor (40–60% of frame):** Bold, high-x-height sans **`pgdiff`** wordmark + compact **`v1.0`** label (**2 words total**).
  2. **Supporting cue:** One clean, stylized **2-bar structural diff mark** showing a removed vs. added state with literal **`−`** and **`+`** glyphs (conveys "schema diff" at tiny scale and stays readable for color-blind viewers and in grayscale).
  3. **Ground / frame:** Solid high-contrast background with quiet negative space and a subtle contrasting edge so the card does not melt into light-mode feeds (LinkedIn/newsletter) or dark-mode feeds (Slack/X).
- **Stacked layout for crop safety:** Place the compact diff mark directly above or tight beside **`pgdiff v1.0`**, vertically centered inside the `630 × 630 px` core.
- **Value & color:** Lock **grayscale value contrast first** (crisp light-on-dark *or* dark-on-light, strong silhouette when squinted). Restrict color to one restrained accent (or standard muted `−` / `+` pair anchored by high-contrast glyphs).

#### 4. Do Not Include
- Terminal dumps, multi-line code/SQL screenshots, or invented table/column names.
- Body sentences, taglines, feature bullets, or `"Free • Open-Source • CLI"` pill rows.
- Invented metrics, star counts, benchmarks, dates, license badges, fake error alerts, or starburst stickers.
- Logos, mascots, or baked-in rounded corners not supplied by your brand system.

#### 5. Required HTML Metadata
- `og:image` (absolute HTTPS URL to the PNG)
- `og:image:width` = `1200`
- `og:image:height` = `630`
- `og:image:alt` = concise visual description (e.g., `"pgdiff v1.0 wordmark with a stylized minus-and-plus schema diff mark."`)
- `twitter:card` = `summary_large_image`

#### 6. Pre-Launch QA
- **Legibility:** Preview at compact Slack/newsletter thumbnail width (~`120–160 px`) in **grayscale**, squinted, and against both **light and dark** UI backgrounds.
- **Crop check:** Mask the master to `1:1` (`630 × 630` center) and `2:1` to confirm nothing clips.
- **Live crawler test:** Verify the published URL via LinkedIn Post Inspector, X card preview, a test Slack paste, and the newsletter archive grid before sharing.

> **Notes:** (1) *Assumption:* Exact launch title and brand palette/typeface were not supplied, so use your existing brand colors/font tokens as long as value contrast passes grayscale and light/dark checks, and re-check non-duplication once the final post title is locked. (2) *Cache hygiene:* If you update the card after publishing, bump the filename or query string and re-run inspectors — Slack, LinkedIn, and X cache old previews aggressively (and double-check live platform crop specs before a major release).
