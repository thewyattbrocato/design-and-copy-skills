# Production Brief: `pgdiff` v1.0 Launch OG Card

## 1. Goal & Scope
Single master Open Graph link-preview image for the `pgdiff` v1.0 launch post, built to unfurl cleanly across **Slack**, **LinkedIn**, **X**, and **newsletter archive embeds** with zero platform-specific crops breaking the message.

## 2. Approved Facts & Copy Constraints
Use **only** the facts below — do not add URLs, license names, star counts, dates, author names, benchmarks, or fabricated CLI flags.

- **Name:** `pgdiff` (lowercase)
- **Milestone:** `v1.0`
- **What it is:** Free, open-source CLI
- **Core promise:** Previews Postgres schema diffs before you deploy

### On-Card Text (3 tiers max, ≤ 12 words)
1. **Primary wordmark:** `pgdiff`
2. **Version / qualifier tag:** `v1.0` · `Free, open-source CLI` *(can split `v1.0` next to the wordmark and put `Free, open-source CLI` as a small eyebrow or footer line inside the safe zone)*
3. **One-line value prop:** `Preview Postgres schema diffs before you deploy.`

**Do not include:** CTA buttons, repo URLs, release dates, handles, testimonials, or paragraphs of body copy.

## 3. Canvas, Export & Safe Zone
| Spec | Requirement |
| --- | --- |
| **Master size** | `1200 × 630 px` (`1.91:1`, exact ratio matches LinkedIn's `1200 × 627 px` within ~1.5 px top/bottom crop) |
| **Safe zone** | Centered **`1040 × 490 px`** (`80 px` side margins, `70 px` top/bottom). Keep all text and the logo mark inside it. |
| **Bottom-left keep-out** | Avoid critical text or badges in the bottom-left **`220 × 60 px`** inside the image canvas (some X clients place a domain pill there). |
| **Background** | **Opaque, full-bleed** surface (no transparency) + subtle `1 px` inner stroke/edge tone so the card separates cleanly on both light and dark Slack/archive themes. |
| **Format & color** | **PNG-24, sRGB** (preferred for crisp type; JPEG fallback only if over budget). **Do not ship SVG or WebP alone** — unfurl/archive compatibility varies. |
| **File size** | Target **≤ 300 KB** (hard ceiling **< 1 MB**, well below platform 5 MB caps) for fast Slack unfurling and archive loads. |

## 4. Layout & Visual Direction
Asymmetric **60 / 40 split** so the card still reads cleanly on its own even when a platform hides or truncates the HTML title (especially X).

```text
+-------------------------------------------------------------------+
|  [80 px margin / 70 px top]                                       |
|  Free, open-source CLI                   .---------------------.  |
|                                          |  -  ████  (muted)   |  |
|  pgdiff   [v1.0]                         |  +  ██████ (accent) |  |
|                                          |     ███             |  |
|  Preview Postgres schema diffs           |  +  █████  (accent) |  |
|  before you deploy.                      '---------------------'  |
|                                                                   |
|  [bottom-left kept clear]                                         |
+-------------------------------------------------------------------+
```

- **Left (~60%):** Clear reading order — eyebrow → `pgdiff` + `v1.0` pill → value prop (2 lines max).
- **Right (~40%):** Restrained visual cue signaling "CLI + schema diff."
  - **Preferred default:** Abstract terminal window frame containing simple `+` / `-` diff bars (no fake SQL or invented flags).
  - **Optional upgrade:** Swap abstract bars for a verified **3–4 line snippet from real v1.0 output** supplied by engineering. Never mock up unverified syntax.
- **Typography floors** (sized to stay legible when Slack shrinks the card to `~360 px` wide, `0.3×` scale):
  - `pgdiff` wordmark: **`88–112 px`** (monospace or crisp geometric sans; use brand font if available)
  - Value prop: **`38–46 px`** (hard floor: `36 px`)
  - `v1.0` badge & `Free, open-source CLI`: **`30–34 px`** medium/semibold (hard floor: `28 px`)
  - Use tabular/clean spacing; no body copy under `28 px` except purely decorative chrome.
- **Color & contrast:**
  - Palette: `[TBD — apply brand tokens if available]`; otherwise a high-contrast dark slate or crisp light neutral surface with one restrained accent.
  - Text contrast: **≥ 4.5:1** minimum for small labels/eyebrow, **≥ 7:1** target for wordmark and headline to survive feed recompression.
  - **Color-blind safe diff cue:** Pair any add/remove colors with explicit **`+` / `-`** glyphs and distinct luminance/bar lengths — do not rely on red vs. green alone.

## 5. Channel-Specific Notes
| Channel | Render & Verification Check |
| --- | --- |
| **Slack** | Unfurls left-bordered at `~360–500 px` wide. Check headline legibility at **`360 px` wide** and card-edge separation on **both light and dark Slack themes**. |
| **LinkedIn** | Renders `1200 × 627 px` in feeds (`~504–555 px` desktop, smaller mobile). Ensure crispness after ~1.5 px top/bottom trim and validate in LinkedIn Post Inspector before launch (caches aggressively). |
| **X** | Requires `twitter:card="summary_large_image"` (otherwise X crops to a small square). Image must communicate *name + v1.0 + purpose* standalone, with bottom-left clear of essential text. |
| **Newsletter archive** | Embedded inline in `~600–680 px` columns and archive index grids on light/dark pages. Opaque frame + PNG format prevents invisible borders or unsupported-format breaks. |

## 6. HTML Metadata Hand-Off
Replace bracketed placeholders before publish; `og:image` must be an **absolute, public HTTPS URL** (no auth or hotlink blocks).

```html
<meta property="og:type" content="article" />
<meta property="og:title" content="pgdiff v1.0 — Preview Postgres schema diffs before you deploy" />
<meta property="og:description" content="A free, open-source CLI that previews Postgres schema diffs before you deploy." />
<meta property="og:url" content="[CANONICAL_POST_URL]" />
<meta property="og:image" content="[HTTPS_ABSOLUTE_IMAGE_URL]" />
<meta property="og:image:type" content="image/png" />
<meta property="og:image:width" content="1200" />
<meta property="og:image:height" content="630" />
<meta property="og:image:alt" content="pgdiff v1.0 — Free, open-source CLI that previews Postgres schema diffs before you deploy." />

<meta name="twitter:card" content="summary_large_image" />
<meta name="twitter:title" content="pgdiff v1.0 — Preview Postgres schema diffs before you deploy" />
<meta name="twitter:description" content="A free, open-source CLI that previews Postgres schema diffs before you deploy." />
<meta name="twitter:image" content="[HTTPS_ABSOLUTE_IMAGE_URL]" />
<meta name="twitter:image:alt" content="pgdiff v1.0 — Free, open-source CLI that previews Postgres schema diffs before you deploy." />
```

## 7. Open Inputs Needed Before Final Export
- Brand palette tokens & typeface (or confirm generic dark-terminal / light-editorial direction)
- Real 3–4 line `pgdiff` v1.0 CLI output (only if choosing actual output over abstract `+`/`-` bars)
- Final `[CANONICAL_POST_URL]` and `[HTTPS_ABSOLUTE_IMAGE_URL]` (plus optional `twitter:site` handle, if used)

## 8. Pre-Ship QA Checklist
- [ ] Readable in **< 1 second** when scaled down to **`360 px` wide**
- [ ] All text inside the `1040 × 490 px` safe zone; bottom-left `220 × 60 px` free of essential info
- [ ] Card edge clearly visible against both **`#FFFFFF`** and **`#121212`** backgrounds
- [ ] Diff cue distinguishable in **grayscale** (`+` / `-` glyphs visible, not color-only)
- [ ] Exported as opaque **sRGB PNG-24**, `1200 × 630 px`, **≤ 300 KB**
- [ ] No unverified facts, URLs, license claims, or placeholder strings left in art or meta tags
- [ ] Test unfurl live on a staging URL in Slack, LinkedIn Post Inspector, X, and the newsletter archive template
