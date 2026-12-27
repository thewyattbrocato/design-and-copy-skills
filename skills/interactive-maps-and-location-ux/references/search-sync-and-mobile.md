# Search, sync and mobile

Load this when choosing a location-search model, designing geolocation permission and denial flows, synchronizing a map with a list, preventing scroll traps, laying out phone views, or handling zero-result states.

## Choosing a search model

Commit to one primary model per product rather than forcing a single pattern onto every tool:

| Model | Default use case | Where it fails | Empty-state fallback |
| --- | --- | --- | --- |
| **Viewport-bound (`"Search this area"`)** | Open exploration where people weigh neighborhoods, transit, water, or price across irregular areas (stays, rentals, dining). | Urgent "closest right now" tasks or strict administrative boundaries; forces stressed users to pan and hunt. | Offer zoom out / widen area or clear active filters. |
| **Point + radius (distance-sorted)** | Finding the nearest open or eligible place from a user's location or entered point (urgent care, late-night services, charging). | Neighborhood comparison across rivers or bridges where straight-line distance misleads. | Auto-expand the radius or show the closest match beyond the default ring with its distance labeled. |
| **Direct address / postal-code lookup** | Returning an assigned district, eligibility status, pickup schedule, or single nearest depot (no viewport browsing). | Exploratory comparison across many nearby options. | Confirm the entered address, note out-of-coverage status plainly, and show the nearest eligible option or support link. |

## Location entry and permission flow

- Show a labeled manual input (postal code, city, or neighborhood) first, paired with an explicit opt-in `"Use my location"` button.
- Place one brief priming line next to the control stating the purpose (for example, `"Used only to sort places by distance"`), so visitors know why before seeing the browser's irreversible prompt.
- Never invoke geolocation automatically on page load, and never hide results or block the page behind a modal when permission is denied.
- Handle denial smoothly: keep the manual input ready (move focus there when denial followed a button press), show a brief calm inline message (`"Location access is off—enter a postal code instead"`), and do not re-prompt automatically during the same visit.
- If the visitor clicks `"Use my location"` again after blocking it, detect the denied state when supported rather than failing silently; explain inline that browser location access is blocked, briefly note how to re-enable it in site settings, and keep manual search immediately usable.

## Synchronized split view and viewport updates

- **Desktop/tablet proportions:** Start around 35–45% width for the scrollable HTML list (plus top search, filter chips, and result count) and 55–65% for the map; adjust if cards carry dense metadata. Keep the split view contained within the viewport height with `min-height: 0` on flex or grid children and independent scrolling on the list pane so list and map stay aligned without clipping or double scrollbars.
- **Bidirectional sync:** Hovering, focusing, or selecting a list item highlights its map pin (and brings it to the front); clicking or activating a map pin highlights the paired list item and scrolls it gently into view only on explicit activation (not on casual pointer hover, which causes disorienting jumps). Always pair color changes with shape, border weight, scale, or a badge/label.
- **Explicit refresh versus auto-search:** Default to showing a floating `"Search this area"` button once the user finishes panning or zooming past a small threshold. Avoid per-pixel refetching, which causes jitter, wasted requests, and dropped selections. If continuous exploration genuinely calls for auto-search, debounce roughly 300–500 ms after the move ends (starting point), display quiet loading feedback, cancel/ignore stale responses, and preserve the currently selected item if it stays in view.
- **Cooperative scroll and zoom:** When a map sits inside a scrollable page, trap-free scrolling beats instant wheel zoom. Require a modifier key plus scroll (or an explicit click inside the map) on desktop, and two-finger panning on touch, displaying a brief non-blocking hint when a single-finger drag or bare scroll hits the canvas. Keep `+` / `-` zoom and pan buttons immediately responsive with one click. Reserve unrestricted scroll-wheel zoom for full-viewport, app-like map pages where the surrounding page does not scroll.

## Mobile map-versus-list architecture

- Never lock a squat horizontal map permanently above a tiny scrollable box that shows only one card at a time.
- **Default: full-height List / Map toggle.** Start on **List** whenever visitors compare attributes (wait times, hours, price, availability, accessibility tags) or want direct screen-reader access to results first. Start on **Map** only when spatial scanning is the primary first action. Provide a clear, solid, high-contrast toggle button (at least ~44x44 CSS px on touch) anchored safely above the bottom edge.
- **Alternative: detented bottom sheet.** Use a three-stop sheet (collapsed peek, roughly half-height, expanded full list) only when users frequently cross-reference map pins and card details and you can handle swipe-versus-scroll handoff cleanly, plus an accessible non-swipe toggle button for the sheet state.
- **Top chrome and clearance:** Keep the search bar and primary filters compact at the top (collapse secondary filters into a sheet/drawer so controls do not consume half the screen). Add bottom padding equal to the floating toggle height plus `env(safe-area-inset-bottom)` so no sticky bar covers the final card's action button.
- **Map mode on phones:** Tapping a pin reveals a single compact preview card anchored above the bottom bar (name, distance, top status/wait/price, and link to details or primary action). Keep the preview dismissible and avoid nested two-axis scroll areas.

## Zero-results and error recovery

- Separate three states instead of showing a blank panel or `"No data"`:
  1. **Nothing in the current area:** State the area and offer `"Zoom out"` or show the closest match outside the current viewport with its distance.
  2. **Nothing matches active filters:** Name the active filter(s) and offer a one-click `"Clear filters"` action (and preview how many match without the strictest filter when available).
  3. **Tile, network, or geocoder failure:** Keep the HTML list usable if location data loaded; if lookup failed, preserve the typed query, say plainly what could not be loaded, and provide a `"Try again"` button.
