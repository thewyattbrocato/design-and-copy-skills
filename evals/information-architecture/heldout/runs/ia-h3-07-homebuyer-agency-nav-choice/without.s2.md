## Bottom-Line Recommendation

On a ~50-page site, Hearthstone needs **clarity, speed, and low maintenance—not enterprise discovery machinery**. Push back on all three vendor proposals: replace the 3-tier mega-menu with a **flat top nav (at most 1 dropdown level) backed by hub pages**, keep **lightweight inline filtering strictly on the workshops and counselors directories**, and offer only a **basic keyword search box** across the site. Leave out site-wide facets and the tag cloud entirely.

Visitors to a housing counseling site are often stressed, on a phone, or reading in a second language. Reducing choices and clicks helps them reach the right guide, workshop, or counselor faster—and keeps the site manageable for a small staff after launch.

---

## 1. Right Navigation Depth: Flat Top Bar + Hub Pages (2 Levels Max)

With ~40 informational pages spread across 5 core topics (averaging ~8 pages per topic), **3 tiers of dropdowns solve a problem you don't have**. Keep global navigation to **1–2 tiers total** and push detail onto **topic hub pages** rather than hovering menus.

**Illustrative structure (2–3 clicks to every page):**
* **Top bar (6 links + 1 primary CTA):**
  * **Buying a Home** *(optional 1-tier dropdown: First-Time Buyer Guides, Down-Payment Assistance)*
  * **Foreclosure Prevention**
  * **Credit Repair**
  * **Tenant Rights**
  * **Workshops**
  * **Counselors**
  * *Primary button:* **Get Help** (or **Contact / Book a Session**)
* **Utility bar / footer:** About, Contact, Partner/Donate, Language switcher (if offered), and basic Search.
* **Inside each topic:** Each top-level link opens a **hub page** grouping its ~6–10 pages as scannable cards with a one-sentence plain-language summary (e.g., *"See income limits and eligible counties before registering"*). Individual guide pages carry **breadcrumbs** (`Home > Tenant Rights > ...`) and a simple local section nav or 2–3 curated **Related Guides** links.

*(If you prefer a narrower header—for example, to leave room for longer translated labels—collapse the 4 guide topics under one `Guides` menu item with a single 4–5 item dropdown list. Still only 1 dropdown tier.)*

**Why this beats 3 tiers:**
* **Works identically on desktop, mobile, and assistive tech.** Hover-based mega-menus routinely break on touchscreens, trap keyboard focus, and overwhelm screen-reader users.
* **No empty or awkward branches.** You won't be forced to invent artificial sub-categories just to fill a third tier, or display 1–2 link columns that look sparse.
* **Handles growth and translation.** Longer labels wrap gracefully on a hub page; they collide inside a fixed mega-menu grid. And doubling from 50 to ~100 pages still fits comfortably in this pattern.

---

## 2. Where Search and Lightweight Filtering Actually Earn Their Keep

Treat your **39 structured records** (25 workshops + 14 counselors) differently from your **40 prose guides**.

### High ROI: Lightweight inline filters on the two directories
Workshops and counselors are homogeneous records that share exact, high-intent attributes (**county, language, virtual vs. in-person**). That is where filtering genuinely saves users time.

* **Keep controls minimal and inline** above the list—no collapsible enterprise facet sidebar, no external search-service subscription, no "Apply" reload needed. With 39 total records, instant client-side or simple URL-parameter filtering is fast, cheap, and lets counselors email pre-filtered links (e.g., `?language=es&format=virtual`).
* **Design around small inventory to avoid dead ends:**
  * **Handle county + virtual intentionally.** If a visitor filters by their county, do **not** accidentally hide virtual workshops or virtual counselors that serve them—either keep virtual items visible in the list or show them in a secondary *"Also available virtually"* band directly underneath.
  * **Prevent zero-result frustration.** With 14 counselors sliced across counties, languages, and formats, exact combinations will often return zero matches. Show live result counts next to options (or hide/mute zero-count options), and give every empty state a one-click fallback (*"No in-person Spanish workshops in this county—show 3 virtual Spanish workshops"* + a direct phone/contact prompt).
  * **Add at most one obvious helper control** if needed: e.g., date/month or topic for workshops. Keep counselor cards scannable by putting all three attributes right on each card.

### Modest ROI: Basic site-wide keyword search (not faceted)
A simple search icon/box in the utility bar is worth having—mostly for returning visitors, referral partners, or people searching exact terms and acronyms (like *"forbearance," "DPA,"* a program name, or a counselor's last name).

* **Keep it plain:** Use the CMS's built-in search (or a lightweight index over titles, summaries, and body text). Return a single ranked list with a 1–2 line snippet and a simple type label (`Guide`, `Workshop`, `Counselor`).
* **Invest in plain language and synonyms, not facets.** Ensuring common queries find the right page (e.g., *"eviction"* surfaces Tenant Rights, *"down payment"* matches *"DPA"*) delivers far more value on 40 guides than checkbox filters ever will.

### Bonus high-value alternative: Homepage "Start Here" triage
Four plain-language cards above the fold (*"Buying a home," "Behind on my mortgage," "Building credit," "Renting issue"*)—plus direct links to Workshops and Counselors—guide anxious visitors more effectively than a search bar.

---

## 3. What to Leave Out (and the Tradeoffs)

| Vendor Proposal | Recommended Alternative | Why Leave It Out | Fair Tradeoff / When to Revisit |
| :--- | :--- | :--- | :--- |
| **3-tier mega-menu** | Flat top nav + max 1 dropdown tier + topic hub pages | ~8 pages per topic doesn't justify 3 layers. Adds hover/touch friction, accessibility risk, translation breakage, and brittle menu upkeep. | Mega-menus earn their keep on **hundreds of pages** with many cross-cutting journeys where users benefit from previewing deep destinations from any screen. |
| **Site-wide faceted search (all 50 pages)** | Basic keyword search + inline filters *only* on Workshops & Counselors | Facets solve "too many similar results to scan." Searching 40 articles usually yields a short list you scan in seconds. Guides don't share uniform attributes (e.g., *county* or *in-person*), causing cluttered UI, empty-result dead ends, ongoing tagging labor, and often extra plugin/SaaS fees. | Revisit **only if** the site grows into a large library (hundreds of PDFs, county-specific policy sheets, or downloadable forms) with consistent metadata fields. *(Do keep clean structured fields on Workshops and Counselors now so future expansion is easy.)* |
| **Tag cloud** | Clear topic hub pages + 2–3 curated **Related Guides** per page | Visually noisy (especially on mobile), poor for accessibility (variable font sizes imply importance when they only reflect tag frequency), duplicates the 5 core topics with fuzzier labels, spawns thin archive pages, and drifts quickly into duplicate/misspelled tags as staff turnover happens. | Almost never worth adding to a modern informational site—even at larger scale, curated links or structured categories outperform tag clouds. |

---

## 4. Pushback Questions for the Vendor Meeting

Use these to keep the conversation grounded in outcomes, cost, and ongoing upkeep:

1. **Cost & lock-in:** *"How many build hours—and are there any ongoing plugin or third-party search fees—tied specifically to the mega-menu, faceted search, and tag cloud?"*
2. **Real-world usability:** *"With ~8 pages per topic, can you show which specific pages would actually sit on Tier 3? How does that menu behave on a small phone, with keyboard-only navigation, with a screen reader, and when labels get 20–30% longer in translation?"*
3. **Directory edge cases:** *"When someone filters 14 counselors or 25 workshops by county + language + format, how will you prevent zero-result dead ends and make sure virtual options don't get filtered out by mistake?"*
4. **Staff maintenance:** *"If a non-technical staff member adds a new guide or retires a workshop, how many tags, menu items, or facet fields do they have to update to keep search accurate?"*
5. **Right-sized foundation:** *"If we build structured fields for Workshops and Counselors today and skip site-wide facets, what stops us from adding facets later if our library genuinely grows past ~150–200 resources?"*

## Where to Reinvest the Saved Budget

Cutting unnecessary discovery chrome frees vendor hours for changes that actually improve outcomes on a housing counseling site:
* **Mobile-first layout and plain-language editing** (short sentences, clear eligibility checklists, scannable headings)
* **WCAG accessibility testing** (keyboard, screen reader, color contrast, clear form labels)
* **Translation readiness** so layouts don't break in Spanish or other languages served
* **Frictionless conversion paths**—making it effortless to register for a workshop or contact/book a certified counselor
* **Clean structured content templates** so staff update a workshop or counselor record once, in one place
