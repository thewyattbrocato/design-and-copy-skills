### 1. Core Architectural Shift

Drop the split-pane (locked 220px map + nested scroll box) below `1024px`. On a 375×667 or 390×844 phone, browser chrome plus fixed bars leave too little room to compare wait times, trap scroll momentum, and force screen-reader users through map controls before reaching a single clinic.

Use a **List-first, full-document-scroll layout** with an on-demand **`List | Map`** toggle:
- **Default view:** Semantic HTML list of all **28 clinics** scrolling with the main page (no inner `overflow-y: auto` box, no virtualization that breaks Find on Page or VoiceOver Rotor).
- **Map view:** Full-viewport map loaded/mounted **only** when toggled on, with one compact selected-clinic preview card at the bottom.
- **Desktop handoff (`min-width: 1024px`):** Re-introduce side-by-side list (`380–420px`) + map when both panes fit comfortably.
- **Eliminate sticky footer overlap:** Remove any fixed footer on this view and place **`List | Map`** inside a single compact sticky control row at the top. Put legal/footer links in normal document flow after clinic #28. *(If an app-wide bottom bar must stay, see Section 4 for the clearance rules.)*

---

### 2. Mobile Screen Architecture (375–390px)

#### Vertical Budget (`List` Default vs. `Map` On-Demand)

| Band | Height | Sticky? | Purpose |
| :--- | :--- | :--- | :--- |
| Header | `~52px` | No | Brand + emergency/menu (scrolls away to give space back) |
| Title + 911 strip | `~52px` | No | `<h1>` Walk-in clinics + `"Emergency? Call 911"` |
| Search + Locate | `~48px` | No | ZIP / city / street input + `"Use my location"` (`44×44px`) |
| Control bar | `~48px` | Yes | `Sort` · `Filters` · `List \| Map` (wraps cleanly at 200% zoom) |
| Live summary | `~32px` | No | `"21 open now · Sorted by shortest wait"` (`aria-live`) |
| Clinic cards | `~160–176px` each | No | Main document scroll; **2+ full cards visible at 375×667, 3+ at 390×844** |
| Page footer | Natural flow | No | Placed *below* card #28 |

*Illustrative wireframe data below (≤34 chars wide per pane):*

```text
LIST VIEW (DEFAULT, 375-390px)      MAP VIEW (ON-DEMAND TOGGLE)
+------------------------------+    +------------------------------+
| Sunridge Urgent Care    [=]  |    | Sunridge Urgent Care    [=]  |
| Walk-in clinics              |    | [ZIP, city, or street]  (o)  |
| Emergency? Call 911          |    +------------------------------+
| [ZIP, city, or street]  (o)  |    | [Open now][Filters] [List|M*]|
+------------------------------+    +------------------------------+
| [Soonest v][Filters] [L*|Map]|    |      [Search this area]      |
+------------------------------+    |                              |
| 21 open · Shortest wait first|    |   (10m)         (45m)        |
+------------------------------+    |          (• closed)          |
| Oak Lawn         [10 min]    |    |     [25m*]           (15m)   |
| Open til 9 PM · 1.4 mi       |    |                        (o)   |
| 123 Sample Rd, Dallas        |    | (i) Map attribution          |
| [P] Free lot behind building |    +------------------------------+
| [  Check in online  ] [Dir.] |    | <  2 of 21 open       >  [x] |
+------------------------------+    | Oak Lawn         [10 min]    |
| Westside         [15 min]    |    | Open til 9 PM · 1.4 mi       |
| Open til 10 PM · 2.8 mi      |    | [P] Free lot behind building |
| 456 Example Ave, Dallas      |    | [  Check in online  ] [Dir.] |
| [P] Garage validated, 1st hr |    +------------------------------+
| [  Check in online  ] [Dir.] |    (safe-area-inset-bottom)
+------------------------------+
```

#### Control Bar Width Budget at 375px (`343px` usable with `16px` gutters)
- `Sort: Soonest ▾` (`~120px`) + `Filters` (`~84px`, shows count badge e.g. `Filters (2)` and opens a sheet with *Open now*, *X-ray*, *Pediatrics*, *Accessible parking*, *Insurance*) + `List | Map` segmented toggle (`~118px`) + two `8px` gaps = **`338px`** on one row, all **`min-height: 44px`**.
- Use `flex-wrap: wrap` so Dynamic Type / 200% zoom wraps cleanly onto two lines instead of clipping off-screen.
- Keep `Open now` as either the default filter (shown as `"21 open · Show all 28"` inline next to the summary) or inside `Filters`, so the sticky row stays uncluttered at 375px.

#### Scannable Clinic Card Anatomy (Comparison Without a Table)
Consistent vertical slots across all 28 cards let patients compare clinics just by scanning straight down:
1. **Top row:** Clinic name (`<h2>`, links to full clinic details/hours) left-aligned; **live wait-time badge** right-aligned using `font-variant-numeric: tabular-nums` and explicit text (e.g., `10 min wait`, never color-only dots).
2. **Metadata row:** Open/closing status + distance (`Open until 9 PM · 1.4 mi`), then street address wrapped naturally (never truncate street numbers with ellipses).
3. **Parking row:** Parking note with subtle icon (`Free lot behind building · 2 accessible spots`). Wrap up to 2 lines; if an outlier note is longer, add an inline `"Full parking info"` disclosure/link rather than clipping directions like *"enter off Elm St."*
4. **Action row (`44px+` touch targets):**
   - Primary (`flex: 1`): **`Check in online`**
   - Secondary (compact, `min-width: 44px`): **`Directions`** (native maps link)
5. **Grouping closed clinics:** Render open clinics first, followed by a clear subheading divider (`Closed right now (7)`) so patients do not accidentally tap a closed clinic. Muted closed cards show `"Closed · Opens tomorrow at 8 AM"` and swap **`Check in online`** for `"View hours"` (or `"Check in for tomorrow"` only if next-day online check-in exists).

#### Map View Rules
- **Single source of state:** Switching `List` ↔ `Map` preserves search query, filters, sort order, and scroll position in List View.
- **Readable pins:** Wait-time pills for open clinics (`10m`, `25m`) with `44×44px` hit slop (`::after`); muted small dots for closed clinics; clusters show count + shortest wait (`4 · 10m+`).
- **One preview card:** Bottom-anchored with safe-area padding, `Previous` / `Next` buttons to step through open clinics, and close `×`. Pass the card height into the map SDK's bottom padding option so map attribution stays uncovered.
- **`"Search this area"` button:** Only appears after a user-initiated pan/zoom, preventing jarring auto-reloads.
- **Lazy initialization:** Don't fetch map tiles/JS until the user taps `Map`, keeping initial load fast on cellular.

---

### 3. Navigation, DOM & Screen-Reader Order

To prevent screen-reader users from swiping past a map before hearing a clinic name or wait time, **unmount the map completely (or apply `hidden` / `display: none`) in List View**—never leave it visually collapsed in the DOM or tab order.

#### Exact DOM / Tab / Swipe Order (List View)
1. **Skip link** (visible on focus): `"Skip to clinic list"` → focuses the results heading / first clinic.
2. **`<header>`:** Logo link, help/menu controls.
3. **`<main>`:**
   - `<h1>`: `"Walk-in clinics"` + emergency callout (`"Life-threatening emergency? Call 911"`).
   - `<form role="search">`: Labeled ZIP/city/address input + `"Use my location"` button.
   - `<div role="group" aria-label="List controls">`: `Sort` button/select, `Filters` button (announces active count, e.g. `"Filters, 1 active"`), and `View mode` group (`List` with `aria-pressed="true"`, `Map` with `aria-pressed="false"`).
   - **Status line** (`role="status" aria-live="polite" aria-atomic="true"`): e.g., `"21 open clinics, sorted by shortest wait. First: Oak Lawn, 10 minute wait, 1.4 miles away."` (Announces only after user filter/sort/search/locate changes, not noisily on passive ticks.)
   - **Clinic list** (`<section aria-labelledby="results-heading">`, `<ul role="list">` with `<li>` cards). Inside **each card**, swipe order is:
     1. `<h2>` clinic name link *(lets VoiceOver/TalkBack users set rotor to **Headings** and skim all 28 clinic names instantly)*
     2. Wait time in natural speech (`"10 minute wait, walk-in"` — avoid raw `"10m"`, which VoiceOver can read as `"10 meters"`)
     3. Status, closing time, distance (`"Open until 9 PM, 1.4 miles away"`)
     4. Full address
     5. Parking note (`"Parking: Free lot behind building…"`)
     6. Primary CTA with **unique accessible name**: `aria-label="Check in online at Oak Lawn"` *(otherwise Rotor lists 28 identical "Check in online" buttons)*
     7. Secondary action with **unique accessible name**: `aria-label="Directions to Oak Lawn"`
4. **`<footer>`:** Standard site links after card #28.

#### Live Updates & Map Focus Hygiene
- **Never put `aria-live` on individual wait-time badges.** Background 60s polls would interrupt reading constantly. Instead show a quiet `"Updated 2 min ago"` timestamp + optional `"Refresh wait times"` button.
- **Switching to Map View:** Move focus to the map view status/heading (`"Map view active. 21 open clinics shown. Select List to compare wait times in order."`). Tapping a pin announces/focuses the preview card; closing the preview card restores focus to the triggering pin (or view toggle). Returning to `List` restores prior scroll position and focus.

---

### 4. Edge States

#### A. Denied Location Permission
- **Never auto-prompt geolocation on page load.** Cold prompts get reflex-denied; request location only when the user taps `"Use my location"`.
- **UI (inline, dismissible banner below Search — never a blocking modal):**
  > **Location is off.** Showing all 28 clinics sorted by shortest wait. Enter a ZIP code or city to sort by distance.
  > `[ Enter ZIP or city ]`  ·  `How to enable location`
- **Button state:** Change the locate icon button to `"Location off"` (tapping re-opens browser-specific help, since mobile browsers will not re-display a denied permission prompt).
- **Data fallback:**
  - Keep **all 28 clinics** visible immediately, open clinics first, sorted by **shortest live wait time** (`Sort` chip updates to `Shortest wait`; `Nearest` shows hint *"Needs location or ZIP"* instead of fake `0.0 mi`).
  - Omit distance text entirely from cards (no `— mi` noise).
  - If the user switches to `Map`, fit bounds to all 28 Sunridge clinics rather than centering on `(0, 0)`.
- **Screen reader:** Announce once via `role="status"`: `"Location access denied. Showing 28 clinics sorted by shortest wait. Enter a ZIP code or city to sort by distance."`

#### B. Zero Open Clinics Nearby
Handle the **three distinct causes** instead of showing a blank `"No results"` box. In every urgent-care empty state, lead with a single plain emergency line (`"Medical emergency? Call 911 or go to the nearest ER."`, plus `[after-hours nurse line]` if Sunridge staffs one).

| Cause | Heading & Explanation | Recovery Actions (Ordered) |
| :--- | :--- | :--- |
| **1. Nearby closed, others still open farther away** | `"No open clinics within 10 miles right now"` + `"2 clinics are still open 12–18 miles away."` | 1. Primary: **`Show open clinics farther away`** (expands radius + updates status)<br>2. Secondary: List nearest closed clinics below (`Opens tomorrow at 8 AM`, `View hours` / `Directions`) |
| **2. All 28 clinics closed (after hours)** | `"All Sunridge clinics are closed right now"` | Show nearest 3–5 clinics **opening next**, sorted by distance (or opening time if no location), badged **`Closed · Opens tomorrow at 8 AM`**. Swap `Check in online` for **`View hours`** (or next-day booking only if supported — never leave a button that fails on tap). |
| **3. Active filters or out-of-area ZIP** | `"No open clinics match your filters within 10 miles"` *(or `"No Sunridge clinics within 25 miles of [ZIP]"`)* | Name the active filters/radius inline + **`Clear filters (2)`** *(showing e.g. `"3 open clinics don't match your filters"`)* or **`Show all 28 clinics`** / nearest clinic card. |

- **Map View during zero-open state:** Anchor the same compact banner + 1-tap recovery button (`Expand radius` / `Show closed clinics` / `Clear filters`) over the map while keeping muted closed pins toggleable so the map isn't an empty street grid.
- **Screen reader:** Announce the empty reason and recovery count politely via `role="status"` (e.g., `"No open clinics within 10 miles. 2 clinics are open 12 to 18 miles away. Showing nearest closed clinics below."`).

#### C. Other Essential Urgent-Care Edge States
- **Slow/timed-out GPS (indoors):** Inline `"Locating…"` state, list stays interactive immediately; after `6–8s` timeout, fall back cleanly to the manual ZIP prompt.
- **Wait-time feed stale (`>15 min`) or offline:** Show banner `"Live wait times temporarily unavailable — showing hours and locations"` + **`Retry`**. Cards display `"Wait time unavailable · Call clinic"` (never `0 min`).
- **Closing soon (`<30 min`) or online check-in paused:** Badge `"Closing at 9 PM (25 min)"` or `"Online check-in paused — walk-ins only"` and disable/replace the button so patients don't drive across town for a closed queue.
- **200% zoom / long parking notes / Dynamic Type:** Cards grow vertically (`min-height`, never fixed `height`), wrap cleanly without clipping or horizontal overflow.

---

### 5. Key CSS & Layout Rules (Fixes the Bugs Directly)

- **Document scroll, no inner trap:** Remove `overflow-y: auto` and fixed heights from the list wrapper below `1024px`.
- **Safe areas + dynamic viewport:** Include `viewport-fit=cover` in `<meta name="viewport">`. Use `height: calc(100dvh - var(--top-chrome-h))` (with `100vh` fallback) **only** on Map View.
- **Sticky chrome without obscuring focus (WCAG 2.2 SC 2.4.11):**
  ```css
  html {
    scroll-padding-top: calc(var(--control-bar-h, 52px) + 12px);
    scroll-padding-bottom: calc(var(--bottom-bar-h, 0px) + env(safe-area-inset-bottom) + 16px);
  }
  .clinic-list-container {
    padding-bottom: calc(var(--bottom-bar-h, 0px) + env(safe-area-inset-bottom) + 24px);
  }
  ```
  Set `--bottom-bar-h: 0px` when the sticky footer is removed; if an app-wide footer bar must remain, measure its actual rendered height (handles text-zoom wrapping) so it can never cover clinic #28's **`Check in online`** button.
- **Landscape phones (`@media (max-height: 500px)`):** Switch the control bar to `position: static` so sticky UI doesn't consume a fifth of the screen.
- **Numbers & motion:** Apply `font-variant-numeric: tabular-nums` to wait times, closing times, and distances; respect `prefers-reduced-motion: reduce` for view switches and scrolling.

---

### 6. Verification Checklist (Before Ship)

- [ ] **375×667 & 390×844 (portrait + landscape):** No horizontal scroll, 2+ full cards visible at 375px, 3+ at 390px, last card's `Check in online` button has full clearance above footer & home indicator.
- [ ] **200% zoom / Large Dynamic Type:** Control bar wraps cleanly; no clipped clinic names, parking text, or buttons.
- [ ] **VoiceOver (iOS Safari) & TalkBack (Android):** First card's clinic name and wait time are reachable without passing *any* map stops; rotor **Headings** steps through all 28 clinics; every `Check in online` and `Directions` label includes the clinic name.
- [ ] **Keyboard / Switch Control:** Focusing card #28 or scrolling via skip link never hides focused controls behind sticky bars.
- [ ] **Location & empty states:** Cold load triggers no permission prompt; denying permission keeps all 28 sorted by shortest wait; after-hours with/without farther open clinics, active-filter empty state, out-of-area ZIP, and stale wait feed each show clear next actions.
