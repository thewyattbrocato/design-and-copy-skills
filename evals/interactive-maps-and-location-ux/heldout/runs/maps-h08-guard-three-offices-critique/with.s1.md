**Do not approve this proposal.** Your existing three-card address list already matches both your location count and what clients actually come to do; replacing it with an enterprise store-locator pattern adds friction, accessibility risk, and maintenance cost without solving a real user problem.

*Assumption: clients visit this page on both phones and desktops to pick or navigate to one of three known city offices (Downtown, Northbrook, Westgate), not to browse regional eligibility or compare dozens of neighborhoods.*

## What Already Works

Keeping Downtown, Northbrook, and Westgate side by side as plain HTML address cards lets every visitor see all three offices at once, copy a phone number or address directly, read the parking-garage note without opening a popup, and tap into their phone's native map app. It should be refined where needed, not replaced.

## Critique (Ranked by Harm)

1. **Blocker — Full-bleed interactive map replacing the HTML list:** With roughly five or fewer fixed locations—and a task focused on phone numbers, hours, parking notes, and native directions—an interactive pan-and-zoom map does not earn its place. Replacing scannable HTML cards with a map canvas hides text that visitors need to select, copy, or read with a screen reader, slows completion for people who already know which office they want, and creates a heavy accessibility surface (requiring full HTML list parity, skip links, controlled Tab order, visible single-pointer pan/zoom controls, `Escape` focus return, polite live regions, and high-contrast overlays) plus ongoing tile/API maintenance and failure states.
2. **Blocker — Automatic geolocation prompt on page load:** Never request browser location automatically on load. Triggering an irreversible permission prompt before a user asks for it catches visitors off guard—especially on a firm's contact page where trust matters—and leads many people to decline it, leaving location blocked in browser settings. Even on sites that need geolocation, it must wait for an explicit opt-in button paired with a one-line reason and a calm manual fallback that never nags on repeat visits or blocks page content.
3. **High — Synchronized split-pane drawer:** A split view (typically ~35–45% list beside ~55–65% map) exists to cross-reference dozens of competing results. With three offices, it squeezes your cards into a cramped scrollable pane, introduces nested-scroll risk, and degrades poorly on phones (either pinning a squat map over one squeezed card or adding a toggle/drawer step between the visitor and a phone number).
4. **High — Radius slider (wrong lookup model):** Point-and-radius filtering helps urgent "closest open" searches across many branches. Applied to three fixed offices in one city, a slider forces unnecessary effort to narrow down something visitors can compare in one glance, can create confusing empty states, and treats straight-line distance as equivalent to real city driving and parking access.
5. **Medium — `"Search this area"` button:** Viewport-bound refresh is for open neighborhood exploration across dense listings. Here nothing exists outside the three offices—panning slightly off-center just produces a pointless empty state and forces users to zoom back to recover content that should always stay visible.
6. **Low (Pure Bloat) — Marker clustering:** Clustering is for dense, overlapping datasets (roughly beyond 25+ locations, or tight local clusters) where individual pins collide. Three city offices cannot meaningfully benefit from clustering—and if two offices ever shared one street address, standard clustering would fail to separate them anyway.
7. **Missing Safeguards (Agency Gap):** The proposal also leaves unaddressed the fundamentals required whenever a map *is* built: non-map HTML parity, cooperative scroll/zoom so embedded maps do not trap page scrolling, single-pointer zoom/pan buttons (at least 24×24 CSS px; ~36–44 px recommended for touch), opaque high-contrast floating controls, native `<button>` markers, `prefers-reduced-motion` handling, and graceful tile/network failure fallback.

## What to Ship Instead

Keep and polish your **three semantic HTML address cards**—one each for **Downtown**, **Northbrook**, and **Westgate**—visible simultaneously with no map wall, drawer, slider, clustering, or geolocation prompt:

- **Header & quick layout:** A clear heading with all three cards arranged in a clean responsive row on desktop and stacked vertically on mobile, keeping copyable text selectable everywhere.
- **Per-card fields (all visible upfront—nothing hidden in tooltips or popovers):**
  - Office name (semantic heading, e.g., `<h2>` or `<h3>`)
  - Full street address in selectable HTML text (`[street address]`) paired with a direct **`"Get directions"` / `"Open in Maps"`** link that launches the visitor's native map app
  - Click-to-call **`tel:`** phone link (`[phone]`)—plus a compact, keyboard-accessible **`"Copy"`** button next to the phone number or address if desktop clients copy frequently, with a subtle confirmation state
  - Office hours (`[hours]`) formatted cleanly for fast scanning
  - **Parking-garage note** (`[parking-garage note]`) directly below the address and hours so drivers never miss it
- **Interaction & target hygiene:** Generous tap targets (aim for ~44×44 CSS px on phone links, copy buttons, and `"Get directions"` links), crisp visible keyboard focus rings, and strong text contrast.
- **Optional orientation visual (only if clients ask "which part of town?"):** Add a lightweight, static, labeled city-overview image showing the three neighborhoods relative to each other—with descriptive `alt` text and never replacing the HTML cards—or a small static thumbnail link per card that opens native directions. Do not embed a live pan-and-zoom map canvas unless testing shows clients genuinely struggle without one.
- **When to revisit this decision:** Only build a synchronized map locator (starting with manual city/postal lookup, opt-in `"Use my location"`, a full HTML list alongside the map, cooperative scroll, and accessible single-pointer controls) if Marigold grows past roughly five to six offices or introduces territory/eligibility lookup.

---

- *Open tradeoff:* If your Downtown and Northbrook offices sit near confusing one-way streets or garage entrances, spend a small fraction of the agency budget on crisp static garage-entrance thumbnails and plain-language entry directions inside each card rather than an interactive map.
- *Testing note:* Neither the agency's proposal nor the recommended card updates have been tested live with keyboard navigation, screen readers, or real mobile devices.
