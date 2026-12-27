Each fix below targets the exact failure without redesigning the split-pane layout, changing colors/typography, or altering the station card appearance.

> **Map library check:** If Voltpath uses Leaflet, Mapbox/MapLibre GL, or Google Maps, check built-in keyboard options first (e.g., Leaflet `keyboard`, Mapbox `keyboard`, Google Maps `keyboardShortcuts`) so you enable/extend existing handlers rather than duplicating listeners.

---

### 1. Reduce 115 map markers to 1 Tab stop, exclude offscreen/stacked duplicates, and add descriptive names

**What to change**
- **Native buttons instead of `<div tabindex="0">`:** Render each interactive marker (or garage group) as `<button type="button">` so `button` role, `Enter`/`Space` activation, and focus styling come built in. Mark decorative pin SVGs/icons inside with `aria-hidden="true" focusable="false"`.
- **Single Tab stop via roving `tabindex`:** Wrap visible markers in a container with `aria-label="Visible charging stations"` and `aria-describedby` pointing to a visually hidden hint (`"Use arrow keys to move between stations, Enter for details."`). Give **only one** visible marker `tabindex="0"` (the active or last-focused one) and all others `tabindex="-1"`. Move between visible markers on `ArrowRight`/`ArrowDown` (next), `ArrowLeft`/`ArrowUp` (previous), `Home` (first), and `End` (last), calling `event.preventDefault()`.
  - Match the station list pane's sort order (or a consistent West-to-East/top-to-bottom order) so movement feels predictable.
  - Because browse-mode screen readers (NVDA/JAWS) capture bare Arrow keys inside a plain `<div>`/`<section>`, note that the **synced station list pane** remains the effortless browse-mode alternative; if you want NVDA/JAWS to pass Arrow keys directly to markers without manually entering focus mode, scope `role="application"` narrowly to the interactive marker/canvas container—never around zoom controls, filters, popovers, or the list pane.
- **Exclude offscreen markers completely:** CSS `overflow: hidden` only clips visually—offscreen markers stay focusable and announced. Recompute visible markers on pan/zoom end (`moveend`/`zoomend`): unmount offscreen markers from the DOM, or mark them `tabindex="-1"` and `aria-hidden="true"` (only *after* moving `tabindex="0"` and any active focus onto a remaining visible marker, or the map viewport if zero remain).
- **Collapse stacked garage markers into 1 control:** Group stations sharing the same `siteId`/coordinates (or within a tight pixel radius at the current zoom) into **one `<button>`** representing that garage/cluster. Without changing how the pin looks, let its existing details popover show/step through the co-located stations when opened. Once the user zooms in far enough that pins separate, ungroup them back into individual buttons.
- **Meaningful `aria-label` (putting distinguishing info first):**
  - Single station: `aria-label="ChargePoint – 4th St Plaza, 150 kW, 3 of 4 available, 0.4 mi"`
  - Garage/cluster: `aria-label="Main Street Garage, 4 stations, up to 350 kW"`

```html
<p id="marker-hint" class="sr-only">
  Use arrow keys to move between visible stations, Enter for details.
</p>
<div role="group" aria-label="Visible charging stations" aria-describedby="marker-hint">
  <button
    type="button"
    tabindex="0"
    aria-label="ChargePoint – 4th St Plaza, 150 kW, 3 of 4 available, 0.4 mi"
    aria-haspopup="dialog"
    aria-expanded="false"
  >
    <svg aria-hidden="true" focusable="false">…</svg>
  </button>
  <button
    type="button"
    tabindex="-1"
    aria-label="Main Street Garage, 4 stations, up to 350 kW"
    aria-haspopup="dialog"
    aria-expanded="false"
  >
    <svg aria-hidden="true" focusable="false">…</svg>
  </button>
</div>
```

**Edge case:** When a filter change or pan removes the marker holding `tabindex="0"`, reassign `tabindex="0"` to the first remaining visible marker silently—do **not** steal focus from the filter checkbox or `"Search this area"` button unless focus was literally on the removed marker.

*(Note: If 100% of station details/actions are already reachable from the synced list pane and you don't need direct keyboard access to pins, an even simpler alternative is `tabindex="-1" aria-hidden="true"` on map pins. Keeping the 1-stop roving layer above preserves Issue 3's marker-to-popover flow.)*

---

### 2. Announce result-count updates for filters and "Search this area"

**What to change**
- Render **one persistent, initially empty** visually hidden live region on page load (never conditionally mount/unmount it—AT often drops the first update on newly inserted live regions):
  ```html
  <div id="results-status" class="sr-only" role="status" aria-live="polite" aria-atomic="true"></div>
  ```
  ```css
  .sr-only {
    position: absolute;
    width: 1px;
    height: 1px;
    padding: 0;
    margin: -1px;
    overflow: hidden;
    clip-path: inset(50%);
    white-space: nowrap;
    border: 0;
  }
  ```
- Use **`polite`** (never `assertive`/`role="alert"`) so the screen reader finishes reading `"Fast charge 150kW+, checked"` before announcing the updated count.
- Update text only after user-triggered changes settle (not on initial page load, and not on every drag frame):
  - Filter toggle (`48 → 6`): `"6 charging stations found matching Fast charge 150kW+."`
  - Area search (`6 → 3`): `"3 charging stations in this area."`
  - Zero results: `"No charging stations found in this area. Try zooming out or clearing filters."`

```js
let announceTimer;
function announceResults(message) {
  const el = document.getElementById("results-status");
  if (!el) return;
  clearTimeout(announceTimer);
  // Clear first so consecutive identical counts (e.g., 3 -> 3 different stations) still re-announce
  el.textContent = "";
  announceTimer = setTimeout(() => {
    el.textContent = message;
  }, 60);
}
```

**Edge cases:**
- Debounce rapid consecutive filter toggles (~150–300 ms) so intermediate counts don't queue up stale announcements.
- If clicking `"Search this area"` disables or hides the button afterward, don't let focus drop to `<body>` (keep focus on it using `aria-disabled="true"` or move focus to the results count/map region).

---

### 3. Fix popover semantics, initial focus, Escape dismissal, and focus restoration

Because this is a floating details popover with no dimming backdrop, treat it as a **non-modal dialog** (`role="dialog"`, omit `aria-modal="true"`). *(Only add `aria-modal="true"`, a Tab focus trap, and `inert` on background siblings if the popover actually blocks outside interaction like a modal.)*

**What to change**
- **Trigger attributes (on the marker `<button>`):**
  - `aria-haspopup="dialog"`
  - `aria-expanded="true"` when open, `"false"` when closed
  - `aria-controls="<popover-id>"` **only while open** (omit when closed so it never points at an unmounted ID)
- **Popover markup:** Unmount when closed (or use `hidden`). When open:
  ```html
  <div
    id="station-popover"
    role="dialog"
    aria-labelledby="station-popover-title"
  >
    <h2 id="station-popover-title">ChargePoint – 4th St Plaza</h2>
    <button type="button" id="station-popover-close" aria-label="Close ChargePoint – 4th St Plaza details">
      ×
    </button>
    <!-- existing station details content unchanged -->
  </div>
  ```
  - If the popover doesn't already have an `×` close button, add this minimal `24×24px+` icon button in the corner so keyboard and pointer users don't rely solely on Escape/click-outside.
- **Initial focus on open (click/Enter/Space only—never hover):**
  - Save `triggerEl = event.currentTarget` before moving focus.
  - On the next frame after render, focus the **close button** (gives an immediate visible focus indicator without drawing a ring around the whole card, while AT still reads `dialog, <aria-labelledby title>, Close … button`), or focus the heading with `tabindex="-1"` if you prefer top-to-bottom reading first.
- **Escape & focus restoration:**
  ```js
  function closePopover({ restoreFocus = true } = {}) {
    const prevTrigger = triggerEl;
    setPopoverOpen(false);
    if (!restoreFocus) return;

    if (prevTrigger && prevTrigger.isConnected && !prevTrigger.closest("[aria-hidden='true']")) {
      prevTrigger.focus();
    } else {
      // Trigger was filtered out or panned away
      (firstVisibleMarker() || mapViewport).focus();
    }
  }

  function onPopoverKeyDown(event) {
    if (event.key === "Escape" && !event.defaultPrevented) {
      event.preventDefault();
      event.stopPropagation();
      closePopover({ restoreFocus: true });
    }
  }
  ```
  - Attach the `Escape` listener on `document` only while the popover is open (checking `!event.defaultPrevented` so a nested menu/dropdown inside the popover closes *first* before the popover does).
  - **Outside-click gotcha:** When closing due to `pointerdown` outside, call `closePopover({ restoreFocus: false })` if the user clicked another focusable element (filter, search box, list row, another marker)—never yank focus back to the old marker.
  - **Switching markers directly:** When marker B is activated while A's popover is open, flip `aria-expanded` from A → B, swap `triggerEl` to B, and move focus into B's popover without flashing back to A.
  - **Portal Tab order:** If the popover renders in a portal at the end of `<body>`, don't drop keyboard users into the footer when they `Tab` past the last control inside the popover—either render it in DOM order right after the active marker, or intercept `Tab`/`Shift+Tab` at the popover edges to close it and continue from the trigger marker's position.

---

### 4. Add keyboard + single-pointer panning and enlarge `+` / `-` zoom targets

**What to change**
- **Keyboard panning & zooming on the map viewport (WCAG 2.1.1):**
  - Make the map pan canvas container its own single Tab stop (`tabindex="0"`, `aria-label="Voltpath charger map"`, `aria-describedby="map-pan-hint"` with a `.sr-only` hint: `"Use arrow keys to pan, Shift plus arrow keys to pan further, plus or minus to zoom."`).
  - Handle keys **only when `event.target === event.currentTarget`** so typing/arrowing on markers, inputs, or the popover never pans the map:
    - `ArrowUp` / `ArrowDown` / `ArrowLeft` / `ArrowRight`: pan by a fixed step (~100–120px or ~20% of viewport); multiply by ~2.5× with `Shift`. Call `event.preventDefault()`.
    - `+` / `=` (zoom in) and `-` / `_` (zoom out): call the same handlers as the zoom buttons. Call `event.preventDefault()`.
  - To have NVDA/JAWS forward bare Arrow keys automatically without requiring manual focus mode, place `role="application"` strictly on the pan canvas container (not wrapping the zoom/pan buttons, `"Search this area"`, popover, or list pane).
- **Single-pointer panning buttons (WCAG 2.5.7 Dragging Movements, AA):**
  - Keyboard panning alone does **not** satisfy WCAG 2.5.7—it requires a single-pointer (click/tap) alternative without dragging.
  - Add 4 compact, matching-style directional nudge `<button type="button">` controls right beside the existing `+`/`-` zoom stack (visible at all times, not hover-only, each ≥`24×24px`):
    - `aria-label="Pan map north"` / `"Pan map south"` / `"Pan map west"` / `"Pan map east"`
  - Route keyboard pans and button pans through the exact same pan handler as mouse dragging so `"Search this area"` updates and offscreen markers recompute consistently. Do **not** spam the live region on every pan step; wait for `"Search this area"` (Issue 2).
- **Enlarge `+` / `-` zoom buttons to at least `24×24px` (WCAG 2.5.8 Target Size (Minimum), AA):**
  - Set `min-width: 24px; min-height: 24px;` (or `28–32px` if the corner stack has room) directly on the `<button>` elements while keeping the `+` / `−` glyph size unchanged—visually just `+3px` padding per side, and unlike `::after` hit-area expansion, it keeps focus rings accurate and passes automated bounding-box audits.
  - Ensure buttons do not overlap; keep at least `0px` gap at `24×24px`. *(If styling ever locks them at `18×18px`, WCAG 2.5.8's spacing exception requires at least a `6px` edge-to-edge gap—`24px` center-to-center—from every neighboring target.)*
  - Use explicit names so AT never reads `"-"` as `"hyphen"`:
    ```html
    <button type="button" class="map-ctrl-btn" aria-label="Zoom in">
      <span aria-hidden="true">+</span>
    </button>
    <button type="button" class="map-ctrl-btn" aria-label="Zoom out">
      <span aria-hidden="true">−</span>
    </button>
    ```
  - At min/max zoom, prefer `aria-disabled="true"` with a no-op click handler (instead of native `disabled`) so keyboard focus isn't dropped to `<body>` on the final zoom press.

---

### Resulting Map Tab Order & Quick Verification

**Expected Tab stops in the map pane:** Map viewport (1) → Visible marker/cluster layer (1, Arrow keys move across visible pins) → Pan buttons (4) → Zoom in / Zoom out (2) → `"Search this area"` (1).

**Quick check after applying:**
1. **Tab count:** Tabbing across all 115 stations traverses **1** marker stop, never focuses offscreen pins, and treats stacked garage pins as **1** control with descriptive names.
2. **Live announcements (NVDA/VoiceOver):** Filter toggle (`48 → 6`), area search (`6 → 3`), and a same-count area search (`3 → 3` different stations) each announce once politely, with no announcement on initial load.
3. **Popover:** `Enter` opens and moves focus inside; `Escape` and `×` close and restore focus to the marker (or nearest visible marker if filtered out); clicking another control outside closes without stealing focus back.
4. **Pan & target size:** Arrow keys + pan buttons move the map cleanly without triggering from inputs/popovers; `+` and `−` measure ≥`24×24px` bounding boxes with no overlap and announce `"Zoom in"` / `"Zoom out"`.
