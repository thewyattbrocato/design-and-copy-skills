# Density and precision

Load this when handling many markers, co-located points sharing identical coordinates, basemap visual hierarchy, approximate delivery or coverage trackers, static fallbacks, or handoffs to statistical mapping.

## Density ladder

| Approximate count / pattern | Default treatment | Notes |
| --- | --- | --- |
| Roughly 5 or fewer fixed places | Skip the interactive map; show semantic HTML address cards + native-app directions links | Optional lightweight static thumbnail only if visual context genuinely helps. |
| Roughly 6 to 25 well-spaced places | Individual interactive markers | Keep labels short; hide secondary labels if they collide. |
| Dense or overlapping across an area | Count-labeled clusters | Group nearby pins so counts stay readable at wide zooms. |
| Multiple items at identical coordinates | Grouped list/drawer or spiderfy at max zoom | Normal clustering cannot separate exact coordinate ties. |

## Marker clustering

- Display the exact count inside each cluster badge, scaling size and lightness modestly across broad density tiers so denser areas read clearly without loud rainbow palettes. Do not encode density with red versus green alone.
- Keep cluster numeral contrast strong (>= 4.5:1) against a solid fill with a crisp outer ring/halo separating the badge from basemap lines.
- Activating a cluster (click, tap, or keyboard) smoothly zooms to fit its bounding envelope (or jumps instantly under reduced motion) until individual markers emerge.
- Give clusters descriptive accessible names naming the count and zoom action, and keep their member pins out of the keyboard Tab order while collapsed.

## Separating co-located markers

Standard clustering stops working when distinct places share the exact same latitude and longitude (multiple units in one building, suites in a mall, stacked chargers in one garage): even at maximum zoom they sit on top of one another.

- **Grouped list or inline drawer (default for roughly 6–8+ co-located items, or multi-unit buildings):** Render one distinct count-badged marker at the coordinate (for example, `"6 units"`). Activating it opens a scrollable, keyboard-accessible list or focuses the grouped card stack in the sidebar so users can compare and sort every unit.
- **Spiderfy (for roughly 2–6 co-located items where spatial pick is quick):** On activation at max zoom, fan markers cleanly outward in a circle or spiral connected to the true coordinate by thin anchor legs so the real location stays unmistakable. Collapse the fan on `Escape`, outside click, or pan/zoom.

## Progressive zoom disclosure and quiet basemaps

- Treat the basemap as background canvas, not the subject. Mute land, water, minor roads, and park fills into calm low-contrast neutrals so interactive pins, the selected location, routes, and active badges carry the strongest ink.
- Suppress minor street names, competing third-party POIs, and non-essential icons at wide zoom levels; reveal local orientation landmarks (transit stops, major cross streets, neighborhoods) progressively as users zoom in.
- Keep marker labels and price/status pills bounded so they do not stack on top of neighboring pins; prioritize the selected marker above all others.

## Honest precision, freshness and trackers

Match the visual mark to the real accuracy of the underlying data:

- **Exact verified street address or dock:** A crisp pinpoint or anchored marker.
- **Approximate, batched, or intermittent location (for example, periodic courier pings, coarse IP/cell lookup, or privacy-masked listings):** Draw a shaded uncertainty zone, radius circle, or neighborhood area—never a sharp live dot implying exact street-level GPS. Visually distinguish the approximate zone from any exact destination marker.
- **Freshness timestamp:** Always print when the position was last updated (for example, `"Approximate area · updated 4 min ago"`). If updates pause beyond the expected interval, replace active language with an honest stale-data note rather than leaving a frozen marker looking live.
- **Arrival windows:** When routes are batched or multi-stop, display the honest estimated time window and remaining stops/stage progress instead of fabricating a single-minute countdown.
- **Standalone non-map summary:** Pair every tracker or service-area map with a complete plain-text summary (reference ID, current stage, ETA window, stops ahead, last-updated time, full destination address, drop-off instructions, and a clear support/contact link) so no user needs the map to check status.
- **Service-area and coverage boundaries:** State clearly when coverage is approximate (postal-code match) versus verified by exact street boundary, especially for addresses near an edge.
- **Distance and attribution:** Distinguish straight-line distance from routed travel distance or time, keep units consistent, and never show a travel duration without a routing calculation. When displaying live map tiles or public map data, keep required attribution readable and unobstructed.

## When a request is actually a statistical map

If the user is comparing a numerical measure across regions (percentages, rates per resident, totals by state, county, or district) for a report, article, or dashboard rather than helping someone locate a physical place:

- Decline interactive pin-locator chrome (marker clustering, `"Use my location"`, address sidebars, `"Search this area"`).
- Hand off the chart craft to `chart-design` if installed: use a static choropleth only for **rates** (never raw totals on uneven area sizes) with an equal-area or local projection, roughly 5 rounded classes, and a restrained lightness-led color-vision-safe ramp (no rainbow); pair with or prefer **sorted horizontal bars** when readers need exact ranks; flag small-population areas whose rates are noisy (counts beside rates, footnote, or subtle cue); and supply an accessible HTML table of the underlying values.
