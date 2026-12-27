Below is a polished, implementation-ready UX specification for Cedarwood Bike Share’s station finder (36 docks). It keeps every sound decision already in the draft, fixes both known rough spots, and closes the interaction, mobile, live-data, and accessibility gaps that usually make a station finder feel rough or unfinished.

---

### What Changed (Executive Summary)

* **Kept intentionally:** Synchronized split view, muted basemap, manual-first search with optional geolocation, explicit `'Search this area'` control (no drag auto-fetch), cooperative scroll zoom, clustering with max-zoom separation, semantic `<button>` markers, skip link, and mobile List/Map toggle. *(No 3D maps, auto-location prompts, translucent pills, or heavy GIS chrome.)*
* **Fixed Rough Spot #1 (`'Search this area'` contrast):** Replaced the translucent white pill with light gray text (`2.4:1`) with an **opaque solid pill** (`#1E4D3B` fill / `#FFFFFF` text, ~`9.6:1`) framed with a crisp light outer keyline and shadow so it holds contrast over roads, parks, and water alike.
* **Fixed Rough Spot #2 (Blocked geolocation):** Added a full geolocation state machine using `Permissions API` pre-check + `onchange` listener + `PERMISSION_DENIED` error fallback so blocked users get immediate, persistent inline recovery instructions instead of a silent failed prompt.
* **Closed hidden polish gaps:**
  * Upgraded `32×32px` zoom/pan buttons to meet touch ergonomics (`44×44px` hit areas on touch) while retaining them as WCAG 2.2 SC 2.5.7 non-drag alternatives.
  * Defined the exact list/map sync contract, mobile selected-dock preview card, and `'Search this area'` lifecycle.
  * Added lightweight, bike-share-specific filters (`All`, `Bikes`, `E-bikes`, `Open docks`), classic-vs-e-bike count disambiguation, freshness/offline states, and smart empty states (*"nearest e-bike is X mi away"*).
  * Hardened mobile viewport handling (`100dvh`, safe-area insets, virtual keyboard clearance, gesture boundaries) and specified exact screen-reader/Tab-order mechanics.

---

### Cedarwood Bike Share — Station Finder UX Spec (v2)

#### 1. Layout & Responsive Architecture

| Viewport | Structure | Key Rules |
| :--- | :--- | :--- |
| **Desktop (`>= 1024px`)** | Synchronized split view: searchable HTML list left (`400px` clamped `360–440px`), muted interactive map right (`1fr`). | Container height locked to `calc(100dvh - var(--header-height))` to prevent awkward double page scrollbars. Search + filter strip stays sticky at the top of the list column; only the card list scrolls. |
| **Compact / Mobile (`< 1024px`, incl. `320px` & 200% zoom)** | Full-height single pane with a **List / Map** toggle and pinned search bar at the top. | Use `100dvh` (not `100vh`) plus `env(safe-area-inset-*)` so mobile browser bars and home indicators never clip controls. Keep pinned top chrome compact so at least `~65%` of the viewport stays open for results or map tiles. |

* **State preservation on mobile toggle:** Switching between `List` and `Map` preserves search query, active filters, origin/location sort, selected dock, and list scroll position.
* **Mobile selected-dock card:** Tapping a pin in `Map` view reveals a compact, single-dock preview card above the bottom toggle (station name, live counts, cross streets, distance, `Directions`, and close `×`). Dismisses on close button, map background tap, or `Esc`.
* **Virtual keyboard behavior:** Give search `inputmode="search"` and `enterkeyhint="search"`. Hide or tuck the floating `List / Map` toggle behind the soft keyboard so it never obscures suggestions or floats mid-screen.
* **Map gesture isolation:** Apply **cooperative scroll zoom** on desktop/embedded contexts (requiring `Ctrl`/`⌘` + scroll to zoom and showing a brief subtle hint). On the dedicated full-height mobile `Map` view, allow natural 1-finger pan and 2-finger pinch zoom with `overscroll-behavior: contain` to avoid accidental pull-to-refresh.

---

#### 2. Search, Filters & Origin Sorting

##### Manual Search & Autocomplete
* **Visible label** (never placeholder-only): `Search neighborhood, address, or dock` (placeholder: `e.g., Midtown or 410 Oak Ave`).
* **Unified instant search:** Matches Cedarwood’s 36 dock names/cross streets and neighborhoods instantaneously on the client; appends geocoded address results below under separate `Docks` and `Places` groups when available.
* **Semantics:** `role="combobox"`, `aria-expanded`, `aria-controls`, Arrow Up/Down navigation, `Enter` to select/submit, `Esc` to close dropdown.
* **Clear control:** Inline `×` button (`aria-label="Clear search"`) shown whenever the field has text. Clearing resets text search without silently wiping an active location sort.
* **Active origin indicator:** When sorted from an address or GPS fix, display a quiet removable origin strip: `Near 410 Oak Ave · sorted by distance` + `Clear`. (Do **not** imply routed walking distance if computing straight-line distance: show `0.3 mi away`, or `450 ft away` under `0.15 mi`, and leave routed distance to `Directions`.)

##### Lightweight Availability Filters (Right-Sized for 36 Docks)
Place a single compact, horizontally scrollable row of toggle chips beneath the search bar (never a hidden multi-select modal):
* `All (36)` (default) · `Classic bikes` · `E-bikes` · `Open docks`
* Default sort order: **Distance** when an origin (address or location) is active; **Alphabetical** (or **Most available** when a filter chip is active) otherwise. Display the active sort rule plainly in the count strip (e.g., `12 docks · Sorted by distance`).

##### `'Use my location'` Privacy & Permission State Machine
Appears beside the manual input with persistent helper copy: **`Only used to sort docks by distance.`** Never auto-prompt on page load. Perform distance sorting client-side over the 36 docks so coordinates never need to leave the device.

| State | Detection | UI & Control Behavior | Inline Message / Live Announcement |
| :--- | :--- | :--- | :--- |
| **`prompt` (default)** | Permissions API `'prompt'` or unsupported pre-check | Button: `Use my location` | Helper stays `Only used to sort docks by distance.` |
| **`loading`** | Request in flight | Button shows spinner + `Locating…` (`aria-busy="true"`). Manual input stays enabled and interactive. | Polite announcement: `Finding your location…` |
| **`granted` (active)** | Success callback | Button updates to active state (`Using your location` / `Clear`). Smoothly centers map on nearest docks unless user already picked a dock. | `Near your location · sorted by distance` (polite: `Sorted 36 docks by distance from your location.`). Note `approximate` if accuracy > `250 m`. |
| **`denied` (previously blocked or newly rejected)** | Pre-check `permissions.query({ name: 'geolocation' })` returns `'denied'` **before** calling `getCurrentPosition()`; **fallback** catches `GeolocationPositionError.code === 1` where Permissions API is absent/inconsistent | **Never re-call `getCurrentPosition()` silently while `'denied'`.** Label updates to `Location blocked` (still clickable to bring attention to guidance, never silently dead). Subscribe to `permissionStatus.onchange` to recover automatically if the user re-enables access in settings. | Persistent inline notice (never a disappearing toast), linked via `aria-describedby` and announced politely: *“Location access is blocked in your browser. Allow location for this site in your browser settings (lock/site info icon in the address bar) to sort from where you are, or enter a neighborhood or address above.”* Optional `<details>` link: `How to allow location` (short steps for Chrome, Safari, Firefox, iOS/Android). |
| **`unavailable` / `timeout`** | Error code `2` or `3` | Return button to `Use my location` so user can retry. Never blame permissions. | *“Couldn’t find your location right now. Try again or enter a neighborhood or address above.”* |
| **`unsupported` / non-HTTPS** | Missing `navigator.geolocation` or insecure context | Hide or disable button cleanly; keep full-width manual input. | No error noise; manual search works normally. |

---

#### 3. Synchronized List–Map Contract & Live Data

##### Station Card Anatomy (Left List & Mobile Preview)
Eliminate ambiguity between classic bikes and total bikes: **never** label e-bikes separately from an ambiguous `"bikes"` total.

```text
Elm & 3rd Plaza                                       0.2 mi away
Elm St & 3rd Ave
[● 4 classic]  [⚡ 2 e-bikes]  [○ 5 open]               Directions ↗
```
*(Use `tabular-nums` on counts and distances so columns never jitter on refresh. Separate full-card select hit area from the `Directions` link hit area.)*

* **Row states:** Selected (subtle tint + `2px` left accent bar + `aria-current="true"`), hovered (soft surface shift), zero availability (muted label `0 classic` / `Full · 0 open` — never rely on color alone), stale/offline (`Status unavailable` — **never** render `0` when telemetry is missing!).
* **`Directions` link:** Visually `Directions`, accessible name `Directions to Elm & 3rd Plaza`. Uses coordinates + walking mode for pickup (with clear external-link cue and `rel="noopener noreferrer"` when opening in a new tab).

##### Exact Synchronization Rules
* **Hover / keyboard focus (subtle, non-disruptive):** Hovering or focusing a list row highlights its map pin (or softly rings the parent cluster if currently clustered) without moving the map. Hovering a pin subtly highlights its list row **without auto-scrolling the list** away from the user’s cursor.
* **Select / click (explicit, bidirectional):**
  * Clicking a **list row** selects the dock, expands its cluster if hidden, and pans gently to bring the pin into view **only if** off-screen or tucked under floating controls.
  * Clicking a **map pin** selects the dock, opens its compact detail state (anchor popover on desktop optional; bottom card on mobile), and smoothly scrolls the matching list row into view on desktop.
  * **Clearing selection:** `Esc` or clicking blank map background deselects without wiping filters/search; keyboard focus returns cleanly to the triggering marker or card.
* **`'Search this area'` lifecycle (no mid-drag flicker):**
  * **Only user-initiated pan/zoom** reveals the floating `'Search this area'` button. Programmatic moves (`Use my location`, cluster expansion, selecting a card, reset) **never** trigger it.
  * While panned before clicking, the list stays anchored to the previous committed area and shows a quiet note above the rows: `Map moved — select "Search this area" to update.`
  * Clicking `'Search this area'` commits the new bounds, refreshes dock availability, hides the button, updates the list, and politely announces the new count (`Showing 12 docks in this area.`).
* **Live data freshness & degraded states:**
  * One calm status line in the list header: `Updated just now` / `Updated 2 min ago` + subtle manual `Refresh` button.
  * Poll silently every `45–60s` only while `document.visibilityState === 'visible'`. Update counts **in place** without re-sorting rows under the user or spamming the live region.
  * **Loading:** Show card skeletons matching final row height (zero layout shift).
  * **Per-dock stale telemetry:** If a dock hasn’t reported in > 10 minutes, show `Last updated 14m ago` on that row; if offline/maintenance, show `Status unavailable` or `Temporarily closed`.
  * **Map tile failure:** List remains 100% functional; map area displays a quiet fallback (`Map unavailable right now — the station list is still up to date.`) with a `Retry` button.

---

#### 4. Map, Pins, Clustering & On-Screen Controls

* **Muted cartography:** Desaturated roads, soft parks/water, low-contrast labels, and subtle bike-lane emphasis so Cedarwood’s 36 pins are unmistakably the focal point.
* **Pin visual grammar (never color alone):**
  * **Available dock:** Solid `#1E4D3B` pill/pin displaying available count for the active intent (e.g., total available bikes, or e-bikes when filtered to `E-bikes`, or open docks when filtered to `Open docks`), white text, thin crisp white border so overlapping pins separate cleanly.
  * **Zero matching availability:** Solid white fill, dashed/muted `#6B7280` border, dark `0` label — visually distinct from active docks even in grayscale.
  * **Offline / closed:** Muted gray marker with slash/wrench icon (`aria-label` states `status unavailable` or `temporarily closed`).
  * **Selected dock:** Scaled `1.15×`, inverted/thick focus-safe ring, raised `z-index`, grounded shadow.
  * **Cluster badge:** Rounded pill displaying count (e.g., `8 docks` or `8` with `"8 docks"` accessible name, slightly heavier structural ring than single pins). Clicking zooms to cluster bounds and announces `Expanded cluster: 8 docks now visible.`
* **Same-plaza separation at max zoom:** Docks sharing identical/near-identical plaza coordinates **spiderfy** along evenly spaced radial anchors with thin hairline connector legs to the plaza origin. Spiderfied buttons maintain non-overlapping hit targets, stay in logical Tab order, and collapse cleanly on zoom-out or `Esc`.
* **Zoom & 4 directional pan buttons (upgraded from `32×32px`):**
  * Keep all 6 buttons to satisfy WCAG 2.2 **SC 2.5.7 Dragging Movements** (single-pointer alternative to dragging/pinching).
  * **Hit targets:** **`44×44px`** on touch devices (`@media (pointer: coarse)`) and **`40×40px` minimum** on fine-pointer desktop (or `44×44px` uniformly; recommended), with crisp `4–6px` visual gap or crisp divider lines and opaque `#FFFFFF` surfaces.
  * **Accessible names (north-up map):** `Zoom in`, `Zoom out`, `Pan north`, `Pan south`, `Pan east`, `Pan west`. Use `aria-disabled="true"` (rather than dropping focus) at `minZoom`/`maxZoom`.
  * **Keyboard pan/zoom:** When the map canvas itself has focus, `+`/`-` zoom and Arrow keys pan; never hijack keys while typing in the search box.
  * **Placement:** Bottom-right rail (desktop) or compact right-side stack clear of the pinned search bar, `'Search this area'` pill, bottom preview card, `List/Map` toggle, and provider attribution. Keep map attribution opaque/readable (`>= 4.5:1`) and never occluded.

---

#### 5. Visual Polish & Contrast Tokens

*(Proposed defaults — verify final hex values against live basemap tiles and Cedarwood brand guidelines.)*

| Element | Surface / Fill | Foreground / Text | Border / Halo | Approx. Contrast |
| :--- | :--- | :--- | :--- | :--- |
| **`'Search this area'` pill** *(Rough Spot #1 fix)* | Solid `#1E4D3B` (opaque; no translucency) | `#FFFFFF` (600 weight, `14px`) | `1px solid #FFFFFF` outer keyline + subtle elevation shadow | **~9.6:1** text; keyline clears white roads & dark parks |
| **Alternative light pill** *(if brand prefers)* | Solid `#FFFFFF` | `#18221E` (600 weight) | `1px solid #6B7280` + subtle shadow | **~16.3:1** text; **~4.0:1** border vs `#E8EAE6` road |
| **Primary list text** | `#FFFFFF` | `#18221E` | — | **~16.3:1** |
| **Secondary text (cross streets, updated)** | `#FFFFFF` | `#4B5563` | — | **~7.6:1** |
| **Selected card surface** | `#F2F6F4` | `#1E4D3B` / `#18221E` | `2px` left bar `#1E4D3B` | **~8.8:1** |
| **Zoom / pan buttons** | Solid `#FFFFFF` | `#18221E` icon | `1px solid #6B7280` + shadow | **~16.3:1** icon; **~4.0:1** border vs `#E8EAE6` road |
| **Blocked / warning inline text** | `#FFFFFF` | `#9A3412` | `1px` subtle left rule | **~7.3:1** |
| **Map focus ring (`:focus-visible`)** | — | — | **Two-layer ring:** `2px #FFFFFF` inner + `2px #14261E` outer | Always visible on light roads and dark parks |

* **`'Search this area'` states:** Default (`#1E4D3B`), hover (darker shade + slight shadow lift), pressed (slight scale/inset), keyboard focus (two-layer focus ring), loading (`Searching…` with inline spinner, `aria-busy="true"`, preserves width to avoid layout shift).
* **Motion:** Restrained `150–250ms` ease-out transitions for selection, mobile preview card, and hover states. Respect `prefers-reduced-motion: reduce` by snapping map bounds, cluster expansions, and list scrolling immediately without fly-to animations.

---

#### 6. Accessibility & Semantic Contract

* **DOM order & skip links:** On desktop, order the DOM **Search & filters → Station list → Interactive map** so keyboard users naturally reach the list first. Retain a visually-hidden-until-focused **`Skip to station list`** link immediately before the map container (and add **`Skip past map`** after the map controls if page content follows below).
* **Marker button labels (concise template):**
  * Active: `Elm & 3rd Plaza, 4 classic bikes, 2 e-bikes, 5 open docks` *(append `, 0.2 miles away` when origin is active; reflect active state with `aria-pressed="true"`).*
  * Offline: `Elm & 3rd Plaza, status unavailable`
  * Cluster: `8 docks clustered near Downtown, activate to zoom in`
* **Tab-order exclusion:** Off-screen pins and pins absorbed inside a cluster must be removed from the DOM **or** given `tabindex="-1"` + `aria-hidden="true"` / `inert` so Tabbing never jumps to invisible markers. When a cluster expands via keyboard, move focus to the first newly exposed dock (or the map region summary) rather than leaving focus stranded on a vanished cluster button.
* **Polite live region (`role="status" aria-live="polite" aria-atomic="true"`):**
  * Debounce text-search updates by `400–600ms`.
  * **Announce:** updated filtered counts (`Showing 8 of 36 docks.`), `'Search this area'` commits, location-sort activation/denial, cluster expansions, manual refresh completion, and empty states.
  * **Do not announce:** hover states, map drag pixels, or silent background polls.

---

#### 7. Microcopy Deck & Empty States

| Scenario | Copy |
| :--- | :--- |
| Search label / placeholder | `Search neighborhood, address, or dock` / `e.g., Midtown or 410 Oak Ave` |
| Location helper | `Only used to sort docks by distance.` |
| Location blocked (inline) | `Location access is blocked in your browser. Allow location for this site in your browser settings to sort from where you are, or enter a neighborhood or address above.` |
| Location unavailable / timeout | `Couldn’t find your location right now. Try again or enter a neighborhood or address above.` |
| Map moved (list strip) | `Map moved — select “Search this area” to update results.` |
| No search match | `No docks match “[query]”. Try a cross street or neighborhood.` + **`Clear search`** |
| No docks in panned area | `No docks in this map area.` + **`Show all 36 docks`** |
| Filter empty (e.g., E-bikes) | `No e-bikes available in this area right now. Nearest e-bike: [Station Name] ([0.6 mi] away).` + **`Show that dock`** · **`Clear filter`** |
| Map tile failure | `Map unavailable right now — the station list is still up to date.` + **`Retry`** |
| Live count announcement | `Showing [X] of 36 docks.` *(append `Sorted by distance.` when origin is active)* |

---

#### 8. Acceptance Criteria (QA Sign-Off Checklist)

- [ ] `'Search this area'` pill measures `>= 4.5:1` text contrast (target `~9.6:1`) and `>= 3:1` boundary separation over white streets, gray highways, green parks, and water in default, hover, focus, and loading states.
- [ ] Blocking geolocation in browser settings and tapping `Use my location` does **not** silently call `getCurrentPosition()` again (when Permissions API reports `'denied'`), immediately shows persistent inline recovery copy, leaves manual search fully usable, and auto-recovers if permission is switched to Allowed.
- [ ] Error codes `PERMISSION_DENIED` (without Permissions API), `POSITION_UNAVAILABLE`, and `TIMEOUT` each render distinct, accurate inline messages.
- [ ] All zoom and directional pan buttons have `>= 44×44px` hit areas on touch (`>= 40×40px` desktop), valid accessible names, `aria-disabled` at zoom limits, and two-layer visible focus rings.
- [ ] Clicking a cluster zooms to bounds and cleanly transfers keyboard focus; same-plaza docks spiderfy cleanly at max zoom with non-overlapping hit targets.
- [ ] Off-screen and clustered markers are unreachable via `Tab`; `Skip to station list` is visible on focus and lands inside the list.
- [ ] Live list never flickers during drag/pan; `'Search this area'` appears only on user-initiated map moves, never on programmatic pans.
- [ ] Counts distinguish classic bikes vs. e-bikes vs. open docks consistently, use `tabular-nums`, show `Status unavailable` (never `0`) on missing telemetry, and update silently in place on background poll.
- [ ] Mobile toggle preserves search, filters, selection, and scroll position; `100dvh` + safe-area insets prevent clipping on iOS Safari and Android Chrome; soft keyboard never traps the toggle; tapping a pin opens the dismissible bottom preview card.
- [ ] Desktop split view, `320px` width, and `200%` zoom show zero horizontal overflow, zero clipped text, and unobstructed map attribution; `prefers-reduced-motion` suppresses fly-to and scroll animations.
