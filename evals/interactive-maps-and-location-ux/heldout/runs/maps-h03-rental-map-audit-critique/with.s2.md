**Assumption:** Harborline Rentals serves apartment hunters on desktop and mobile (including touch, keyboard, and screen-reader users) comparing 340 listings across neighborhoods on a scrollable page.

### What works already
- **The map earns its place:** With 340 listings where neighborhood, proximity, and spatial trade-offs matter, an interactive map adds real value over a plain list alone.
- **Core data and area fetching exist:** Rent, bedroom count, move-in date, and area-scoped API fetching are already in place—this is primarily a presentation, interaction, and fallback problem rather than a missing data model.

---

### Harm ranking overview

| Rank | Severity | Reported behavior | Primary harm |
| --- | --- | --- | --- |
| 1 | **Blocker** | Geolocation on load + dead-end denial modal, no manual search | Completely locks out anyone who denies location or searches from another city |
| 2 | **Blocker** | Canvas-only map + hover-only details, no list or table | Blocks touch, keyboard, and screen-reader users; breaks attribute comparison for everyone |
| 3 | **Blocker** | 340 identical unclustered dots + stacked multi-unit coordinates | Renders overlapping units literally unclickable and turns density into an unreadable smear |
| 4 | **Access blocker** | Drag-only panning and pinch/scroll-only zooming | Locks out users who cannot drag or pinch (no single-pointer controls) |
| 5 | **Major friction** | Immediate API re-fetch on few-pixel drag clearing selection | Causes jitter, wasted requests, and repeated loss of context mid-inspection |
| 6 | **Major friction** | Scroll-wheel capture zooming out to the ocean | Traps page scrolling, disorients visitors, and hides the local market |

*(If triaging a phased rollout: ship Ranks 1–3 alongside quick fixes for 5–6 to halt support tickets fastest, and include Rank 4 before treating the page as accessible to single-pointer users.)*

---

### 1. Forced geolocation prompt and dead-end denial wall
- **Critique:** Calling `navigator.geolocation.getCurrentPosition()` on load fires an irreversible browser prompt before visitors see value or know why location is requested. Blocking access behind *"Location access is required to view listings"* with no manual search creates a hard dead end for privacy-conscious visitors, corporate/VPN users, anyone relocating from outside the area, and repeat visitors whose browsers remember the denial and refuse to re-prompt.
- **Concrete UX fixes:**
  - Remove `getCurrentPosition()` on page load and render listings (or a default Harborline market view) immediately.
  - Lead with a labeled **city, neighborhood, or ZIP search** input.
  - Add an explicit opt-in **`Use my location`** button beside a one-line priming note explaining why (e.g., `"Used only to sort listings by distance"`).
  - On denial, keep manual search usable, show a calm inline message (`"Location access is off—enter a city, neighborhood, or ZIP instead"`), move focus to the search input if denial followed clicking the button, and do not re-prompt automatically during the same visit.
  - If a visitor clicks **`Use my location`** again after denying, detect the blocked state where supported, explain inline that browser location is blocked and how to re-enable it in site settings, and keep manual search immediately ready.

### 2. Canvas-only, hover-only details with no HTML list or table
- **Critique:** Painting pins and tooltips solely inside `<canvas>` hides all listings from screen readers (an `aria-label` on `<canvas>` only names the container) and keyboard users. Hover-only tooltips also make rent, bedroom count, and move-in date inaccessible on touch devices with no hover. Even sighted mouse users cannot scan or compare units side by side without hovering dots one by one.
- **Concrete UX fixes:**
  - Treat the map as an enhancement layered over a complete **semantic HTML list** (`<ul>`/`<li>` cards) or `<table>` holding every decision-critical detail: building/unit name, street address (or approximate neighborhood label if masked), rent, bedroom count, move-in date, key tags, primary action link, and an external `"Directions"` / `"Open in Maps"` link.
  - **Desktop/tablet split view:** Pair a scrollable list (~35–45% width) beside the map (~55–65% width) within the viewport height using `min-height: 0` on flex/grid children so panes scroll independently without clipping or double scrollbars. Put search controls and the list before the map in DOM order, or place a prominent **`Skip to list`** link immediately before the map.
  - **Mobile view:** Never stack a squat map permanently over a cramped single card. Use a full-height **`List / Map` toggle**, defaulting to **List** since renters compare attributes (rent, beds, move-in date). Anchor the toggle above the bottom edge (~44×44 CSS px touch target) with bottom padding matching the toggle height plus `env(safe-area-inset-bottom)`. In Map mode, tapping a pin opens a single compact, dismissible preview card above the toggle.
  - **Click/keyboard details & focus return:** Open details on click, tap, `Enter`, or `Space`—never hover alone. Move focus into the opened popover/panel, allow closing with both `Escape` and a labeled close button (`aria-label="Close details"`), and return focus to the triggering marker button (or the paired list item if the marker zoomed out or merged).
  - **Bidirectional sync:** Hovering, focusing, or selecting a list card highlights its map pin (and brings it forward) using more than color alone (outline, border weight, scale, or label). Only scroll the list into view on explicit map activation—never on casual pointer hover.
  - **Live-region announcements:** Keep an empty pre-mounted `aria-live="polite"` / `role="status"` region in the DOM to announce brief settled count updates (e.g., `"[N] apartments in this area"`), without stealing focus or using `aria-live="assertive"`.

### 3. 340 identical red dots and unreachable co-located units
- **Critique:** Multi-unit buildings sharing exact coordinates literally bury every unit beneath whichever dot renders last, making valid inventory impossible to click at any zoom level. Drawing all 340 listings as identical tiny red dots turns dense areas into an unreadable mass with no cluster counts, unit/price differentiation, color-blind-safe cue, or semantic controls.
- **Concrete UX fixes:**
  - **Cluster nearby markers:** Aggregate overlapping pins into count-labeled cluster badges at wide/medium zooms, scaling size and lightness modestly across broad density tiers (never red-vs-green alone). Keep cluster numeral contrast ≥ 4.5:1 on a solid fill with a crisp outer ring/halo. Activating a cluster zooms to fit its bounds (instant jump under `prefers-reduced-motion: reduce`).
  - **Separate exact coordinate ties:** Normal clustering still stacks identical coordinates at maximum zoom.
    - **Default for larger multi-unit buildings (roughly 6–8+ units):** Render one count-badged marker (e.g., `"[N] units"`). Activating it opens a grouped, scrollable, keyboard-accessible drawer or focuses that building's grouped card stack in the sidebar so every unit's rent, beds, and move-in date can be compared and sorted.
    - **Option for small stacks (roughly 2–6 units):** Spiderfy outward at max zoom with thin anchor legs back to the true coordinate; collapse on `Escape`, outside click, or pan/zoom.
  - **Semantic markers & Tab-order hygiene:** Render interactive visible markers and clusters as native `<button type="button">` elements with descriptive accessible names (e.g., `"[Building], [N] units, from [$rent]"` or `"Cluster of [N] listings, zoom in"`—never `"marker 7"`). Exclude off-screen pins and pins inside collapsed clusters from the Tab order (`hidden`, omitted from DOM, or `tabindex="-1"`). Either treat the HTML list as the primary Tab browsing path or expose visible markers via a roving `tabindex` moved with arrow keys.
  - **Visual hierarchy & honest precision:** Quiet the basemap (mute land, water, minor roads, and third-party POIs) so markers, active selections, and floating controls hold strong contrast. Differentiate selected/active markers with shape, border, scale, or label rather than color alone, and draw a shaded approximate zone instead of a sharp pinpoint if any listing coordinates are privacy-masked.

### 4. Drag-only panning and pinch/scroll-only zooming
- **Critique:** Users who cannot drag with a pointer or perform multi-point pinch gestures—including motor-impaired visitors, switch/single-pointer users, and desktop mouse users without trackpads—cannot navigate the map. This fails WCAG 2.2 SC 2.5.7 (Dragging Movements) and SC 2.5.1 (Pointer Gestures); keyboard arrow panning alone does not satisfy the single-pointer drag alternative.
- **Concrete UX fixes:**
  - Add visible, labeled **`+` (Zoom in)** and **`-` (Zoom out)** buttons.
  - Add visible, labeled **directional pan buttons** (North/South/East/West or Up/Down/Left/Right) alongside keyboard arrow-key panning.
  - Keep rotation/tilt disabled on this locator (if ever enabled, include a visible reset-north button).
  - Size every floating overlay control (zoom, pan, close, `List / Map` toggle, `Search this area`) to at least **24×24 CSS px** (WCAG 2.2 SC 2.5.8 minimum), aiming for **36–44×44 CSS px** with clear spacing on touch screens.
  - Style floating controls with an opaque solid fill, crisp border/shadow, ≥ 4.5:1 text contrast (≥ 3:1 for icons and UI boundaries), and unmistakable focus outlines regardless of tiles underneath. Under `prefers-reduced-motion: reduce`, replace smooth pans/fly-to zooms with instant jumps.

### 5. Immediate API re-fetch on few-pixel drag clearing selection
- **Critique:** Firing an API request after a few pixels of movement closes tooltips and drops selection whenever a user nudges the map or slightly moves the cursor while clicking. It creates visual jitter, wastes API calls, invites stale out-of-order responses, and breaks comparison flow.
- **Concrete UX fixes:**
  - Commit to a **viewport-bound explicit refresh** model (best fit for neighborhood and price exploration): once panning or zooming settles past a small movement threshold, reveal a solid, high-contrast **`Search this area`** button instead of auto-refetching. Leave the current list, open details, and selection intact until the user clicks it.
  - If product insists on auto-search on pan, debounce roughly **300–500 ms** after movement *ends* (not per pixel), require a meaningful viewport delta, cancel/ignore stale in-flight responses, show subtle loading feedback without wiping the list, and preserve the open selection if it stays in view.
  - Pair refreshes with three distinct fallback states: (1) **empty area** (name the area + offer zoom out / nearest match outside bounds), (2) **empty filters** (name active filters + one-click clear), and (3) **network/geocoder failure** (keep any loaded HTML listings usable and show a retry button).

### 6. Unguarded scroll-wheel capture zooming out to the ocean
- **Critique:** On a scrollable page, wheel-scrolling down toward page content gets hijacked by the map and rockets out to the ocean—trapping users inside the canvas, erasing spatial context, and requiring tedious manual zooming back in.
- **Concrete UX fixes:**
  - Enable **cooperative scroll/zoom**: require a modifier key plus scroll (e.g., `Ctrl`/`Cmd` + wheel) or an explicit click inside the map to zoom on desktop, and two-finger panning on touch.
  - Show a brief, non-blocking hint when bare wheel scroll or a single-finger drag hits the map (e.g., `"Hold Ctrl/⌘ + scroll to zoom"` / `"Use two fingers to move the map"`).
  - Keep the on-screen `+` / `-` zoom and pan buttons immediately responsive on one click without needing a modifier key or map activation.
  - Set sensible minimum zoom limits (and optional pan bounds around Harborline's market region) so users cannot accidentally zoom out to the ocean.

---

**Open tradeoff:** An explicit `"Search this area"` button protects open selections and cuts request churn better than auto-search, while debounced auto-search (300–500 ms) only pays off if browsing speed outweighs occasional list shifts.
**Not verified:** No live build was tested here; live keyboard, screen-reader, and real-device touch verification are still required before claiming accessibility compliance.
