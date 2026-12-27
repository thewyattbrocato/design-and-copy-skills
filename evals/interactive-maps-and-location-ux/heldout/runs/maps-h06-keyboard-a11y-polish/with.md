Voltpath’s desktop split-pane layout, station data, and visual style stay as-is. Assuming the synchronized HTML results list already exposes full station details (name, address, distance, status, connectors/kW, and directions) and `"Search this area"` remains an explicit manual button, here are the minimal, targeted fixes for the four flagged issues:

---

### 1. Stop tabbing through 115 raw `<div tabindex="0">` markers

* **Swap marker semantics and names.** Replace bare `<div tabindex="0">` elements with native `<button type="button">` so `Enter`/`Space` activation and button roles work natively. Give every interactive marker a concise name with its top distinguishing fact:
  ```html
  <!-- Single visible station -->
  <button
    type="button"
    aria-label="[Station name], [max kW], [availability], [distance]"
    aria-expanded="false"
    aria-controls="station-popover"
  >…</button>

  <!-- Density cluster -->
  <button type="button" aria-label="Cluster of [N] stations, zoom in">…</button>

  <!-- Co-located garage stack (exact same coordinates) -->
  <button
    type="button"
    aria-label="[Garage name], [N] chargers, show list"
    aria-expanded="false"
  >…</button>
  ```
* **Separate stacked parking-garage markers.** Standard clustering cannot separate identical coordinates at max zoom. Collapse them into one count-badged `<button>` while unexpanded:
  * **6–8+ chargers (default for garages):** activating opens a scrollable, keyboard-accessible grouped list/drawer or focuses the garage’s grouped cards in the split-pane list.
  * **2–6 chargers:** spiderfy them outward on activation at max zoom with thin anchor legs to the true coordinate; collapse on `Escape`, outside click, or pan/zoom.
* **Exclude off-screen and collapsed pins from the Tab order.** Omit from the DOM, mark `hidden`, or set `tabindex="-1"` on every marker outside the current viewport bounds, inside a collapsed cluster, or inside an unexpanded garage stack.
* **Keep `Tab` crossing the map once (no pin gauntlet).** Place a `"Skip to station list"` link directly before the map if the map precedes the list in DOM order (no change needed if the list already comes first). Then use **one** of these sequential patterns:
  * **Simplest default (list-first):** set `tabindex="-1"` on map markers so keyboard users browse stations in the synchronized HTML list, and `Tab` only hits map controls (`Zoom`, `Pan`, `"Search this area"`).
  * **Direct map keyboard access:** use a **roving `tabindex`** across *currently visible, unclustered* buttons only—one active item has `tabindex="0"`, all others have `tabindex="-1"`, and Arrow keys move between them so `Tab` enters and exits the map as a single stop.
* Keep a high-contrast `:focus-visible` outline on every marker, cluster, garage button, and paired list item.

---

### 2. Announce filter and `"Search this area"` count updates

* **Pre-mount an empty polite live region on initial page load** (do not inject it only when an update runs, or screen readers often skip the announcement). Visually hide it with `.sr-only` so nothing on screen shifts:
  ```html
  <div id="results-status" role="status" aria-live="polite" aria-atomic="true" class="sr-only"></div>
  ```
* **Update once per settled change** (never on per-pixel drags, never with `aria-live="assertive"`, and never steal focus from the filter toggle or `"Search this area"` button):
  ```js
  function announceResults(count, { areaSearch = false, activeFilter = '' } = {}) {
    const region = document.getElementById('results-status');
    const noun = count === 1 ? 'station' : 'stations';
    const scope = areaSearch ? ' found in this area' : ' shown';
    const filter = activeFilter ? `, filtered by ${activeFilter}` : '';
    const msg = count === 0
      ? `No stations match${activeFilter ? ` ${activeFilter}` : ''}${areaSearch ? ' in this area' : ''}`
      : `${count} ${noun}${scope}${filter}`;

    region.textContent = '';
    requestAnimationFrame(() => { region.textContent = msg; });
  }
  ```
  * Filter toggle (`48 → 6`): `"6 stations shown, filtered by Fast charge 150kW+"`
  * Pan + `"Search this area"` (`→ 3`): `"3 stations found in this area, filtered by Fast charge 150kW+"` (or `"3 stations found in this area"` with no filter active)

---

### 3. Move focus into the details popover and handle `Escape` + focus return

* **Popover semantics.** Keep the popover non-modal (`role="dialog"`, no `aria-modal="true"`) so clicking outside and interacting with the list keep working without trapping focus. Tie it to its heading and add a labeled Close button (at least `24×24 CSS px`):
  ```html
  <div id="station-popover" role="dialog" aria-labelledby="popover-title" tabindex="-1" hidden>
    <h2 id="popover-title" tabindex="-1">[Station name]</h2>
    <button type="button" class="popover-close" aria-label="Close station details">×</button>
    <!-- existing details content -->
  </div>
  ```
* **Focus behavior on open and close:**
  ```js
  let popoverOpener = null;
  let popoverStationId = null;

  function openPopover(markerBtn, stationId) {
    popoverOpener = markerBtn;
    popoverStationId = stationId;
    markerBtn.setAttribute('aria-expanded', 'true');
    popover.hidden = false;
    popoverTitle.focus(); // reads station name immediately; Tab goes to Close / actions
  }

  function closePopover({ restoreFocus = true } = {}) {
    if (popover.hidden) return;
    popover.hidden = true;
    popoverOpener?.setAttribute('aria-expanded', 'false');

    if (restoreFocus) {
      const openerUsable = popoverOpener?.isConnected && popoverOpener.tabIndex !== -1 && !popoverOpener.hidden;
      const fallback =
        document.querySelector(`[data-list-station="${popoverStationId}"]`) ||
        document.getElementById('results-heading');
      (openerUsable ? popoverOpener : fallback)?.focus();
    }
    popoverOpener = null;
    popoverStationId = null;
  }

  popover.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') {
      e.stopPropagation();
      closePopover({ restoreFocus: true });
    }
  });
  popoverCloseBtn.addEventListener('click', () => closePopover({ restoreFocus: true }));
  // Outside pointer click: closePopover({ restoreFocus: false }) so clicked target keeps focus.
  ```
* Also trigger `closePopover({ restoreFocus: true })` if `Escape` is pressed while focus is still on the open marker button. If open/close animates, make it instant under `@media (prefers-reduced-motion: reduce)`.

---

### 4. Add single-pointer pan controls and enlarge `+` / `-` zoom buttons

* **Add four clickable directional pan buttons** in an existing corner control stack using the current button styling (keyboard arrow panning does not replace single-pointer drag alternatives under WCAG 2.2 SC 2.5.7):
  ```html
  <div role="group" aria-label="Map pan controls" class="map-pan-group">
    <button type="button" aria-label="Pan north" data-pan="n">↑</button>
    <button type="button" aria-label="Pan west"  data-pan="w">←</button>
    <button type="button" aria-label="Pan east"  data-pan="e">→</button>
    <button type="button" aria-label="Pan south" data-pan="s">↓</button>
  </div>
  ```
  * Step the viewport by a fixed increment (e.g., ~25–35% of container width/height per click). If map rotation/tilt is enabled, add a `"Reset north"` button or disable rotation.
  * Optionally support arrow-key panning only when the map container/controls hold focus (never inside the station list or inputs).
* **Resize `+` / `-` (and pan buttons) above the `24×24 CSS px` floor.** Increase the existing `18×18px` zoom buttons to **at least `24×24 CSS px`** (`28–32px` keeps desktop chrome compact; aim for `36–44×44 CSS px` with spacing if touchscreens are also targeted). The geographic “essential” size exception applies only to pins locked to coordinates, never floating UI controls.
  * Keep explicit `aria-label="Zoom in"` and `aria-label="Zoom out"` labels and disable each at min/max zoom.
  * Preserve an opaque solid fill with a border/shadow, `>= 4.5:1` text contrast (`>= 3:1` for icon glyphs and control boundaries) over any tile underneath, and visible `:focus-visible` outlines.
* **Respect reduced motion:** jump immediately instead of animating pan/zoom button moves under `@media (prefers-reduced-motion: reduce)`.

---

*Open tradeoff:* Leaving markers at `tabindex="-1"` (list-first keyboard browsing) is the smallest fix with zero arrow-key management, whereas roving `tabindex` adds direct keyboard pin traversal if users expect to step across visible pins on the map itself.  
*Verification note:* Live keyboard, screen-reader, and touch/pointer testing were not run against Voltpath; verify all four fixes in-browser before treating them as resolved.
