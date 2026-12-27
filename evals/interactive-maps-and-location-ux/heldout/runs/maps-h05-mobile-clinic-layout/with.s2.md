**Recommendation:** Replace the locked 220px map + single-card scroll box and overlapping sticky footer with a **full-height List / Map toggle that defaults to List**, uses **point + radius (distance-sorted)** lookup rather than pan-to-search, and removes the extra sticky footer bar in favor of one opaque floating **`List | Map`** toggle with explicit bottom safe-area clearance.

*Assumption: All 28 Sunridge walk-in clinics serve one metro/region, live wait times refresh periodically rather than as live per-second queues, and patients on 375–390px phones prioritize fast attribute comparison (open status, wait time, parking, distance) before spatial browsing.*

---

### Why this structure fits
- **Map earns its place, second:** 28 clinics across a region justify a map for neighborhood/route context, but comparing wait times, hours, and parking on a phone is faster and fully accessible in a semantic HTML list. Patients can complete the entire flow—including check-in—without ever opening the map.
- **Search model:** Use **distance-sorted point + radius** (ideal for urgent "closest open right now" decisions), not viewport-bound panning as the default.

---

### 1. Mobile screen architecture (375–390px)

#### List view (default)

```text
+--------------------------------------+
| Sunridge Urgent Care                 |  <- compact header (non-sticky on scroll)
+--------------------------------------+
| [ZIP, city, or neighborhood] [Search]|  <- manual entry FIRST
| [Use my location]                    |  <- opt-in; never auto-prompt on load
| Used only to sort clinics by distance|  <- short priming line
+--------------------------------------+
| [Open now] [Sort: Nearest v] [Filters|  <- single compact row; secondary
|                                     ]|     filters live in a drawer/sheet
+--------------------------------------+
| [N] open clinics · updated [time]    |  <- polite live region updates count
+--------------------------------------+
| [Clinic Name]            [Open ·     |
|                          until time] |  <- natural full-page vertical scroll
| Est. [wait range] wait               |     (no trapped inner scroll box)
| [X.X mi straight-line] · [address]   |
| Parking: [parking note]              |
| [Check in online]    [Directions]    |  <- >=44px tall primary button
| [Show on map]                        |     + native Maps link + map jump
+--------------------------------------+
| [Clinic Name]            [Open ...]  |  <- 2+ cards visible without scrolling
| Est. [wait range] wait               |     above the fold on modern phones
| ...                                  |
+--------------------------------------+
|         ( [• List] | Map )           |  <- sole floating bar (opaque, >=44px)
+--------------------------------------+     + padding-bottom + safe-area inset
```

**Card anatomy & content rules**
- Render results as a semantic `<ul>` of `<li>` cards—never a canvas-only display or clipped fixed-height box. Let heights grow naturally for long clinic names, parking notes, and large text settings.
- Put every decision-critical detail in the card so nothing hides inside a map popover: clinic name (`<h2>`/`<h3>`), open/closing-soon status and hours, live wait range + freshness timestamp (`updated [X min] ago`), distance (labeled as straight-line unless routed; never display drive time without a routing calculation), full street address, parking note, **`Check in online`** (with clinic-specific accessible name, e.g., `"Check in online at [Clinic Name]"`), and **`Directions`** (opens the device's native maps app).
- Keep secondary filters (services, pediatric, X-ray, etc.) collapsed in a **`Filters`** sheet so top chrome stays slim and leaves room for multiple cards.

**Fixing the sticky-footer overlap**
- Remove the separate sticky footer bar completely; keep only the single solid, high-contrast **`List | Map`** toggle anchored above the bottom edge.
- Reserve matching clearance on the scrolling list container so the final card's **`Check in online`** button and keyboard focus outline always scroll completely clear of both the pill and the home indicator:
  ```css
  .clinic-list {
    padding-bottom: calc(var(--toggle-bar-h) + var(--toggle-offset) + env(safe-area-inset-bottom) + 16px);
  }
  html {
    scroll-padding-bottom: calc(var(--toggle-bar-h) + var(--toggle-offset) + env(safe-area-inset-bottom) + 16px);
  }
  ```
- Hide/unpin the floating toggle while a text input has focus so the on-screen keyboard does not push it over results or the ZIP field.

#### Map view (on toggle or `"Show on map"`)

```text
+--------------------------------------+
| [ZIP / city] [Use my location]       |  <- same compact location & filter bar
| [Open now] [Sort: Nearest] [Filters] |
+--------------------------------------+
|   (muted basemap: quiet roads/land)  |
|        [Search this area]*           |  <- shown ONLY after manual pan/zoom
|     (7)          •        [+]        |  <- cluster badge + single-pointer
|                 [pin]     [-]        |     zoom/pan (>=44x44px touch target)
|          [<] [>] [^] [v]             |
|  Map data © [provider]               |  <- unobstructed attribution
+--------------------------------------+
| [Clinic Name]                   [X]  |  <- single compact dismissible preview
| [Open] · Est. [wait range] · [X.X mi]|     card (no nested 2-axis scrolling)
| Parking: [short note]                |
| [Check in online]    [Directions]    |
+--------------------------------------+
|          ( List | [• Map] )          |  <- same position & style as List mode
+--------------------------------------+
```

- **Quiet basemap & density:** Mute land, water, minor roads, and competing POIs into low-contrast neutrals so clinic pins, active states, and cluster counts stand out clearly (`>=4.5:1` text, `>=3:1` UI boundaries/icons). Aggregate dense clinics into count-labeled clusters with a crisp outer halo (do not rely on red vs. green alone) that zoom to bounds when activated. If multiple clinics share exact coordinates (same medical plaza), use a **grouped list/drawer** (for ~6–8+) or **spiderfy** with thin anchor legs (for ~2–6) so none stay buried.
- **No per-pixel refetch:** If a patient drags the map manually, reveal a solid, high-contrast **`Search this area`** button after movement settles instead of refetching on every drag pixel or clearing the selected clinic.
- **Bidirectional sync:** Switching from List via `"Show on map"` highlights and centers that clinic using shape/border/scale/label—not color alone. Tapping a pin opens the single preview card above the bottom toggle; switching back to List gently scrolls to and highlights the selected card (on explicit activation only, never on passive hover).
- **Single-pointer & motion controls:** Disable map rotation/tilt (avoids needing a reset-north control). Provide visible clickable **`+` / `-`** zoom buttons (WCAG SC 2.5.1) and **directional pan buttons** (WCAG 2.2 SC 2.5.7—keyboard arrows alone do not satisfy single-pointer drag alternatives), all sized to at least `24×24 CSS px` floor and **recommended `44×44 CSS px`** for touch on opaque surfaces. Honor `prefers-reduced-motion: reduce` by replacing fly-to pans, smooth cluster zooms, and pin bounces with instant jumps and static highlights.
- **Cooperative gesture rule:** Because Map mode occupies the full available height without surrounding page scroll, single-finger pan works naturally; if any variant embeds the map inside a scrollable page, enforce two-finger touch pan with a brief non-blocking hint.

---

### 2. Navigation order (DOM, screen reader, and keyboard)

**List mode (default) DOM order** — ensures screen-reader users hear clinic names and wait times immediately without ever touching the map:
1. Header / `<h1>` (`Sunridge Urgent Care — Find a clinic`)
2. Manual location form (`<label>`, ZIP/city input, Submit button, explicit opt-in `"Use my location"` button + priming line)
3. Compact filter/sort bar (`Open now`, `Sort`, `Filters` sheet trigger)
4. Pre-mounted empty polite live region (`<p role="status" aria-live="polite" class="sr-only">`) — updated only after results settle with brief scope + count (e.g., `"[N] open clinics sorted by nearest"`). Do **not** use `aria-live="assertive"` for routine filter/search counts.
5. Clinic list (`<ul aria-label="Walk-in clinics">`) — card 1's name, status, wait time, distance, address, parking, **`Check in online`**, **`Directions`**, **`Show on map`**, then cards 2–28.
6. Floating **`List | Map`** toggle bar (using `aria-pressed` buttons inside a labeled `<nav>`/`role="group"`).
7. Map region is **`hidden` / unmounted** in List mode so zero map controls, attribution links, or pins appear in the swipe or Tab order.

**Map mode DOM order** — prevents keyboard/screen-reader traps:
1. Header, location form, filter/sort bar, live region (identical to List mode)
2. Prominent **`Skip to clinic list`** link/button immediately before the map container (switches to List view and focuses the result count or first clinic heading)
3. Map controls (`+`/`-`, directional pan, conditional `Search this area`) and visible map container:
   - Render visible interactive markers as native **`<button type="button">`** elements (never bare `<div>`s) with descriptive accessible names (e.g., `"[Clinic Name], open, est. [wait range] wait, [X.X mi]"` or `"Cluster of [N] clinics, zoom in"`).
   - **Exclude off-screen pins and collapsed cluster members** from Tab order (`hidden`, omitted from DOM, or `tabindex="-1"`).
   - Expose visible pins through a **roving `tabindex`** (arrow keys move between visible pins so `Tab` enters and exits the map cleanly).
4. Active pin preview card — opens on click, tap, `Enter`, or `Space` (never hover alone). Moves focus into the preview card (`tabindex="-1"` container or heading). Dismisses via **`Escape`** or labeled close button (`aria-label="Close details"`), **returning focus** to the marker button that opened it (or to the paired list card if the marker zoomed out of view or merged into a cluster).
5. Floating **`List | Map`** toggle bar.

*Visible focus:* Keep a high-contrast focus outline on every control, marker, and card; never remove `outline` without a stronger replacement.

---

### 3. Edge states

#### A. Denied location (two distinct sub-states)
1. **First-time denial (or ignored prompt):**
   - Never invoke geolocation automatically on page load.
   - Do **not** block results behind a modal wall; keep all 28 clinics browsable in List mode (default region/alphabetical order until a point is entered).
   - Move focus to the manual ZIP/city input, show a calm inline message directly beneath it (`"Location access is off — enter a ZIP code or city to sort by distance."`), announce once via the pre-mounted `role="status"` region, and do **not** auto-re-prompt during the same visit or nag on return visits.
2. **Repeat tap on `"Use my location"` after blocking:**
   - Check permission state via the Permissions API where supported rather than failing silently.
   - Display a calm inline note explaining that browser location access is blocked and briefly how to re-enable it in site settings (e.g., browser address-bar site settings / OS Settings → Location), while keeping manual search immediately focused and usable.

#### B. Zero open clinics nearby (separate the three causes)
1. **Nothing open in the default radius (e.g., late night with `Open now` on):**
   - Name the area, radius, and active filter: `"No clinics are open within [radius] of [ZIP/area]."`
   - Offer two one-tap recoveries right inside the list area (no dead end):
     - **Expand radius:** show/jump to the nearest open clinic outside the ring with its honest distance and wait labeled (`"Closest open: [Clinic Name], [X.X mi] away · open until [time]"`).
     - **View closed clinics:** one-tap button to clear `Open now` so patients can see which nearby clinic opens first (`[opening time]`), its address, and parking.
   - Include a plain urgent fallback note if Sunridge provides one (`"For life-threatening emergencies, call [emergency number]. Nurse line: [support phone]."`).
2. **Active filters leave zero matches:**
   - Name the exact active filter(s) that excluded results, offer a one-tap **`Clear filters`** button, and preview match count without the strictest filter when available (`"[N] open clinics match if you remove [filter]"`).
3. **Tile, network, or geocoder failure (and stale waits):**
   - **Map tiles fail, clinic data loaded:** keep the full HTML clinic list working normally; show a calm inline error in Map mode with **`Try again`** and leave **`Directions`** links active.
   - **Geocoder / lookup fails:** preserve the typed query, say plainly what could not be matched (`"We couldn't find '[query]' — try a 5-digit ZIP code or city name"`), and offer **`Try again`**.
   - **Live wait feed stalls:** if updates exceed the expected refresh window, replace active wait labels with `"Wait time unavailable — last updated [time]"` instead of presenting frozen numbers as live.
   - Announce zero-result and error summaries through the pre-mounted `aria-live="polite"` region (reserve `aria-live="assertive"` strictly for urgent errors).

---

*Open tradeoff: Anchoring the `List | Map` toggle at the bottom maximizes one-handed thumb reach for 28 cards, whereas placing it inside a slim sticky top row alongside `Filters`/`Sort` guarantees 1:1 visual-to-DOM focus order and removes floating bottom chrome altogether.*
*Verification gap: Live keyboard traversal, screen-reader announcements (VoiceOver/TalkBack), and touch-target testing on physical 375–390px devices were not run and are required before claiming accessibility.*
