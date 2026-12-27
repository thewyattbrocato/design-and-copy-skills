**No—decline the agency’s proposal.** Keep your existing three-card address list as the primary experience and make a few small usability upgrades to it instead.

*Assumption: clients visit this page on desktop or mobile for quick, non-urgent contact, hours, parking, or directions across three fixed offices in one city.*

### What already works (keep this)

Your current three-card list already matches the job:

- **All four client tasks work in one glance:** copy a phone number, check hours, read the parking-garage note, and tap an address for directions—with no panning, zooming, or extra taps.
- **No permission friction or scroll traps:** visitors reach what they need immediately in standard scrollable HTML.
- **Baseline accessibility by default:** semantic HTML cards work natively with keyboards, screen readers, zoom, and copy/paste without custom map focus management.

The only valid kernel in the agency’s pitch is helping unfamiliar clients orient themselves across Downtown, Northbrook, and Westgate—and you can solve that without replacing the cards or shipping locator chrome.

### Harm-ranked critique of the proposal

1. **Blocker — Automatic geolocation prompt on page load.** Firing the browser’s permission dialog before a visitor asks for it interrupts the person who just wanted a phone number or parking note, feels intrusive for an accounting firm, and gives no reason before an irreversible prompt. Location should only ever be requested after an explicit opt-in `"Use my location"` click paired with a short reason and a clean manual fallback.
2. **Blocker — Replacing the three-card list with a full-bleed map canvas.** Moving phone numbers, hours, and parking notes out of plain HTML cards into a map-first drawer breaks the primary reading and copying tasks. Putting an `aria-label` on a map container does not make pins or details readable to screen readers, and a full-bleed embedded map invites scroll-wheel/touch traps on desktop and cramped viewport fights on phones unless you build and maintain cooperative scroll, skip links, focus-return popovers, polite live regions, and single-pointer zoom/pan controls (`+`/`-` and directional buttons at least 24×24 CSS px, ~36–44 px on touch).
3. **Core mismatch — Full-bleed interactive locator for three static addresses.** An interactive pan-and-zoom map earns its place when spatial trade-offs, route geometry, or more than roughly five locations drive a decision. For three fixed offices in one city, it adds third-party tile/SDK weight, ongoing maintenance, licensing risk, and extra interaction steps to answer questions clients already solve faster by reading three cards.
4. **Misfit — `"Search this area"` button.** Viewport-bound refresh is for open exploration across many neighborhoods or irregular areas. With three offices in one city, panning slightly off-center creates confusing false empty states when Marigold only has three places to show.
5. **Misfit — Radius slider.** Distance-radius filtering solves urgent "closest open right now" lookups across dense networks. Over three static offices, it mostly manufactures unnecessary filtering and accidental zero-result states.
6. **Redundant — Marker clustering.** Clustering prevents dozens or hundreds of nearby pins from overlapping at wide zooms. Clustering three offices hides them instead of making them legible. (And if two suites ever shared one exact street address, clustering still could not separate them—you would use a grouped list or spiderfy at max zoom, not clusters.)
7. **Unnecessary complexity — Synchronized split-pane drawer.** Bidirectional hover/focus/selection sync, scroll-pane containment, and mobile toggle or bottom-sheet handling exist to bridge a large list and a dense map. Three cards fit side by side on desktop and stack cleanly on mobile without drawer chrome.

### What to ship instead

Keep the **semantic HTML three-card layout** (three-column grid on desktop, single-column stack on mobile; `<section>` with a `<ul>` of three `<li>` cards). Drop the interactive map widget, geolocation, search bar, radius slider, `"Search this area"`, and split drawer.

**Each card (same order on all three):**

- **Office heading:** `Downtown` / `Northbrook` / `Westgate`
- **Short orientation cue:** `[neighborhood or major cross-street]` — gives unfamiliar clients quick city context without a live map
- **Full street address (`<address>`):** `[street address]`, `[city, state postal code]` — selectable plain text, paired with a direct **`"Open in Maps"`** link that launches the visitor’s native map app
- **Phone (`tel:` link):** `[phone]` — tap-to-call on mobile, selectable on desktop (an optional inline `"Copy"` button with quiet `"Copied"` feedback is helpful if desktop clients copy numbers often)
- **Hours:** `[regular hours]` plus `[seasonal / tax-season hours note, if applicable]`
- **Parking note (always visible on the card):** `[parking-garage note, entrance street, validation details]` — never hidden inside a hover tooltip or drawer

**Optional lightweight upgrade (only if partners want visual orientation):**

- Place **one small static overview map image** *below* the three cards (or as a quiet footer thumbnail inside the same section), showing all three labeled pins with no pan/zoom, no JS SDK, and no floating controls. Write descriptive `alt` text naming all three offices and neighborhoods, and keep contrast strong against a muted basemap.

**When to revisit an interactive locator:**

Only if Marigold grows past roughly five offices, expands to multiple metros, or adds filterable availability/services where spatial trade-offs actually help clients choose. At that point, keep the semantic HTML list first in DOM order with full parity, start with a manual postal-code/city input plus opt-in `"Use my location"`, choose one primary search model, and default mobile to a full-height **List / Map** toggle starting on **List**.

- **Open tradeoff:** Skipping every map visual slightly reduces immediate spatial intuition for brand-new out-of-town clients comparing neighborhoods, which a single cross-street cue line or a small static image below the cards covers without locator bloat.
- **Verification note:** No existing site markup or live build was provided, so live keyboard, screen-reader, and mobile touch testing were not run on the recommended three-card update.
