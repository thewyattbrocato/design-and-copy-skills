---
name: interactive-maps-and-location-ux
description: >-
  Use when designing, building, reviewing or fixing an interactive map or location-finder interface, in any words - "build a store locator", "too many pins on the map", "make our map accessible", "map and list split view", "should we ask for geolocation on load", "search when panning the map", "show a delivery zone or tracker". Covers deciding whether a map earns its place, non-map accessible list parity, synchronized split views and mobile map-list switching, viewport versus radius versus direct lookup, clustering and co-located markers, cooperative scroll and single-pointer pan/zoom controls, permission-respecting location entry, and honest approximate precision. Not for statistical choropleth or data maps (chart-design), postal address form fields (form-design), data tables without a map (data-tables), general CSS breakpoints (responsive-layout), or cartographic tile styling and GIS back-end engineering.
---

# Interactive maps and location UX

An interactive map works when it makes spatial trade-offs faster to read without trapping anyone who cannot see, drag, pinch, or hover. The default draft does the opposite: it fires a browser geolocation prompt on load, dumps hundreds of overlapping dots onto an opaque canvas, hides hours and prices inside hover tooltips with no HTML list, refetches on every drag pixel, hijacks page scrolling, or embeds a heavy map for three static addresses.

## Do not produce

- An interactive pan-and-zoom map (with clustering, radius sliders, or split drawers) for roughly five or fewer fixed addresses, a footer address block, or a task where people only need a phone number, hours, or a link to native directions.
- A canvas-only map with no equivalent semantic HTML list or table containing every essential detail, or an `aria-label` on the map container treated as full accessibility.
- A geolocation prompt triggered automatically on page load, or a dead-end wall that blocks content when the visitor declines location access.
- Hover-only pin popovers with no click, tap, or keyboard route, or raw unlabeled `<div>` markers dumping dozens of stops (including off-screen or clustered pins) into the Tab order.
- Per-pixel refetching on drag that clears selection or shifts the list continuously, or an unguarded scroll-wheel zoom that traps users trying to scroll past an embedded map.
- Drag-only panning or pinch-only zooming with no visible single-pointer buttons, or undersized overlay buttons under the 24x24 CSS px floor.
- Exact street-level pins or invented minute-by-minute countdowns when data is approximate, batched, or delayed.
- Decorative 3D globes, forced tilt, or heavy chrome bolted onto a clean locator that already works.

## When to use

- Designing, building, auditing, or fixing interactive store, branch, clinic, charger, station, or property locators.
- Choosing between a map and a plain list, or between viewport search, radius search, and direct postal-code/address lookup.
- Designing synchronized map-and-list split views, mobile map-versus-list layouts, clustering, co-located marker separation, and search-on-pan behavior.
- Fixing map accessibility: non-map list parity, skip links, Tab order, marker semantics, popover focus return, live-region count announcements, and single-pointer pan/zoom controls.
- Designing location-permission flows, service-coverage views, and honest local delivery or courier trackers.

## When not to use

- Statistical or thematic maps comparing regional values (choropleths of rates, proportional symbols, projections, legends): `chart-design`, if installed. Name the handoff and do not build pin-locator chrome around a statistical chart.
- Street-address or postal-code input mechanics, autofill tokens, and form validation copy: `form-design`, if installed.
- Plain sortable/filterable tables with no map: `data-tables`. General page-grid and CSS breakpoint mechanics: `responsive-layout` and `layout-structure`. Non-map undo, modes, and selection: `interface-behavior`. Broad non-map pre-release sweeps: `ui-polish-pass`. Microcopy tone alone: `ux-microcopy`. Consent ethics beyond location priming: `fair-persuasion`. Scored critiques: `design-critique`. Animation curves: `ui-motion`. All if installed.
- Cartographic tile styling, custom map shaders, or GIS back-end indexing.
- A targeted fix (for example, keyboard Tab order or one contrast defect) needs only the matching decision and checks—do not redesign the rest of the screen.
- An existing locator that already follows these fundamentals should be praised plainly and left intact aside from its real gaps (at most one or two minor optional checks). Explicit user constraints, design systems, and platform conventions win over defaults.

## When facts are missing

Infer the user's task, device, approximate location count, and urgency from the brief, and state the assumption in one line. Never invent addresses, coordinates, wait times, load-time numbers, conversion rates, or accessibility claims. Use clearly labeled sample data in mockups and bracketed placeholders (`[hours]`, `[support phone]`) in specs. Do not claim a map is verified accessible without testing it with a live keyboard and screen reader; note that check as not run.

## Decisions, in order

Start at the decision the request touches.

1. **Confirm a map earns its place.** Default: use a clean, scannable HTML list or table (copyable address, hours, phone, practical notes, and a direct `"Open in Maps"` link to the native map app) when there are roughly five or fewer fixed locations, when users only need an assigned single match, or when place comparison is not the task. Change to an interactive map when relative proximity, neighborhood context, route geometry, or dense geographic trade-offs drive the decision. For a static or statistical map of regional rates, switch to `chart-design` (choropleth or sorted bars plus a data table) and drop locator controls.
2. **Guarantee non-map parity.** Treat the map canvas as an enhancement layered over complete semantic HTML. Put every decision-critical fact—name, street address, distance, hours, price or availability, key tags, and action links—inside a synchronized HTML list or table, plus a prominent skip/jump link before the map. On desktop and mobile, ensure the task completes from start to finish without touching the map. See [accessibility and controls](references/accessibility-and-controls.md).
3. **Enter location with consent and fallback.** Default: lead with a manual postal-code, city, or neighborhood input paired with an explicit opt-in `"Use my location"` button and one short line explaining what it unlocks. Never call geolocation on page load. If the user declines, keep manual search open and usable; never nag on repeat visits, and if they tap the button again after denying, show a calm inline note explaining location is off, move focus to manual search, and note how to re-enable it in browser settings.
4. **Match the search model to the job.** Pick one primary lookup model—**viewport-bound refresh** (`"Search this area"`) for exploring neighborhoods and spatial trade-offs, **distance-sorted / expanding-radius lookup** around a point for urgent closest-open tasks, or **direct address/postal-code lookup** (no viewport browsing) for assigned zones, eligibility checks, or a single nearest depot. See [search, sync and mobile](references/search-sync-and-mobile.md).
5. **Pair map and list cleanly on desktop and phones.** Default on desktop/tablet: a synchronized split view with the scrollable list beside a muted map (roughly 35–45% list to 55–65% map as a starting point). Sync hover, focus, and active selection bidirectionally using a cue beyond color (outline, label, badge, or scale) without hijacking scroll or dropping selection on minor pans. Default on phones: never stack a squat map permanently over a single cramped card; use a full-height **List / Map toggle** (defaulting to List when people compare attributes such as wait times, hours, or prices) with a sticky/floating switch and generous bottom safe-area clearance so nothing covers the final card's button.
6. **Manage density, overlaps and visual noise.** Aggregate dense markers into count-labeled clusters that expand to bounds on activation. Whenever distinct items share the exact same coordinates (multi-unit buildings, malls, stacked bays), separate them at maximum zoom via a **spiderfy** or a **grouped list/drawer** so no item stays buried underneath another. Trim basemap clutter and keep roads, land, and water quiet so pins, cluster counts, active states, and floating controls hold crisp contrast. See [density and precision](references/density-and-precision.md).
7. **Keep gestures, updates and keyboard access safe.** Default: reveal an explicit `"Search this area"` button on a solid, high-contrast surface after the user pans or zooms, rather than refetching on every pixel. On scrollable pages, enable cooperative scroll/zoom (modifier plus scroll, or click to activate; two-finger pan on touch) so the map never traps page scroll. Provide visible single-pointer zoom (`+` / `-`) and directional pan buttons alongside keyboard arrow panning (keyboard alone does not replace a single-pointer drag alternative), sized to at least 24x24 CSS px minimum (roughly 36–44 px recommended for touch). Keep off-screen and clustered pins out of the Tab order, render interactive markers as native `<button>` elements with descriptive accessible names, move focus into opened popovers with `Escape` and close-button return, and announce filter or viewport count changes through a pre-mounted polite live region (`aria-live="polite"` / `role="status"`).
8. **Show precision, freshness and empty states honestly.** Use an exact pinpoint only for verified street-level coordinates. When position is batched, intermittent, or approximate, draw a shaded uncertainty zone or radius, label it approximate, print the freshness timestamp, and state arrival as an honest time window plus stop/stage progress—paired with a standalone non-map status summary containing every order or service detail. For zero results, state what matched nothing (area and active filters) and offer one-step recovery (expand area, clear filters, or show the nearest match outside bounds).

## Judgment calls

- **Map versus list.** Default: list when count is roughly five or fewer or comparison is non-spatial. Change to a map (optionally a small static image or native-app link first) only when geometry or neighborhood context helps choose.
- **Explicit refresh versus auto-search on drag.** Default: explicit `"Search this area"` button after panning. Change to debounced auto-search (roughly 300–500 ms after movement settles, as a starting point) only for rapid exploratory browsing, and always preserve the open selection, show subtle loading feedback, and discard stale responses.
- **Mobile toggle versus detented bottom sheet.** Default: full-height List / Map toggle with List first for scanning attributes and straightforward screen-reader order. Change to a detented bottom sheet (collapsed peek, half, expanded) only when users constantly cross-reference map position and cards and the team can test swipe-vs-scroll behavior on real phones.
- **Spiderfy versus grouped list for exact overlaps.** Default: grouped list/drawer showing count and sortable rows when roughly more than 6–8 items share a coordinate (apartments, large hubs). Change to spiderfying with thin anchor legs for a handful (roughly 2–6) of co-located items where spatial fan-out is faster to pick.
- **Already-working locator.** Default: confirm what already works up front, fix only the specific defects, and decline to add flashy features to make it look less "basic".

## Output

- Lead with what was asked: a self-contained HTML screen for a build (with realistic sample data and every key element visible without clipping at 1280x800), a harm-ranked critique opening with what works (blockers before jitter/polish), or a crisp, committed recommendation for a choice or layout task.
- Honor every stated length, word, sentence, or item cap. In a targeted polish, touch only the flagged defects and keep the rest untouched.
- End with at most two one-line notes (for example, one open tradeoff and that live screen-reader or device testing was not run).

## Quick checks

- Does a map genuinely beat a plain HTML list or a statistical chart here?
- Is every essential detail available in a synchronized semantic HTML list or table reachable without touching the map?
- Is manual location entry shown first, with `"Use my location"` opt-in, a brief reason, and a clean denial fallback?
- Are dense pins clustered and exact co-located pins separated so nothing is buried?
- Are floating controls and markers high-contrast over a quiet basemap, with single-pointer zoom/pan buttons (>= 24x24 CSS px; ~44 px for touch) and cooperative scroll on scrollable pages?
- Are off-screen/clustered pins excluded from Tab order, markers built as descriptive `<button>`s, popovers returning focus on `Escape`, and result-count updates announced via a polite live region?
- Does the UI stay honest about approximate positions, freshness timestamps, time windows, and empty states—without bloating an already solid design?

## References

- [accessibility-and-controls.md](references/accessibility-and-controls.md): load when fixing or specifying non-map parity, skip links, Tab order, marker semantics, popover focus return, live regions, single-pointer pan/zoom, target sizes, contrast, or reduced motion.
- [search-sync-and-mobile.md](references/search-sync-and-mobile.md): load when choosing viewport versus radius versus direct lookup, handling geolocation permissions and denials, synchronizing map and list, configuring cooperative scroll, or designing mobile toggles and zero-result recovery.
- [density-and-precision.md](references/density-and-precision.md): load when planning clustering, separating co-located markers, quieting basemaps, designing approximate courier or coverage trackers, or handing off statistical maps to `chart-design`.
