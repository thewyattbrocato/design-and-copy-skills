*Assumption:* Prospective renters on desktop and mobile are comparing roughly 340 Harborline listings across multiple neighborhoods and buildings, weighing location context alongside rent, bedroom count, and move-in date.

## What already works
- **A map earns its place.** With ~340 listings across multiple buildings, relative geography and neighborhood trade-offs matter—far beyond the roughly five-location threshold where a plain list alone would beat a map.
- **Core listing fields exist.** Having coordinates plus rent, bedroom count, and move-in date gives you the right data to power a synchronized map-and-list search once surfaced properly.

---

## Issues ranked by user harm

| Rank | Issue | Harm level | Who is blocked or hurt |
| --- | --- | --- | --- |
| 1 | Geolocation prompt on load, blocking modal on deny, no manual search | **Critical blocker** | Anyone who clicks Block, uses VPN/privacy settings, or searches another city |
| 2 | Hover-only `<canvas>` tooltips with no HTML list or table | **Critical blocker** | Touch/mobile, keyboard, and screen-reader users; anyone comparing listings |
| 3 | Co-located units buried at identical coordinates + 340 tiny red dots | **Severe** | All users—multi-unit inventory is physically unreachable; high visual noise |
| 4 | Drag-only pan and pinch/scroll-only zoom (no on-screen buttons) | **Severe** | Single-pointer, switch, trackpad, and tremor/low-dexterity users |
| 5 | Immediate re-fetch on small drags clearing tooltip and selection | **Major** | Anyone nudging the map while reading a unit; unnecessary API load |
| 6 | Scroll-wheel capture zooming out to the ocean | **Major** | Desktop users scrolling past the map; lost neighborhood context |

---

### 1. Geolocation on load + dead-end denial modal + no manual search (Critical blocker)
**Critique:** Calling `navigator.geolocation.getCurrentPosition()` on load forces an irreversible browser permission prompt before the user knows why it is needed. Blocking the entire page behind `'Location access is required to view listings'` turns a normal privacy choice—or relocating to another city—into a total dead end.

**Concrete UX fixes:**
- **Never call geolocation on page load** and never gate the map or listings behind a location modal. Render an initial Harborline market overview immediately so listings are visible right away.
- **Lead with manual search:** place a labeled city, neighborhood, or ZIP code input first, paired with an explicit opt-in **`"Use my location"`** button and a one-line priming note (`"Used only to center the map and show nearby rentals"`).
- **Use a calm denial fallback:** if location is denied, keep the map and listings open, move focus to the manual search input, and display a short inline note (`"Location access is off — enter a city, neighborhood, or ZIP instead"`). Do not re-prompt automatically during the same visit.
- **Handle repeat clicks when blocked:** detect the denied state where supported, explain inline that browser location is blocked with brief browser-settings guidance, and keep manual search immediately usable.
- **Separate empty and error states:** distinguish *nothing in this area* (offer `"Zoom out"` or show the closest match), *nothing matching filters* (name active filters + `"Clear filters"`), and *geocoder/network errors* (preserve the typed query, keep already-loaded HTML listings usable, offer `"Try again"`).

---

### 2. Hover-only `<canvas>` tooltips with no HTML list or table (Critical blocker)
**Critique:** Rent, bedroom count, and move-in date live only inside a hover tooltip painted onto `<canvas>`. Mobile/touch users cannot hover, keyboard users cannot tab inside a canvas, and screen-reader users get nothing beyond a container label—even if you add `aria-label` to the `<canvas>`. Sighted desktop users also have to hunt blind dot-by-dot instead of scanning, sorting, or comparing units.

**Concrete UX fixes:**
- **Build semantic HTML parity first.** Treat the map as a spatial enhancement over a synchronized HTML list (`<ul>`/`<li>` cards) or `<table>` holding every decision-critical fact: building/unit name, street address (or approximate area if privacy-masked), rent, bedroom count, move-in date, key tags, primary action link, and a native-app `"Directions"` link where exact addresses are public.
- **Provide a skip path:** put a **`"Skip to list"`** link right before the map container—or place search controls and the listing pane ahead of the map in DOM order.
- **Desktop/tablet split view:** pair a scrollable HTML list (roughly **35–45%** width) beside the map (**55–65%**) inside a viewport-height layout (`min-height: 0` on flex/grid children) with independent list scrolling. Sync hover, focus, and active selection bidirectionally using cues beyond color (outline, border weight, scale, or badge); scroll the list item into view only on explicit activation, not casual hover.
- **Mobile layout:** replace any cramped stacked map with a full-height **List / Map toggle** defaulting to **List** (so renters can compare price, beds, and move-in dates immediately). Anchor a solid, high-contrast toggle (at least ~44×44 CSS px) with bottom padding covering the toggle height plus `env(safe-area-inset-bottom)`. In Map mode, tapping a pin opens one compact, dismissible preview card above the bottom bar.
- **Accessible markers and focus return:** open unit details on click, tap, `Enter`, or `Space`—never hover alone. Expose interactive markers as native `<button type="button">` elements (e.g., an overlay layer over the basemap) with descriptive names (`"Harborline Wharf, 2 bd, $2,150/mo, available May 1"`). Exclude off-screen and collapsed-cluster pins from the Tab order, keeping the HTML list as the primary keyboard path (or using roving `tabindex` with arrow keys inside the map). When a details popover opens, move focus into it, support `Escape` and a labeled close button (`aria-label="Close details"`), and return focus to the triggering marker button (or its paired list item if the marker merged or left the viewport).
- **Live region for counts:** pre-mount an empty `aria-live="polite"` / `role="status"` element before updates run and announce brief settled summaries (e.g., `"24 apartments shown in this area"`). Never use `aria-live="assertive"` for routine updates.

---

### 3. Buried co-located units + 340 unclustered tiny red dots (Severe)
**Critique:** Multi-unit buildings sharing identical coordinates stack permanently on top of each other, making lower units completely unclickable even at maximum zoom. Plotting 340 identical tiny red dots simultaneously turns dense neighborhoods into an unreadable smear, gives zero count/price differentiation, relies on color alone, and makes accurate clicking or tapping frustrating.

**Concrete UX fixes:**
- **Separate exact-coordinate overlaps** (standard clustering cannot split identical lat/lng pairs):
  - **Grouped list/drawer (default for ~6–8+ units / multi-unit buildings):** render one count-badged building marker (e.g., `"8 units"`). Activating it opens a scrollable, keyboard-accessible unit drawer or focuses the grouped building card stack in the list so users can compare/sort every unit.
  - **Spiderfy (alternative for ~2–6 co-located units):** at max zoom, fan markers outward in a circle/spiral joined to the true coordinate by thin anchor legs; collapse on `Escape`, outside click, or pan/zoom.
- **Cluster dense buildings:** aggregate nearby markers into count-labeled badges that scale modestly in size and lightness across density tiers (do not encode density with red vs. green alone). Maintain ≥ 4.5:1 numeral contrast with a solid fill and outer halo. Give clusters descriptive names (`"Cluster of 18 buildings, zoom in"`), keep collapsed member pins out of Tab order, and zoom to cluster bounds on activation.
- **Differentiate markers and quiet the basemap:** replace identical tiny red dots with legible markers carrying a key attribute (e.g., unit count or rent pill) whose selected state changes border weight, scale, or badge—not just color. Mute land, water, minor roads, and third-party POIs into low-contrast neutrals and reveal neighborhood landmarks progressively as users zoom in.
- **Be honest about precision:** use sharp pinpoints only for verified street-level building coordinates; if any listing hides its exact street address, draw a shaded approximate zone labeled approximate instead.

---

### 4. Drag-only panning & pinch/scroll-only zooming (Severe)
**Critique:** Requiring click-drag to pan and pinch/scroll to zoom creates a hard barrier for single-pointer users (switch controls, head pointers, older mice, trackpad users, and users with tremors). It lacks required single-pointer alternatives for both multipoint gestures (WCAG 2.2 SC 2.5.1) and dragging movements (WCAG 2.2 SC 2.5.7); keyboard arrows alone do not substitute for clickable pan buttons.

**Concrete UX fixes:**
- **Add visible single-pointer controls:** **`+` (Zoom in)**, **`-` (Zoom out)**, and directional **pan buttons** (North/South/East/West or up/down/left/right), paired with keyboard arrow panning. Keep rotation and tilt disabled (or add a visible reset-north control if enabled).
- **Enforce target size and contrast:** keep every overlay button (`+`, `-`, pan, `"Search this area"`, toggle, close) at least **24×24 CSS px** (WCAG 2.2 SC 2.5.8 floor), aiming for **~36–44×44 CSS px** with clear spacing on touch. Give floating controls opaque solid fills, crisp borders or subtle shadows, and ≥ 4.5:1 text contrast (≥ 3:1 for icons and UI boundaries) regardless of map tiles underneath.
- **Respect reduced motion:** under `prefers-reduced-motion: reduce`, replace animated fly-to pans and smooth cluster zooms with instant viewport jumps.

---

### 5. Immediate API re-fetch on small drags wiping selection (Major)
**Critique:** Refetching on a few pixels of drag wipes out the listing the user was actively reading whenever their hand slips or they nudge the map to inspect a nearby street. It also causes jittery churn, wasted requests, and stale-response races.

**Concrete UX fixes:**
- **Default to an explicit `"Search this area"` button:** once panning or zooming ends past a small movement threshold, reveal a solid, high-contrast `"Search this area"` button over the map instead of auto-refetching. Keep the open tooltip/selection intact during panning.
- **If auto-search is needed for exploratory browsing:** debounce roughly **300–500 ms** after movement settles, show subtle non-blocking loading feedback, cancel or ignore stale in-flight responses, and **preserve the active selection** (keeping its details panel open until explicitly dismissed).
- **Announce settled counts only:** update the polite live region after new results finish rendering, never mid-drag.

---

### 6. Scroll-wheel capture zooming out to the ocean (Major)
**Critique:** Unbounded scroll-wheel zoom hijacks normal vertical page scrolling, trapping desktop users inside the map and ejecting them to continental/ocean scale before they can reach content below—wiping their neighborhood context instantly.

**Concrete UX fixes:**
- **Enable cooperative scroll/zoom:** require a modifier key plus scroll (e.g., `Ctrl`/`Cmd` + scroll) or an explicit click inside the map to activate wheel zoom on desktop, and two-finger pan on touch. Show a brief non-blocking hint when a bare scroll or single-finger drag hits the map (`"Use Ctrl + scroll to zoom the map"` / `"Use two fingers to move the map"`).
- **Keep buttons instant:** ensure single-click `+` / `-` and directional pan buttons always work immediately without unlocking scroll mode.
- **Clamp minimum zoom bounds** to Harborline's actual service area so intentional zooming never dumps users into the ocean. Reserve unrestricted scroll-wheel zoom only for full-viewport app screens where the surrounding page does not scroll.

---

*Open tradeoff:* Explicit `"Search this area"` favors stability and predictable selection over zero-click refreshes—only switch to 300–500 ms debounced auto-search if testing shows renters expect continuous updates while panning.
*Verification caveat:* No live keyboard, screen-reader, touch-device, or browser accessibility testing was run; validate focus return, live-region announcements, Tab order, and real mobile scroll/zoom before claiming the updated locator is accessible.
