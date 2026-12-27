# pgdiff v1.0 — Open Graph Card Production Brief

## Export & Safe Zones
- **Master file:** `1200 × 630 px` (1.91:1), **PNG**, **sRGB**, solid opaque background (no alpha/transparency), target **200–350 KB** (hard cap ~1 MB).
- **Cross-channel crops:**
  - **LinkedIn:** `1200 × 627 px` (~3 px vertical trim).
  - **X (`summary_large_image`):** Closer to 16:9 / 2:1 (~15–22 px trimmed top/bottom, or slight side trims by card type).
  - **Slack & newsletter archive:** Often rendered as compact thumbnails or cropped to **3:2** or **center-square (1:1)**; do not bake rounded corners into the file.
- **Safe core:** Keep all essential content inside the central **1080 × 600 px** (inner ~80%) box, and stack/center the primary lockup + diff mark inside the central **630 × 630 px square** so clipped sides in Slack or archive grids never break identity.

## Composition (3-Element Ceiling)
1. **Focal anchor (~40–60% of frame):** Bold, high-x-height `pgdiff` wordmark paired with a crisp `v1.0` label (**2 tokens total** — no taglines, feature bullets, URLs, or body text).
2. **Supporting visual cue:** Minimal, abstract 2-bar structural schema-diff motif (one muted `-` removed bar beside/above one accented `+` added bar). Avoid 40-line terminal dumps, unreadable code screenshots, neon stock graphics, or fabricated error/warning banners.
3. **Quiet solid ground:** Single flat neutral backdrop with generous negative space.

## Title–Image Pairing
- **Divide the work:** The card delivers identity (`pgdiff`), release (`v1.0`), and the schema-diff cue at a one-second glance. The companion post title carries context (*free, open-source CLI that previews Postgres schema diffs before you deploy*).
- **No duplication:** Do not set the full post headline or CLI description on the graphic. Sanity-check both halves independently: hiding the title should still signal a Postgres-diff tool release; hiding the image should still explain why to click.

## Value Separation & Theme Check
- **Design in grayscale first:** Strong value contrast (dark mark on crisp light ground, or crisp light mark on deep dark neutral), plus **one restrained accent** reserved for the diff cue.
- **Light & dark feed edges:** Verify the outer rectangle does not melt into light or dark UI chrome on Slack, LinkedIn, X, or the newsletter archive (rely on tonal separation or a subtle inner hairline, not transparency).
- **Small-size legibility:** Preview at compact Slack/archive thumbnail width, squinted and in grayscale, to confirm `pgdiff`, `v1.0`, and the diff cue stay sharp.

## Facts & Constraints
- **Approved facts only:** `pgdiff`, `v1.0`, and the abstract schema-diff concept.
- **Exclude:** Unsupplied metrics, star/download counts, license labels, dates, awards, testimonials, or fake "breaking change" alerts.

## Metadata & Pre-Publish Check
- Declare `og:image`, `og:image:width` (`1200`), `og:image:height` (`630`), `og:image:alt` (concise factual description of the rendered card), and `twitter:card` (`summary_large_image`).
- Sign off using actual small-scale previews in light mode, dark mode, grayscale, and a center-square crop.

*Notes:*
1. **Assumptions:** Exact post title, brand palette, and typeface were not supplied—swap in your brand tokens while keeping the grayscale value gap and central `630 × 630 px` core.
2. **Cache refresh:** After deploy, run the live URL through LinkedIn Post Inspector, X's preview check, Meta Sharing Debugger, and a test Slack paste, since link crawlers cache old cards aggressively.
