Replace the locked split-screen and nested scroll box with a **list-first, full-document scroll architecture** backed by a single-row sticky **`List | Map`** toggle and **no sticky footer bar** on the list view.

On urgent care mobile visits, patients compare three things first: **open status, live wait time, and distance** (then address and parking). Locking a 220px map above a nested scroll container hides comparison data, creates scroll-jacking, and forces screen-reader users through map controls before reaching a single clinic.

---

### 1. Mobile Screen Architecture (375–390px)

#### Vertical layout comparison

Assuming browser bars reduce usable height to **~560px** at `375×667` (iPhone SE) and **~710px** at `390×844`:

```text
LIST VIEW (initial, ~560px usable)       LIST VIEW (scrolled)                  MAP VIEW (on demand)
┌───────────────────────────┐ 0px        ┌───────────────────────────┐ 0px     ┌───────────────────────────┐ 0px
│ Sunridge       [Call] [=] │ 48         │ [List|Map] ⇅Sort  Filters │ 52*     │ [List|Map] ⇅Sort  Filters │ 52*
├───────────────────────────┤ (scrolls)  ├───────────────────────────┤         ├───────────────────────────┤
│ Find a clinic  78701·Edit │ 48         │ ● Barton Creek     15 min │         │          [22m]   [Search  │
├───────────────────────────┤ (scrolls)  │   Open · 1.4 mi      wait │         │   [15m]           this    │
│ [List|Map] ⇅Sort  Filters │ 52*        │   412 Oak St, Ste 100     │         │       (•)         area]   │
├───────────────────────────┤ (sticky)   │   P: Free lot, 15 ft      │         │    [● 15m]   [35m]   [+]  │
│ 19 open · 9 closed · 2m ↻ │ 24         │   [Check in online][Dir.] │ ~170    │                      [-]  │
├───────────────────────────┤            ├───────────────────────────┤         │                     [◎]   │
│ Barton Creek       15 min │            │ Cedar Park         25 min │         ├───────────────────────────┤
│ Open · 1.4 mi        wait │            │ Open · 2.1 mi        wait │         │ Barton Creek  15 min  [×] │
│ 412 Oak St, Ste 100       │            │ 880 Pine Rd               │         │ Open · 1.4 mi · Free lot  │
│ P: Free lot, 15 ft        │            │ P: Garage, level 1 free   │         │ 412 Oak St, Ste 100       │
│ [Check in online]  [Dir.] │ ~170       │ [Check in online]  [Dir.] │ ~170    │ [Check in online]  [Dir.] │
├───────────────────────────┤            ├───────────────────────────┤         └───────────────────────────┘ dvh
│ Cedar Park         25 min │            │ Southgate          30 min │          (bottom safe-area inset)
│ Open · 2.1 mi        wait │            │ Open · 3.0 mi        wait │
│ 880 Pine Rd               │            │ 1900 Lamar Blvd           │
│ P: Garage, level 1 free   │            │ P: Street meter/back lot  │
│ [Check in online]  [Dir.] │ ~170       │ [Check in online]  [Dir.] │ ~170
├───────────────────────────┤            └───────────────────────────┘
│ Southgate  30 min (peek!) │ ~48
└───────────────────────────┘ 560px      * Only 52px stays pinned (~9% height)
```

*Clinic names, addresses, and wait times above are illustrative placeholders.*

- **Above the fold before scroll:** `48 + 48 + 52 + 24 = 172px` of chrome leaves **~388px on `375×667` (2 full clinics + peek of a 3rd)** and **~538px on `390×844` (3 full clinics)**.
- **Once scrolled:** only the `52px` toolbar stays sticky — showing **nearly 3 full clinics** at `375×667` and **nearly 4** at `390×844`.
- **No nested scrolling:** the clinic list uses natural document scroll. Render all 28 rows directly (no virtualization, so Find-in-Page, scroll restoration, and screen-reader rotors work reliably).
- **Sticky chrome guardrail:** unstick the `52px` toolbar inside `@media (max-height: 500px)` (landscape phones or soft keyboard open) so fixed UI never swamps short viewports.

#### Single-column toolbar budget (`343px` inner width at `375px`, `16px` page gutters)

| Control | Width | Notes |
| --- | --- | --- |
| `List \| Map` segmented toggle | `~124px` | `44px` height per button; preserves location, sort, filters, and selected clinic when toggled. |
| `Sort` (`⇅ Closest` / `⇅ Wait`) | `~108px` | `44px` height. Defaults to **Closest** (with open clinics pinned above closed) when location is known; **Shortest wait** when location is denied. Use *Fastest (drive + wait)* only if live drive-time data is available. |
| `Filters` (`Filters (1)`) | `~95px` | `44px` height. Opens bottom sheet/modal for radius, capabilities (X-ray, pediatric, lab), and parking type. Active count badge inside button. |

*(Allow `flex-wrap: wrap` so at 200% zoom or 320px viewports the controls wrap instead of clipping.)*

#### Flat clinic row anatomy (`343px` inner width, zero nested card boxes)

Use **full-bleed hairline-divided rows** (`border-bottom: 1px solid`) instead of boxed cards with outer + inner padding — that saves `~24–32px` of horizontal width at `375px` so clinic names, addresses, and parking notes wrap far less.

1. **Top comparison grid** (2 columns, `12px` gap):
   - Left (`flex: 1; min-width: 0`): Clinic name (`16px` semibold, link to clinic detail page) + status/distance line right under (`Open until 9 PM · 1.4 mi`, `13px`).
   - Right (`min-width: 68px`, right-aligned): Live wait time (`20px` bold **`tabular-nums`**, e.g. `15 min`, with `wait` label underneath). `tabular-nums` keeps digits vertically aligned down the list. Never signal urgency with color alone.
2. **Address** (`14px`, 1 line normal flow, wraps cleanly if needed).
3. **Parking note** (`13px`, always visible in 1–2 compact lines with `Parking:` text prefix or icon + screen-reader prefix; disclose extra multi-sentence notes via an inline `More parking details` link rather than truncating silently).
4. **Action row** (`margin-top: 10px`, `gap: 8px`, `flex-wrap: wrap`):
   - Primary: **`Check in online`** (`flex: 1`, `min-height: 44px`).
   - Secondary: **`Directions`** (`min-height: 44px`, compact outline/link, opens native map).
   - For **closed clinics** (grouped below under `Closed now (9)`), replace `Check in online` with **`View hours`** (or next-day scheduling only if supported) so patients never hit a misleading live walk-in CTA.

Expect **`~168–184px` per open row** (up to `~210px` if a clinic name wraps to 2 lines). Never set a fixed `height` on a row.

#### Fixing the sticky footer overlap

- **Recommended fix:** **Remove the sticky footer bar** on the list view. Every row already carries `Check in online` and `Directions`, and `List | Map` sits cleanly in the sticky `52px` top bar. Put emergency `911` guidance, nurse line, and legal links in the normal-flow `<footer>` (and inline in the zero-open-clinics state).
- **If a persistent bottom bar is required** (e.g., for business/triage requirements): reserve its exact height **plus** the device home-indicator inset on both the document bottom and focus scroll padding:

```css
:root {
  --top-bar-h: 52px;
  --bottom-bar-h: 0px; /* set to actual height (e.g. 64px) ONLY if a sticky footer remains */
}

html {
  scroll-padding-top: calc(var(--top-bar-h) + 12px);
  scroll-padding-bottom: calc(var(--bottom-bar-h) + env(safe-area-inset-bottom) + 16px);
}

.clinic-list {
  padding-bottom: calc(var(--bottom-bar-h) + env(safe-area-inset-bottom) + 24px);
}

/* Only the Map view locks to viewport height — never the List view */
.map-shell {
  height: calc(100dvh - var(--top-bar-h));
  min-height: 320px;
  padding-bottom: env(safe-area-inset-bottom);
}

.sticky-toolbar {
  position: sticky;
  top: 0;
  z-index: 20;
  min-height: var(--top-bar-h);
}
@media (max-height: 500px) {
  .sticky-toolbar { position: static; }
}
```

*(Also ensure a persistent bottom bar hides or unsticks while a search `<input>` has focus so the mobile keyboard doesn't push it into mid-screen.)*

#### Map view details (only when `Map` is selected)

- **Single docked preview card** on pin tap (with dismiss `×`, `env(safe-area-inset-bottom)` clearance, and focus moved to the card heading; `Escape`/close returns focus to the pin). Never stack a scrolling list under the map.
- Compact wait-time pins (`15m`), clustered when zoomed out so 28 pins stay tappable, distinguishing open/closed/selected via border, fill, and text — not color alone.
- Explicit **`+`**, **`-`**, and **`Recenter`** buttons (`44×44px`) so pinch gestures are never required (WCAG 2.2 SC 2.5.1), plus a **`Search this area`** button on pan instead of silently re-sorting results.
- Keep `view`, `location`, `sort`, `filters`, and `clinic` synced in URL query parameters so switching views and hitting browser Back preserve state.

---

### 2. Navigation Order & Accessibility

Visual order and DOM order match strictly top-to-bottom (no CSS `order` swaps or `column-reverse`). **Do not keep the map mounted or visually hidden in the DOM when `List` view is active** — unmount it (or mark it `hidden`/`inert`) so screen readers and mobile RAM never touch it until the user chooses `Map`.

#### Exact DOM, keyboard `Tab`, and screen-reader swipe order

1. **Skip link** (visually hidden until focused): `"Skip to clinic list"` → jumps to `#clinic-results`.
2. **`<header>`** (non-sticky): Sunridge home link, phone link, menu button.
3. **`<main>` → `<h1 tabindex="-1">`** `"Find a clinic"` + inline location row: `"Near 78701"` + `"Change"` button (`aria-label="Change location, currently near 78701"`). *(When location is denied, the search form expands directly here in normal flow.)*
4. **Sticky control bar (`role="group"`, `aria-label="View and sorting controls"`)**:
   - `List` button (`aria-pressed="true"`) / `Map` button (`aria-pressed="false"`) — simpler and cleaner on mobile screen readers than `role="tablist"` for a full view swap.
   - `Sort` control (`<select>` or labeled trigger).
   - `Filters` button (`aria-expanded`, opens modal sheet with focus trap and focus restored on close).
5. **Results summary & refresh** (`id="clinic-results"`, `role="status"`, `aria-live="polite"`, `aria-atomic="true"`):
   - `"19 open clinics, 9 closed. Sorted by closest. Updated 2 min ago."`
   - **Polling rule:** update the timestamp silently on background refreshes; announce via `aria-live` **only** after user actions (location change, sort, filter, view toggle, manual refresh).
6. **`<h2>` `"Open now (19)"`** followed by `<ul>` of clinic `<li>` items.
   - **Swipe order inside each clinic item** (use CSS Grid to place wait time visually top-right while keeping DOM reading order logical):
     1. `<h3>` Clinic name link — `"Barton Creek"`
     2. Live wait time — `"15 min wait"` *(immediately follows the name so users hear both comparison keys in two swipes)*
     3. Open status & distance — `"Open until 9 PM, 1.4 miles away"`
     4. Address — `"412 Oak St, Suite 100"`
     5. Parking note — `"Parking: Free surface lot, 15 ft from entrance"` *(always include the `Parking:` label/prefix so the note makes sense out of context)*
     6. Primary button — `aria-label="Check in online at Barton Creek"` *(unique names across all 28 rows for VoiceOver/TalkBack rotors)*
     7. Secondary link — `aria-label="Directions to Barton Creek"`
7. **`<h2>` `"Closed now (9)"`** — grouped below open clinics (either visible muted rows with ≥4.5:1 contrast or a `<details>` disclosure defaulting to collapsed if the list feels long; include `"Opens 7 AM tomorrow"` and `View hours`).
8. **`<footer>`** (normal document flow) — `911` emergency disclaimer, nurse line, accessibility help, terms.

#### Map view accessibility & focus transitions

- When switching to `Map`, keep focus on the `Map` toggle button and politely announce `"Map view, 19 open clinics shown. Use pins to preview a clinic or switch back to List."`
- Wrap the map in `role="region" aria-label="Clinic map, 28 locations"` — **do not** use `role="application"`, which breaks mobile screen-reader swipes.
- Make **only** clinic pin buttons and `+` / `-` / `Recenter` focusable (`aria-label="Barton Creek, 15 min wait, 1.4 miles, open until 9 PM"`). Exclude decorative tiles and attribution from the tab sequence where compliant.
- Activating a pin opens the docked preview card and moves focus to its heading; pressing close / `Escape` returns focus to that pin.

---

### 3. Edge States

#### A. Denied location (plus timeout / unavailable)

- **Never block the list or show a modal gate.** All 28 clinics remain immediately usable, sorted by **`Shortest wait`** with open clinics first.
- **Don't cold-fire the permission prompt on load** without context; let users tap `Use my location` or enter a ZIP/city directly. If permission *was* denied, expand an inline search bar directly below `<h1>` (non-sticky so it scrolls away cleanly):
  - Copy: `"Location is off. Enter a ZIP code or city to sort by distance."`
  - Field: `<input type="search" autocomplete="postal-code" enterkeyhint="search">` labeled `"ZIP code, city, or clinic name"` + `Go` button (`44px`). *(Don't use `inputmode="numeric"` since city and clinic names are valid.)*
  - Distinguish **denied** (`"How to turn on location"` brief tip link — don't nag) from **GPS error/timeout** (`"Couldn't get your location · Try again"`).
- **Card display:** omit empty distance placeholders (no `"— mi"`); show `"Open until 9 PM"` cleanly.
- **Map view:** auto-fit all 28 clinics (clustered), with no broken user dot or `(0, 0)` pin.
- **Announcement (`aria-live="polite"`):** `"Location is off. Showing 19 open clinics sorted by shortest wait."`
- **Persistence:** remember a manually entered ZIP/city in URL query params (and session/local storage) so refreshing or hitting Back doesn't reset it.

#### B. Zero open clinics nearby

Handle the two distinct causes differently so patients never hit a dead end:

1. **All clinics in the default radius are closed right now** (late night, early morning, holiday)
   - Inline calm notice inside `#clinic-results` (never hidden in the footer):
     - `"No clinics are open within 10 miles right now."`
     - Immediate safety line: `"Severe symptoms (chest pain, trouble breathing, heavy bleeding)? Call 911 or go to the nearest ER."`
   - **If another Sunridge clinic IS open farther away:** render that card immediately under `Nearest open now` (e.g., `"Eastside 24-Hour · 14.2 mi · 20 min wait"`) with a 1-tap **`Expand search to 25 miles`** button.
   - **If all 28 clinics are closed:** render the nearest clinic(s) under `Next to open` with exact opening time (`"Barton Creek — Opens 7:00 AM tomorrow · 1.4 mi"`), address, parking note, and **`View hours`** (only offer next-day check-in if truly supported). Include **`Call 24/7 nurse line`** if Sunridge runs one.
   - **Map view:** show the same compact recovery banner docked at the bottom while displaying muted outlined pins labeled `"Closed · opens 7 AM"` — never a blank map.

2. **Active filters hid open clinics** (e.g., `X-ray` + `5 mi` + `Open now`)
   - Copy: `"No open clinics match your filters within 5 miles."`
   - Render active filters as removable 1-tap chips (`× X-ray`, `× 5 miles`) plus a primary **`Clear filters`** button.
   - Add an honest near-miss summary when available: `"3 open clinics are nearby without X-ray"` / `"1 clinic with X-ray opens at 8 AM tomorrow"`.
   - **Announcement:** announce the zero-result message plus the concrete recovery option; keep focus on the toggled filter chip so users don't lose their place mid-filtering.

#### C. Other high-impact urgent care edge states

| State | Behavior & copy rule |
| --- | --- |
| **Wait exceeds closing time** | Show warning text + icon (`"Est. wait may pass 9 PM close — call ahead"`); don't imply guaranteed same-day visit. |
| **Live wait stale / unavailable** | Never fall back to `0 min`. Show `"Wait unavailable"` or `"Last updated 22 min ago"` + manual `Refresh` button. |
| **Walk-ins paused / at capacity** | Replace `Check in online` with explicit status (`"Walk-ins paused · Next spot 4 PM"`) + link to nearest open alternative — no unexplained disabled button. |
| **Offline / request failed** | Keep cached clinics visible with `"Offline — wait times may be outdated"`; on cold failure, show `Retry` + clinic/nurse phone number. |
| **Zero matches for typed location/query** | `"No Sunridge clinics found near '[query]'."` + **`Show all 28 clinics`** button. |
| **320px / 200% zoom / Dynamic Type** | Rows grow vertically (`min-height`), wait badge wraps below name if constrained, and `Check in online` / `Directions` stack full width with zero horizontal overflow. |

---

### Verification Checklist Before Shipping

- At `375×667` (with mobile browser bars open), **2 full clinics + a peek of the 3rd** are visible on load without scrolling, and the bottom clinic's `Check in online` button is completely unobstructed on iOS Safari (including home indicator) and Android Chrome.
- Tabbing to or VoiceOver-swiping to the last clinic scrolls its `Check in online` button fully above any sticky chrome (`scroll-padding-top` / `scroll-padding-bottom`).
- In `List` view, VoiceOver/TalkBack reads `Skip link → header → heading/location → List|Map/Sort/Filters → count → first clinic name → wait time` with **zero map controls** in the swipe order.
- Scanning the rotor/elements list for buttons distinguishes all 28 rows (`Check in online at [Clinic]`).
- Both **denied location** and **zero open clinics** (all-closed and filter-induced) offer a working 1-tap path to care without forcing the user to backtrack.
