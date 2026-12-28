This spec already gets the core interactive-map fundamentals right—it does **not** need a redesign or extra chrome. With 36 docks across town, an interactive map genuinely earns its place, and the existing choices already cover non-map HTML list parity, manual-first location entry with an opt-in explanation, clustering with max-zoom plaza separation, a pre-map skip link, `<button>` markers with off-screen/clustered Tab exclusion, a polite live region, cooperative scroll, explicit `"Search this area"` refresh, `32×32px` single-pointer pan/zoom buttons (above the `24×24 CSS px` minimum floor), and a full-height mobile List/Map toggle.

To keep it clean and reliable, **decline** flashy additions meant only to make it look less "basic"—no 3D globe, forced tilt or rotation, auto-fetching on every drag pixel, geolocation prompt on load, radius sliders, or detented bottom sheets.

*Assumption: Riders are comparing nearby docks and live bike/e-bike/return-dock counts on desktop and mobile web browsers inside a scrollable page.*

### Two targeted fixes (blockers first)

1. **`"Search this area"` button contrast (2.4:1 → compliant)**
   - **Defect:** Light gray text on a translucent white pill drops to 2.4:1 over map roads and will fluctuate unpredictably across parks, water, and labels.
   - **Fix:** Give the pill an **opaque solid fill**, a distinct border or subtle shadow separating it from map tiles underneath, text contrast of **≥ 4.5:1**, icon and outer UI-boundary contrast of **≥ 3:1**, and a clear high-contrast visible focus indicator. Use the same opaque solid treatment on sibling floating controls (`+` / `−`, pan buttons, mobile toggle, attribution). Specify final values via your design system tokens (`[surface-solid]`, `[ink-primary]`, `[border-strong]`).

2. **Re-tapping `"Use my location"` after blocking browser permission**
   - **Defect:** Calling geolocation again silently after permission is denied leaves users with no feedback and no path forward.
   - **Fix:** Before calling `getCurrentPosition`, check permission state via the Permissions API when supported (`state === 'denied'`), falling back cleanly to handling `PERMISSION_DENIED` where unsupported. Never re-prompt silently or auto-prompt on load/repeat visits. When denied (first block or repeat tap), show a calm inline note explaining that location access is blocked and briefly how to re-enable it in browser site settings (e.g., `"Location access is blocked in your browser. Turn it back on in site settings to sort by distance, or search by neighborhood or address instead."`), move focus directly to the manual neighborhood/address input, and keep manual search immediately usable.

### Polished spec (untouched items kept intact)

- Desktop uses a synchronized split view: searchable HTML list of docks on the left (station name, live available bikes/e-bikes/empty docks, cross streets, distance, and a `"Directions"` link) paired with a muted interactive map on the right.
- A manual neighborhood/address input appears first alongside an optional `"Use my location"` button that says `"Only used to sort docks by distance"`; manual search keeps working if location is denied. **[Updated]** Before invoking geolocation, check whether permission is already denied (Permissions API where supported, falling back to `PERMISSION_DENIED` handling) rather than silently re-triggering the prompt call. On denial or repeat tap, display a calm inline message stating browser location access is blocked and how to re-enable it in site settings, move focus to the manual input, and never auto-prompt on load or repeat visits.
- Nearby docks cluster into count-labeled badges (e.g., `"8 docks"`) with accessible names, expand to bounds on click, and docks at the same plaza separate cleanly at max zoom.
- A `"Skip to station list"` link appears before the map, markers are `<button>` elements with descriptive labels, off-screen and clustered pins stay out of the Tab order, and a polite live region announces updated filtered counts.
- On-screen `+` / `−` zoom and 4 directional pan buttons are `32×32px`, cooperative scroll zoom avoids trapping page scroll, and panning reveals a floating `"Search this area"` button instead of auto-fetching on every drag. **[Updated]** Style `"Search this area"` (and sibling floating controls) on an opaque solid fill with a distinct border or subtle shadow, **≥ 4.5:1** text contrast, **≥ 3:1** icon and boundary contrast regardless of underlying map tiles, and a clear visible focus indicator.
- Mobile uses a full-height List/Map toggle with the search bar pinned cleanly at the top.

### Two minor optional checks (not blockers)

- **Touch sizing & mobile clearance:** `32×32 CSS px` already clears the `24×24 CSS px` floor; on touch viewports, consider `36–44×44 CSS px` pan/zoom controls with spacing, default mobile to **List** for comparing counts, and reserve bottom padding equal to the toggle height plus `env(safe-area-inset-bottom)` so the final card's `"Directions"` link isn't covered.
- **Build-time edge cases:** During implementation, keep the polite live region pre-mounted before updates, move focus into opened marker popovers and return it to the trigger on `Escape`/close, switch fly-to/cluster zooms to instant jumps under `prefers-reduced-motion: reduce`, include a last-updated timestamp (with a stale-data note if the live feed pauses), and define one-step recovery for empty-viewport, zero-filter, and tile/geocoder error states.

- Tradeoff: keeping an explicit `"Search this area"` button adds one tap during rapid browsing, in exchange for stable lists and no per-pixel refetch jitter.
- Live keyboard, screen-reader, real touch-device testing, and final-token contrast measurement have not been run on this spec yet—do not mark the station finder verified accessible until those pass.
