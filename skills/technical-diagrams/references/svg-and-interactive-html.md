# Standalone SVG and interactive HTML diagrams

Load when creating a self-contained SVG figure or interactive HTML architecture walkthrough (for example rendered at 1280x800, printed, or viewed offline in a browser).

## Self-containment and offline rules

- Inline all CSS, SVG, and any JavaScript into one file with zero external CDN requests, icon fonts, Mermaid runtime scripts, or remote font imports.
- Use system font stacks (`system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif` and monospace `ui-monospace, SFMono-Regular, Menlo, monospace`).
- Keep semantic SVG accessibility in place: `role="img"`, an `aria-labelledby` pointing to `<title>` and `<desc>`.

## Layout geometry and legibility

- Set an explicit `viewBox` (for example `viewBox="0 0 1200 680"`) matched to the target aspect ratio and leave outer padding (starting point: 28 to 48 px) so nothing touches or clips the viewport border.
- Fit the entire diagram, title, concise status line, and any tiny key cleanly inside the target screen (commonly 1280x800) with no horizontal or vertical overflow required to read primary structure.
- Place nodes on a consistent grid before drawing connectors:
  - One primary reading direction (left to right for wide screens, top to bottom for stacked stages).
  - Equal gaps between peer nodes, generous column spacing for edge labels (at least 60 to 100 px clear gap between adjacent boxes so text never collides with borders).
  - Align horizontal flows on shared `y` centers so arrows stay straight rather than jagged.
- Route edges cleanly around boxes (orthogonal L-bends or gentle cubic/quadratic curves) with `<marker>` arrowheads whose `markerEnd` matches the stroke color and weight. In workflow and state diagrams, route happy paths and secondary/exit branches forward or downward so arrows rarely point upward or backward. Never run an arrow behind a label or across an unrelated node box.
- Place edge labels on a small opaque background pill (`<rect>` matching the canvas fill) or cleanly offset above/beside the line midpoint so labels never collide with strokes.
- Size text for reading at rendered scale:
  - Title: 20 to 24 px bold
  - Region/layer headings: 12 to 13 px uppercase or semibold
  - Node titles: 14 to 16 px semibold (prefer larger sizes when the canvas allows); node sub-labels: 12 px
  - Edge/transition labels: 11 to 12 px minimum (never microscopic 8 to 9 px text)
- Estimate box widths generously for label strings (roughly 7.5 to 8.5 px per character plus 24 to 32 px horizontal padding) so text never clips or overflows rounded rectangles.

## Visual encoding and grayscale safety

- Limit the palette to quiet neutral surfaces, crisp dark ink (4.5:1 or higher contrast against fills), and at most 1 to 2 restrained accent hues — never neon rainbow boxes.
- **Test mentally in grayscale.** Every semantic difference must use at least two visual channels:
  - Live vs planned component: solid border vs dashed border **plus** `[planned]` text tag.
  - Synchronous vs async/batch flow: solid stroke vs dashed/dotted stroke **plus** verb/protocol label.
  - Normal vs terminal state (in state diagrams): single rounded border vs double border (inner + outer stroke) or filled end dot **plus** grouping/label. Distinguish distinct outcome kinds (for example success vs rejection vs timeout/expiry) with separate stroke patterns or end markers rather than identical styling.
  - Deprecated vs active link: dashed/thin stroke **plus** `[deprecated]` text cue.
- Put labels directly on nodes and edges rather than numbering boxes (`1`, `2`, `3`) and forcing eyes to jump to a decoder legend.
- Keep any key compact (at most 3 to 4 symbol definitions) and place it neatly along the header or footer without crowding nodes.

## Optional interactive features (only when asked)

Add interactivity only when the request calls for a click-through walkthrough, mode toggles, or inspection panels. Do not bloat a static single-screen figure with unrequested toolbars.

- **Mode toggles** (for example `Local` / `Prod`, `Online` / `Batch`): dim inactive paths while keeping layout positions stable so nodes do not jump.
- **Step-through controls**: Previous/Next buttons plus keyboard ArrowLeft/ArrowRight support, highlighting only the active step's nodes, edge, and explanation line.
- **Detail drawer / side panel**: keep the canvas focused by showing only names and protocols on the diagram and moving payload schemas or notes into a clean side panel toggled on click or focus.
- **Safe static snapshot**: ensure the initial load state (before any clicks) renders the full, readable diagram immediately so screenshots and printouts work cleanly.
