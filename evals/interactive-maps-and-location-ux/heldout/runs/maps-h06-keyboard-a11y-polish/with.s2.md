Voltpath’s desktop split-pane layout, visual style, and station data stay as-is—these four patches address only the flagged accessibility gaps without redesigning the page.

*Assumption: Voltpath’s synchronized HTML station list already holds full station details and the map renders interactive DOM overlay markers (not a bare canvas).*

---

### 1. Tab order, co-located garage pins, and marker semantics

**What to change**
- **Keep off-screen and collapsed pins out of keyboard and screen-reader reach:** Omit markers outside the current viewport (and members inside collapsed clusters) from the DOM, or apply `hidden` so neither `Tab` nor a screen-reader browse cursor hits them (`tabindex="-1"` alone still leaves nodes in virtual-cursor navigation).
- **Stop forcing `Tab` through every visible pin:** Place a skip link (`<a href="#station-list">Skip map to station list</a>`) right before the map container (or keep the station list ahead of the map in DOM order). Treat the synchronized HTML list as the primary keyboard browsing path so `Tab` enters the map’s controls and exits cleanly. *(Alternative if you want direct pin traversal on the map: roving `tabindex`—one visible marker at `tabindex="0"`, all others `-1`, Arrow keys move across visible pins.)*
- **Replace `<div tabindex="0">` with native `<button type="button">`:** Gives `Enter`/`Space` activation and button semantics automatically, removing the generic `"group"` announcement. Give each button a concise, distinguishing `aria-label` instead of `"marker 17"`.
- **Group pins stacked inside the same parking garage:** Standard clustering cannot separate identical coordinates even at max zoom. Replace overlapping pins at the same coordinate with one count-badged `<button type="button">`:
  - **~6–8+ stations (or large garage):** open a scrollable, keyboard-accessible grouped list/drawer (or focus the grouped cards in the sidebar).
  - **~2–6 stations:** spiderfy outward at max zoom with thin anchor legs; collapse on `Escape`, outside click, or pan/zoom.
- **Keep a clear `:focus-visible` ring** on every marker, cluster, and control (never remove `outline` without a high-contrast replacement).

```html
<a class="skip-link" href="#station-list">Skip map to station list</a>

<!-- Individual visible station -->
<button type="button" class="map-pin"
  aria-label="[Station name], [max kW / connector], [availability], [distance]">
  <!-- existing visual pin -->
</button>

<!-- Area cluster (member pins omitted or hidden while collapsed) -->
<button type="button" class="map-cluster"
  aria-label="Cluster of [N] stations, zoom in">
  [N]
</button>

<!-- Exact co-located parking garage marker -->
<button type="button" class="map-cluster map-colocated"
  aria-expanded="false"
  aria-label="[Garage/site name], [N] stations, show list">
  [N]
</button>
```

---

### 2. Live-region announcements for result counts

**What to change**
- **Pre-mount an empty polite live region on initial load** (before any filter click or pan happens). Dynamically inserting a new live region already filled with text frequently fails to announce. It can stay visually hidden (`.sr-only`) so the visible UI doesn’t change.
- **Update its text once results settle** (never per-pixel during drag). Never use `aria-live="assertive"` and never move focus for routine count updates.

```html
<!-- Mounted empty on page load -->
<div id="results-status" class="sr-only" role="status" aria-live="polite" aria-atomic="true"></div>
```

**Announcement strings (for your reported states)**
- After toggling `"Fast charge 150kW+"` (48 → 6): `"6 stations shown (Fast charge 150kW+)"`
- After panning and clicking `"Search this area"` (6 → 3): `"3 stations found in this area"` *(or append the active filter label: `"3 stations found in this area (Fast charge 150kW+)"`)*
- Zero-results state: `"No stations match Fast charge 150kW+ in this area"`

*(If a repeat pan settles on the same number, clearing the element and setting the new text on the next tick ensures screen readers re-announce if needed.)*

---

### 3. Details popover focus, `Escape`, and focus return

**What to change**
- **Open on click, tap, `Enter`, or `Space`** (never hover alone)—handled natively by the `<button>` markers from fix #1.
- **Mark up as a non-modal dialog** (`role="dialog"`, `aria-labelledby="[heading-id]"`), keeping page interaction intact unless you explicitly want a modal focus trap with `inert` background.
- **Move focus into the popover on open:** Focus the popover heading or container (`tabindex="-1"`) so screen readers announce the station title immediately, with a visible labeled close button (`aria-label="Close details"`, at least `24×24` CSS px) inside.
- **Dismiss on `Escape`, close button, or outside click.** Keep a reference to the triggering `<button>` before opening.
- **Return focus on close:** Focus the original marker `<button>`. If that marker panned out of view or merged into a cluster while the popover was open, fall back to the **paired station item in `#station-list`** (or the enclosing cluster button) so focus never drops to `<body>`.

```js
let lastTrigger = null; // marker <button> that opened the popover
let activeStationId = null;

function openPopover(stationId, triggerEl) {
  lastTrigger = triggerEl;
  activeStationId = stationId;
  popover.hidden = false;
  popoverHeading.focus(); // heading has tabindex="-1"
}

function closePopover() {
  if (popover.hidden) return;
  popover.hidden = true;
  const target =
    lastTrigger?.isConnected && !lastTrigger.hidden
      ? lastTrigger
      : document.querySelector(`#station-list [data-station-id="${activeStationId}"]`);
  target?.focus();
}

popover.addEventListener('keydown', (e) => {
  if (e.key === 'Escape') {
    e.stopPropagation(); // avoid collapsing parent fan/cluster in the same press
    closePopover();
  }
});
```

---

### 4. Single-pointer panning and `+` / `-` target sizes

**What to change**
- **Add visible single-pointer directional pan buttons** alongside drag panning (keyboard arrows alone satisfy keyboard access, not the single-pointer dragging alternative under WCAG 2.2 SC 2.5.7). Shift the viewport by a fixed step (e.g., ~25–35% per click) and bind arrow-key panning to the focusable map viewport container (not conflicting with roving-tabindex pins if you adopt those).
- **Resize `+` / `-` (and new pan buttons + close button) to at least `24×24` CSS px** (WCAG 2.2 SC 2.5.8 floor). Aim for `36–44×44` CSS px if touch users hit the map; keep `24–32px` if preserving tight desktop chrome is critical. Add explicit `aria-label`s (`"Zoom in"`, `"Zoom out"`, `"Pan map north/south/east/west"`).
- **Keep existing control styling**, ensuring an opaque solid fill, distinct border, and at least `3:1` icon/border contrast (`4.5:1` for text) over any map tile underneath; honor `prefers-reduced-motion: reduce` by jumping immediately instead of animating pan/zoom.

```html
<div class="map-controls" role="group" aria-label="Map navigation">
  <button type="button" class="map-ctrl" aria-label="Pan map north">↑</button>
  <button type="button" class="map-ctrl" aria-label="Pan map west">←</button>
  <button type="button" class="map-ctrl" aria-label="Pan map east">→</button>
  <button type="button" class="map-ctrl" aria-label="Pan map south">↓</button>
  <button type="button" class="map-ctrl" aria-label="Zoom in">+</button>
  <button type="button" class="map-ctrl" aria-label="Zoom out">−</button>
</div>
```

```css
.map-ctrl {
  min-width: 24px;   /* WCAG 2.2 SC 2.5.8 floor; 36–44px recommended for touch */
  min-height: 24px;
}
```

---

- **Open tradeoff:** List-first `Tab` order is simpler and keeps Arrow keys free for map panning; roving `tabindex` adds direct spatial browsing across visible pins at the cost of extra key-handling around pan and cluster state.
- **Verification not run:** These fixes haven't been tested with a live keyboard, screen reader, or touch/pointer device—verify focus order, announcement timing, `Escape` return fallback, and button hit targets directly in the running app before considering Voltpath verified accessible.
