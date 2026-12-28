Below are minimal, targeted fixes for each of the four issues that keep Voltpath’s visual design, split-pane layout, and station styling intact.

---

### 1. Map markers: 115 tab stops, off-screen/stacked pins, and `"group"` / `"marker 17"` labels

**Goal:** Reduce 115 tab stops to **1**, drop off-screen pins from focus/AT, collapse stacked pins, and give every visible pin button semantics and a real name.

**DOM & ARIA structure (split the map region into siblings so controls don’t fight Arrow keys):**
```html
<section aria-label="Charger map" class="map-pane">
  <!-- Sibling 1: Pan/zoom canvas (empty of buttons/text; see Issue 4) -->
  <div id="map-viewport" role="application" aria-roledescription="map"
       aria-label="Station map viewport. Use arrow keys to pan, plus and minus to zoom."
       tabindex="0"></div>

  <!-- Sibling 2: Visible markers layer — 1 tab stop via roving tabindex -->
  <div id="map-markers" role="group" aria-label="Visible station markers">
    <button type="button" class="marker" tabindex="0"
            aria-label="Oak St Garage, 4 of 6 stalls available, 150 kW"
            aria-haspopup="dialog" aria-expanded="false">
      <!-- existing pin visual, decorative parts aria-hidden="true" -->
    </button>
    <button type="button" class="marker" tabindex="-1"
            aria-label="Main St Plaza, 3 stations, 50 to 350 kW"
            aria-haspopup="dialog" aria-expanded="false">
      <!-- cluster count badge kept as-is -->
    </button>
  </div>

  <!-- Sibling 3: Existing zoom buttons (+ compact pan buttons, see Issue 4) -->
</section>
```

**Minimal changes:**
- **Replace `<div tabindex="0">` with `<button type="button">`** using a CSS reset (`background: none; border: 0; padding: 0; font: inherit;`) so visuals don’t change while gaining native `button` role plus both `Enter` and `Space` activation. Add `:focus-visible` outline and elevate `z-index` on `:focus-visible` only (no resting visual change).
- **Accessible naming:** Replace `"marker 17"` with `<name>, <availability or station count>, <kW>`. Mark decorative SVGs `aria-hidden="true"`. If a pin displays visible text (such as a cluster number like `3`), keep that text in the `aria-label` (e.g., `"3 stations"`) for WCAG 2.5.3 Label in Name.
- **Roving `tabindex` (1 tab stop instead of 115):**
  - Only one currently visible marker has `tabindex="0"`; every other marker has `tabindex="-1"`.
  - When focus is inside `#map-markers`: `ArrowRight`/`ArrowDown` moves focus to the next visible marker, `ArrowLeft`/`ArrowUp` to the previous, `Home`/`End` to first/last (updating `tabindex` as it moves). `Tab` exits straight out of the marker layer to the zoom controls.
  - Let the existing synced results list pane remain the primary sequential browsing path.
- **Hide off-screen markers on `moveend` / `zoomend`:** Unmount/virtualize pins outside the current viewport bounds (preferred), or mark them `inert` + `tabindex="-1"` + `aria-hidden="true"`. If the marker holding `tabindex="0"` pans off-screen (and is not currently focused), reassign `tabindex="0"` to the first remaining visible marker; if 0 markers are visible, leave no active marker stop (so `Tab` skips directly from the viewport to zoom controls).
- **Stacked parking-garage markers:** Group co-located coordinates into a single focusable cluster `<button>` (e.g., `"Oak St Garage, 3 stations, 50 to 350 kW"`). Activating it opens the same popover chrome showing a compact picker list of those stations instead of stacking invisible focusable divs underneath each other.

---

### 2. Missing screen-reader announcements for filter & `'Search this area'`

**Goal:** Announce updated result counts cleanly (WCAG 4.1.3 Status Messages) without touching visible text or putting `aria-live` on the whole results list.

**Markup (mount once, empty on initial load, *outside* the re-rendered list):**
```html
<div id="results-status" class="sr-only"
     role="status" aria-live="polite" aria-atomic="true"></div>
```
*(Keep the element persistently mounted so React/framework list re-renders don’t destroy it and drop announcements.)*

**Behavior & exact wording:**
- **Never** wrap the station cards list in `aria-live` (it would read every card on every update).
- **Filter toggle (`'Fast charge 150kW+'`):** Ensure the control exposes state (`aria-pressed="true"`/`"false"` on a `<button>`, or use native `<input type="checkbox">`). Keep focus on the toggle; once results update, announce:
  - On: `"6 stations shown. Fast charge 150kW+ filter on."`
  - Off: `"48 stations shown. Fast charge 150kW+ filter off."`
- **`'Search this area'`:**
  - Keep focus on the button while updating—use `aria-disabled="true"` (with a no-op click handler) instead of hiding it or setting native `disabled`, which kicks focus back to `<body>`.
  - Optional loading notice only if request takes > ~500 ms: `"Searching this area."`
  - Completion: `"3 stations found in this area."` (or `"No stations found in this area."` for 0).
- **Repeat-value safeguard:** If two searches both return `"3 stations found in this area."`, clear `textContent = ""` first and write the new string on the next tick (`requestAnimationFrame` or ~50–100 ms `setTimeout`) so screen readers announce it again.

---

### 3. Floating details popover: focus stuck behind it, `Escape` broken

**Goal:** Proper non-modal dialog semantics, focus entry, `Escape` dismissal, and safe focus return—without adding a backdrop or changing the popover’s look.

Because the page stays unblocked and clicking outside closes the popover, keep it **non-modal** (do **not** set `aria-modal="true"` unless you also block background interaction and trap focus).

**Markup & attributes:**
```html
<div id="station-popover" role="dialog" tabindex="-1"
     aria-labelledby="station-popover-title">
  <h2 id="station-popover-title" tabindex="-1">Oak St Garage</h2>
  <button type="button" aria-label="Close station details">×</button>
  <!-- existing details content unchanged -->
</div>
```
Link the active marker with `aria-haspopup="dialog"`, `aria-expanded="true"` (when open) / `"false"` (when closed), and `aria-controls="station-popover"`. (Ensure the × control is a real `<button type="button">`, not a clickable `<span>`/`<div>`, and meets the 24×24px minimum target size.)

**Exact focus behavior:**
1. **Open (`Enter`, `Space`, or click):** Record `triggerRef` (the invoking marker button). Wait until the popover is mounted/visible (`requestAnimationFrame`), then move focus to `#station-popover-title` (so the station title and `"dialog"` role announce immediately, with Close and actions right after on `Tab`). Show ring via `:focus-visible` only so mouse opens look unchanged.
2. **Portal / DOM-order guard:** Prefer rendering the popover right after `#map-markers` (keeping its current floating CSS positioning). If it *must* stay portaled at the end of `<body>`, handle `Tab` on the last focusable element (and `Shift+Tab` on the first) to close/return cleanly to the trigger or next map control so focus never falls off onto `<body>`.
3. **Close via `Escape` or Close button:**
   - Call `event.stopPropagation()` on `Escape` so parent overlays don’t also close.
   - Hide popover and set `aria-expanded="false"` on `triggerRef`.
   - Restore focus to `triggerRef`. **Fallback** if `triggerRef` is no longer visible/mounted (e.g., filtered out or panned away): focus the matching station row in the results list, else the first visible marker, else `#map-viewport`.
4. **Close via clicking outside:** Dismiss the popover and set `aria-expanded="false"`, but **do not steal focus** back to the marker—let focus land naturally on whatever the user clicked.
5. **Switching directly from marker A to marker B:** Update `aria-expanded` (`false` on A, `true` on B), update `triggerRef` to B, and focus B’s title without leaving the popover closed.

---

### 4. Drag-only panning & `18×18px` zoom buttons

**Goal:** Satisfy both **WCAG 2.1.1 (Keyboard)** and **WCAG 2.5.7 (Dragging Movements)**, and bring controls to **WCAG 2.5.8 (Target Size Minimum: 24×24 CSS px)**.

- **Keyboard pan & zoom on `#map-viewport` only** (zero collision with marker roving arrows):
  - `role="application"` scoped **strictly** to the empty `#map-viewport` element (never wrapping buttons, markers, or the popover) ensures NVDA/JAWS pass Arrow keys straight through to the pan handler.
  - `ArrowUp` / `ArrowDown` / `ArrowLeft` / `ArrowRight`: pan ~10–15% of viewport width/height (optional `Shift + Arrow` for ~30–40%); call `event.preventDefault()` to avoid page scrolling.
  - `+` / `=` zooms in, `-` / `_` zooms out — **only when** `!event.ctrlKey && !event.metaKey && !event.altKey` (so browser page zoom `Ctrl`/`Cmd + +/-` is never hijacked) and focus is not inside an input/textarea/select.
  - Run the same bounds-recalculation hook from Issue 1 on pan/zoom end. Avoid spamming the live region on every small arrow step; let `'Search this area'` announce refreshed results.
- **Single-pointer non-drag pan alternative (WCAG 2.5.7):**
  - Arrow keys alone do not satisfy pointer-only users. Add a compact, persistent 4-way pan cluster (`Pan up`, `Pan down`, `Pan left`, `Pan right` `<button type="button">`s with `aria-label`s) alongside the existing zoom controls using the exact same border, surface, and icon styling. (Keep them visible to pointer users rather than hover-only.)
- **Zoom (and pan) button target size (`18×18px` → ≥ `24×24px`):**
  - Two adjacent `18×18px` buttons sit `18px` center-to-center and fail WCAG 2.5.8 (`24×24px` minimum, or `≥ 6px` gap so 24px circles don’t intersect).
  - Minimal visual change: set `min-width: 24px; min-height: 24px;` on each `<button>` (just `+6px` per button; or keep the drawn icon `18×18px` inside a `24×24px` non-overlapping button box). Optionally bump to `32–44px` only if you have room and want touch/AAA comfort.
  - Use clear labels: `aria-label="Zoom in"` and `aria-label="Zoom out"` (not `"plus"`/`"minus"`). At min/max zoom bounds, prefer `aria-disabled="true"` (with a no-op handler) instead of native `disabled` so keyboard focus stays put.

---

### Resulting keyboard flow (quick regression check)
`Fast charge 150kW+` toggle (announces count) → `Search this area` (announces count, keeps focus) → synced results list → `#map-viewport` (**1 stop**, Arrows pan, `+/-` zoom) → active visible marker in `#map-markers` (**1 stop**, Arrows cycle visible/clustered pins, `Enter`/`Space` opens non-modal popover + focuses title, `Escape` returns to marker) → compact Zoom/Pan buttons (`≥ 24×24px`).
