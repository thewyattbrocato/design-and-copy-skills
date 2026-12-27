# Accessibility and controls

Load this when designing or auditing map accessibility: non-map alternatives, skip links, keyboard Tab order, marker semantics, popover focus, live regions, single-pointer pan/zoom controls, target sizes, contrast, and reduced motion.

## Non-map parity

- Adding `aria-label` to a `<canvas>` or map container only names the box; assistive technology cannot read pins, clusters, addresses, hours, or hover tips drawn inside it, and keyboard or single-pointer users often cannot drag or hover reliably.
- Every task-essential fact shown on the map (name, full street address, distance, hours or live status, price or key tags, primary action, and a `"Directions"` link to open in the user's map app) must appear in an equivalent semantic HTML list (`<ul>`/`<li>`) or `<table>` on the same page.
- Place a `"Skip to list"` (or `"Skip map"`) link immediately before the map region—or place the search controls and list ahead of the map in DOM order—so keyboard and screen-reader users never have to cross the canvas before reaching results.

## Keyboard order and marker semantics

- Avoid forcing users to `Tab` through dozens or hundreds of map pins. Exclude off-screen markers and markers hidden inside a collapsed cluster from the Tab order (omit them from the DOM, set `hidden`, or use `tabindex="-1"`).
- Prefer one of two sequential patterns: treat the synchronized HTML list as the primary keyboard browsing path (keeping the map to a single skip-friendly entry plus its controls), or expose visible map markers via a roving `tabindex` moved with arrow keys so `Tab` enters and exits the map cleanly with no keyboard trap.
- Build interactive DOM markers as native `<button type="button">` elements (never bare `<div tabindex="0">` nodes). Give each marker a concise, descriptive accessible name with identity and the top distinguishing fact (for example, `"Northgate Depot, open, 0.4 km"`—never `"marker 7"` or `"group"`).
- Name cluster buttons with the count and action (for example, `"Cluster of 9 locations, zoom in"`).
- Keep a clear, high-contrast visible focus indicator on every map button, marker, and list item; never remove `outline` without a stronger replacement.

## Popovers and focus return

- Trigger pin details on click, tap, `Enter`, or `Space`—never hover alone.
- When a marker opens a floating details popover or panel, move focus cleanly into it (its heading, container with `tabindex="-1"`, or labeled close control).
- Support dismissal via both `Escape` and a visible labeled close button (`aria-label="Close details"`).
- On dismissal, return focus directly to the marker button that opened the popover (or to the paired list item if the marker zoomed out of view or merged into a cluster).

## Live-region updates

- Keep an empty `aria-live="polite"` (or `role="status"`) element pre-mounted in the DOM before any filter, search, or viewport refresh occurs; injecting a brand-new live region with text often fails to announce.
- Announce brief, plain count-and-scope summaries after updates settle (for example, `"7 locations shown"`, `"4 locations found in this area"`, or `"No locations match these filters"`).
- Never use `aria-live="assertive"` or steal keyboard focus for routine filter or map-move counts; reserve assertive alerts for urgent failures or errors.

## Single-pointer navigation and target sizes

| Gesture | Single-pointer alternative required | Why |
| --- | --- | --- |
| Drag to pan | Visible clickable directional pan buttons (North/South/East/West or up/down/left/right) | Keyboard arrows satisfy keyboard access, not single-pointer dragging alternatives (WCAG 2.2 SC 2.5.7). |
| Pinch or scroll to zoom | Visible clickable `+` (Zoom in) and `-` (Zoom out) buttons | Replaces multi-point gestures with one tap or click (WCAG SC 2.5.1). |
| Two-finger rotate or tilt | Visible reset-north button if rotation is enabled; better, disable rotation on locators | Avoids stranded orientation without a single-pointer reset. |

- Give every independent overlay control (zoom, pan, reset, close, view toggle, `"Search this area"`) an accessible label and a minimum target size of at least 24x24 CSS px (WCAG 2.2 SC 2.5.8 floor). On touch devices, aim for roughly 36–44x44 CSS px with clear spacing as a starting point.
- Note that the geographic "essential" size exception covers only pins locked to exact coordinates where spacing is physically impossible—never floating UI buttons.

## Contrast and motion

- Floating controls (`"Search this area"`, toggle pills, zoom stacks, attribution) sit over unpredictable map tiles (white roads, dark parks, water). Give them an opaque solid fill, a distinct border or subtle shadow, and text contrast of at least 4.5:1 (at least 3:1 for icons and UI boundaries) regardless of the tile underneath.
- Respect `prefers-reduced-motion: reduce`: replace animated fly-to pans, smooth cluster zooms, and bouncing pins with instant viewport jumps and steady state highlights.
- Never report a map as "WCAG compliant" or "accessible" from markup review alone; state plainly that live keyboard, screen-reader, and touch-device verification are still needed.
