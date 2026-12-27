**No — decline the proposal.** Keep your three-card address list and invest the budget in making those cards faster to read, copy, and tap on a phone.

*Assumption:* Clients are mostly returning or scheduled visitors across desktop and mobile phones who already know which office they need (or recognize Downtown, Northbrook, and Westgate) and want practical visit details immediately.

### What already works (keep this)
Your existing three-card address list is the right default for roughly five or fewer fixed locations. It puts every critical fact in plain, semantic HTML, lets visitors scan all three offices in one glance, works on phones and with keyboards/screen readers without fighting a map canvas, and never hijacks page scroll or triggers intrusive permission dialogs.

---

### Critique of the agency's proposal (ranked by user harm)

1. **Replacing the three-card list with a full-bleed interactive map — Blocker**
   None of your clients' top tasks (copying a phone number, checking hours, reading a parking-garage note, tapping for directions) require panning or zooming. Moving those facts onto or behind a map canvas makes them harder to read, select, copy, and reach with assistive tech (an `aria-label` on a map container cannot expose pins, hours, or parking notes inside it). It also adds heavy gesture and accessibility obligations you don't need to maintain: cooperative scroll so the map doesn't trap page scrolling, single-pointer zoom (`+`/`-`) and directional pan buttons (at least 24×24 CSS px; roughly 36–44 px for touch), opaque high-contrast controls over unpredictable map tiles, native `<button>` markers with `Escape`/close focus return, reduced-motion fallbacks, and tile/network error handling.

2. **Automatic geolocation prompting on page load — Blocker**
   Triggering the browser's permission prompt before the visitor sees the page or understands why it's asking leads to reflexive denials and an uninviting first impression. Worse, geolocation solves the wrong problem here: someone with a meeting at Westgate doesn't want the page auto-sorting by straight-line distance to Downtown, and any implementation that hides or delays content until permission is answered breaks the page.

3. **Synchronized split-pane drawer — High friction, wrong layout**
   Split views (typically a 35–45% scrollable list beside a 55–65% map on desktop) exist so people can cross-reference dozens of places against spatial trade-offs. With three static offices, a split drawer wastes screen space, crowds parking notes and hours, risks double scrollbars or awkward cramped mobile stacking (a squat map pinned over one card), and adds bidirectional focus/hover/scroll synchronization with zero payoff.

4. **"Search this area" button — Dead-end confusion**
   Viewport-bound refresh belongs on open exploration tools with dense, shifting inventory (rentals, dining, dozens of branches). With three fixed offices in one city, panning a street over and pressing "Search this area" can only produce an empty result — turning a quick lookup into a false error state.

5. **Radius slider — Misleading extra control**
   Distance sliders help narrow too many results to scan. For three offices, a slider only hides two-thirds of your firm or misleads drivers across rivers, highways, and rush-hour corridors where straight-line radius doesn't match actual drive time or parking convenience.

6. **Marker clustering — Dead weight**
   Clustering aggregates dense, overlapping pins so counts stay readable at wide zooms. Three offices across a city have nothing to cluster. (And if two suites ever shared identical coordinates, standard clustering still couldn't separate them — that requires a grouped list or spiderfy at max zoom.)

---

### What to ship instead

#### 1. Upgrade the three-card HTML list (primary experience)
Show all three cards side by side in a clean three-column grid on desktop, stacking vertically on mobile — no map interaction required, no drawer, no permission prompt:

- **Office name:** `Downtown`, `Northbrook`, `Westgate`
- **Phone number:** Plain selectable text wrapped in a `tel:` link (`[phone]`) so mobile visitors can tap to call and desktop visitors can copy immediately.
- **Hours:** Scannable lines directly on the card (`[regular hours]`, plus `[tax-season hours]` if different).
- **Parking-garage note:** Always visible in plain text (`[garage name/entrance, validation, clearance]`) — never tucked inside a hover tooltip or drawer.
- **Address + Directions:** Copyable street address (`[street address, city, state ZIP]`) paired with a clear **`Open in Maps`** / **`Directions`** link (at least ~44 px tap height on mobile) that launches the client's native maps app.
- **Optional small helper:** A one-tap **`Copy address`** or **`Copy phone`** button with brief inline confirmation (for example, `"Copied"`) if desktop clients copy details frequently, plus generous bottom spacing so sticky UI never covers a card button.

#### 2. Add a lightweight static map *only* if visitors ask where each neighborhood sits
If you want spatial orientation for out-of-town or first-time clients, place a single **static, non-interactive overview image** (or simple labeled SVG) *below* the three cards — showing muted streets/corridors, three crisp high-contrast labeled pins (`Downtown`, `Northbrook`, `Westgate`), clear `alt` text pointing readers to the card list above, and unobstructed attribution if exported from public map tiles. No pan/zoom chrome, no scroll trap, no live SDK to maintain.

#### 3. Optional message to push back on the agency
> "We only have three fixed offices, and clients mainly visit to copy phone numbers, check hours, read parking notes, and tap for directions. Please keep our three-card HTML list front and center (with `tel:` links, visible parking notes, one-tap copy, and native `Open in Maps` links), and put the remaining budget toward a clean static overview graphic below the cards rather than an interactive map locator with clustering, radius filtering, search-this-area, split drawers, or auto-geolocation."

#### When to revisit an interactive map
Hold off until you expand beyond roughly **five to six offices** or genuine proximity/neighborhood comparisons start driving client decisions. If you cross that threshold later, keep the semantic HTML list as the primary keyboard/screen-reader path, put manual postal-code input first with an opt-in `"Use my location"` button (plus a one-line reason and calm denial fallback), pick one search model instead of stacking viewport + radius, default mobile to a full-height List/Map toggle on List, and include single-pointer pan/zoom controls, cooperative scroll, and a polite live region.

- *Open tradeoff:* The one thing a static card layout won't show is live drive time from a client's exact starting point — which native `"Open in Maps"` links already handle more accurately than an embedded locator.
- *Verification note:* No live screen-reader, keyboard, or mobile-device testing was run because this is a proposal critique rather than a built page.
