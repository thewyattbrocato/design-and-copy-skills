*Assumption: Harborline Rentals is a public web apartment-finder (~340 units across desktop and mobile browsers) where renters compare neighborhoods, rent, bedrooms, and move-in dates inside a scrollable page.*

### What works
With **340 apartments**, an interactive map earns its place: neighborhood context, proximity, and spatial trade-offs genuinely help renters narrow options faster than a flat list alone. Keep the map—just demote it from being the sole interface to a synchronized layer alongside an accessible HTML list, using a viewport-bound (**`"Search this area"`**) search model.

### Harm-ranked overview

| Rank | Issue | Severity | Primary impact | Core fix |
| --- | --- | --- | --- | --- |
| 1 | Geolocation prompt on load + blocking denial modal | **Blocker** | Total lockout for anyone who blocks location or searches another city | Load listings immediately; lead with manual city/ZIP search + opt-in `"Use my location"` |
| 2 | Canvas-only pins, hover-only unit details, no HTML list/table | **Blocker** | Rent/bedrooms/move-in date unreachable on touch, keyboard, and screen readers; no comparison | Synchronized semantic HTML list/table with click/tap/keyboard details and mobile List/Map toggle |
| 3 | 340 identical tiny red dots + exact-coordinate overlaps | **Severe** | Stacked units in multi-unit buildings are physically unclickable; heavy visual clutter | Count-labeled clusters + grouped building markers/drawers (or spiderfy for 2–6 units) |
| 4 | Drag-only panning and pinch/scroll-only zooming | **High** | Users who cannot drag, pinch, or scroll cannot navigate the map | On-screen `+`/`-` zoom and directional pan buttons (≥ 24×24 CSS px; ~36–44 px touch) |
| 5 | Immediate refetch on tiny drags that clears selection | **High** | Lost tooltip/selection, jitter, and wasted API calls on minor nudges | Explicit `"Search this area"` button after panning (or debounced auto-search preserving selection) |
| 6 | Unguarded scroll-wheel zoom trap | **Medium–High** | Scrolling down the page zooms out to the ocean instead of moving the page | Cooperative scroll (modifier + scroll / click to activate; two-finger touch) with subtle hint |

---

### 1. Geolocation on load with a blocking dead-end modal (Blocker)
**Why it hurts:** Triggering `navigator.geolocation.getCurrentPosition()` on load forces an irreversible browser permission prompt before visitors trust the site or know why it is asking. Replacing the map with `'Location access is required to view listings'`—with no city or ZIP field—completely locks out privacy-conscious visitors, desktops without location services, corporate networks, and renters relocating from another city who are not physically standing where they want to live.

**Concrete UX fixes:**
- **Never call geolocation on page load.** Load Harborline's full market area (all 340 listings) immediately so visitors see results with zero permission prompts.
- **Lead with manual search.** Place a labeled city, neighborhood, or ZIP code input first, paired with an explicit opt-in **`"Use my location"`** button and one short priming line stating what it unlocks (e.g., `"Used only to center the map and sort listings by distance"`).
- **Remove the blocking modal.** If the visitor declines the opt-in prompt, keep all listings and manual search open, show a calm inline note (`"Location access is off—enter a city or ZIP code instead"`), move focus to the manual input, and do not re-prompt during the same visit.
- **Handle repeat clicks cleanly.** If someone clicks `"Use my location"` again after denying it, detect the denied state where supported, explain inline that browser location access is blocked with brief instructions for site settings, and keep manual search immediately usable.
- **Plan for lookup/error recovery.** On failed geocoding or API errors, keep the typed query and any already-loaded list intact, state plainly what failed, and show a **`"Try again"`** button.

### 2. Canvas-only rendering with hover-only details and no list/table (Blocker)
**Why it hurts:** Putting rent, bedrooms, and move-in date solely inside a canvas-painted hover tooltip breaks three core groups at once: touch-device users have no hover so core listing data is unreachable; keyboard and screen-reader users get an opaque `<canvas>` (adding an `aria-label` to the canvas only names the container, not pins or tooltips); and everyone else has to memorize values dot by dot to compare rentals.

**Concrete UX fixes:**
- **Add full semantic HTML parity.** Render a synchronized semantic HTML list (`<ul>`/`<li>`) or `<table>` holding every decision-critical detail for each unit/building: name, street address (or labeled approximate neighborhood if masked), rent, bedroom count, move-in date, key tags, distance when a reference point is set, and action links (listing details, tour/contact, and a `"Directions"` link to open in the user's native map app). Every task must be completable without touching the map.
- **Desktop/tablet split view.** Place search controls and the scrollable HTML list beside the map—start around **35–45% list to 55–65% map** inside a viewport-constrained layout (`min-height: 0` on flex/grid children, independent list scrolling) to avoid clipping or double scrollbars. Put the search controls and list ahead of the map in DOM order, or place a prominent **`"Skip to list"`** / **`"Skip map"`** link right before the map region.
- **Mobile List / Map toggle.** Never lock a squat map permanently above a single cramped card. Use a full-height **List / Map toggle** defaulting to **List** (best when comparing rent, bedrooms, and move-in dates), with a solid, high-contrast switch (~44×44 CSS px) and bottom padding equal to toggle height plus `env(safe-area-inset-bottom)` so nothing covers the last card's button. In Map mode, tapping a pin opens a single compact, dismissible preview card above the bottom bar.
- **Click, tap, and keyboard details—never hover-only.** Render interactive markers as native `<button type="button">` elements (not bare `<div tabindex="0">` nodes) with descriptive accessible names (e.g., `"[Building Name], [N] units, from $[rent]"` or `"[Building Name], [N] bed, $[rent], available [date]"`). Keep off-screen and collapsed-cluster pins out of the Tab order (either let the HTML list be the primary keyboard browsing path or use a roving `tabindex` moved with arrow keys).
- **Focus management and live counts.** Move focus cleanly into opened detail popovers/drawers, dismiss via both `Escape` and a labeled close button (`aria-label="Close details"`), and return focus to the triggering marker (or its paired list item if the marker zoomed out or clustered). Pre-mount an empty `aria-live="polite"` (`role="status"`) region to announce settled count updates (e.g., `"[N] apartments in this area"`, `"No apartments match these filters"`) without using `assertive` or stealing focus.
- **Bidirectional sync and empty states.** Hovering, focusing, or selecting a list item highlights and raises its map pin; clicking/activating a pin highlights and scrolls its paired list item into view (only on explicit activation, not casual hover). Always pair color changes with outline, scale, badge, or label. Separate zero-result states for nothing in the current area (`"Zoom out"` / closest match outside bounds) vs. nothing matching active filters (name them + `"Clear filters"`).

### 3. Unclustered 340 identical tiny red dots with exact-coordinate overlaps (Severe)
**Why it hurts:** When multiple units in a building share the exact same coordinates, standard clustering still leaves them stacked on top of one another even at maximum zoom—users can only click whichever dot happened to paint last, permanently hiding the rest of that building's inventory. Rendering 340 identical tiny red dots also removes visual hierarchy (no unit count, price, or selection cue) and creates heavy clutter.

**Concrete UX fixes:**
- **Separate exact-coordinate multi-unit buildings.**
  - *Default (recommended for apartments, especially ≥ 6–8 units per building):* Render **one count-badged building marker** per shared coordinate (e.g., `"[N] units"` or `"[N] units · from $[rent]"`). Activating it opens a scrollable, keyboard-accessible unit drawer or focuses that building's grouped, sortable unit cards in the side list so every unit is reachable and comparable.
  - *Alternative (for 2–6 units at one coordinate where quick spatial selection helps):* **Spiderfy** at max zoom—fan unit pins out in a circle or spiral tethered by thin anchor legs to the true coordinate, collapsing on `Escape`, outside click, or pan/zoom.
- **Cluster dense pins at wide zooms.** Aggregate nearby markers into **count-labeled cluster badges** scaling modestly in size and lightness across density tiers (never red vs. green alone), with ≥ 4.5:1 numeral contrast and a crisp outer ring/halo. Activating a cluster zooms to fit its bounds (instant jump under `prefers-reduced-motion: reduce`). Give clusters descriptive accessible names (e.g., `"Cluster of [N] apartments, zoom in"`).
- **Replace tiny red dots and quiet the basemap.** Use larger, higher-contrast building pills or anchored pins with strong selected states (border weight, scale, badge/label—not color alone). Mute roads, water, land, and minor POIs on the basemap at wide zoom, progressively revealing neighborhoods and transit landmarks as users zoom in. Only draw exact pinpoint markers for verified street addresses; if any listing hides its exact street address, draw a shaded approximate zone labeled as approximate.

### 4. Missing on-screen zoom and pan controls (High)
**Why it hurts:** Drag-only panning and pinch/scroll-only zooming exclude visitors who cannot drag reliably (motor impairments, switch/single-pointer tools, trackpad friction) or perform multi-point pinch gestures. Keyboard arrow panning alone does not replace a single-pointer alternative to dragging (WCAG 2.2 SC 2.5.7) or pinching (SC 2.5.1).

**Concrete UX fixes:**
- **Add single-pointer pan and zoom buttons.** Provide visible, labeled **`+` (Zoom in)**, **`-` (Zoom out)**, and directional **pan buttons** (North/South/East/West or up/down/left/right), paired with keyboard arrow-key panning. Disable map rotation/tilt unless needed (if enabled, add a visible reset-north button).
- **Meet target-size and contrast floors.** Size every floating control (`+`, `-`, pan buttons, `"Search this area"`, List/Map toggle, close button) to **at least 24×24 CSS px** (WCAG 2.2 SC 2.5.8 floor), targeting **~36–44×44 CSS px** with clear spacing on touch. Place controls on an **opaque, high-contrast surface** with a subtle border/shadow (**≥ 4.5:1** text contrast, **≥ 3:1** icon/boundary contrast) so they stay legible over parks, water, or white roads. Keep clear visible focus indicators.
- **Honor reduced motion.** Under `prefers-reduced-motion: reduce`, make pan, zoom, and cluster-fit transitions jump immediately instead of animating.

### 5. Immediate API refetch on tiny drags that clears selection (High)
**Why it hurts:** Firing a new API call after a few pixels of movement destroys the user's open detail tooltip and selection just for nudging the map to check a nearby block or transit line, causing visual jitter, dropped state, and unnecessary backend traffic.

**Concrete UX fixes:**
- **Switch to explicit `"Search this area"` by default.** Only after a pan or zoom finishes past a small movement threshold, show a solid, high-contrast floating **`"Search this area"`** button. Do not refetch automatically or close the open selection while panning.
- **If auto-search is truly required,** debounce **~300–500 ms after movement settles**, show subtle non-blocking loading feedback, cancel or discard stale responses, and keep the selected building/unit open as long as it remains within the viewport (or keep its detail drawer open until explicitly dismissed).

### 6. Unguarded scroll-wheel zoom trap (Medium–High)
**Why it hurts:** Capturing bare mouse-wheel events on a map embedded in a scrollable page intercepts normal reading/scrolling and strands visitors zoomed out over the ocean whenever their pointer happens to cross the canvas.

**Concrete UX fixes:**
- **Enable cooperative scroll/zoom.** On scrollable pages, require a modifier key (`Ctrl`/`Cmd` + scroll) or an explicit click inside the map to enable wheel zoom on desktop, and two-finger panning on touch. When a bare wheel scroll or single-finger drag hits the map, show a brief non-blocking hint (e.g., `"Hold Ctrl + scroll to zoom the map"` / `"Use two fingers to move the map"`).
- **Keep buttons instant.** Ensure the `+` / `-` zoom and pan buttons respond immediately to a single click without requiring map activation first.
- *(Only skip cooperative scroll if the finder is rebuilt as a full-viewport, non-scrolling app shell where no surrounding page scrolls.)*

---

- *Open tradeoff:* Explicit `"Search this area"` keeps browsing calm and predictable, while debounced auto-search (300–500 ms) feels faster for rapid neighborhood scanning if stale-response cancellation and selection preservation are built properly.
- *Testing note:* Live keyboard, screen-reader, and real mobile touch-device testing were not run, so accessibility remains unverified until tested on assistive tech and devices after these fixes ship.
