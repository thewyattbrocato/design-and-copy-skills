Voltpath’s desktop split-pane layout, visual style, station data, and explicit `"Search this area"` refresh already work well and stay untouched below.

*Assumption: this is a desktop-first EV charger locator with ~115 stations where drivers compare chargers via keyboard, screen reader, or single-pointer controls, and I am specifying minimal code-level fixes without access to Voltpath’s source files.*

---

### 1. Tab order, marker semantics, and stacked garage pins

**What to change:**
- **Skip path:** Ensure the synchronized HTML station list either precedes the map in DOM order or place a `"Skip to station list"` link immediately before the map region (visually hidden until focused).
- **Tab order (115 stops → 1 stop):** Omit off-screen markers and collapsed cluster/garage members from the DOM, set `hidden`, or assign `tabindex="-1"`. Expose only currently visible markers via a **roving `tabindex`** (`tabindex="0"` on the single active visible marker, `tabindex="-1"` on the rest, arrow keys move focus across visible markers) so `Tab` enters and exits the map cleanly.
- **Native semantics & labels:** Replace `<div tabindex="0">` markers with native `<button type="button">` elements (reusing the existing visual pin styles—no redundant `role="button"` needed, and `Enter`/`Space` work natively). Replace `"group"` / `"marker 17"` with descriptive `aria-label` strings carrying identity and the top distinguishing fact.
- **Stacked parking-garage pins:** Standard clustering cannot separate exact coordinate ties. Collapse co-located garage stations into one count-badged `<button type="button">` marker and keep buried pins out of the Tab order while collapsed:
  - **~6–8+ stacked (default):** open a scrollable, keyboard-accessible grouped list/popover (or focus the grouped card stack in the sidebar).
  - **~2–6 stacked:** optionally spiderfy outward with thin anchor legs on activation at max zoom; collapse on `Escape`, outside click, or pan/zoom.

```html
<a href="#station-list" class="skip-link">Skip to station list</a>

<!-- Visible individual station marker (roving tabindex="0" on active only) -->
<button
  type="button"
  tabindex="0"
  aria-label="[Station name], [max kW] kW, [status/availability], [distance]"
  aria-haspopup="dialog"
  aria-expanded="false"
  aria-controls="station-popover"
>
  <!-- existing pin visual -->
</button>

<!-- Area cluster (member pins omitted, hidden, or tabindex="-1") -->
<button
  type="button"
  tabindex="-1"
  aria-label="Cluster of [N] stations, zoom in"
>
  [N]
</button>

<!-- Co-located parking garage (stacked pins omitted, hidden, or tabindex="-1") -->
<button
  type="button"
  tabindex="-1"
  aria-label="[Garage name], [N] stations, open list"
  aria-haspopup="dialog"
  aria-expanded="false"
  aria-controls="station-popover"
>
  [N]
</button>
```

Keep a clear `:focus-visible` indicator on every marker button; do not remove `outline` without an equal or stronger replacement.

---

### 2. Screen-reader announcements for filter and area updates

**What to change:**
- **Pre-mount one empty polite live region** in the DOM on initial load (before any filter toggle or `"Search this area"` click—injecting a brand-new live region with text often fails to announce). Either attach `role="status" aria-live="polite" aria-atomic="true"` to the existing visible count element *or* add a single `.sr-only` element—not both, to avoid double announcements.
- **Keep it polite and non-intrusive:** Do not use `aria-live="assertive"` and do not move focus on routine count changes.
- **Announce after updates settle** with brief count-and-scope phrasing:
  - Filter toggle (`48 → 6`): `"6 stations shown for Fast charge 150kW+."`
  - Area refresh (`6 → 3`): `"3 stations found in this area for Fast charge 150kW+."`
  - Zero results: `"No stations match [active filter] in this area."`

```html
<div id="results-announcer" role="status" aria-live="polite" aria-atomic="true" class="sr-only"></div>
```

```js
function announceResults(count, { filterLabel = "", inArea = false } = {}) {
  const el = document.getElementById("results-announcer");
  const noun = count === 1 ? "station" : "stations";
  let msg;

  if (count === 0) {
    msg = `No stations match${filterLabel ? ` ${filterLabel}` : ""}${inArea ? " in this area" : ""}.`;
  } else if (inArea) {
    msg = `${count} ${noun} found in this area${filterLabel ? ` for ${filterLabel}` : ""}.`;
  } else {
    msg = `${count} ${noun} shown${filterLabel ? ` for ${filterLabel}` : ""}.`;
  }

  // Brief clear ensures identical consecutive counts (e.g., panning 3 -> 3) still re-announce
  el.textContent = "";
  requestAnimationFrame(() => {
    el.textContent = msg;
  });
}
```

---

### 3. Popover focus entry, `Escape`, close button, and focus return

**What to change:**
- Keep click, tap, `Enter`, and `Space` opening (native `<button>` handles all four) and keep outside-click dismissal intact.
- Give the floating popover `role="dialog"`, `aria-modal="false"` (non-modal so outside clicks and list interaction still work without trapping Tab), and `aria-labelledby` pointing to its heading.
- Add a visible labeled close button (`aria-label="Close details"`) sized to at least `24×24 CSS px`.
- **On open:** set `aria-expanded="true"` on the marker and move focus into the popover (the heading with `tabindex="-1"`, so the station name is read immediately without landing directly on Close).
- **On `Escape` or close button:** hide the popover, set `aria-expanded="false"`, and return focus to the exact marker button that opened it. If that marker is now off-screen, filtered out, or merged into a cluster, fall back to the paired station item’s focusable control (or `tabindex="-1"` card) in the HTML list.
- **On outside click:** close without pulling focus away from whatever control the user clicked.

```html
<div
  id="station-popover"
  role="dialog"
  aria-modal="false"
  aria-labelledby="station-popover-title"
  hidden
>
  <h2 id="station-popover-title" tabindex="-1">[Station name]</h2>
  <button type="button" aria-label="Close details" class="popover-close map-ctrl-btn">×</button>
  <!-- existing popover details unchanged -->
</div>
```

```js
let lastTrigger = null;
let activeStationId = null;

function openPopover(triggerEl, stationId) {
  if (lastTrigger) lastTrigger.setAttribute("aria-expanded", "false");
  lastTrigger = triggerEl;
  activeStationId = stationId;
  lastTrigger.setAttribute("aria-expanded", "true");
  populatePopover(stationId);
  popover.hidden = false;
  popoverTitle.focus();
}

function closePopover({ returnFocus = true } = {}) {
  if (popover.hidden) return;
  popover.hidden = true;
  if (lastTrigger) lastTrigger.setAttribute("aria-expanded", "false");

  if (returnFocus && lastTrigger) {
    if (isMarkerVisibleAndConnected(lastTrigger)) {
      lastTrigger.focus();
    } else {
      const listFallback = document.querySelector(`[data-station-card="${activeStationId}"]`);
      listFallback?.focus(); // card link/button or container with tabindex="-1"
    }
  }
  lastTrigger = null;
  activeStationId = null;
}

document.addEventListener("keydown", (e) => {
  if (e.key === "Escape" && !popover.hidden) {
    e.preventDefault();
    closePopover({ returnFocus: true });
  }
});

closeBtn.addEventListener("click", () => closePopover({ returnFocus: true }));

document.addEventListener("pointerdown", (e) => {
  if (!popover.hidden && !popover.contains(e.target) && !lastTrigger?.contains(e.target)) {
    closePopover({ returnFocus: false });
  }
});
```

---

### 4. Single-pointer pan controls and zoom target size

**What to change:**
- **Target size (WCAG 2.2 SC 2.5.8):** Raise `+` / `−` from `18×18px` to at least **`24×24 CSS px`** (hard minimum; `36–44 CSS px` is recommended if touch users share these controls). Keep the existing solid opaque surface, border, and styling; ensure `>= 3:1` icon/boundary contrast (`>= 4.5:1` for text) over any map tile underneath. The geographic "essential" size exception applies only to pins locked to coordinates—never to floating UI buttons.
- **Single-pointer pan buttons (WCAG 2.2 SC 2.5.7):** Add compact, clickable directional pan buttons (`Pan north`, `Pan south`, `Pan east`, `Pan west`) styled to match the existing zoom stack at the same `>= 24×24 CSS px` floor. Wire each click to pan by a fixed viewport step and trigger the existing `"Search this area"` reveal rather than auto-refetching.
- **Keyboard panning:** Support arrow-key panning on the focused map viewport container (`e.target === mapViewport`, with roving-marker arrow handlers calling `e.stopPropagation()` so marker traversal doesn’t pan the map). Keyboard arrows alone do **not** replace the clickable pan buttons.
- **Motion:** Under `@media (prefers-reduced-motion: reduce)`, jump pan/zoom steps instantly instead of animating.

```html
<div role="group" aria-label="Zoom controls" class="map-zoom-controls">
  <button type="button" aria-label="Zoom in" class="map-ctrl-btn">+</button>
  <button type="button" aria-label="Zoom out" class="map-ctrl-btn">−</button>
</div>

<div role="group" aria-label="Pan map" class="map-pan-controls">
  <button type="button" aria-label="Pan north" class="map-ctrl-btn" data-pan="0,-1">↑</button>
  <button type="button" aria-label="Pan west" class="map-ctrl-btn" data-pan="-1,0">←</button>
  <button type="button" aria-label="Pan east" class="map-ctrl-btn" data-pan="1,0">→</button>
  <button type="button" aria-label="Pan south" class="map-ctrl-btn" data-pan="0,1">↓</button>
</div>
```

```css
.map-ctrl-btn {
  min-width: 24px; /* floor; increase to 36–44px for touch comfort */
  min-height: 24px;
}

.map-ctrl-btn:focus-visible {
  outline: 2px solid currentColor;
  outline-offset: 2px;
}
```

---

- *Open tradeoff:* Roving `tabindex` lets keyboard users inspect visible pins on the map directly, whereas keeping the synchronized HTML list as the sole station-browsing Tab stop is simpler to maintain if every station detail is already in the list.
- *Not verified:* Live keyboard, screen-reader (NVDA/VoiceOver/JAWS), and touch/pointer testing were not run, so accessibility compliance cannot be confirmed from these specifications alone.
