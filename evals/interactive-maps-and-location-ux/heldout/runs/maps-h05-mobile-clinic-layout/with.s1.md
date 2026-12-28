**Assumption:** Patients are on 375–390px phones needing the fastest open Sunridge clinic nearby; 28 clinics justify keeping an interactive map as an optional view for neighborhood/route trade-offs, while **List view** is the default because patients compare wait times, open status, distance, and parking notes before tapping **Check in online**.

### Committed Recommendation

Replace the locked 220px map + inner scroll box + overlapping sticky footer with a **single-document scrolling screen** using a **full-height `List` / `Map` toggle** (defaulting to **List**). Use **point + radius, distance-sorted lookup** as the primary search model around a manual location or opt-in device location—not viewport browsing—and remove the generic sticky footer so the compact bottom view-switcher pill is the only fixed bottom element, with full safe-area clearance.

---

### 1. Mobile Screen Architecture (375–390px)

#### A. List View (Default)

Single vertical page scroll (no nested card scroll container). Keep the top search/filter controls compact so at least 2 clinic cards are scannable on an 844px-tall phone (and the first card + action button fit completely on a 667px phone).

```text
+----------------------------------------+  375–390px
| Sunridge Urgent Care  (Find a clinic)  |  Compact header (non-sticky)
+----------------------------------------+
| [ZIP, city, or street address] [Go]    |  Manual input FIRST (sticky optional)
| [◎ Use my location]                    |  Opt-in; never called on load
| Used only to sort clinics by distance. |  1-line priming text
+----------------------------------------+
| [Open now ✓] [Sort: Distance ▾] [Filt.]|  Single row, >= 44px touch height
+----------------------------------------+
| 12 open clinics · Updated [X min ago]  |  Count + wait freshness (aria-live)
|                                        |
| ┌────────────────────────────────────┐ |
| │ [Clinic Name]        Est. [XX] min │ |  H3 + wait badge (text + border)
| │ Open until [time] · [X.X mi] away* │ |  Status + honest distance label
| │ [Street address, City, ST ZIP]     │ |  Full copyable address
| │ Parking: [concise parking note]    │ |  Always visible (never hidden)
| │ [   Check in online   ] [Directions] │  >= 44px buttons; unique aria-label
| └────────────────────────────────────┘ |
|                                        |
| ┌────────────────────────────────────┐ |
| │ [Clinic Name #2]     Est. [XX] min │ |  All 28 clinics in semantic <ul>
| │ ...                                │ |  (Closed clinics grouped in a
| └────────────────────────────────────┘ |   collapsible section below open)
|                                        |
| ▸ Closed clinics (16)                  |  Expandable; shows next open time
|                                        |
|   [clearance: toggle + 24px + inset]   |  padding-bottom & scroll-padding
+----------------------------------------+
|          ( 🗺  Map view )              |  Floating pill >= 48px tall
|      [safe-area-inset-bottom]          |  Opaque fill, border/shadow, sole bar
+----------------------------------------+
```

**Key layout and card rules:**
- **Eliminate sticky-footer overlap:** Remove the legacy sticky footer bar completely (move any secondary site links below the clinic list). Anchor only the floating `Map view` pill at `bottom: calc(12px + env(safe-area-inset-bottom))`, and apply matching bottom clearance to the document scroll area:
  - `padding-bottom: calc(48px + 28px + env(safe-area-inset-bottom))`
  - `scroll-padding-bottom: calc(48px + 28px + env(safe-area-inset-bottom))` (so keyboard focus, Jump links, and programmatic scrolls never tuck the final clinic's **Check in online** button under the pill).
- **Non-map parity:** Every decision-critical fact—clinic name, estimated wait + freshness timestamp, open/closed status and hours, distance, full street address, parking note, **Check in online**, and **Directions** (opens native Maps app)—lives in the semantic HTML `<ul>`/`<li>` list. Patients never need to touch the map to pick a clinic.
- **Unique action labels:** Give each primary CTA a clinic-specific accessible name (e.g., `Check in online at [Clinic name]`, `Directions to [Clinic name]`) so screen-reader button/link lists don't repeat 28 identical labels.
- **Compact filter sheet:** Collapse secondary filters (e.g., X-ray, pediatrics, accessible parking) into a **Filters** button opening a sheet/drawer so controls don't consume half the viewport.
- **Honest distance & wait precision:**
  - Label straight-line distance honestly (e.g., `[X.X mi] straight-line`) unless routed travel distance/time is actually calculated.
  - Pair every wait time with a freshness timestamp (`Est. wait · updated [X min ago]`). Never show a fake minute-by-minute countdown when waits are batched.

#### B. Map View (On Toggle)

Full-viewport interactive map filling the space between the compact top bar and the floating `List view` pill—no outer page scroll trap.

```text
+----------------------------------------+
| [ZIP, city, or address] [Go] [Filters] |  Same compact top bar & state
+----------------------------------------+
| [← Back to list]  (skip/exit control)  |  High-contrast button >= 44px
|                                        |
|          (Search this area)            |  Appears ONLY after manual pan/zoom
|                                        |
|    (6)                  [+]            |  Count-labeled cluster; opaque +/-
|                [15m]    [-]            |  Selected pin: border+scale+label
|                         [↑]            |  Single-pointer pan controls
|      [22m]          [←] [↓] [→]        |  (all >= 44x44px, solid fill)
|                                        |
| [Map data attribution]                 |  Kept readable above card/pill
+----------------------------------------+
| ┌────────────────────────────────────┐ |
| │ [Clinic Name]      [X] Close       │ |  Single compact preview card
| │ Est. [XX] min · Updated [X min ago]│ |  Anchored ABOVE floating toggle
| │ Open until [time] · [X.X mi]       │ |  (never overlaps List pill)
| │ Parking: [concise parking note]    │ |
| │ [  Check in online  ] [Directions] │ |
| └────────────────────────────────────┘ |
|          ( ☰  List view )              |  Floating pill >= 48px tall
|      [safe-area-inset-bottom]          |  Opaque fill + safe-area inset
+----------------------------------------+
```

**Map-specific rules (28 clinics):**
- **Clustering & co-located clinics:** Aggregate nearby pins into count-labeled cluster badges at wide zooms (solid fill, `>= 4.5:1` numeral contrast, outer halo; never color density red-vs-green alone). Activating a cluster zooms to its bounds. If distinct clinics share identical coordinates (same medical plaza), use **spiderfy** (2–6 co-located pins fanning out with thin anchor legs) or a **grouped list** (>6) so no clinic stays buried.
- **Quiet basemap & high-contrast overlays:** Mute land, water, minor roads, and competing POIs. Give every floating button (`+`/`-`, pan arrows, `Search this area`, `List view`, attribution) an opaque solid fill, distinct border/shadow, `>= 4.5:1` text contrast, and `>= 3:1` icon/UI boundary contrast.
- **Approximate user marker:** Exact pins are for verified clinic street addresses only. If showing a ZIP centroid or coarse GPS fix, render a shaded uncertainty radius labeled approximate.
- **Explicit refresh on pan:** Keep distance-sorted lookup as the default. When a patient manually pans or zooms the map, reveal **Search this area** instead of refetching per pixel (prevents jitter and dropped selection).
- **Gestures & rotation:** Disable map rotation/tilt so users cannot get stranded without a reset-north control. Single-pointer `+`/`-` zoom and N/S/E/W pan buttons (`>= 44x44px` on touch) provide full alternatives to drag and pinch (WCAG 2.2 SC 2.5.1 / 2.5.7 / 2.5.8). If the map ever runs inside a longer scrollable page, enable cooperative two-finger pan with a brief non-blocking hint.
- **State sync:** Preserve search query, active filters, sort order, and any selected clinic across `List ↔ Map` switches. Switching `Map → List` with a clinic selected highlights that card (border + badge, not color alone) and scrolls it into view.
- **Reduced motion:** Under `prefers-reduced-motion: reduce`, replace animated fly-to pans, cluster zooms, and pin animations with instant jumps and steady highlights.

---

### 2. DOM, Keyboard & Screen-Reader Navigation Order

#### List View DOM Order (Default)
The map canvas is **unmounted or `hidden`** while List view is active, so screen-reader users never encounter a map before clinic results.

1. **Skip link** (visually hidden until focused): `Skip to clinic list` → jumps focus to `#results-heading`.
2. **Banner / `<header>`**: `<h1>Find a Sunridge Urgent Care clinic</h1>`.
3. **Search & filter `<section aria-label="Search and filter clinics">`**:
   - `<label>` + text `<input>` (`ZIP, city, or street address`) + `Search` submit button.
   - `<button type="button">Use my location</button>` with `aria-describedby` pointing to `"Used only to sort clinics by distance."`
   - `Open now` toggle (`aria-pressed`), `Sort` control, `Filters` button.
4. **Pre-mounted live region** (`role="status"` / `aria-live="polite"`, mounted empty on initial load before updates settle): announces brief settled count/scope changes (e.g., `"12 open clinics near [ZIP], sorted by distance"` or `"No open clinics within [X] miles"`). Never use `aria-live="assertive"` or steal focus on routine updates.
5. **Results `<main>`** (`<section aria-labelledby="results-heading">`):
   - `<h2 id="results-heading">12 open clinics</h2>` + freshness text (`"Wait times updated [X min ago]"`).
   - `<ul>` of open clinic `<li>` cards in reading order: **Name (`<h3>`) → Wait time & freshness → Open status & distance → Address → Parking note → `Check in online at [Clinic]` → `Directions to [Clinic]`**. Screen-reader users hear Clinic #1's name and wait time immediately after the search controls.
   - Collapsible `Closed clinics (16)` disclosure (`<button aria-expanded="false">`).
6. **View toggle button**: `<button type="button">Switch to map view</button>` (styled visually as the floating bottom pill). Keeping it after the list matches top-to-bottom visual and DOM focus order 1:1.

#### Map View DOM Order
1. **`Back to list` button** (first stop immediately before the map container—also doubles as the skip exit from the map).
2. **Compact Search & filter controls** (same `<section>` and pre-mounted `role="status"` live region).
3. **Map region** (`role="region"` with `aria-label="Map of Sunridge Urgent Care clinics"`):
   - Visible unclustered markers as native `<button type="button">` elements using a **roving `tabindex`** (arrow keys move among visible pins; `Tab` enters/exits cleanly without traversing 28 stops). Accessible names include identity and top distinguishing facts: `"[Clinic name], Est. [XX] min wait, open until [time], [X.X mi]"`.
   - Cluster buttons named `"Cluster of [N] clinics, zoom in"`.
   - Off-screen pins and pins inside collapsed clusters are **excluded** from the DOM / Tab order (`hidden` or `tabindex="-1"`).
   - `Search this area` button (only in DOM/visible after manual pan/zoom), followed by `+`, `-`, and directional pan buttons (`Pan north`, `Pan south`, `Pan east`, `Pan west`).
4. **Selected clinic preview card** (when a pin is activated via tap, `Enter`, or `Space`—never hover alone):
   - Move focus cleanly into the preview heading or container (`tabindex="-1"`).
   - Include dismiss button (`aria-label="Close clinic details"`) and `Escape` handler.
   - On close, return focus directly to the marker `<button>` that opened it (or to `Back to list` if that pin merged into a cluster or panned off-screen).
5. **`Switch to list view` floating pill** (keeps DOM aligned with visual bottom anchor; preview card sits above it with explicit gap).

---

### 3. Edge States & Recovery

| State | What the patient sees | One-step recovery & focus handling |
| --- | --- | --- |
| **Location denied (first denial)** | No blocking modal; no auto re-prompt during the visit. Calm inline banner below the location button: *"Location access is off. Enter a ZIP code or city to sort clinics by distance."* All 28 clinics remain visible, clearly labeled *"Not sorted by distance — showing shortest wait first"* (no fabricated distances). | Move focus directly to the manual location input after a denied button press. |
| **Repeat tap on `Use my location` while blocked** | Detect denied permission state (via Permissions API where supported, or immediate error). Show calm inline note: *"Location is blocked in your browser settings. Enable Location for this site to sort by your position, or enter a ZIP code above."* | Never fail silently or leave a spinner running; keep manual search focused and immediately usable. |
| **Zero open clinics nearby** (radius + `Open now`) | Replace blank list with honest scope message: *"No clinics are open right now within [X mi] of [location]."* (Never `"No data"`.) | Show **two immediate actions** above the fold: (1) **Closest open clinic card** outside the radius (distance, wait time, parking, **Check in online**, **Directions**), and (2) **`Show closed clinics opening next`** button (clears `Open now` filter, sorts by next opening time). |
| **All 28 clinics closed** (overnight / holiday) | State plainly: *"All 28 Sunridge clinics are currently closed."* | Show the **earliest-opening nearest clinic(s)** with opening time, address, parking note, and `[support phone / nurse line]` if applicable, plus a brief emergency line: *"For a medical emergency, call 911 or go to the nearest ER."* |
| **Active filter mismatch** (`Open now` + secondary filters = 0) | Name the exact active filters: *"No open clinics match [Filter A, Filter B] near [location]."* | One-tap **`Clear filters`** button, plus match preview when available (e.g., *"[N] open clinics without [Filter B]"*). |
| **Unrecognized / out-of-coverage query** | Echo entered text: *"We couldn't find clinics near '[query]'."* | Offer **`Edit location`** plus the closest Sunridge clinic with its labeled distance. |
| **Wait-time feed stale or down / map tile failure** | If directory data loaded, keep all 28 clinic cards usable. Replace missing/stale wait numbers with *"Wait time unavailable"* or *"Wait time delayed (last updated [time]) — call [clinic phone] to confirm"* (never `0 min`). If map tiles fail, keep **List view** working and show a plain inline message + **`Try again`** button in Map view. | Preserve typed query and active filters across retries; announce errors politely (reserve `assertive` only for hard failures). |

---

- **Open tradeoff:** Placing the floating `Map view` pill after the list in DOM preserves 1:1 visual/DOM focus order and thumb reach, but means screen-reader users who specifically want the map must swipe to the end—if quick switching matters more than one-handed reach, move `List | Map` into a compact top segmented control right beneath the filters and leave the bottom edge completely empty.
- **Not yet verified:** Live keyboard navigation, VoiceOver/TalkBack swipe order, contrast over actual production map tiles, and physical 375–390px device testing (including iOS Safari dynamic toolbar resizing and `env(safe-area-inset-bottom)`) have not been run.
