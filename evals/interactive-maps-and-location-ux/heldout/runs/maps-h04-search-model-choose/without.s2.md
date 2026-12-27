Don't standardize on a single UX model across all three tools—each one serves a different user job, so forcing one pattern onto the other two creates real failure modes. Share the underlying platform layer instead (geocoding, polygon/radius spatial queries, live hours/eligibility filtering), and expose three distinct query modes at the product layer.

### 1. Weekend boutique-hotel browser — **Model A: Viewport-bound "Search this area"**
Travelers booking a getaway are making open-ended spatial trade-offs across irregular geography—a waterfront strip, a historic district, or two adjacent neighborhoods—rather than measuring crow-flies distance from a single pin. A viewport-bound map lets them frame the exact corridor they care about, compare nightly rates against location visually, and keep results steady while clicking listings (updating on an explicit "Search this area" trigger so pins don't thrash on micro-pans).

- **If you force B (radius search):** A circle centered on one point ignores real geography—it reaches across bays, highways, or rail lines into unwanted areas while slicing off appealing waterfront blocks just past the radius edge. Users end up fiddling with mile sliders and guessing center pins instead of dragging directly to where they want to stay.
- **If you force C (direct lookup / single nearest match):** It kills comparison shopping altogether. Returning one hotel—or locking the user to a single neighborhood—hides trade-offs between price, atmosphere, and waterfront access, turning visual browsing into blind address guessing.

### 2. After-hours emergency vet clinic finder — **Model B: Radius search around a point**
At 1:00 AM, a stressed pet owner needs an immediate, distance-sorted list of currently open clinics anchored to their GPS location or address, not a map to explore. A radius query around that point puts the closest open clinic at the top while keeping immediate backups visible (with drive time, open/capacity status, and tap-to-call), provided the radius **auto-expands** if a tight default like 5 miles returns zero open clinics.

- **If you force A (viewport-bound "Search this area"):** Making someone in an emergency pan, zoom, and tap "Search this area" wastes time and risks silently hiding the closest open clinic just outside the viewport edge. Worse, viewport results aren't framed around urgency from the user's exact spot, adding friction on a phone in a high-stress moment.
- **If you force C (direct lookup / single nearest match):** A single match is a dangerous single point of failure overnight—if that clinic just closed early, hit capacity, has a four-hour wait, or doesn't treat that animal or trauma, the owner is stuck re-querying instead of tapping option #2 right below it. *(Note: a rigid fixed radius with no auto-expansion fails the same way if the nearest open clinic is 7 miles out.)*

### 3. Curbside-compost and drop-off depot checker — **Model C: Direct postal-code/address lookup**
Residents have a deterministic, rules-based question—what day is my pickup, or which single depot serves my home—not a browsing problem. A direct lookup (with **street address** primary and postal code as a fallback, since pickup routes and city limits often split inside a ZIP) returns the one authoritative assignment or nearest eligible site with no map clutter, keeping the flow fast and accessible.

- **If you force A (viewport-bound "Search this area"):** Putting a browsable map of depots or route zones in front of residents invites them to pick a site that looks closer on the screen but sits in a neighboring jurisdiction or requires a different permit. It also adds unnecessary map interaction to a task that should take one input and one answer (including on screen readers).
- **If you force B (radius search):** Municipal service boundaries aren't circles. A fixed radius sweeps in out-of-district depots residents aren't eligible to use and surfaces conflicting pickup days from nearby streets, forcing people to guess which dot actually applies to their curb.

---

**Bottom line for the platform team:** Standardize the **data and query engine** (geocoder, point-in-polygon assignment, distance-ranked search with auto-expand, and open/eligibility filters), not the **search interaction**. That gets the reuse benefits without forcing an exploratory map onto a 1:00 AM emergency or a circle filter onto municipal pickup rules.
