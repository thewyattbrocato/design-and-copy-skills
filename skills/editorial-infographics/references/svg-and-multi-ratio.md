# Inline SVG craft and multi-ratio recomposition

Use this reference when authoring self-contained HTML/SVG infographics or adapting one graphic across multiple canvas sizes.

## 1. Self-contained HTML and inline SVG hygiene

- **Canvas framing:** Match the requested output ratio explicitly. When a portrait or square card must be inspected inside a landscape viewport (for example `1280x800`), center the card with a quiet neutral page background and cap its height so the entire card, border and footer fit inside the frame with zero clipping or scrolling.
- **External assets:** Zero remote fonts, CDN scripts or external images. Use clean system font stacks (`system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif`, optional serif/mono only when it clarifies hierarchy).
- **SVG `viewBox`:** Always declare an explicit integer `viewBox="0 0 W H"` plus responsive CSS (`width: 100%; height: auto; display: block;`) so geometry scales cleanly and remains editable. Group layers semantically (`<g id="axis">`, `<g id="connectors">`, `<g id="nodes">`, `<g id="labels">`).
- **Arrows and connectors:** Define crisp `<marker>` arrowheads inside `<defs>` (matching line stroke color and weight). Keep paths orthogonal or gentle arcs with generous padding from text bounds so lines never strike through letters.
- **Zero label overlap:** Reserve explicit vertical bands for titles, upper labels, axis line, lower labels and footnotes. Measure text lengths conservatively (`~0.55-0.65 * font-size` per average character) and wrap lines with `<tspan x="..." dy="1.3em">` rather than letting text run past the `viewBox` edge.
- **Flat solid marks:** Avoid drop-shadow filters, glossy gradients, faux 3D extrusions and clipped background photos. Use subtle 1px structural rules (`#d8d8d4` or similar) and restrained tinted regions (`#f5f4f0`) to separate bands quietly.

## 2. Palette and legibility floors

- **Color budget (default starting point):**
  - Canvas background: soft off-white (`#fafaf8` or `#ffffff`).
  - Primary ink: dark neutral (`#18181b` or `#1f2428`).
  - Secondary/muted ink: medium gray (`#52525b` or `#5f666e`), maintaining readable contrast (4.5:1+ for body/caption text).
  - Structural rules/tracks: light gray (`#d4d4d8` / `#e4e4e7`).
  - One primary accent hue (e.g., deep teal, rust, slate blue, forest green) for key figures, primary progress/share bars, active connectors or headline kicker. For two-sided comparisons or myth-vs-reality, add at most one quiet contrasting secondary tone — never encode status or category by hue alone (always pair with text labels, stroke style or marker shape).
- **Legibility floors (starting points at final display/export size):**
  - Landscape briefing (`1280x800` / `1920x1080`): headline 26-38px, key callout numbers 28-44px, body/node text 13-16px, source footer 11-12px (never below 11px inside a scaled SVG).
  - Social feed exports (`1080x1350` portrait, `1080x1080` square): body 24-30px at 1080px artboard width (equivalent to ~13-15px on a 540px phone display), minimum footnote ~18-20px at 1080px wide.
  - Print handouts (US Letter / A4): body 9.5-11pt, labels/footnotes 8pt absolute floor, keep generous print margins (0.5-0.75in) and confirm readability in grayscale.
- **Numbers:** Apply `font-variant-numeric: tabular-nums;` in CSS where numbers align in rows or columns.

## 3. Multi-ratio recomposition (never shrink or crop)

Treat each aspect ratio as a separate layout problem sharing the **same verified facts, takeaway and attribution**:

| Target ratio | Wrong shortcut | Proper recomposition |
| --- | --- | --- |
| **16:9 / landscape** (web briefing, desktop deck, header) | Cramming long vertical prose into narrow columns | Wide 2-to-4-column layout or left-to-right timeline/process spine; headline and hero stats across the top band; footer strip at the bottom. |
| **4:5 portrait** (`1080x1350`, vertical social feed) | Scaling down the 16:9 canvas to half size (leaves unreadable single-digit pixel text) or side-cropping columns | Vertical top-to-bottom stack: headline + takeaway at top, stacked parallel cards or attribute-by-attribute rows in the middle, source line anchored inside bottom safe margin. Use a **swipeable multi-card carousel** if more than 3-4 comparison items compete for height. |
| **1:1 square** (`1080x1080`, LinkedIn/X feed card) | Clipping the margins off a wide graphic | Compact single-focus summary: hero headline + core 2x2 or 3-row metric grid (or one distilled chart/comparison) with side notes trimmed cleanly; keep required categories intact or explicitly split across a linked carousel. Anchor attribution inside safe edges. |

### Safe-margin checklist for social exports

- Leave **60-90px** clear outer margin on 1080px-wide canvases (top/bottom slightly larger on portrait stories/feeds where platform overlays or captions intrude).
- Keep exact source name, period and unit on **every** standalone exported card — a reader scrolling a feed will not see the original wide page.
- Verify parity: never silently drop a comparison category, caveat or "estimate" qualifier when tightening for a square frame; either keep it visibly or note it belongs on slide 2 of a carousel.
