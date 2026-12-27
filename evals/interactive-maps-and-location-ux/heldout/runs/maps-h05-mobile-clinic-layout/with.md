Replace the fixed 220px map and single-card scroll box with a **full-height List / Map toggle defaulting to List**, backed by a **distance-sorted, expanding-radius search model** around a manual location input (with opt-in geolocation). Keep all 28 clinics in one scrollable semantic HTML list so patients can compare wait times, parking, and distance side by side—and complete check-in—without ever touching the map.

*Assumptions:* Patients are urgently picking a walk-in clinic on a 375–390px mobile browser by open status, wait time, distance, and parking; clinic addresses are verified street-level coordinates, while live wait times are periodic estimates. Placeholder values in brackets (`[...]`) mark data not supplied in the brief.

---

### 1. Mobile screen architecture (375–390px wide)

On a 375–390px phone (~667–844px tall; ~560–720px usable inside browser chrome), splitting height between a locked map and a boxed list guarantees neither view works. Give each mode the full screen height and remove nested scroll containers.

```text
LIST VIEW (default) — 390px wide          MAP VIEW (toggled) — 390px wide
┌──────────────────────────────┐          ┌──────────────────────────────┐
│ Find an urgent care clinic   │          │ [← List]  [Postal / city  ]  │
│ [Postal code or city     ]   │          │ [Skip to list]  (if tabbed)  │
│ [Use my location]            │          ├──────────────────────────────┤
│ Used only to sort by distance│          │      [Search this area]*     │
│ (Open now ▾) (Soonest) (Filt)│          │                    [+] [-]   │
│ 8 open · sorted by wait      │          │    (3)            [↑←↓→]     │
├──────────────────────────────┤          │        ●                     │
│ Clinic A        ~[X–Y] min   │          │              ● (selected)    │
│ Open til [time] · [1.2] mi   │          │      © tiles                 │
│ [Street address]             │          │ ┌──────────────────────────┐ │
│ Parking: [short note]        │          │ │ Clinic B    ~[X–Y] min × │ │
│ [Check in online] [Direct.]  │          │ │ [1.9] mi · [Parking note]│ │
├──────────────────────────────┤          │ │ [Check in online][Direct]│ │
│ Clinic B        ~[X–Y] min   │          │ └──────────────────────────┘ │
│ Open til [time] · [1.9] mi   │          │        ┌─────────────┐       │
│ ... (2–3+ cards visible) ... │          │        │ List | *Map │       │
├──────────────────────────────┤          │        └─────────────┘       │
│      (padding-bottom:        │          └──────────────────────────────┘
│       ~88px + safe-area)     │           *Appears only after pan/zoom
│        ┌─────────────┐       │
│        │ *List | Map │       │
│        └─────────────┘       │
└──────────────────────────────┘
```

#### Fixes for the three reported bugs
1. **No locked map or nested scroll box:** Remove the 220px top map and the inner scrollable list container. List view uses a single natural page scroll showing ~2–3 clinic cards on typical phone heights (targeting ~160–190px per card at 375–390px wide).
2. **No overlapping sticky footer:** Replace the overlapping bar with a single high-contrast floating **`List | Map`** toggle pill (44px+ touch height, opaque fill, crisp border/shadow) anchored above `env(safe-area-inset-bottom)`. Reserve clearance on the list container so the last card's **`Check in online`** button scrolls completely clear of the toggle:
   - `padding-bottom: calc(88px + env(safe-area-inset-bottom))` *(toggle height + bottom offset + breathing room + home-indicator inset)*
   - `scroll-padding-bottom: calc(88px + env(safe-area-inset-bottom))` *(prevents keyboard focus or in-page jumps from landing behind the pill)*
3. **No map before results:** In List view, the map is not rendered in the swipe path at all—screen readers go straight from the compact search/filter header to the result count and Clinic 1's name and wait time.

#### Top chrome and density budget
- Let the title, manual location input (`Postal code, city, or neighborhood`), opt-in `"Use my location"` button + priming line, and single compact filter/sort row (`Open now`, `Sort: Soonest / Nearest`, `Filters` sheet trigger for secondary options) **scroll naturally** rather than sticking—so mid-scroll patients get nearly 100% of the viewport for cards.
- **Keep List as the default.** Consider a three-stop detented bottom sheet (peek / half / expanded) only if testing proves patients constantly cross-reference map geometry against card details *and* the team can verify swipe-vs-scroll handoff (plus provide a non-swipe state button) on real phones.

#### Clinic card anatomy (List view — full non-map parity)
Every decision-critical fact lives in semantic HTML (`<ul>` / `<li>`) so the task finishes start-to-finish without opening the map:
- **Header row:** Clinic name (`<h3>`), open/closing status (`Open until [time]` / `Closed · opens [day time]`), distance (state whether straight-line or routed, e.g., `[1.8] mi away`; never show drive duration without a routing calculation), and wait badge (`~[X–Y] min est.` + freshness timestamp `Updated [X] min ago`—never a fake minute-by-minute countdown; mark stale if updates lag past the expected interval).
- **Details:** Copyable full street address + parking note (`Parking: [note]`).
- **Action row (≥ 44×44 CSS px targets):** Primary **`Check in online`** button, secondary **`Directions`** link (native Maps app universal link), optional phone link `[clinic phone]` or `Show on map` button.

#### Map view anatomy (when toggled to Map)
- **Clustering & co-location (28 clinics):** Use count-labeled clusters at wider zooms (solid fill, outer ring/halo, ≥ 4.5:1 numeral contrast, not red-vs-green alone; activating zooms to fit cluster bounds, or jumps instantly under `prefers-reduced-motion`). If multiple clinics share exact coordinates (e.g., adjacent suites in one medical complex), use **spiderfy** with thin anchor legs for ~2–6 co-located items at max zoom, or a grouped list drawer for larger stacks.
- **Quiet basemap & contrast:** Mute land, water, parks, and minor roads to calm neutrals; suppress competing third-party POIs at wide zoom; keep attribution readable above the bottom toggle + safe-area inset. All floating controls (`Search this area`, toggle pill, `+`/`-`, pan pad) sit on opaque solid fills with distinct borders/shadows and ≥ 4.5:1 text contrast (≥ 3:1 for icons and UI boundaries).
- **Single-pointer controls & orientation:** Disable map rotation/tilt (avoids needing a reset-north control). Render visible `+` / `-` zoom buttons *and* visible clickable directional pan buttons (North/South/East/West)—keyboard arrows satisfy keyboard access, not single-pointer dragging alternatives (WCAG 2.2 SC 2.5.7). Keep every button ≥ 24×24 CSS px minimum; target 36–44×44 px on touch with clear spacing.
- **Updates & selection sync:** Because point + expanding-radius is the primary urgent-care model, hide `"Search this area"` until the user pans or zooms past a small threshold—never refetch per pixel. Preserve active selection across toggles using a cue beyond color (strong border/outline, larger scale, or badge). Tapping a pin opens **one compact, dismissible preview card** anchored cleanly above the toggle bar (name, distance, wait + freshness, parking snippet, `Check in online`, `Directions`, close button) with no two-axis scrolling.

---

### 2. Navigation order (DOM, keyboard Tab, and screen reader)

Match DOM order to visual order so focus never jumps unexpectedly. Keep one empty polite live region (`<div role="status" aria-live="polite"></div>`) pre-mounted in the DOM before any filter, search, or viewport update runs.

| Order | List view (default) | Map view (after toggling to Map) |
| --- | --- | --- |
| 1 | `<header>` → `<h1>` (`Find an urgent care clinic`) | Compact header + search input + filter trigger |
| 2 | `<search>` / `<form role="search">`: labeled manual input → opt-in **`Use my location`** button → priming line (`Used only to sort clinics by distance`) | Pre-mounted empty `role="status"` live region (announces e.g. `"Map view, 8 open clinics shown"` on switch) |
| 3 | Compact filter & sort controls (`Open now`, `Sort`, `Filters`) | **`Skip to list`** button/link immediately before the map canvas (switches to List view or jumps past pins/controls) |
| 4 | Pre-mounted empty `role="status"` live region (announces settled updates only, e.g., `"8 open clinics near [postal code], sorted by shortest wait"` — never `aria-live="assertive"` for counts) | Conditional **`Search this area`** button (only after pan/zoom settles) |
| 5 | `<ul>` clinic cards (`<li>` → `<h3>` name, wait + timestamp, status, distance, address, parking note, `Check in online`, `Directions`, optional `Show on map`) | Visible single-pointer map controls (`Zoom in`, `Zoom out`, directional pan buttons), all native `<button type="button">` |
| 6 | `<nav aria-label="View mode">` holding the floating **`List \| Map`** toggle (last in DOM to match bottom visual position) | Interactive map region: exclude off-screen pins and collapsed cluster members from Tab order (`tabindex="-1"` / `hidden` / omitted). Expose visible markers via **roving `tabindex`** (arrow keys move across pins; `Tab` enters once and exits cleanly) |
| 7 | — | Dismissible preview card when a pin is activated (moves focus into its heading/`tabindex="-1"` container; dismiss via **`Escape`** or labeled close button `aria-label="Close clinic details"`, returning focus to the triggering marker—or paired list row if the marker zoomed out or clustered) |
| 8 | — | `<nav aria-label="View mode">` holding the floating **`List \| Map`** toggle |

**Marker naming & gestures:**
- Interactive pins and clusters must be native `<button type="button">` elements (never bare `<div>` nodes).
  - Clinic pin: `"Sunridge [Clinic name], open, [X–Y] min wait, [distance] mi"`
  - Cluster: `"Cluster of [N] clinics, zoom in"`
- Trigger preview cards on click, tap, `Enter`, or `Space`—never hover alone.
- Keep visible high-contrast focus outlines on every control, card action, and marker.
- In full-screen Map mode there is no outer page scroll; if a surrounding scrollable container is ever used, require two-finger touch panning (or modifier+scroll on desktop) with a brief non-blocking hint so the map never traps scroll.
- Under `prefers-reduced-motion: reduce`, swap smooth pans, cluster zooms, and pin bounce for instant jumps and static highlight rings.

---

### 3. Edge states

#### Initial load (before location choice)
- **Never fire browser geolocation on page load.**
- Render all 28 clinics immediately in a deterministic default order (e.g., open clinics first, then alphabetical) with a plain status line: `"All 28 clinics · enter a postal code or use your location to sort by distance."`

#### Denied or blocked location
- **First denial after tapping `"Use my location"`:** No modal, no blocked list, and no automatic re-prompt during the visit. Display a calm inline message (`"Location access is off—enter a postal code or city to sort by distance."`), move focus directly to the manual input, and keep all 28 clinics usable.
- **Repeat tap after browser-level block:** Detect the denied state via the Permissions API when supported (degrade gracefully where unsupported). Show an inline note explaining browser location access is blocked, briefly note how to re-enable it in site settings, and keep manual search focused and ready.
- **Coarse/manual reference:** When sorting from an entered postal code or city centroid, label distances honestly (`"Distances from [postal code], approximate"`).

#### Zero open clinics nearby (separate the three causes)
1. **Zero open within current radius / area** *(urgent-care primary failure)*:
   - Name the exact constraint: `"No open Sunridge clinics within [radius] miles of [postal code]."`
   - Offer one-step recovery immediately—don't leave an empty panel:
     - Surface the **nearest open clinic beyond the radius** right below the message with its labeled distance (`"[distance] mi away"`), wait estimate + timestamp, **`Check in online`**, and **`Directions`**, paired with an **`Expand to [next radius] miles`** action.
     - If **all 28 clinics are closed right now** (after hours): state that plainly, show the nearest clinic with its next opening time (`"Opens [day] at [time]"`), let the user turn off **`Open now`** to inspect addresses/parking for later, and display `[after-hours / emergency care notice and nurse-line phone]`.
2. **Zero matches due to active filters:**
   - Name the active filter(s) (e.g., `Open now` + `[selected filter]`), show a one-click **`Clear filters`** button, and preview how many clinics match without the strictest filter when available.
3. **Network, tile, geocoder, or wait-feed failure:**
   - *Map tiles fail:* Keep the full HTML clinic list completely usable; show a calm inline fallback in Map view with **`Try again`**.
   - *Geocoder / lookup fails:* Preserve the typed query, say plainly what could not be matched, offer **`Try again`**, and leave all 28 clinics browsable.
   - *Live wait-time feed lags/fails:* Keep clinic names, hours, addresses, parking notes, `Check in online`, and `Directions` working; replace wait badges with an honest status (`"Wait time unavailable · last updated [time]"` or `"Call [clinic phone]"`).

---

### Notes
- *Open tradeoff:* Putting the floating `List | Map` toggle at the bottom matches thumb reach and DOM end-order, while on 375px width keeping visible single-pointer pan arrows (`+`/`-` + N/S/E/W) at ~36–44px each leaves tight canvas space when a pin preview card is open—validate button spacing on a 375×667 viewport first (alternatively, moving the `List | Map` toggle inline beneath the header eliminates bottom overlap completely at the cost of one-handed reach).
- *Verification status:* Live keyboard, VoiceOver/TalkBack screen-reader, and physical 375–390px device tests (including `env(safe-area-inset-bottom)` clearance) have not been run; verify those before shipping.
