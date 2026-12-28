# Cedarwood Bike Share — Station Finder UX Specification (Polished Draft)

The original draft had sound foundations for a 36-dock system. It felt "basic" mainly because it stopped at happy-path structure and left visual hierarchy, edge states, mobile mechanics, permission recovery, and accessibility wiring underspecified. This revision keeps the architecture lean, preserves every baseline requirement, fixes both known rough spots, and defines the exact behaviors needed to ship cleanly.

---

## 1. Fixes for the Two Known Rough Spots

### A. Floating `"Search this area"` button contrast (was 2.4:1)
**Root cause:** Translucent white let road lines, highways, and labels bleed behind low-contrast gray text, failing both WCAG 1.4.3 (4.5:1 text) and WCAG 1.4.11 (3:1 control boundary).

**Spec fix:**
- **Opaque surface only (`opacity: 1`, no backdrop blur over text):** `#FFFFFF` fill, `#134E3A` text (**9.6:1** contrast), `1.5px solid #134E3A` outer border (**9.6:1** against the button; prevents white-on-white bleed against light streets), and `0 3px 10px rgba(24, 41, 33, 0.22)` elevation shadow.
- **Interactive states:**
  - *Hover / active:* Invert to `#134E3A` fill / `#FFFFFF` text (**9.6:1**), `#0D3B2C` on press (**12.5:1**).
  - *Keyboard focus:* `2px` white gap + `2px solid #182921` outer ring (**15.2:1** against white tiles, visible on both streets and parks).
  - *Loading:* Keep width locked (`min-width`), swap icon to spinner, label `"Updating area…"`, `aria-busy="true"`.
- **Sizing & placement:** `40px` min-height on desktop (`44px` on mobile/touch), `16px` horizontal padding, pill radius, anchored top-center of the map viewport (`16px` below top edge, clear of the zoom/pan controls and pinned search bar).
- **Visibility lifecycle:** Hidden on initial load. Appears only after a *manual* pan or zoom exceeds a deadzone (≥10% viewport shift or ≥0.5 zoom step) so micro-drags do not flicker it. Clicking fetches/filters docks inside the current map bounds, announces the new count, and hides the button until the map moves again.

*(Contrast ratios above are calculated from sRGB relative luminance; re-verify rendered pixels in browser DevTools across road, park, and water tiles during QA.)*

### B. `"Use my location"` after blocked browser permission
**Root cause:** Re-calling `geolocation.getCurrentPosition()` when permission is already denied fails silently in browsers, making the button feel broken.

**Spec fix — explicit geolocation state machine:**
Track state via `navigator.permissions.query({ name: 'geolocation' })` (listening to `onchange` so changes made in browser settings take effect immediately) with a session-level fallback for browsers that lack reliable Permissions API reporting (remembering `PERMISSION_DENIED` code `1` from the current visit).

| State | Button appearance & label | Behavior on tap | Helper / inline status |
| --- | --- | --- | --- |
| `prompt` (default) | Secondary button: **"Use my location"** | Calls `getCurrentPosition()` (`timeout: 9000ms`, `maximumAge: 60000ms`). | Persistent trust caption linked via `aria-describedby`: **"Only used to sort docks by distance."** |
| `loading` | Disabled-while-running: **"Locating…"** with spinner (`aria-busy="true"`) | Prevents duplicate prompts; manual search input stays editable. | Same trust caption; if user submits a manual search, cancel/ignore the stale GPS response. |
| `granted` (active) | Active pill: **"Using your location"** + adjacent **"Clear"** action | Re-centers map on user (without overriding active filters). | Status under input: *"Sorted by distance from your location."* |
| `denied` (blocked) | Remains **focusable and interactive** (muted icon, `aria-describedby` linked to status)—never a dead silent button | **Does NOT call `getCurrentPosition()`.** Opens/highlights inline recovery notice and offers a button to jump focus to the manual search input. | Persistent amber-tinted notice (`#FEF3C7` bg / `#92400E` text, **6.4:1**): **"Location is turned off in your browser. Search by neighborhood, street, or address instead—or allow location in your browser's site settings and try again."** Include a collapsible *"How to re-enable"* disclosure explaining the address-bar site-settings control. |
| `unavailable` / `timeout` | Reset to **"Try again"** | Retries `getCurrentPosition()` once. | *"Couldn't find your location right now. Try again or search by neighborhood or address."* |
| `unsupported` / insecure | Hide button (or show read-only muted state) | N/A | Manual search remains primary; no broken affordance shown. |

**Origin precedence rule:** The user's most recent *explicit* action sets the sort origin. Selecting a neighborhood/address replaces GPS sorting; tapping **"Use my location"** replaces the manual origin.

---

## 2. Layout, Breakpoints & Visual Hierarchy

### Responsive Breakpoints
- **Desktop (`≥1024px`):** Synchronized split view sized to viewport (`height: calc(100dvh - var(--header-height))`). Left rail `400px` (`clamp(360px, 36vw, 440px)`) scrolls independently; right interactive map stays locked in view with zero outer page-scroll conflict.
- **Tablet & Mobile (`<1024px`):** Full-height (`100dvh`) single-pane view with a **List / Map** segmented control (`role="tablist"` with `List (N)` and `Map` tabs, `44px` min-height). Switching to `1024px` instead of `768px` prevents cramped side-by-side panels on portrait tablets and supports 200% zoom reflow cleanly.
- **Mobile safe areas & header budget:** Respect `env(safe-area-inset-top)` and `env(safe-area-inset-bottom)`. Keep the pinned top bar compact (`≤128px` total before the optional permission banner): Row 1 = search input + compact location button; Row 2 = single horizontally scrollable row of quick filter chips (with subtle fade edge). Place the `List / Map` toggle cleanly in the top header or anchored bottom-center above the safe area—pick **one** location across mobile (recommended: bottom-center floating segmented pill when keyboard is closed, hiding smoothly when virtual keyboard opens so input + suggestions stay unobstructed).

### Station List Anatomy & Scanning Hierarchy
Each dock row/card uses consistent alignment (`font-variant-numeric: tabular-nums` on all counts and distances) and clear hierarchy rather than heavy nested borders:
1. **Top row:** Station name (bold, `#182921`, **15.2:1** on `#FFFFFF`) + right-aligned distance (*"0.3 mi from you"*, *"0.4 mi from Elm & 5th"*, or omitted before an origin is set—never show `"0.0 mi"` from an arbitrary default).
2. **Middle row (availability):** Three distinct icon + number + label readouts—never bare colored dots:
   - Classic bikes (`[bike] 6 bikes`)
   - E-bikes (`[bolt] 2 e-bikes`)
   - Open docks (`[dock] 4 empty`)
   - If **Empty** (`0` bikes & `0` e-bikes), **Full** (`0` empty docks), or **Out of service**, display an explicit text badge (*"No bikes available"*, *"Dock full"*, *"Temporarily closed"*).
3. **Bottom row:** Cross streets (`#4B5853`, **7.4:1** on `#FFFFFF`) + right-aligned **"Directions"** external link (`aria-label="Directions to Oak St & 4th Ave"`, clear external-app/new-tab cue).

### Toolbar Controls (Kept Lean for 36 Docks)
- **Dual-purpose search input:** Visible `<label>` (*"Search neighborhood, street, or station"*), instant inline **Clear (`×`)** button when non-empty (`32px` desktop / `44px` mobile hit area).
- **Quick filter chips (single-tap toggles, multi-select where sensible):** `Has bikes` · `Has e-bikes` · `Has empty docks` (directly covering pick-up, electric, and drop-off intents without adding a filter modal).
- **Sort control (compact dropdown):** Default to **Distance** once an origin (manual address or GPS) is set; default to **Name (A–Z)** when no origin is set (with options for *Most bikes*, *Most e-bikes*, *Most open docks*).
- **Live data freshness bar:** Subtle single line directly above the list: `"Showing 12 of 36 docks · Updated 1 min ago"` + compact **Refresh** icon button.

### Map Visual Grammar (Muted Base vs. High-Contrast Markers)
Keep roads, buildings, parks, and base labels desaturated and low-contrast so stations carry 100% of the visual weight. Encode dock status with **shape + border + icon + count**, never color alone:
- **Normal available dock:** Solid `#134E3A` pin with crisp white bike-count number (total rideable bikes, or matching active filter—e.g., show e-bike count when `Has e-bikes` is active!) and `2px solid #FFFFFF` halo.
- **Has e-bikes indicator:** Small corner bolt glyph/badge inside or beside the pin (distinct silhouette, legible at a glance).
- **Empty dock (`0` bikes, open returns):** Hollow white pin with `2px solid #5C6B65` border (**5.6:1** vs. white) and `"0"`—stays clearly clickable for riders returning a bike.
- **Full dock (`0` empty docks):** Filled pin with subtle flat-bar/lock badge indicator when `Has empty docks` is unchecked; de-emphasized if `Has empty docks` is active.
- **Out of service:** Muted dashed-border pin with `×` / wrench glyph and `#4B5853` ink.
- **Hovered / Focused / Selected:** Elevate `z-index`, scale slightly (`1.15×`, instant when reduced motion is enabled), add bold `#182921` outer ring + white gap.
- **Clusters:** Solid circular badge (`min 36px` desktop / `44px` touch) labeled with dock count (e.g., `8`, sub-text or accessible tooltip `"8 docks"`), plus subtle availability subtitle or ring so riders know whether the cluster has rideable bikes.

---

## 3. Synchronized Interactions & Map Mechanics

### List ↔ Map Synchronization
- **Hover (desktop pointer):** Hovering a list row subtly emphasizes its map pin (and shows a faint ring around a cluster if the dock sits inside one). Hovering a map pin subtly highlights the matching row—no auto-scrolling on hover.
- **Select from list:** Click/Enter on a dock row sets it as active, pans/zooms the map gently **only if** the pin is currently off-screen or hidden in a cluster (zooming just enough to reveal the individual pin with viewport padding), and expands/highlights the pin.
- **Select from map:**
  - *Desktop:* Highlights the pin, scrolls the matching row into view **inside the left list container** (never scrolling the outer page), and optionally displays a slim anchored summary card if the user is browsing the map directly. Does **not** steal keyboard focus from the map button unless the user activates a *"View details in list"* link inside the popover.
  - *Mobile (`Map` tab):* Opens a compact **bottom dock preview card** above the safe area (station name, classic / e-bike / empty counts, cross streets, distance, **Directions** button, `×` close button). `Escape` or tapping map background dismisses it.
- **Search autocomplete:** Typing offers instant grouped suggestions via `role="combobox"` + `listbox`: *Direct station matches* (selecting jumps straight to and highlights that dock) and *Neighborhoods / addresses* (selecting geocodes, sets the origin, fits nearby docks, and sorts by distance). Pressing `Enter` executes search directly without forcing dropdown clicks.

### Clustering & Co-Located Plaza Docks
- Calibrate clustering specifically for **36 docks across town** using collision-based radius (~`44px`) so the city overview does not collapse into one giant `"36 docks"` circle.
- **Cluster activation (click / Enter / Space):** Fits the map to the cluster's bounding box with comfortable padding (`48px–64px` top/bottom/sides, capped at max zoom so single streets stay legible). **Focus handling:** because the activated cluster `<button>` unmounts on zoom-in, move focus cleanly to the first newly visible dock marker inside that cluster (or announce the expansion if multiple docks appear and user prefers staying on map).
- **Co-located docks at the same plaza (max zoom):** Deterministically spiderfy/offset overlapping pins in an arc/grid with thin leader lines anchored to the exact physical rack coordinate so spatial accuracy is preserved. Collapses automatically on zoom-out or outside click. Keep every spiderfied pin keyboard-focusable (`<button>`) and clearly differentiated by name (e.g., *"Civic Plaza — North"* vs. *"Civic Plaza — South"*).

### On-Screen Pan/Zoom Controls & Cooperative Scroll
- **Desktop (`pointer: fine`):** Keep `+ / −` zoom buttons and 4 directional pan buttons at **`32×32px`** (meets WCAG 2.2 AA `2.5.8` `24×24px` minimum) with `≥4px` gaps, opaque `#FFFFFF` surfaces, `#182921` icons, and `1.5px solid #5C6B65` borders (**5.6:1**). Place a **`32×32px` Recenter / Fit all 36 docks** button cleanly in the center of the pan cluster (or directly beneath `+ / −`).
- **Touch / mobile (`pointer: coarse`):** Bump `+ / −` and Recenter controls to **`44×44px`**. Omit the 4-way directional pan pad on touch screens (native single-finger drag is already available, freeing map canvas), while retaining `+ / −` and Recenter.
- **Pan step & bounds:** Each directional pan click shifts `25–30%` of the current map viewport so riders keep visual landmarks in view. At min/max zoom, keep `+` or `−` rendered with `aria-disabled="true"` (visually muted, explanatory tooltip) rather than popping out of layout.
- **Cooperative scroll zoom:** Default page wheel scrolls the page normally; `Ctrl + scroll` (Windows/Linux) or `⌘ + scroll` (macOS) zooms the map; touch requires two fingers to pan/zoom inside embedded page contexts (note: when mobile `Map` tab is full-height with no outer page scroll, single-finger pan should work immediately without friction!). When bare scroll/touch tries to move the map cooperatively, show a brief, opaque high-contrast toast overlay (*"Use Ctrl + scroll to zoom"* / *"Use ⌘ + scroll to zoom"* / *"Use two fingers to move the map"*) fading out after ~`1.5s` without trapping focus.

### Mobile Toggle State Preservation
Switching between `List` and `Map` preserves: search text, active filter chips, sort order, selected dock, map center/zoom, and exact list scroll offset.

---

## 4. Complete State & Edge-Case Matrix

| Scenario | UI Behavior & Copy |
| --- | --- |
| **Initial load** | Skeleton rows (fixed height to prevent CLS) + map shell ready immediately; show last cached geometry quickly if available, hydrate live counts cleanly. |
| **No origin set (default)** | Show all 36 docks sorted A–Z (no distance labels shown). Map fits all 36 docks with comfortable padding. |
| **Map-area filter active** | Show compact removable chip above the list: *"In this map area (11)"* with **"Show all 36 docks"** reset so riders always know why docks are hidden. |
| **Zero results (filters)** | Clear empty state naming active constraints: *"No docks with e-bikes match 'Oak Park' in this area."* Primary recovery buttons: **"Reset filters"** and **"Show all 36 docks"**. |
| **Unmatched search text** | *"We couldn't find 'Xyzzy' in Cedarwood. Try a station name, cross street, or neighborhood."* Keep **Clear search** button prominent. |
| **User GPS outside Cedarwood** | Still sort honestly by distance, show inline banner (*"Nearest dock is 18.4 mi away — showing all 36 docks"*), and keep map framed on Cedarwood (do not zoom out to an empty regional map). |
| **Live feed stale (`>5 min`)** | Show non-blocking amber bar (`#FEF3C7` / `#92400E`): *"Live counts may be outdated (last updated 8 min ago)."* + **Refresh** button. Keep map and Directions working. |
| **Live feed error / offline** | Keep static dock locations, cross streets, and Directions usable; replace counts with `—` (never `"0"`, which misleads riders into thinking docks are empty) and show inline Retry banner. |
| **Directions handoff** | Opens platform-appropriate maps link (`geo:` / Apple Maps / Google Maps — see Open Decisions) with exact destination coordinates; clearly announces external navigation. |

---

## 5. Accessibility & Keyboard Contract

- **DOM order & Skip link:** Reconcile desktop and mobile DOM order so visual order matches Tab order on both (avoid CSS `order` swaps). Order:
  1. **"Skip to station list"** link (visually hidden until keyboard focus; high-contrast opaque pill above sticky chrome; moves focus to the station list heading with `tabindex="-1"` and visible ring).
  2. Search input, **"Use my location"** button + linked trust text, quick filter chips, sort control.
  3. On desktop, Station List **before** Map (and add a secondary skip option or *"Show on map"* action inside rows). On mobile `Map` view, keep **"Skip to station list"** as the first focusable control before the map region so keyboard/screen-reader users can bypass pins immediately.
- **Map container semantics:** `role="region"` with `aria-label="Cedarwood Bike Share station map"` and `aria-describedby` pointing to a concise hint (*"Use arrow keys to pan and plus or minus keys to zoom when this map is focused."*). Do **not** use `role="application"`, which breaks standard screen-reader browse mode. Never bind bare global key shortcuts when typing in the search field.
- **Marker `<button>` semantics & Tab hygiene:**
  - Individual dock: `<button>` with descriptive `aria-label` including status, counts, and distance when known, e.g.:
    - *"Oak St & 4th Ave — 6 bikes, 2 e-bikes, 4 empty docks, 0.3 miles away"*
    - *"Library Plaza — Empty, 0 bikes, 10 empty docks"*
    - *"Union Station — Temporarily closed"*
  - Selected marker uses `aria-pressed="true"`.
  - Cluster badge: `<button>` with `aria-label`, e.g., *"Cluster of 8 docks near Downtown Plaza, 24 bikes and 19 empty docks available. Activate to expand."*
  - **Off-screen and clustered pins:** Remove from DOM or apply **both** `tabindex="-1"` and `aria-hidden="true"` (or `inert`) so they stay out of *both* the keyboard Tab order and screen-reader virtual cursors. Order visible markers predictably (matching list order or north-to-south).
- **Polite live region (`aria-live="polite" aria-atomic="true"`):**
  - **Debounce `350–500ms`** after typing/panning settles so screen readers are never flooded per keystroke.
  - Announce **user-initiated** changes only:
    - Filter/search: *"Showing 9 of 36 docks matching 'Downtown' with e-bikes available."*
    - Area search applied: *"Updated to 11 docks in this map area."*
    - Location granted: *"Sorted 36 docks by distance from your location."*
    - Cluster expanded: *"Expanded cluster to show 8 docks."*
    - Zero results: *"No docks match your current filters."*
  - **Do NOT** announce silent 30–60s background live-feed refreshes (only manual refreshes or feed outage/recovery transitions).
- **Motion, contrast & reflow:** Honor `prefers-reduced-motion: reduce` (instant map jumps, no fly-to/sheet slide/pulse animations), `prefers-contrast: more`, and Forced Colors Mode (ensure button borders, focus rings, and pin states survive system palettes). Support **320px viewport width** and **200% browser zoom** with zero horizontal scrolling or clipped labels.

---

## 6. Acceptance Criteria & Open Decisions

### Key Acceptance Checks
- [ ] `"Search this area"` button is `100%` opaque, measures **≥4.5:1** text contrast (target **9.6:1**) and **≥3:1** border contrast over white streets, green parks, water, and labels; hides after apply and ignores micro-drags.
- [ ] Tapping `"Use my location"` when browser permission is `denied` **never** invokes `getCurrentPosition()` silently, renders the inline explanation + re-enable help, keeps manual search usable, and updates automatically if permission changes in site settings.
- [ ] Keyboard walkthrough completes with no traps: Skip link lands on station list; off-screen and clustered pins are unreachable by Tab and screen-reader browse cursor; expanding a cluster never drops focus to `<body>`; `Escape` dismisses selected pin/popover cleanly.
- [ ] Live region announces debounced filtered counts on user actions and stays silent on background polling.
- [ ] Mobile (`320px–1023px`) uses `100dvh` with safe-area padding, `≥44×44px` touch controls, preserved state across List/Map toggles, and an unclipped bottom preview card on pin tap.
- [ ] Co-located plaza docks separate cleanly with leader lines at max zoom, remain keyboard-focusable, and show distinct names.
- [ ] Feed failure renders `—` (never `0`) while keeping locations, cross streets, and Directions functional.

### Open Decisions Needed Before Engineering Handoff
1. **Directions target:** Open Google Maps, Apple Maps (OS-detected), or a generic `geo:` / `maps` link on mobile?
2. **Data-feed capabilities:** Does the live station feed expose `temporarily_closed` flags, `last_updated` per station vs. global, e-bike battery/range, or ADA-accessible dock metadata?
3. **Stale-data threshold & polling cadence:** Confirm exact refresh interval (e.g., `60s`) and when to show the amber stale warning (proposed: `>5 min`).
4. **Search geocoding scope:** Restrict neighborhood/address autocomplete strictly to Cedarwood's bounding box so out-of-town street matches don't hijack searches?
5. **Map tile provider:** Confirm chosen style supports muted vector road/park/water palettes and crisp hi-DPI text without cluttering pins at zoom levels 12–18.
