## Fix Summary

Replace the stacked map + boxed list + sticky footer with a **list-first, single-scroll mobile layout** (`100dvh`), move the map behind an explicit **`List | Map` view toggle** (unmounted/hidden while in List mode), and **remove the sticky footer bar** on the clinic finder route so all 28 clinic cards and their `Check in online` buttons stay fully visible, scrollable, and first in screen-reader order.

---

## 1. Mobile Screen Architecture (375–390px)

### Wireframe: List View (Default) vs. Map View

```text
LIST VIEW (default — single document scroll)     MAP VIEW (toggled — full viewport)
┌──────────────────────────────────────┐         ┌──────────────────────────────────────┐
│ ←  Urgent Care Clinics         48px  │         │ ←  Urgent Care Clinics         48px  │
│ Emergency? Call 911            32px  │         ├──────────────────────────────────────┤
│ ┌──────────────────────────┐ ┌────┐  │         │ [List | Map*]  [Sort ▾]  [Filter 1]  │ ← sticky (52px)
│ │ Search city or ZIP       │ │ GPS│  │ 52px    ├──────────────────────────────────────┤
│ └──────────────────────────┘ └────┘  │         │                                      │
├──────────────────────────────────────┤         │        [15m]     [35m]               │
│ [List* | Map]  [Sort ▾]  [Filter 1]  │ ← sticky│                     [20m]            │
├──────────────────────────────────────┤  (52px) │         [10m*]                       │
│ 18 open now · Updated 2 min ago 32px │         │                                      │
│ ┌──────────────────────────────────┐ │         │  (interactive map — 100% remaining   │
│ │ Oak Avenue               1.2 mi  │ │         │   height, no nested list scroll)     │
│ │ 15 min wait · Open until 9 PM    │ │         │                                      │
│ │ 1420 Oak Ave                     │ │         │ ┌──────────────────────────────────┐ │
│ │ [P] Free lot behind building     │ │         │ │ Oak Avenue               1.2 mi  ×│ │ ← single
│ │ [ Check in online ] [Directions] │ │         │ │ 15 min wait · Open until 9 PM    │ │   selected-
│ └──────────────────────────────────┘ │         │ │ [P] Free lot behind building     │ │   pin card
│ ┌──────────────────────────────────┐ │         │ │ [ Check in online ] [Directions] │ │   (above safe
│ │ North Lamar              2.4 mi  │ │         │ └──────────────────────────────────┘ │   area inset)
│ │ 25 min wait · Closes in 50 min   │ │         └──────────────────────────────────────┘
│ ...all 28 cards in normal page flow..│
│ Static footer (hours FAQ, privacy)   │
└──────────────────────────────────────┘
```

### Vertical Viewport Budget

Use **document (`window`) scroll only** — remove the nested `overflow-y: auto` box.

| Region | Height | Scroll behavior | Notes |
| --- | ---: | --- | --- |
| App header (`<h1>Urgent Care Clinics</h1>`) | `48px` | Scrolls away | Slim, no hero image or oversized padding. |
| 1-line emergency strip | `32px` | Scrolls away | Plain high-contrast text: `Medical emergency? Call 911 or visit an ER.` (Avoid accidental one-tap `tel:911` dialers.) |
| Search / ZIP input + GPS button | `52px` | Scrolls away | `44px` min tap height on both input and GPS icon button. |
| Utility bar (`List \| Map`, Sort, Filter) | `52px` | `position: sticky; top: 0` | Opaque background, `border-bottom`, `z-index` above cards. |
| Result summary line | `32px` | Scrolls away | `18 open now · Nearest first · Wait times updated 2 min ago`. |
| **Total above first card (at `y = 0`)** | **`216px`** | — | **After scroll, only `52px` stays pinned.** |

**Resulting cards visible (card height ≈ `194px` + `12px` gap = `206px`):**
- **390×844** (iPhone 14/15/16): `628px` usable → **3 full cards** on initial load; **~3.8 cards** once scrolled.
- **375×667** (short phone): `451px` usable → **2 full cards + peek of card 3** on initial load; **~3 cards** once scrolled.
- Previous layout showed 1 card inside a trapped box below a 220px map.

### Clinic Card Anatomy (Built for Fast Comparison)

At `375px` width with `16px` page margins and `16px` card padding, inner content width is **`311px`**. Keep cards **open by default** with uniform row order so eyes scan straight down wait times and parking:

1. **Header row:** Clinic name (`<h3>`, left, wraps cleanly up to 2 lines) + Distance (`tabular-nums`, e.g., `1.2 mi`, right). Omit distance when location is unknown and show neighborhood/city under the name instead.
2. **Primary comparison row:** Live wait time as the dominant metric (`15 min wait`, bold `20–22px`, `tabular-nums`) + semantic status label + hours (`Low wait · Open until 9 PM` or `Closes in 40 min`). Never encode wait load or open status by color alone.
3. **Location & parking block:**
   - Street address on 1 line (`1420 Oak Ave`).
   - Parking note directly visible (never hidden in a modal): icon (`aria-hidden="true"`) + text label (`Free lot behind building`). Allow up to 2 lines; if a clinic's parking note exceeds ~75 characters, add an inline `<button aria-expanded="false">More parking info</button>` disclosure rather than silently truncating critical rules (e.g., `Garage validation required`).
4. **Action row (`flex-wrap: wrap`, `gap: 8px`):**
   - Primary: **`Check in online`** (`min-height: 44px`, `flex: 1 1 176px`).
   - Secondary: **`Directions`** (`min-height: 44px`, `flex: 0 0 auto`, `min-width: 96px`).
   - Together (`~280px` min) they sit side-by-side at `375px` default text size and cleanly wrap to stacked full-width buttons at 200% zoom or large Dynamic Type.
5. **Closed clinic state:** Muted card styling, wait reads `—` (never `0 min`), status reads `Closed · Opens 8:00 AM`, and the primary button switches to `View hours` (or `Reserve for tomorrow` if Sunridge supports next-day holds).
6. **All 28 clinics stay in the DOM:** 28 compact cards are lightweight, need no virtual list, preserve browser Find-in-Page, and support full screen-reader heading navigation.

### Default Sorting & Controls

- **Location granted:** Default sort = **`Nearest`**, **open clinics pinned ahead of closed clinics** (so a closed clinic never outranks an open one, and users don't get sent 45 minutes away solely for a 5-minute shorter wait). One-tap sort options: `Nearest`, `Shortest wait`.
- **Location denied/unknown:** Default sort = **`Shortest wait`** (open first), with `Nearest (add location)` clearly unavailable until an address or ZIP is entered.
- **Filter chip/sheet:** `Open now` quick toggle plus optional services (X-ray, pediatrics, etc.) inside a native bottom sheet. Keep active filter count on the button label (`Filter (1)`).
- **`List | Map` toggle:** Use a `role="group" aria-label="View mode"` with two `<button aria-pressed>` controls (`List` / `Map`), not a persistent half-screen split. Restoring `List` from `Map` must preserve **exact scroll offset, sort, filter, and selected clinic**.

### Map View Rules

- Occupies `calc(100dvh - 52px)` below the sticky utility bar (or below header + sticky bar on initial switch). Because the map is its own view, single-finger pan/zoom never fights page scrolling.
- Render **wait-time pills on pins** (`15m`, `40m`, `Closed`) with minimum `44×44px` hit targets and clustering when zoomed out.
- Tapping a pin opens **one** floating bottom preview card (`margin-bottom: calc(16px + env(safe-area-inset-bottom))`) containing name, distance, wait time, parking note, `Check in online`, `Directions`, and `Close` (`×`). No competing sticky footer or second card underneath it.

### Eliminating Sticky-Footer Overlap (Two Options)

1. **Recommended:** **Remove the sticky footer bar** on the clinic finder route. Place legal/privacy/secondary links in a normal static `<footer>` *after* the 28th clinic card.
2. **If a global mobile bottom nav bar is mandatory across the site:**
   - Do **not** overlay it blindly with `position: fixed`. Either use a shell grid (`height: 100dvh; display: grid; grid-template-rows: 1fr auto;`) where only the top pane scrolls, **or** reserve real space on the document scroller:
     ```css
     .clinic-page {
       min-height: 100dvh;
       padding-bottom: calc(var(--bottom-nav-h) + env(safe-area-inset-bottom) + 16px);
     }
     html {
       scroll-padding-top: calc(52px + 8px); /* sticky utility bar */
       scroll-padding-bottom: calc(var(--bottom-nav-h) + env(safe-area-inset-bottom) + 16px);
     }
     ```
   - This guarantees the 28th card's `Check in online` button scrolls completely clear of the bar and never sits behind sticky chrome when focused (WCAG 2.4.11 Focus Not Obscured).

---

## 2. Navigation, DOM, and Screen-Reader Order

Visual order, DOM order, keyboard `Tab` order, and VoiceOver/TalkBack swipe order must be **identical** — no CSS `order` reordering and no map DOM left alive ahead of the list.

### Landmarks & DOM Sequence (List Mode)

1. **Skip link (first focusable control):** `<a href="#clinic-results">Skip to clinic list</a>` (visually hidden until focused) — jumps past header, search, and filters directly to the summary heading.
2. **`<header>`:** Back link + `<h1>Urgent Care Clinics</h1>` + 1-line 911 emergency note.
3. **`<main>`**
   - **`<search aria-label="Find clinics">`:**
     1. Visible `<label>` + ZIP/address input + `Use my location` button (`aria-label` explains action; see Denied Location below).
     2. View-mode group: `List` (`aria-pressed="true"`) / `Map` (`aria-pressed="false"`).
     3. `Sort` control (reads current value: `Sort: Nearest, open first`).
     4. `Filter` button (reads count: `Filters, 1 active`).
   - **Live-region announcer (visually hidden, single node):** `<div aria-live="polite" aria-atomic="true" class="sr-only"></div>` — announces **only user-triggered changes** (search, sort, filter, location change, manual refresh), never background wait-time ticks across 28 clinics.
   - **`<section id="clinic-results" aria-labelledby="results-heading">`:**
     - `<h2 id="results-heading" tabindex="-1">18 open now · Nearest first</h2>` + visible timestamp `Wait times updated 2 min ago`.
     - `<ul aria-label="Urgent care clinics">` with 28 `<li>` items, each ordered:
       1. `<h3>` **Clinic name** (gives Heading-rotor jumping across all 28 clinics).
       2. **Wait time + status + hours** with spoken units (e.g., `15 minute wait, low wait, open until 9 PM`).
       3. **Distance** (e.g., `1.2 miles away`) — omitted cleanly when location is off.
       4. **Address** (`1420 Oak Avenue`).
       5. **Parking note** with screen-reader prefix (`Parking: Free lot behind building`) so users don't hear a dangling icon or bare phrase.
       6. Optional **`More parking info`** disclosure (`aria-expanded`).
       7. **`Check in online`** action with **unique accessible name**: visible text `Check in online`, `aria-label="Check in online at Oak Avenue"` (avoids 28 identical button names in VoiceOver/TalkBack rotors). Same for `Directions` → `aria-label="Directions to Oak Avenue"`.
4. **Map container is NOT in the accessibility tree in List mode:** Unmount it or set `hidden` / `inert`. Screen-reader users never swipe past a single tile, pin, zoom button, or map attribution link.
5. **Static `<footer>`** after the 28th card.

### Before vs. After: Screen-Reader Swipe Check (List Mode)

- **Before:** Header → Map region → Zoom in → Zoom out → Pan/attribution links → 28 map pins → Boxed list → finally first clinic name & wait time.
- **After:** Skip to clinic list → Header / 911 note → Search + GPS → `List`/`Map` + Sort + Filter → `18 open now` → **Swipe straight into `Oak Avenue` (`<h3>`) → `15 minute wait, open until 9 PM` → `1.2 miles` → Address → Parking → `Check in online at Oak Avenue`**. (Or jump directly from swipe 1 via the skip link, or jump clinic-to-clinic via Heading rotor.)

### DOM & Focus Order When Switching to Map Mode

1. Announce politely: `Map view. Showing 18 open clinics. Use List view to compare all clinics.`
2. Keep focus predictable: focus stays on the `Map` button (with updated `aria-pressed="true"`) or moves to the Map status heading (`tabindex="-1"`).
3. Order inside Map mode: `List | Map` toggle & controls → **`Return to list view`** affordance → Map region (`role="region" aria-label="Interactive map of 18 clinics"`, short SR hint pointing to List view for full comparison; suppress redundant tile/attribution tab stops) → **Selected clinic preview card** (rendered right after the map in DOM; when a user taps a pin, move focus to the card's `<h3>` clinic name, and when they tap `Close`, return focus to the originating pin or the `Map`/`List` toggle).

### Live Wait-Time Polling Accessibility Rule

- Refresh wait times silently in-place every 60–120s without shifting scroll position or stealing focus.
- **Do not** place `aria-live` on individual wait-time badges (causes constant speech interruption).
- If a clinic closes while open on screen, update its card state in place and announce once politely only if it is the user's currently selected/previewed clinic.

---

## 3. Edge States

### A. Denied Location (Plus Dismissed, Unavailable, and Imprecise)

Never block the screen with a permission modal, never re-prompt automatically on reload, and never show `0.0 mi`, `NaN mi`, or an empty list — all 28 clinics are still browsable.

- **Prompt timing:** Load all 28 clinics immediately with no automatic permission dialog on page load. Trigger the browser geolocation prompt **only on explicit tap** of `Use my location`.
- **When denied (inline, non-blocking info banner directly under search — NOT alarming red):**
  - **Headline:** `Location is off`
  - **Body:** `Showing all 28 clinics, shortest wait first. Enter a city or ZIP to see distances.`
  - **Primary action:** Focusable ZIP / city / neighborhood search input right above (plus quick region chips such as `North · Central · South` *only* if Sunridge serves distinct named zones).
  - **Secondary helper:** If Permissions API reports `denied`, change the GPS button behavior so tapping it opens a short inline disclosure (`How to turn location on` with brief browser/OS steps) instead of firing a silent no-op.
- **Card adaptations:** Omit distance completely (no blank gap or `— mi`). Show the **neighborhood/city** next to the street address so users can judge geography manually. Keep live wait, parking notes, and `Check in online` untouched.
- **Sort adaptation:** Automatically switch to **`Shortest wait`** (open first). Mark `Nearest` as `Nearest (add location)`.
- **Map mode:** Frame all 28 clinics (`fitBounds` with comfortable padding) instead of defaulting to `(0, 0)` or a random pin, and show the same slim top prompt to enter a ZIP/city.
- **Screen-reader announcement (once):** `Location access is off. Showing all 28 clinics sorted by shortest wait. Enter a ZIP code or address to sort by distance.`
- **Sub-variants:**
  - *Approximate location enabled:* Display `Approx. 1.2 mi` and offer exact address/ZIP refinement.
  - *GPS lookup timeout (>5s):* Keep all 28 clinics rendered immediately and show inline note: `Couldn't get your location. Enter a city or ZIP instead.`

### B. Zero Open Clinics Nearby

Handle **three distinct causes** instead of a generic "No results found" screen. Keep the search input and `Filter` button visible above the state card.

| Sub-case | Heading & Body Copy | Ordered Recovery Actions |
| --- | --- | --- |
| **1. After-hours / all nearby closed** | `No open clinics within 5 miles right now` <br> `Nearby Sunridge clinics have closed for the night.` | 1. **If farther clinics are still open:** Render a **`Still open farther away`** mini-section right below (1–3 cards with distance, wait, closing time, parking, `Check in online`) + `Expand to 15 miles` button.<br>2. **If all 28 are closed:** Render **`Opening next`** (2–3 nearest clinics sorted by earliest opening time, e.g., `Opens tomorrow at 8:00 AM · 1.2 mi · Free lot`, with `Reserve for tomorrow` if supported, else `View hours & directions`).<br>3. Real alternate care link only if offered (e.g., `Virtual visit` / `Nurse line`).<br>4. High-contrast emergency box: `Chest pain, trouble breathing, or severe bleeding? Call 911 or go to the nearest ER.` |
| **2. Filters or search typo excluded all open clinics** | `No open clinics match your filters` *(or `No clinics found for "787990"`)* | Keep typed query editable. Offer exact 1-tap removals:<br>• `Clear "Open now"` (shows closed clinics with next open times)<br>• `Reset all filters`<br>• `Show all 28 clinics` |
| **3. User is outside Sunridge's service area** | `No Sunridge clinics within 50 miles of [City / ZIP]` | Show nearest Sunridge clinic distance honestly, plus `Search another ZIP`, `Browse all 28 clinics`, and the calm `Call 911 or search local emergency care` notice. |

- **Map mode behavior:** Never show a blank gray map. Overlay the same compact empty-state banner with `Expand radius` or `Show closed clinics`. If the user turns off `Open now`, display dimmed pins labeled `Closed` so they can still orient.
- **Screen-reader behavior:** Move focus to the state heading (`tabindex="-1"`) only when triggered by a search/filter change (or announce once via `aria-live="polite"`: e.g., `No open clinics within 5 miles. 2 clinics are still open farther away.`).

### C. Operational Urgent-Care Edge States (Brief)

| State | Display & Action |
| --- | --- |
| **Wait time unavailable / stale (>15 min)** | Keep the clinic listed. Show `Wait time unavailable` (or `Updated 18 min ago` in muted warning style) + `Call clinic`. Never invent `0 min`. |
| **Initial loading** | Render 3 card skeletons at exact card height (`~194px`) to prevent layout shift. Keep header and search interactive; show polite SR status `Finding clinics near you…`. |
| **Check-in paused / at capacity** | Keep card visible with status `Online check-in paused` + `Call clinic` or `See nearby wait times` instead of letting a patient tap into a failing form. |
| **Closing within 30 min** | Highlight `Closes in 25 min` so patients don't drive across town to a locked door. |

---

## 4. QA & Implementation Checklist

- **Viewport & Zoom:** Verify `375×667`, `390×844`, and `320px` / 200% text zoom — zero horizontal overflow, zero clipped buttons, no nested list scroll container.
- **Safe Areas & Focus:** Confirm `Check in online` on card #28 scrolls completely above any global bar and notched home indicator (`env(safe-area-inset-bottom)` + `scroll-padding-bottom`), and `Tab` focus is never hidden behind the sticky utility bar (`scroll-padding-top`).
- **Touch Targets & Motion:** Every button, tab toggle, GPS icon, pin, and disclosure is `≥ 44×44px` (`min-height`, never fixed `height`), with `prefers-reduced-motion` respected on view switches/sheets.
- **Screen Reader Test (iOS VoiceOver + Android TalkBack):** In List mode, confirm **zero** map elements appear anywhere in swipe order, heading rotor jumps cleanly across all 28 clinics, and the button/link rotor distinguishes every `Check in online at [Clinic]` button.
- **Edge-State Test:** Fresh visit with denied location, reload after denial (no re-prompt), manual ZIP entry after denial, 11 PM after-hours simulation (both partial and all-28-closed), restrictive filter producing 0 results, and stale wait-time feed.
