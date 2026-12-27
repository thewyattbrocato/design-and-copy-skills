Each fix below leaves Voltpath’s layout, styling, and station data intact.

---

### 1. Map markers: single tab stop, viewport-only, garage clustering, real names
*(Fixes tab-stop bloat, off-screen/stacked pins, and `group` / `marker 17` announcements — WCAG 2.1.1, 2.4.3, 4.1.2)*

- **Semantics:** Replace each `<div tabindex="0">` with a native `<button type="button">` (and remove any map-library wrapper `role="group"` / `tabindex` around it). Set `aria-haspopup="dialog"` and `aria-expanded="true|false"` matching popover state. Only add `aria-controls` while the popover node is mounted.
- **Accessible names:** Lead with what distinguishes the pin (name → max power → availability if live), no index numbers or `"marker"`:
  - Single station: `aria-label="Civic Center Garage, 150 kW, 2 of 4 available"`
  - Stacked/garage cluster: `aria-label="Civic Center Garage, 4 stations, up to 150 kW, 2 available"`
- **Single tab stop (roving `tabindex`):** Keep `tabindex="0"` on **one** visible marker/cluster button at a time and `tabindex="-1"` on all others.
  - With focus on a marker button, handle `ArrowLeft`/`ArrowRight` (or `ArrowUp`/`ArrowDown`) to move focus among **currently visible** markers/clusters only, `Home`/`End` to jump to first/last visible, and `Enter`/`Space` to open details. Call `event.stopPropagation()` so arrow keys don’t bubble to map panning (Fix #4).
  - Rely on the existing split-pane station list as the primary full-browse list for keyboard/screen-reader users.
- **Exclude off-screen markers:** Track markers inside the current map bounds. For any marker outside the viewport (or hidden inside a collapsed cluster), set `tabindex="-1"` and `aria-hidden="true"` (or omit from the DOM if the map library allows). If the active `tabindex="0"` marker gets panned out of view, reassign `tabindex="0"` to the first/nearest remaining visible marker so the tab stop is never orphaned off-screen.
- **Cluster stacked garage pins:** Group pins sharing the same garage/coordinates (or overlapping at the current zoom level) into one `<button>` with the combined count label above.
  - On activation: if pins have distinct coordinates, zoom in to separate them; if they share exact coordinates inside one garage, **zooming won’t separate them**—open the popover with a simple list of those stacked stations to pick from.

```html
<!-- Active visible marker (all other visible markers get tabindex="-1") -->
<button
  type="button"
  class="map-marker"
  tabindex="0"
  aria-haspopup="dialog"
  aria-expanded="false"
  aria-label="Civic Center Garage, 150 kW, 2 of 4 available"
>
  <!-- existing visual pin, unchanged -->
</button>
```

---

### 2. Live-region announcements for filter and “Search this area” updates
*(WCAG 4.1.3 Status Messages)*

- **Keep one persistent polite live region mounted at initial load** (never conditionally mount/unmount it, or the first update is often skipped). Use **either** the existing visible result-count element **or** a single visually hidden element—not both, to avoid double announcements:

```html
<div
  id="results-status"
  role="status"
  aria-live="polite"
  aria-atomic="true"
  class="sr-only"
></div>
```

*(Never hide with `display: none`, `visibility: hidden`, or `aria-hidden="true"`.)*

- **Exact announcement behavior:**
  - **Initial load:** Leave empty (don’t interrupt page load).
  - **Filter toggled (48 → 6):** `"6 stations shown. Fast charge 150 kW+ on."` (when cleared: `"48 stations shown. Fast charge 150 kW+ off."`).
  - **“Search this area” finished (6 → 3):** `"3 stations in this area."`
  - **Singular / empty:** `"1 station shown."` / `"0 stations found. Try widening the map or clearing filters."`
  - **Keep focus in place** on the filter toggle or “Search this area” button; don’t jump focus to the results list.
  - **Debounce rapid filter toggles** (~150–250 ms) so multiple changes announce one settled count. Don’t announce on every pan frame—only after filter toggles or completed “Search this area” queries.
  - **Async fetches:** Toggle `aria-busy="true"` on the results list container while fetching, then remove it before updating the live region.
  - **Unchanged count on re-query:** If clicking “Search this area” still returns 3, screen readers skip identical text; clear `textContent = ''` and rewrite the message on the next tick (~50 ms) for explicit user-triggered re-searches.

---

### 3. Station details popover: dialog semantics, focus management, Escape, Close button
*(WCAG 2.1.2, 2.4.3, 4.1.2)*

- **Semantics:** Put `role="dialog"` and `aria-labelledby="station-popover-title"` on the popover container.
  - **Modal vs. non-modal:** Use `aria-modal="true"` **with a Tab/Shift+Tab focus trap** (and mark background non-popover siblings inert or intercept Tab) if you keep the popover mounted in a portal at the end of `<body>`—this guarantees focus can’t fall behind it or out to the footer. Omit `aria-modal` **only** if you render the popover directly after the trigger in DOM order and want keyboard users to tab freely back into the split-pane list.
  - Add an explicit close button matching existing styling (≥ 24×24px hit area):

```html
<div
  id="station-popover"
  role="dialog"
  aria-modal="true"
  aria-labelledby="station-popover-title"
>
  <button
    type="button"
    class="popover-close"
    aria-label="Close station details"
  >
    <span aria-hidden="true">×</span>
  </button>
  <h2 id="station-popover-title" tabindex="-1">Civic Center Garage</h2>
  <!-- existing station details unchanged -->
</div>
```

- **Exact focus lifecycle:**
  1. **Open (`Enter`/`Space`/click on marker):** Save `lastTrigger = event.currentTarget`, set `aria-expanded="true"`, render popover, and move focus inside—to `#station-popover-title` (reads station name first; Close is the first Tab stop) or directly to `.popover-close`.
  2. **While open:** Keep `Tab`/`Shift+Tab` cycling inside the popover (when using `aria-modal="true"`).
  3. **`Escape`:** Listen on the popover (`event.stopPropagation()` so global/map handlers don’t also fire), close popover, set `aria-expanded="false"`, and **restore focus to `lastTrigger`**. If that marker was filtered/panned out while open, fall back to the active visible marker or the map viewport—never drop focus to `document.body`.
  4. **Close button click:** Same close + restore focus to `lastTrigger`.
  5. **Click outside:** Close popover. Restore focus to `lastTrigger` **only** when clicking inert/empty space—if the user clicked another marker, list item, filter, or input, leave focus on that target (or open the newly clicked marker’s popover).

---

### 4. Keyboard + single-pointer panning, and ≥ 24×24px zoom buttons
*(WCAG 2.1.1 Keyboard, 2.5.7 Dragging Movements, 2.5.8 Target Size Minimum)*

- **Keyboard panning on the map viewport:** Make the map viewport a single focusable region—use `role="region"`, **not** `role="application"` (which disables screen-reader browse mode for child controls):

```html
<div
  id="map-viewport"
  role="region"
  tabindex="0"
  aria-label="Station map"
  aria-describedby="map-kbd-hint"
>
  <!-- map canvas + controls -->
</div>
<span id="map-kbd-hint" class="sr-only">
  Use arrow keys to pan, Shift plus arrow keys for larger steps, plus and minus to zoom.
</span>
```

  - Guard the keydown handler with `if (event.target !== event.currentTarget) return;` so keys pressed on markers, buttons, or inside the popover never pan/zoom the map.
  - Bind: `ArrowUp/Down/Left/Right` → pan ~15–20% of viewport (`event.preventDefault()` so the page doesn’t scroll); `Shift + Arrow` → pan ~50%; `+` or `=` → zoom in; `-` or `_` → zoom out.
  - Ensure a visible `:focus-visible` outline isn’t clipped by `overflow: hidden`.

- **Single-pointer alternative to dragging (WCAG 2.5.7):** Keyboard panning alone doesn’t cover pointer users who can’t drag (switch, tremor, head pointer). Add four compact pan `<button type="button">` controls (`aria-label="Pan map up"`, `"down"`, `"left"`, `"right"`, each ≥ 24×24px, reusing the exact existing zoom-button border/background/icon style) tucked beside the zoom controls. Keep them moving by the same ~15–20% step. Don’t trigger live-region count announcements on pan/zoom; let `"Search this area"` do that.

- **Zoom button target size (18×18px → ≥ 24×24px, WCAG 2.5.8):**
  - Use native `<button type="button">` with `aria-label="Zoom in"` and `aria-label="Zoom out"` and `aria-hidden="true"` on the `+`/`−` glyph so screen readers don’t announce `"plus Zoom in"`.
  - Keep the **icon glyph** at its current size, and set the `<button>` itself to at least **`24px × 24px`** (28×28px or 32×32px if space allows) with non-overlapping placement. If the visible chrome literally must stay `18×18px`, draw the 18×18px border on an inner `<span>` inside a transparent `24×24px+` `<button>` (with ≥ 2px gap between `+` and `−` so hit targets never overlap—and so automated checks reading `getBoundingClientRect()` on the button still pass).
  - At min/max zoom, use `aria-disabled="true"` (and ignore activation) rather than native `disabled`, so keyboard focus isn’t dropped if a user keeps pressing `+`/`-`.

---

### Quick Verification Checklist
1. **Tab count:** Tabbing past the map hits **1** map viewport + compact pan/zoom controls + **1** active visible marker (no off-screen pins, no unexpanded garage duplicates, no `"group"` / `"marker 17"`).
2. **Announcements:** Toggle `Fast charge 150kW+` (48 → 6) and click `Search this area` (6 → 3); verify each announces once, and initial load stays silent.
3. **Popover:** `Enter` on a marker moves focus into the dialog; `Tab`/`Shift+Tab` stays inside; `Escape` and `×` close and return focus to that marker; clicking another pin switches cleanly.
4. **Pan/zoom:** Arrow keys and the 4 single-click pan buttons move the map without dragging; `+`/`-` measure ≥ `24×24px` (non-overlapping) and accept `Enter`/`Space` as well as `=`/`-` on the focused map viewport.
