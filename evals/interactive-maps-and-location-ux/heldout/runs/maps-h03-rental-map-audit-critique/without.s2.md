Splitting your fourth bullet into its two separate bugs gives **6 distinct issues**. Below they are ranked by **user harm** (severity, reach, and recoverability — not just ticket noise).

### Harm Ranking at a Glance

| Rank | Issue | Severity | Primary Impact | Recoverable? |
| --- | --- | --- | --- | --- |
| **1** | Hard-blocking geolocation modal with no city/ZIP search | **P0 — Critical** | Zero listings visible to anyone who blocks GPS or searches another city | No (requires browser settings reset) |
| **2** | Rent, beds & move-in date only in canvas hover tooltips (no list/table) | **P0 — Critical** | Core data unusable on touch, keyboard & screen readers; blocks comparison | No for touch/AT/keyboard |
| **3** | 340 identical tiny stacked `<canvas>` dots hiding multi-unit buildings | **P1 — High** | Silent inventory loss (lower units unclickable); poor targets & zero pin semantics | No for buried units |
| **4** | Micro-drag triggers immediate API re-fetch that closes tooltip & clears selection | **P1 — High** | Punishes natural panning; wipes state mid-task; causes flicker & request races | Repeatedly broken |
| **5** | No on-screen zoom or pan buttons (drag/pinch/scroll only) | **P2 — High (A11y)** | Hard blocker for non-drag/non-pinch, keyboard, switch & motor-impaired users (WCAG 2.2 SC 2.5.1, 2.5.7) | No for affected users |
| **6** | Mouse-wheel page scroll hijacked into zooming out to the ocean | **P2 — Medium-High** | Frequent desktop scroll trap & disorientation (likely high ticket volume) | Yes (zoom back in / reload) |

*(Note on #5 vs. #6: #6 likely drives **more everyday frustration tickets** on desktop mice/trackpads, while #5 ranks higher on **harm** because affected users have zero workaround and it is a direct WCAG 2.2 compliance failure. Both are quick wins and should ship together.)*

---

### 1. Hard-Blocking Geolocation Modal & No Search Input *(P0)*

**Critique & harm**
- **Complete dead end:** Calling `getCurrentPosition()` immediately on load ambushes visitors before they see any value, driving reflex denials. Hiding the map behind `"Location access is required to view listings"` locks out privacy-conscious users, desktop users with OS location off, VPN/corporate-network users, and **anyone relocating** who wants to search a city they aren't physically standing in.
- **Zero recovery path:** Once a browser permission is set to Block, dismissing and reloading won't re-prompt the user, leaving them stuck until they manually edit browser site settings.

**Concrete UX fixes**
- **Remove geolocation on page load.** Immediately open to a usable default view covering Harborline's primary market (or fitted bounds for all 340 listings). Persist the last search/viewport in URL query params (`?q=&bounds=`) so reloads and shared links work without re-prompting.
- **Add a prominent City / Neighborhood / ZIP search input** with autocomplete suggestions (accessible combobox pattern), a submit button, and a clear `"No apartments found in [area] — zoom out or clear filters"` empty state.
- **Make geolocation opt-in only** via a secondary `"Use my location"` button next to the search bar. Call `getCurrentPosition()` exclusively inside that click handler.
- **Replace the blocking modal with a non-blocking inline notice** that keeps the map and listings visible. Handle every error branch (`PERMISSION_DENIED`, `POSITION_UNAVAILABLE`, `TIMEOUT`):
  - *Example copy (only after user clicks "Use my location" and it's blocked):* `"Location access is blocked. Search by city or ZIP code, or browse all listings below. To use your location, enable it in your browser's site settings."`

---

### 2. Key Listing Data Trapped in Canvas Hover Tooltips *(P0)*

**Critique & harm**
- **Unusable without a mouse:** Phones and tablets have no hover. Keyboard-only users can't hover arbitrary `<canvas>` coordinates. Screen readers cannot read bitmap text painted on a canvas (violates WCAG SC 1.1.1, 2.1.1, and 4.1.2).
- **Breaks how people actually apartment-hunt:** Renters compare units side by side by rent, bedrooms, and move-in date. Forcing dot-by-dot hovering relies on short-term memory, hides everything else as soon as the cursor moves, and prevents sorting or filtering.
- **Ephemeral, unselectable text:** Canvas-painted tooltips disappear on tiny cursor drift and can't be highlighted, copied, magnified cleanly, or inspected by assistive tech.

**Concrete UX fixes**
- **Add a synchronized side list on desktop (~40% list / ~60% map split) and a `List | Map` toggle on mobile.** Render cards (with an optional sortable table view) in semantic HTML (`<ul>`/`<li>` or `<table>`), showing **rent, bed/bath count, move-in date, building/address, and unit count** up front without hovering.
- **Add sorting and basic filters above the list:** sort by rent, soonest move-in, and bedrooms; filter by max rent, beds, and move-in window. Announce result changes via an `aria-live="polite"` counter (e.g., `"42 apartments in this area"`).
- **Use a persistent detail card/drawer on click or `Enter`:** clicking either a pin or a list card selects that listing (synced both ways) and opens a dismissible detail panel with selectable text, full details, a close button, and `Esc` to close and return focus to the trigger.
- **Treat hover tooltips as strictly optional desktop previews:** render them in DOM (not canvas), never as the sole source of price/beds/move-in, and follow WCAG SC 1.4.13 (dismissible via `Esc`, hoverable without vanishing when moving onto the tooltip, persistent until dismissed/blur).

---

### 3. 340 Identical Tiny Stacked `<canvas>` Dots *(P1)*

**Critique & harm**
- **Silent inventory loss:** Units sharing building coordinates stack invisibly, making every unit beneath the top dot literally unclickable. Renters miss cheaper or better-fit apartments in multi-unit buildings without knowing they exist.
- **Visual clutter & zero differentiation:** 340 identical tiny red dots offer no glanceable signal for price, unit count, selected state, or viewed state. Red alone also risks reading as an alert and drops contrast for some color-vision deficiencies over certain map layers.
- **Poor target size & canvas accessibility:** Tiny dots miss WCAG 2.2 SC 2.5.8 (24×24 CSS px minimum) and touch guidelines (44×44 px recommended), and raw `<canvas>` pins have no focus order, accessible names, or high-contrast/zoom resilience.

**Concrete UX fixes**
- **Group co-located units into one building pin** keyed by `building_id` or `address_id` (falling back to rounded coordinates only if no ID exists). Show the unit count badge and lowest rent (e.g., `6` or `$1,650+`). Clicking a multi-unit pin opens a drawer/popover listing every unit in that building, sortable by rent/beds/move-in. *(Avoid spiderfying actual multi-unit buildings; reserve spiderfying only for separate neighboring addresses colliding at max zoom.)*
- **Cluster nearby pins dynamically by zoom level** (e.g., Supercluster) so zoomed-out views collapse dense blocks into legible numbered clusters that zoom to fit their bounds on click/Enter.
- **Use meaningful, distinct pin states (not color alone):**
  - Single-unit pin (closer zooms): compact price pill (e.g., `$1,850`).
  - Multi-unit pin: larger pill/badge with count + distinct border/stacked cue.
  - Selected: high-contrast inverted fill, thicker border/focus ring, elevated z-index.
  - Viewed: muted neutral styling + subtle marker.
  - Ensure **≥3:1 non-text contrast** against map tiles (WCAG SC 1.4.11) and **≥4.5:1** text contrast inside pills (slate/navy or brand color with a white border usually beats plain red on light basemaps).
- **Render pins as accessible DOM buttons/markers** with clear `aria-label`s (e.g., `"420 Bay St, 6 units from $1,650"`), Tab/Enter support, and hit areas **≥24×24 px on desktop / ≥44×44 px on touch** (`@media (pointer: coarse)`). With only 340 records plus clustering, DOM markers easily stay fast without canvas accessibility tradeoffs.

---

### 4. Immediate Drag Re-Fetch Wiping Tooltip & Selection *(P1)*

**Critique & harm**
- **Hostile interaction loop:** Firing an API request on a few-pixel drag (even micro-jitter during a click or slight pan to read a pin) closes the active listing and clears selection mid-task.
- **Flicker, race conditions, and wasted load:** Rapid drags trigger overlapping requests where an older, slower response can overwrite the current viewport, flashing stale pins or emptying the map momentarily.

**Concrete UX fixes**
- **Decouple viewport movement from selection state.** Panning or zooming must **never** close the selected detail card or clear the selected building — even if that pin moves temporarily off-screen. Clear selection only on explicit close (`×` / `Esc`), clicking empty map canvas (not dragging), or changing search/filters so the unit no longer matches.
- **Stop fetching per drag — load the 340 listings once.** 340 compact apartment records is small (typically tens of KB gzipped). Fetch once per market (or once on load) and filter/cluster client-side instantaneously on pan/zoom.
- **If you later scale to server-side viewport queries**, fetch only on `moveend`/`zoomend` with a **250–300 ms debounce**, pad the bounding box by ~20–25% so small pans stay cached, ignore trivial pan deltas, cancel in-flight calls with `AbortController`, keep previous markers visible while loading, and consider an explicit `"Search this area"` button instead of auto-refetching.

---

### 5. No On-Screen Zoom or Pan Controls *(P2 — Accessibility Blocker)*

**Critique & harm**
- **Direct WCAG 2.2 failures:** Pinch-to-zoom lacks a single-pointer alternative (**SC 2.5.1 Pointer Gestures**, Level A), and click-and-drag panning lacks a single-pointer non-drag alternative (**SC 2.5.7 Dragging Movements**, Level AA).
- **Unrecoverable for affected users:** Keyboard-only, switch, voice-control, head-pointer, and desktop mouse users without a wheel or pinch trackpad cannot navigate the map at all — doubly severe while there is no side list.

**Concrete UX fixes**
- **Add crisp, high-contrast on-screen controls** in a dedicated corner clear of the search bar and detail drawer:
  - **Zoom In (`+`)** and **Zoom Out (`−`)** buttons with `aria-label`s, clearly disabled at `maxZoom` / `minZoom`.
  - **Directional pan buttons (`↑ ↓ ← →`)** moving ~25% of the viewport per click so single-pointer users can navigate anywhere without dragging.
  - **Fit all / Reset view** button returning the map to all matching results (also recovers lost users).
- **Add keyboard navigation when the map is focused** (`tabindex="0"` with a `"Skip map"` link or placing Search + List earlier in Tab order so users aren't trapped tabbing through controls first): Arrow keys pan, `+`/`=` and `-` zoom, `R`/`Home` fits results, `Esc` closes the open card.
- **Size controls cleanly:** ≥24×24 CSS px minimum everywhere, **≥44×44 px** on touch devices, with clear `:focus-visible` outlines.

---

### 6. Mouse-Wheel Scroll Hijacking & Ocean Zoom *(P2)*

**Critique & harm**
- **High-frequency scroll trap:** Desktop visitors scrolling down the page (especially with trackpad inertia or a mouse wheel) inadvertently hit the map container and zoom all the way out to an empty ocean with no obvious way back to Harborline's listings.

**Concrete UX fixes**
- **Choose the right scroll pattern for your layout:**
  - *If the map sits inside a normal scrolling page (with header/footer content below):* enable **cooperative gesture handling** — default wheel scroll scrolls the *page*, and zooming the map requires `Ctrl`/`Cmd` + scroll (or on-screen `+`/`−` buttons), showing a brief, non-blocking overlay hint (`"Use Ctrl + scroll to zoom the map"`) only when someone scrolls over the map.
  - *If the page is a dedicated finder app:* lock the split layout to viewport height (`100dvh`) so the **side list** scrolls independently and the map never hijacks page scrolling.
- **Hard-clamp `minZoom` and `maxBounds`** to a padded region around Harborline's actual service area so users can never zoom out to the ocean or pan away from all inventory.
- **Pair with the `"Reset view"` / `"Fit all listings"` button** from #5 so getting back to all matching results is always one click away.

---

### Suggested Fix Order (Fastest Relief First)

1. **Stop the ticket spike immediately (same day):**
   - Remove on-load geolocation blocking; default to all 340 units and add a City/ZIP search bar + opt-in `"Use my location"`.
   - Clamp `minZoom`/`maxBounds` and enable cooperative scroll zoom (or viewport-locked split layout).
   - Load all 340 listings once (or debounce `moveend` + `AbortController`) and stop clearing selection on pan/zoom.
2. **Restore core discovery & inventory (next):**
   - Add the synchronized HTML side list (mobile `List | Map` toggle), sort/filter controls, and persistent click-to-open detail drawer.
   - Group multi-unit buildings into count/price pins, add clustering, and move interactive pins to accessible DOM buttons.
3. **Complete accessibility & polish:**
   - Add on-screen `+`/`−`, directional pan, and `"Fit all"` controls with full keyboard navigation, verified focus management, and 44×44 px touch targets.

*(If you want to verify fixes against your codebase or test the live page, share the repo path or URL and I can audit the exact implementation.)*
