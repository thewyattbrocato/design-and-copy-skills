Below is the polished, build-ready UX spec for **Cedarwood Bike Share’s station finder (36 docks)**.

**Design stance:** Keep the quiet, fast split-view foundation—for 36 docks, polish comes from figure-ground clarity, tighter card hierarchy, live-data trust cues, honest permission handling, and closed edge cases, not added chrome (no filter drawer, 3D map, or login wall). Suggested hex tokens below are contrast-verified neutrals; swap in Cedarwood brand tokens only if they meet the same ratios.

---

## 1. Known Rough Spots — Resolved

### 1.1 Floating `Search this area` button (was 2.4:1 contrast)
- **Visual treatment (opaque, no translucency over map roads):**
  - *Primary option (recommended):* Solid `#1F2937` fill, `#FFFFFF` label (**~14.7:1**), `1px` white outer halo (`box-shadow: 0 0 0 1px #FFFFFF, 0 4px 12px rgba(17, 24, 39, 0.22)`). Readable against pale streets, parks, gray water, and dark highways alike.
  - *Light alternative:* Solid `#FFFFFF` fill, `#111827` label (**~17.7:1**), `1px solid #6B7280` border (**~4.8:1** against white, clearing WCAG 1.4.11’s 3:1 boundary minimum) plus subtle drop shadow.
  - `14px` medium weight, `padding: 0 16px`, pill radius; height `36–40px` desktop, **`≥44px` on touch/mobile**; fixed minimum width while loading so the pill doesn’t jump.
- **Trigger & lifecycle (avoid noisy false triggers):**
  - Hidden on initial load and immediately after a search finishes.
  - Appears **only after a user-initiated pan or zoom** shifts the viewport beyond a deadband (e.g., ≥15% viewport move or ≥0.5 zoom change). **Never** show on programmatic `fitBounds` (clicking a cluster, selecting a dock, or `Clear search`).
  - Auto-hides if the user pans back to the already-searched bounds, or when a new search/filter runs.
  - **States:** Default, Hover, Pressed, Dual-ring `:focus-visible` (`2px` accent + `2px` white offset), Loading (`Searching…`, `aria-busy="true"`, disabled to prevent duplicate requests), and Error (`Couldn’t update area · Retry`).
  - **Focus handoff:** When clicking the button hides it after results return, move focus to the station list count/summary heading (`tabindex="-1"`) so focus never drops to `<body>`, and announce the new count via the polite live region.
  - **Placement:** Centered `12–16px` from the top edge of the map pane, clear of zoom controls and mobile sheets.

### 1.2 `Use my location` permission-denied dead end
Never call `navigator.geolocation.getCurrentPosition()` blindly when permission is already blocked, and **never** auto-prompt on page load.

| State | Detection | UI & Behavior | Copy |
| :--- | :--- | :--- | :--- |
| **`prompt`** *(default)* | Permissions API returns `'prompt'`, or unsupported with no prior denial | Secondary button next to the manual input. Never blocks or hides manual search. | Button: `Use my location` · Helper: `Only used to sort docks by distance.` *(Verify wording matches implementation—if coords hit a server API, say so accurately.)* |
| **`loading`** | Request in flight | Inline spinner inside button, fixed width, `aria-busy="true"`; manual input stays interactive. | `Finding your location…` |
| **`granted`** | Active coords available | Button shifts to subtle active state with quick `Reset` / `Clear` control; list sorts nearest-first and displays distance (`0.3 mi`). | `Sorted by your location` |
| **`denied`** | `permissions.query({ name: 'geolocation' })` reports `'denied'`, **or** a prior `getCurrentPosition` returned `PERMISSION_DENIED` (code `1`, persisted for the session as fallback for browsers without Permissions API support) | Do **not** re-trigger the silent prompt. Clicking the button expands/focuses a calm, non-modal inline notice directly below the search row—no modal or page-load nag. Listen to `permissionStatus.onchange` so enabling access in browser settings updates the UI automatically. | **Location access is turned off in your browser.** You can still search by neighborhood or address above. To sort by distance, allow location for Cedarwood Bike Share in your browser’s site settings, then select **Check again** (or refresh). `[Check again]` `[Search manually]` *(focuses input)* |
| **`unavailable` / `timeout`** | Error code `2` or `3` | Separate from permission denial so users aren’t wrongly told they blocked access. | `Couldn’t get your location right now. Try again, or enter a neighborhood or address above.` `[Try again]` |
| **Unsupported / insecure context** | No `navigator.geolocation` or non-HTTPS | Hide or calmly note location isn’t available; manual search takes full width. | `Location sorting isn’t available in this browser. Search by neighborhood or address instead.` |

> Note: **`Check again`** re-queries the Permissions API where available (and only calls `getCurrentPosition` when state is no longer `'denied'`). If the browser lacks `permissions.query`, prompt the user to refresh after changing site settings.

---

## 2. Layout, Visual Hierarchy & Restraint

### 2.1 Desktop synchronized split view
- **Proportions:** Left list rail `380–440px` (or `~38%`, `min-width: 360px`, `max-width: 480px`), right map fills remaining width (`1fr`). Full container height minus global site header; **left rail scrolls independently** with a crisp `1px` vertical divider (no heavy drop shadow).
- **Sticky rail header:** Manual search input, `Use my location` control, 3 quick filter chips, result count (`18 of 36 docks`), and live-data freshness line stay pinned at the top of the left rail while cards scroll beneath.
- **Bidirectional sync contract:**

| User action | List rail response | Map response |
| :--- | :--- | :--- |
| Hover or focus list row | Subtle surface tint | Matching pin elevates (`z-index`) with ring highlight; **never** auto-pan/zoom on hover |
| Click / Enter list row | Selected border/surface + expands extra details if condensed | Smoothly pans pin into view **only if off-screen or obscured**; auto-expands containing cluster or spiderfied plaza |
| Click pin on map | Selects matching row and scrolls gently into view (`block: 'nearest'`, never hijacks outer page scroll) | Pin enlarges slightly (`1.15×`, solid dark ring). Do **not** open a duplicate full-card popover next to an already-visible list row—optionally show a tiny name/count tooltip on hover |
| Click empty map canvas / `Escape` | Clears selection | Restores pin emphasis (and collapses spiderfied plaza first if open) |
| Type query / toggle chip | Filters list immediately; updates count & live region | Shows **only** matching docks (re-clusters visible set) so the map stays scannable |

### 2.2 Station row anatomy (scannable, no walls of text)
Use `font-variant-numeric: tabular-nums` on every count and distance so columns align cleanly as live numbers update.

*Illustrative example (placeholder names/numbers):*
```text
Cedar Ave & 4th St                                      0.3 mi
Main plaza · Cross: Cedar Ave & 4th St

[🚲 5 bikes]   [⚡ 2 e-bikes]   [🅿 7 docks]         Directions →
```
- **Line 1:** Station name (semibold, primary `#111827`, wraps cleanly—no mid-word ellipsis) + distance right-aligned (`#4B5563`, **~7.6:1** on white). Omit distance completely when no location or searched address reference exists (never `— mi`).
- **Line 2:** Cross streets (secondary `#4B5563`, `13–14px`).
- **Line 3:** Live availability trio—icon + bold numeral + plain label (**never color-only**). Differentiate states calmly:
  - Normal: numeral in `#111827`, label in `#4B5563`.
  - `0` of one type (e.g., `0 e-bikes` when classic bikes exist): muted text, no alarming red badge.
  - **Empty dock** (`0` total bikes), **Full** (`0` empty docks), or **Out of service / Offline**: explicit compact pill label (`No bikes`, `Full`, `Temporarily offline`) with icon + border, not just a colored dot.
- **Action:** `Directions` link (opens native maps / external handoff with subtle external-link indicator). Unique accessible name per row: `Directions to Cedar Ave & 4th St` (never 36 identical `"Directions"` links in a screen reader’s link list).

### 2.3 Restrained quick filters & live-data trust
- **Three toggle chips only** directly beneath search (covering the two real rider jobs—pick up vs. return—without a filter drawer):
  - `Bikes` (any rideable bike, classic or e-bike)
  - `E-bikes` (e-bikes > 0)
  - `Empty docks` (return slots > 0)
  - Toggleable independently with `aria-pressed`; show a quiet `Clear filters` text button whenever ≥1 chip or query is active.
- **Freshness line:** `Live · Updated 1 min ago` with a compact `Refresh` button (`aria-label="Refresh dock availability"`).
  - If feed age `>5 min`, switch to a calm notice: `Availability may be outdated · Updated 8 min ago` + `Refresh`.
  - If feed fails, keep the static station directory and `Directions` working (see §5).

### 2.4 Search & input ergonomics
- **Manual input appears first** (clear placeholder: `Neighborhood, address, or dock name`).
- Match **all 36 station names and cross streets instantaneously client-side** on input, while neighborhoods/addresses resolve via geocoder suggestions (`ArrowUp`/`ArrowDown`/`Enter`/`Escape`, explicit `×` Clear button with `44×44px` tap target on mobile).
- Keep exact clarity on *why* a subset is shown: e.g., `12 of 36 docks in this map area` vs. `6 of 36 docks with e-bikes near Oak Park`.

### 2.5 Mobile layout (full-height List/Map toggle)
- **Viewport:** Use `100dvh` (not `100vh`) plus `env(safe-area-inset-top)` / `env(safe-area-inset-bottom)` so collapsing browser bars, notches, and the home indicator never clip controls or map attribution.
- **Pinned top bar:** Compact search input (with `×` Clear) + concise `Use my location` action (or inline permission notice when denied—collapsible once dismissed so it doesn’t crowd the screen) + **docked `List (36) | Map` segmented toggle directly below** (`44px` tall, `role="tablist"` or `aria-pressed`). Keeping the toggle docked at the top leaves the bottom edge completely collision-free for map attribution and the selected-dock sheet.
- **Selected pin on Mobile Map:** Tapping a pin slides up a **compact bottom preview sheet** (station name, cross streets, bikes/e-bikes/docks, distance, `Directions`, close `×`, and swipe-down/`Escape` dismiss) so riders don’t have to flip back to List just to get directions.
- **State preservation:** Toggling between `List` and `Map` preserves query, active chips, sort order, selected station, list scroll position, and map viewport.
- **Keyboard open:** Focusing search on mobile keeps the map/list stable without layout jumps or trapped scroll.

---

## 3. Map Behavior, Clustering & Controls

### 3.1 Muted basemap & pin figure-ground
- Desaturate roads, blocks, and non-essential POIs so dock pins carry all visual weight; keep street labels legible for orientation.
- **Pin encoding (single numeral + shape, never cramped 3-number pins):**
  - Default mode displays **available bike count** (classic + e-bike) inside the pin; switching the `Empty docks` filter flips pin numerals to **empty dock count** (and updates a tiny legend/label note so the switch is unmistakable).
  - Optional crisp corner mark/badge for e-bike availability without relying on color alone.
  - Empty/offline pins stay outlined with **≥3:1** border contrast against the muted map (never invisible light gray).
  - Selected pin lifts in `z-index`, scales subtly (`1.15×`), and gets a dark solid outline + white inner ring.
  - Cluster badges (`8 docks`) show tabular numerals, clear border/halo, and expand smoothly to bounds on click; `aria-label` reads e.g. `Cluster of 8 docks near Main St. Select to zoom in.`

### 3.2 Same-plaza separation at max zoom
- Use **deterministic spiderfy / fan-out** (not random jitter that moves between reloads) with thin leader lines back to the shared plaza anchor point.
- Minimum pin-center spacing: `≥44px` on touch (`pointer: coarse`), `≥32px` on desktop so hit targets never overlap.
- Re-collapse automatically on zoom-out, selecting empty canvas, or pressing `Escape` (returning focus to the plaza anchor/cluster button).

### 3.3 Zoom, pan & cooperative scroll controls
- **On-screen buttons:**
  - `+` / `−` zoom and 4 directional pan buttons keep a **`32×32px` visual footprint on desktop** with `≥4px` gaps and full labels (`Zoom in`, `Zoom out`, `Pan north/south/east/west`). Disable `+` at max zoom and `−` at min zoom (`aria-disabled="true"` rather than removing from DOM mid-focus).
  - **Touch / coarse pointer (`@media (pointer: coarse)`):** Scale interactive hit targets to **`≥44×44px`**, and **do not crowd narrow mobile viewports with a 4-way D-pad**—rely on direct pan gestures on mobile while keeping compact `44×44px` `+`/`−` zoom buttons (or collapse pan buttons behind desktop/keyboard/accessible map controls). Confirm arrow-key panning works when the map viewport has focus (without intercepting arrow keys inside the search input or list).
- **Cooperative scroll zoom:**
  - Detect platform so hints match (`⌘ + scroll to zoom` on macOS, `Ctrl + scroll to zoom` on Windows/Linux). Show the hint briefly as a high-contrast opaque pill (`#1F2937` / `#FFFFFF`) on un-modified wheel scroll, never blocking the whole map indefinitely.
  - Note: apply two-finger mobile pan **only if embedded inside a taller scrollable page**; if the finder is a standalone full-viewport route, allow single-finger panning (see Open Decisions).
- **Map attribution:** Keep provider attribution readable (≥4.5:1 on subtle opaque strip) and clear of floating controls and the mobile bottom sheet.

---

## 4. Accessibility & Focus Contract

- **DOM order & skip link:** Reconcile the spec’s reading order explicitly:
  - *Recommended DOM order:* Header → Search & Location → **Skip to map / Skip to station list** → (List before Map on desktop, OR if map is placed earlier in DOM for any responsive reason, keep **`Skip to station list`** immediately before the map container).
  - Make skip links **clearly visible on `:focus-visible`** (solid `#1F2937` pill with `#FFFFFF` text, top-left of viewport). Clicking moves focus to the target heading/region (`tabindex="-1"`).
- **Markers & Tab hygiene:**
  - Every visible pin and cluster is a native `<button>` with a full descriptive `aria-label`, e.g.:
    - Single dock: `Cedar Ave & 4th St: 5 classic bikes, 2 e-bikes, 7 empty docks, 0.3 miles away`
    - Offline dock: `Cedar Ave & 4th St: Temporarily offline, 0.3 miles away`
    - Cluster: `8 docks clustered near Downtown. Activate to zoom in.`
  - Off-screen pins and docks inside a collapsed cluster stay **out of the Tab order and accessibility tree** (`inert` / `hidden`, or `tabindex="-1"` + `aria-hidden="true"`).
  - **Cluster expansion focus handoff:** When activating a cluster replaces it with individual docks, move focus to the first newly exposed dock pin (or plaza anchor) and announce the expansion—never strand focus on `<body>`.
- **Polite live region (`aria-live="polite" aria-atomic="true"`):** Debounce typing updates (`~300–400ms`) so screen readers aren’t spammed mid-word. Templates:
  - Filter/search update: `Showing 12 of 36 docks matching "Oak Park".`
  - Area search: `Map updated. 9 of 36 docks in this area.`
  - Cluster expand: `Zoomed in to 8 docks near Downtown.`
  - Manual refresh: `Dock availability updated.`
  - Zero results: `No docks match your filters. Try clearing E-bikes.`
- **Focus indicators & reduced motion:**
  - Consistent dual-ring `:focus-visible` across light cards and map tiles (2px dark/brand ring + 2px white offset).
  - Honor `@media (prefers-reduced-motion: reduce)`: swap animated pan/zoom, pin scaling, and mobile sheet slides for instant transitions.

---

## 5. States, Edge Cases & Recovery

| Scenario | What users see | Recovery action |
| :--- | :--- | :--- |
| **Initial load** | Subtle static-height skeleton rows (no layout shift when data arrives); map frame renders immediately | Auto-replaces cleanly on fetch |
| **Zero docks in panned area** | `No docks in this map area.` | Primary: `Zoom out to all 36 docks` (or `Show nearest dock`) |
| **Zero results from query + filter** | Names the active constraint: `No e-bikes available near Downtown right now.` | `Clear E-bikes filter` + `Show all docks` |
| **Unrecognized address** | `We couldn’t find that address. Try a street intersection, neighborhood, or dock name in Cedarwood.` | Focus stays in input with text intact for quick edit |
| **Stale live data (`>5 min`)** | Calm banner: `Availability may be outdated · Updated 8 min ago` | `Refresh` (no full-page wipe) |
| **Live feed outage** | `Live counts are temporarily unavailable. Dock locations and directions still work.` | Keeps all 36 dock addresses + `Directions` + `Retry` |
| **Map tile failure / blocked CDN** | Calm fallback inside map pane: `Map couldn’t load. All 36 docks are available in the list.` | `Retry map`; left HTML list stays 100% functional |
| **Empty dock / Full dock / Offline** | Explicit text badge (`No bikes`, `Full`, `Temporarily offline`), not red dots alone | Still shows `Directions` (for nearby lookup) or highlights nearest available alternative |

---

## 6. Subtle Motion & Finish
Keep animations quick (`150–250ms` ease-out, `transform`/`opacity` only) and strictly functional:
- Pin selection scales cleanly (`1.0 → 1.15`, `~160ms`, no bouncy overshoot).
- Cluster expand eases bounds (`~260ms`).
- Mobile preview sheet slides up/down cleanly (`~200ms`).
- Subtle opacity cross-fade on manual refresh only—no distracting shimmer on every filter click.
- Under `prefers-reduced-motion: reduce`, all motion collapses to immediate state changes.

---

## 7. Sign-Off Acceptance Criteria
- [ ] `Search this area` meets `≥4.5:1` text contrast and `≥3:1` boundary contrast against worst-case map tiles (solid opaque fill, never translucent white).
- [ ] `Search this area` does **not** appear after programmatic pans (cluster click, list selection, `Clear search`), and dismissing it never drops focus to `<body>`.
- [ ] Tapping `Use my location` while browser permission is blocked **never** silently re-fires a prompt; it explains permission is off, links to `Check again`, and keeps manual search unobstructed.
- [ ] `permission_denied`, `timeout`/`unavailable`, and `unsupported` show distinct messages.
- [ ] All 36 station names filter instantaneously client-side; `Directions` links carry station-specific accessible names.
- [ ] Empty, full, offline, stale (`>5 min`), feed-outage, and map-tile-failure states are handled without losing access to dock locations.
- [ ] Clustered and off-screen pins are excluded from Tab order; expanding a cluster transfers focus intentionally; spiderfied plazas separate deterministically and close on `Escape`.
- [ ] Mobile uses `100dvh` + safe-area insets, keeps the `List (N) | Map` toggle free of bottom-edge collisions, preserves state across toggles, and enforces `≥44×44px` touch targets.
- [ ] Keyboard users can navigate solely with keyboard (`Skip to station list` visible on focus, dual-ring focus over map tiles, `Arrow` pan when map focused, `prefers-reduced-motion` honored).

---

### Two Quick Decisions to Confirm Before Build
1. **Embedded vs. standalone viewport:** Will this live inside a scrollable page (use two-finger touch pan + `⌘`/`Ctrl` + scroll hint) or as a dedicated full-viewport `/stations` route (allow single-finger mobile pan)?
2. **Brand accent swap & default pin count:** Should `Search this area` and selected pins use a dark neutral (`#1F2937`) or Cedarwood’s primary brand color (once verified `≥4.5:1` text / `≥3:1` pin boundary), and should default pin numerals show **total bikes** (classic + e-bike) as specified above?
