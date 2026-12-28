The spike in support tickets comes from two compounding choices: **a hard geolocation gate at the front door** and **an entire apartment finder painted into an opaque `<canvas>` with no DOM list, clustering, or cooperative gestures**. Even visitors who clear the modal hit dead ends on touch devices, keyboards, screen readers, and multi-unit buildings.

---

### Ranked by User Harm

| Rank | Issue | Severity | Who Is Blocked / Harmed | Core Failure |
| :--- | :--- | :--- | :--- | :--- |
| **1** | Forced geolocation on load + blocking modal with no city/ZIP search | **Critical** | Everyone who clicks Block, uses a VPN/desktop without GPS, or is relocating from another city | Zero-content dead end with no recovery path |
| **2** | Rent, beds, and move-in date only in a canvas hover tooltip; no list/table | **Critical** | 100% of mobile/touch, keyboard, and screen-reader users; makes comparison painful for desktop mouse users | Data inaccessible without hover + sight; breaks WCAG 1.1.1, 1.4.13, 2.1.1, 4.1.2 |
| **3** | 340 identical tiny red `<canvas>` dots; stacked multi-unit coordinates | **Severe** | Shoppers viewing multi-unit buildings, touch/motor users, color-blind users, screen readers | Silently unreachable inventory; fails target size & non-color differentiation (WCAG 1.4.1, 2.5.8) |
| **4** | Immediate API re-fetch clears selection on tiny drags + scroll-wheel hijacking | **Severe** | Every user panning, comparing nearby options, or scrolling past the map | Destroys context/selection, traps page scroll, and spams API |
| **5** | Drag/pinch-only navigation; no on-screen zoom or pan controls | **High** | Keyboard-only, switch, single-pointer, and tremor-affected users; laptop trackpad users without pinch | Hard accessibility failure with no non-drag/multipoint alternative (WCAG 2.5.1, 2.5.7) |

*(Ranking weighs **reach × severity × recoverability**: Rank 1 leaves users with zero listings and no path forward; Rank 2 denies core unit data across entire device classes; Rank 3 hides real inventory behind top-rendered dots; Rank 4 actively breaks navigation and state mid-task; Rank 5 is a hard WCAG failure, though sighted pointer users still retain drag/wheel workarounds.)*

---

### Critique & Concrete UX Fixes

#### 1. Forced Geolocation & Blocking Modal (Rank 1 — Critical)
**Critique:** Calling `navigator.geolocation.getCurrentPosition()` on load without user intent triggers reflexive "Block" clicks—and browsers remember the denial, so refreshing never re-prompts. It also fails out-of-market renters (relocating to a new city), VPN users, and desktops without location services. Hiding the map behind *"Location access is required to view listings"* converts every denial into an immediate bounce or support ticket, and conflates permission denial with hardware/timeout errors.

**Concrete UX fixes:**
- **Remove auto-prompt on load.** Render the map and listings immediately at Harborline's full service region, flagship market, or the last location saved in URL params.
- **Make location search primary:** Place a visible **City, neighborhood, or ZIP** input with autocomplete above the map/list. Sync the active search/bounds to the URL (`?q=...` or `?bbox=...`) so refreshes and shared links preserve context.
- **Make geolocation opt-in:** Add a **"Use my location"** button beside the search bar. Call `getCurrentPosition()` *only* on click with `enableHighAccuracy: false` (faster and sufficient at neighborhood level) and a timeout (e.g., `8000` ms).
- **Replace the modal with non-blocking inline states:** Never hide the map. Distinguish failure types:
  - *Denied:* *"Location access is blocked. Enter a city or ZIP code to browse apartments, or allow location in your browser settings."*
  - *Unavailable / timeout:* *"Couldn't determine your location. Search by city or ZIP code instead."*
- **Handle out-of-area searches:** If coordinates or a query fall outside Harborline's footprint, show nearest available markets rather than an empty map.

---

#### 2. Hover-Only Canvas Tooltip & No Side List/Table (Rank 2 — Critical)
**Critique:** Touch devices have no hover. Keyboard and screen-reader users cannot inspect pixels painted onto `<canvas>`. Even sighted desktop mouse users cannot compare rent, bedrooms, and move-in dates across 340 units when every value disappears the moment the pointer moves—turning basic apartment comparison into a memory exercise.

**Concrete UX fixes:**
- **Add a synchronized DOM listing view:**
  - *Desktop:* Split layout with a scrollable side list (cards or a sortable table) alongside the map (e.g., ~40% list / 60% map).
  - *Mobile:* Default to a clean **List / Map** toggle (sticky pill) plus a draggable/dismissible bottom sheet when a pin is tapped.
- **Expose core decision fields on every card:** Rent (with range for multi-unit buildings, e.g., `$1,850–$2,400/mo`), beds/baths, move-in date, address/neighborhood, and a primary action (*View details*). Pair with **sort** (rent low–high, soonest move-in, bedrooms) and **filters** (max rent, beds, move-in window).
- **Two-way map ↔ list sync with persistent selection:**
  - Hovering or focusing a card highlights its matching pin.
  - Clicking/tapping a pin opens a **persistent card/popover** (anchored on desktop or opened in the side panel/bottom sheet) and scrolls the matching list card into view.
  - Treat mouse hover tooltips strictly as an optional desktop preview—never the sole source of data—and ensure any preview stays open when hovered/focused and dismisses with `Esc` (WCAG 1.4.13).
- **Semantic markup & live counts:** Render cards as semantic HTML (`<ul>`/`<li>` or `<table>`) and announce filtered viewport updates via an `aria-live="polite"` region (e.g., *"24 apartments in this area"*).

---

#### 3. 340 Identical Tiny Red Dots & Stacked Multi-Unit Coordinates (Rank 3 — Severe)
**Critique:** Identical red dots give zero information scent (users can't tell price, availability, or density without hunting blindly). Worse, multi-unit buildings share identical coordinates, so every unit beneath the top-rendered dot is silently unreachable—lost inventory for Harborline and a frustrating bug for renters. Tiny dots also fail minimum target sizes (WCAG 2.5.8: 24×24 CSS px), rely on color alone for states (WCAG 1.4.1), and expose nothing to assistive technology.

**Concrete UX fixes:**
- **Aggregate same-coordinate units into one building pin:** Group apartments sharing a building/address into a single pin displaying unit count and starting price (e.g., `"4 units · from $1,950"` as an example format). Clicking it opens the **full list of units at that address** (rent, beds/baths, move-in date per unit) so nothing is buried.
- **Cluster at lower zoom levels:** Merge nearby buildings into numbered cluster badges (e.g., `18`) that zoom in to expand on click/activation. Avoid plotting all 340 pins on top of one another at city scale.
- **Use accessible DOM markers instead of raw `<canvas>` dots:** At 340 listings (even fewer after building aggregation and clustering), standard semantic HTML `<button>` markers perform smoothly and expose roles, labels, and focus states automatically. Example label: `"1240 Harbor Ave, 4 units from $1,950/mo, 1–2 bedrooms"`.
- **Replace identical dots with scannable price pills & clear states:** Display price (or unit count at mid zoom) with ≥ 3:1 non-text contrast against map tiles (WCAG 1.4.11). Differentiate **default / hover / selected / viewed** using size, border weight, icon/badge, and z-index—not color alone.
- **Enforce hit-target floors:** Keep every clickable marker ≥ **24×24 CSS px** (aim for **36–44 px** tap targets on touch using padding/invisible hit areas).

---

#### 4. Re-Fetch Clearing Selection on Tiny Drags & Scroll-Wheel Hijacking (Rank 4 — Severe)
**Critique:** Triggering an immediate API call on small drags wipes the user's open detail card right when they nudge the map to check a neighboring street, hammers the backend, and causes flicker. Catching vertical wheel scrolling inside the map traps users ("scroll jacking") and dumps them out at ocean zoom instead of letting them read the rest of the page.

**Concrete UX fixes:**
- **Decouple selection from viewport fetches:** Never close an open listing card or clear selection when the map pans. Keep the card open until the user presses `×`, hits `Esc`, clicks empty map space, or chooses another listing. Keep existing pins/cards visible during fetches with a subtle loading indicator rather than blanking the UI.
- **Stop fetching on every drag pixel:**
  - *Best option at 340 listings:* Fetch the market's full dataset once (for 340 listings, typical JSON is lightweight) and filter against viewport bounds **client-side**—zero flicker, instant pan/zoom, no race conditions.
  - *If server-side bounds fetching is required:* Trigger only on `moveend`/`zoomend`, **debounce 300–500 ms**, ignore tiny moves (< 10–15% of viewport width/height) or pad the requested bounding box slightly, cancel stale requests with `AbortController`, and offer a **"Search this area"** button (or *"Update as I move the map"* toggle).
- **Stop scroll-wheel hijacking:** Choose one of two patterns based on page layout:
  - *Embedded map inside a scrolling page:* Enable **cooperative gesture handling**. Plain wheel scrolling scrolls the page; zooming requires `Ctrl + scroll` (or `⌘ + scroll` on macOS) with a brief non-blocking hint overlay on hover/scroll, and touch requires two fingers to pan inside the map.
  - *Dedicated full-height finder:* Lock the finder layout to viewport height (`100dvh`) so the outer page does not scroll—only the listing panel scrolls—making wheel zoom over the map unambiguous.

---

#### 5. No On-Screen Zoom or Pan Controls (Rank 5 — High)
**Critique:** Drag-only panning fails **WCAG 2.2 SC 2.5.7 (Dragging Movements)**, and pinch-only zooming fails **WCAG 2.1/2.2 SC 2.5.1 (Pointer Gestures)**. Keyboard-only users, switch users, people with tremors, and desktop users without trackpad pinch gestures cannot reliably navigate the map—and anyone zoomed out to the ocean has no one-click way back.

**Concrete UX fixes:**
- **Add on-screen `+` / `−` zoom buttons:** ≥ **40×40 px** (`44×44 px` on touch), high contrast, clear of mobile bottom sheets, disabled at min/max zoom, with `aria-label="Zoom in"` and `"Zoom out"`.
- **Add single-pointer pan controls:** Provide a compact directional pad (North / South / East / West buttons, labeled via `aria-label="Pan north"`, etc.) so users can reposition the map via clicks/taps without dragging.
- **Add a "Reset view / Fit listings" button:** Gives lost users instant recovery back to all matching results in the current search area.
- **Wire full keyboard navigation & safe tab order:** Make the map container focusable (`role="region"`, `aria-label="Apartment listings map"`) supporting arrow keys to pan, `+`/`-` to zoom, and `Esc` to close the active listing card. Place **Search → Filters → List / Skip-to-list link** cleanly before individual map markers so keyboard users aren't forced to tab through dozens of pins to reach the listings.
- **Honor reduced motion:** Respect `prefers-reduced-motion: reduce` by using instant pan/zoom steps instead of animated transitions.

---

### Recommended Fix Order (Fastest Support-Ticket Drop)

1. **Immediate hotfixes (stop the bleeding):**
   - Remove the auto geolocation call and blocking modal; add a city/ZIP input with default market view.
   - Disable scroll-wheel hijacking (cooperative gestures or `100dvh` shell) and stop clearing selection on pan/re-fetch.
   - Add `+` / `−` / Reset view buttons.
2. **Core UX fix (restore usability & hidden inventory):**
   - Add the synchronized HTML side list/table (and mobile List/Map toggle + bottom sheet) with rent, beds, move-in date, sort, and filters.
   - Replace identical `<canvas>` red dots with clustered DOM price pills that aggregate same-coordinate multi-unit buildings into a selectable unit list.
3. **Accessibility hardening & verification:**
   - Add single-pointer directional pan controls, keyboard shortcuts + visible focus states, `aria-live` result count announcements, and reduced-motion support.
   - Test four exact flows before closing out the incident: (a) incognito load + **Block** location, (b) mobile touch with zero hover, (c) multi-unit building showing every unit, and (d) keyboard-only navigation from search to unit details.
