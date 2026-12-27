These 5 reported behaviors break down into **6 distinct UX and accessibility failures**. Ranked below by **user harm** (severity × inability to recover), with concrete fixes for each.

*(Note: **Harm** measures how severely affected users are blocked; likely **ticket volume** differs slightly—e.g., scroll-wheel hijacking is easier to recover from than missing zoom/pan buttons, so it ranks #6 in harm even though it probably drives a high share of desktop complaints.)*

### Ranked Summary

| Rank | Issue | Severity | Who Is Most Harmed | Root Failure |
| :--- | :--- | :--- | :--- | :--- |
| **1** | Forced geolocation on load + blocking modal, no search input | **Critical** | Privacy-conscious users, VPN/desktop users, anyone relocating from another city, GPS errors | 100% task blockage with zero recovery path |
| **2** | Hover-only `<canvas>` tooltips + no apartment list/table | **Critical** | All mobile/touch users, keyboard & screen-reader users; desktop users comparing units | Core evaluation data (rent, beds, move-in) is unreachable or uncomparable |
| **3** | 340 identical red dots stacked on exact building coordinates | **High** | Everyone viewing multi-unit buildings, low-vision / color-blind users, users scanning by budget | Hidden, unclickable inventory + zero information scent + tiny targets |
| **4** | Drag-triggered API re-fetch that closes tooltip & clears selection | **High** | Anyone nudging the map slightly, trackpad users, slow-network users | Destroys in-progress reading/selection + redundant requests & flicker |
| **5** | No on-screen zoom or pan controls | **High** | Motor-impaired / switch users, keyboard-only users, mouse users without pinch | Hard accessibility barrier; fails WCAG 2.2 SC 2.5.1 (A) & 2.5.7 (AA) |
| **6** | Mouse-wheel scroll trap zooming out to the ocean | **Medium–High** | Desktop mouse-wheel and trackpad users scrolling the page | Frequent disorientation and lost geographic context (recoverable) |

---

### 1. Forced Geolocation on Load & Blocking Modal (Critical)

**Critique**
- Calling `navigator.geolocation.getCurrentPosition()` immediately on load without user intent triggers reflexive **Block** clicks and conflates *where the user is physically standing* with *where they want to live* (breaking the flow for anyone relocating or browsing across town).
- Hiding the map behind `"Location access is required to view listings"` turns a benign preference into a dead end. The message is also inaccurate: displaying 340 existing listings does not require GPS coordinates.

**Concrete Fixes**
- **Remove geolocation from initial load.** Default the map to the bounding box of Harborline's full portfolio (or restore the last query from URL params such as `?q=...&bounds=...`).
- **Make manual search primary.** Place a city, neighborhood, ZIP code, or address search input with autocomplete prominently above the map/list so visitors can jump straight to where they want to live.
- **Make location strictly opt-in.** Move geolocation behind a secondary `"Use my location"` button inside or beside the search bar, calling `getCurrentPosition()` only on explicit click.
- **Replace the modal with a non-blocking inline notice.** Never hide the map or list on denial, timeout, or error. Keep all listings visible, focus the search input, and show concise copy:
  > *"Location access is turned off. Search by city, neighborhood, or ZIP code instead."*

---

### 2. Hover-Only `<canvas>` Tooltips & Missing List/Table (Critical)

**Critique**
- Painting rent, bedroom count, and move-in date solely inside mouse-hover canvas tooltips makes the page **completely unusable** on touch devices (no hover), keyboards (no focusable targets), and screen readers (text drawn onto `<canvas>` has no DOM semantics, cannot be read aloud, copied, or found with Ctrl+F).
- Even for mouse users, serial hover-hunting forces users to hold details in working memory across 340 dots with no way to sort, compare, or share a listing.

**Concrete Fixes**
- **Add a synchronized HTML list/table as a first-class view.**
  - **Desktop:** Split-pane layout (scrollable list on the left, map on the right).
  - **Mobile:** List-first view with a clear **`List` / `Map`** toggle (or expandable bottom sheet) so touch users never rely on tiny pins.
  - Show the decision fields directly on every card/row: address/building name, rent (or range like `$1,850–$2,400/mo`), bedrooms/baths, earliest move-in date, unit count badge (e.g., `4 units`), and a link to the full listing page.
  - Add basic sorting (Rent low–high, Soonest move-in, Bedrooms) and core filters (price, beds, move-in date).
- **Replace hover-only tooltips with click/tap/focus-triggered DOM popovers or a persistent detail card.** Use real HTML (selectable text, copyable address/rent, keyboard-dismissible with `Esc`, visible close button, `"View details"` CTA) meeting WCAG 2.2 SC 1.4.13 (Content on Hover or Focus). Hover can subtly highlight a marker, but must never be the only way to reveal data.
- **Two-way sync list and map.** Focusing/hovering a list item highlights its map marker; clicking a marker scrolls to and highlights the matching card. Make the list alone sufficient to complete the entire search without ever using the map.

---

### 3. 340 Identical Stacked Dots on `<canvas>` (High)

**Critique**
- **Hidden inventory:** Units sharing exact building coordinates stack invisibly, leaving only the top dot clickable—apartments exist in the backend but cannot be reached in the UI.
- **Zero scannability:** 340 identical red dots communicate no price, size, or availability difference before clicking.
- **Inaccessible targets & color reliance:** Tiny uniform dots fail WCAG 2.2 SC 2.5.8 (Target Size, 24×24 CSS px minimum; 44×44 px recommended for touch) and rely on color alone with no label or shape distinction (SC 1.4.1).

**Concrete Fixes**
- **Group listings by building/coordinate first.** Render **one marker per unique building**, not one dot per unit.
  - Display a count or starting price for multi-unit buildings (e.g., `$1,850+ · 4` or a `4 units` badge).
  - Clicking a building marker opens a popover/drawer (and filters/scrolls the side list) showing **every** unit inside that building with its rent, bedrooms, and move-in date.
  - If distinct properties genuinely share coordinates, apply deterministic spiderfying/offsetting *plus* show all of them together in the side list—never allow silent stacking.
- **Add zoom-dependent clustering.** At low/mid zoom levels, aggregate nearby buildings into numbered cluster bubbles (e.g., `24`) that zoom/fit to their contents on click; expand into individual building markers as the user zooms in.
- **Use informative, accessible HTML/pill markers instead of identical red dots.** Grouping and clustering 340 units typically yields far fewer visible markers, making DOM markers fast and accessible:
  - Label markers with compact rent text (`$1,950` or `$1,850+`).
  - Distinguish selected/hovered/viewed states using **multiple cues** (inverted fill, heavier border, elevated `z-index`, slight scale, plus `aria-pressed`/`aria-current` and visible keyboard focus outlines)—not color alone.
  - Give every marker at least a 24×24 CSS px click area (ideally 36–44 px height/padding on touch).

---

### 4. Immediate Re-Fetch on Small Drags Destroying State (High)

**Critique**
- Wiring raw drag events directly to an API call and state reset means a few-pixel nudge, trackpad micro-jitter, or panning to center a selected pin closes the tooltip and clears the selection mid-read.
- It also wastes API calls, creates loading flicker, and risks stale out-of-order responses overwriting newer views.

**Concrete Fixes**
- **Decouple selection state from viewport updates.** Store `selectedBuildingId` / `selectedUnitId` independently from the fetched bounds. Keep the open popover/card alive during panning and zooming; close it only on explicit user action (`Esc`, close button, clicking empty map background, or changing search/filters). If the user pans it off-screen, keep the card visible with a subtle `"Outside map view · Recenter"` link.
- **Stop fetching on drag—for 340 listings, fetch once and filter client-side.** 340 apartment records is small (typically ~30–60 KB gzipped). Loading the current city/portfolio once and filtering the side list by map bounds in memory removes drag latency, flicker, and race conditions completely.
- **If server-side bounds queries are needed (e.g., for future scale):**
  - Fetch only on `moveend`/`dragend` (never continuously while dragging).
  - Require a meaningful movement threshold (e.g., >15–20% viewport shift or ≥0.5 zoom change) and debounce **300–400 ms**.
  - Cancel in-flight requests with `AbortController`, and keep existing pins/list rendered behind a subtle loading indicator instead of clearing them.
  - Alternatively, expose an explicit **`"Search this area"`** pill button after the user pans/zooms.

---

### 5. No On-Screen Zoom or Pan Controls (High — Accessibility Barrier)

**Critique**
- Requiring drag-to-pan and pinch/wheel-to-zoom creates a hard barrier for keyboard-only users, switch/head-pointer users, people with tremors/motor impairments, and mouse users without trackpad pinch.
- This directly violates **WCAG 2.2 SC 2.5.1 (Pointer Gestures, Level A)** (multipoint pinch needs a single-pointer alternative) and **SC 2.5.7 (Dragging Movements, Level AA)** (dragging needs a single-pointer non-dragging alternative).

**Concrete Fixes**
- **Add labeled, high-contrast HTML map controls** in a fixed corner (44×44 px touch targets on mobile, ≥32–36 px on desktop, clear focus rings):
  - **`+` Zoom in** and **`−` Zoom out** buttons (`aria-label="Zoom in"` / `"Zoom out"`), disabled at `maxZoom` / `minZoom`.
  - **Compact 4-way directional pan pad** (North / South / East / West), shifting the map by ~25% of viewport width/height per click so users can pan with single clicks and no dragging.
  - **Reset / Fit all listings** button so anyone can recover immediately if lost.
- **Wire keyboard support** on the focused map container (arrow keys to pan, `+`/`−` to zoom, `Esc` to dismiss popovers) and respect `prefers-reduced-motion` during zoom/pan animations.
- Avoid creating a 340-stop Tab trap inside the map: keep the companion apartment list as the primary sequential Tab path and expose the map controls cleanly (with roving `tabindex` or a skip link if individual markers are focusable).

---

### 6. Mouse-Wheel Scroll Trap ("Zooms Out to the Ocean") (Medium–High)

**Critique**
- Unconditionally intercepting `wheel` events over the map hijacks vertical page scrolling. Anyone scrolling down past the map with a cursor resting on it loses their location immediately and ends up staring at the ocean.

**Concrete Fixes**
- **Disable bare scroll-wheel zoom by default** (cooperative gesture handling / `scrollWheelZoom: false`). Normal wheel/trackpad scroll should always scroll the page.
- **Require a modifier key for wheel zoom** (`Ctrl + scroll` on Windows/Linux, `⌘ + scroll` on macOS). When a user scrolls over the map without the modifier, briefly show a non-blocking, auto-fading overlay hint (`"Use Ctrl + scroll to zoom the map"` / `"Use ⌘ + scroll to zoom"`), without stealing focus or shifting layout.
- **Or use a fixed-height (`100dvh`) split-pane layout** where the list scrolls independently inside its own panel and there is no outer page competing with the map for wheel events.
- **Clamp `minZoom` and `maxBounds`.** Set `minZoom` to the regional metro area enclosing Harborline's properties (with modest padding) and enforce `maxBounds` so even intentional zooming can never strand users in the ocean.

---

### Recommended Rollout Order

1. **Immediate (stop ticket spike):** Remove on-load geolocation and the blocking modal; add city/ZIP search + `"Use my location"` opt-in (**#1**); disable bare wheel zoom and clamp `minZoom`/`maxBounds` (**#6**); stop drag-triggered clearing/re-fetching (**#4**).
2. **Core architectural fix (unlocks mobile, AT & hidden units):** Replace the bare `<canvas>` dot approach with a synchronized HTML list/table + accessible DOM/clustered building markers + click/focus HTML popovers (**#2** and **#3**), grouping co-located units by building. *(Note: moving to a map library like Leaflet or MapLibre GL handles cooperative gestures, clustering, `minZoom`/`maxBounds`, and zoom controls—but keep the companion HTML list even if map tiles/layers use WebGL canvas.)*
3. **Accessibility hardening:** Add the `+`/`−`, 4-way pan, and reset buttons, verify full keyboard operation, focus rings, target sizes, and `prefers-reduced-motion` (**#5**).

### Quick QA Checklist Before Re-Shipping
- [ ] Blocking location permission in browser settings still loads the full map, list, and working city/ZIP search—zero modal.
- [ ] On a phone (no hover), every building and multi-unit apartment's rent, beds, and move-in date are readable and selectable.
- [ ] Keyboard-only + screen-reader pass can search, filter, sort, read every unit in a multi-unit building, pan, and zoom without dragging or pinching.
- [ ] Nudging the map by 5 px keeps the open listing popover/selection intact with zero flicker.
- [ ] Scrolling continuously over the map with a mouse wheel scrolls the page normally and never zooms out to the ocean.
