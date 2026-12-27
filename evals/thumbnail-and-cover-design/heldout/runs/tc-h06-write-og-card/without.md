# Production Brief: `pgdiff` v1.0 Launch OG Card

## Objective
Produce one canonical link-preview card for the `pgdiff` v1.0 launch post that reads cleanly in under a second at thumbnail scale across **Slack, LinkedIn, X, and the newsletter archive**.

## Allowed Facts & Copy Rules
Use **only** the verified facts below on the card and in metadata:
- Product name: `pgdiff`
- Category: free, open-source CLI
- Function: previews Postgres schema diffs before you deploy
- Release: v1.0 launch post

Do **not** invent metrics, GitHub star counts, license names, install commands, benchmarks, logos/badges, or sample CLI flags/table schemas presented as real output.

## Recommended On-Card Copy (12 words total)
1. **Eyebrow (tertiary):** `FREE · OPEN-SOURCE CLI`
2. **Headline (dominant):** `pgdiff v1.0`
3. **Subline (secondary):** `Preview Postgres schema diffs before you deploy.`

## Specs & Safe Zone
- **Canvas:** `1200 × 630 px` (`1.91:1` aspect ratio), sRGB, opaque background (no alpha).
- **Export format:** PNG-24 (best for crisp text and diff lines), target **< 500 KB** (hard ceiling `< 1 MB` for fast unfurling). Use a versioned filename (`pgdiff-v1-0.png`) to avoid stale caches.
- **Safe zone:** `64 px` padding on all sides (active content area: `1072 × 502 px`). This clears:
  - X’s `2:1` crop (~`15 px` trimmed top/bottom)
  - `16:9` newsletter thumbnail crops (~`40 px` trimmed left/right)
- **Corner clearance:** Keep the bottom-left zone (~`280 × 64 px` inside the canvas edge) free of essential text; X overlays the domain label there.

## Visual Direction & Hierarchy
- **Layout:** Left-aligned text stack (≈60% width) with generous whitespace, paired with a minimal right-side diff motif (≈35–40% width). No browser chrome, window dots, drop-shadow clutter, or busy gradients.
- **Diff motif:** Abstract added/removed lines (`+` / `−` bars or muted placeholder lines) communicating “schema diff” without faking real SQL output—swap in a real, verified v1.0 snippet only if engineering supplies one.
- **Type scale (must stay legible at ~360 px wide / 0.3× scale):**
  - `pgdiff v1.0`: `80–96 px` (monospace or brand wordmark; renders ~24–29 px at thumbnail width)
  - Subline: `42–50 px` clean sans-serif (renders ~13–15 px)
  - Eyebrow: `28–32 px` tracked uppercase (minimum floor so it stays readable on Slack mobile)
  - Max 2 font families.
- **Surface & contrast:** Single high-contrast dark **or** light background (body/subline ≥ `4.5:1`; headline ≥ `7:1`). Add a subtle `1 px` inner border/edge so the card holds its boundary on both white feeds (LinkedIn, light newsletter/Slack) and dark feeds (X, dark Slack).

## Metadata & Accessibility Handoff
```html
<meta property="og:type" content="article" />
<meta property="og:title" content="pgdiff v1.0 — Preview Postgres schema diffs before you deploy" />
<meta property="og:description" content="Meet pgdiff v1.0, a free open-source CLI that previews Postgres schema diffs before you deploy." />
<meta property="og:image" content="https://<your-domain>/og/pgdiff-v1-0.png" />
<meta property="og:image:type" content="image/png" />
<meta property="og:image:width" content="1200" />
<meta property="og:image:height" content="630" />
<meta property="og:image:alt" content="pgdiff v1.0 launch card: Preview Postgres schema diffs before you deploy. Free, open-source CLI." />

<meta name="twitter:card" content="summary_large_image" />
<meta name="twitter:title" content="pgdiff v1.0 — Preview Postgres schema diffs before you deploy" />
<meta name="twitter:description" content="Meet pgdiff v1.0, a free open-source CLI that previews Postgres schema diffs before you deploy." />
<meta name="twitter:image" content="https://<your-domain>/og/pgdiff-v1-0.png" />
<meta name="twitter:image:alt" content="pgdiff v1.0 launch card: Preview Postgres schema diffs before you deploy. Free, open-source CLI." />
```

## Channel Notes
- **Slack:** Unfurls inline at small width and caches strictly by URL; verify text contrast at `~360 px` wide in both light and dark themes.
- **LinkedIn:** Shows full `1.91:1` image above a light title strip; verify edge definition on `#FFFFFF` and refresh via LinkedIn Post Inspector if iterating.
- **X:** Uses `summary_large_image` (~`2:1` crop) with a bottom-left domain overlay on many clients; keep that corner clear and confirm dark-mode legibility.
- **Newsletter archive:** Render with explicit `width="1200" height="630"` and `alt` text to prevent layout shift; verify framing if the archive grid enforces `16:9` `object-cover` cropping.

## Deliverables & QA Checklist
1. Layered source file + exported `pgdiff-v1-0.png` (`1200 × 630`, sRGB, `< 500 KB`).
2. Thumbnail legibility check at `360 × 189 px` placed on both `#FFFFFF` and `#0F1419`.
3. Overlay check with simulated X bottom-left domain badge, `2:1` crop, and `16:9` crop.
4. Live unfurl verification against the public, unauthenticated launch URL in Slack, LinkedIn Post Inspector, X composer preview, and the newsletter archive template.

## Open Inputs Before Production
- Brand palette, font pairing, and logo mark (if any—otherwise monospace wordmark only).
- Final production image URL/domain for `og:image`.
- Optional verified `pgdiff` v1.0 diff snippet (if replacing the abstract `+`/`−` graphic).
- Confirmation on whether the newsletter archive requires a separate `1200 × 675` (`16:9`) export.
