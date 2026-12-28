For a ~50-page housing counseling site, the vendor’s pitch solves problems you don’t have while creating real friction for the people who rely on Hearthstone most—often stressed visitors on mobile phones looking for urgent help, a specific grant rule, or a counselor in their language.

**Bottom line:** Cap global navigation at **2 levels**, keep a **simple keyword search** in the header, put **lightweight filtering only on the two directories** (workshops and counselors), and cut the **3-tier mega-menu, site-wide faceted search, and tag cloud**.

---

### 1. Recommended Navigation Depth: 2 Levels Max

With ~40 guide pages spread across 5 clear topics (roughly 6–10 pages per topic on average), every page on the site can live **1–2 clicks from the homepage** without deep menus.

* **Level 1 — Flat top bar (6–7 primary items + small utility links):**
  * **Buy a Home** *(first-time homebuyer guides + down-payment assistance eligibility—or split Down-Payment Assistance into its own top-level item if it’s your #1 traffic driver)*
  * **Foreclosure Help** *(urgent, high-stakes; never bury inside a submenu)*
  * **Tenant Rights** *(urgent, high-stakes)*
  * **Credit Repair**
  * **Workshops** *(25 upcoming)*
  * **Counselors** *(14 certified)*
  * *Small utility bar (top right):* `About`, `Contact`, and language toggle (if pages are translated—crucial given your multilingual counseling).
* **Level 2 — Simple single-column dropdown *and/or* topic hub pages:**
  * Clicking a topic opens either a short, single-column dropdown (4–8 plain-language links) or—even better—a **Topic Hub page** that sequences the guides clearly (*“1. Check eligibility → 2. Compare programs → 3. Attend a workshop”*).
  * Topic hubs work identically on phones, tablets, keyboards, and screen readers, and let you cross-link straight to matching workshops and counselors.
* **Sub-detail inside a guide (instead of Level 3 dropdowns):**
  * If a specific guide covers multiple sub-topics (e.g., eligibility rules by county or loan program), use **in-page jump links** (“On this page”) or a small **local section sidebar** on that page—not a 3-tier global menu.

---

### 2. Where Search and Filtering Actually Earn Their Keep

#### Keep: Simple Keyword Search (Global Header)
A single search box covering titles and body text earns its place on a 50-page site because visitors rarely know agency terminology. Someone typing *“eviction notice,”* *“behind on mortgage,”* or *“DPA”* should jump straight to the right page without guessing which menu label fits. Adding a handful of plain-language synonym mappings (e.g., *“grant” → Down-Payment Assistance*, *“foreclose” → Foreclosure Prevention*) delivers far more value than facets.

#### Keep: Lightweight Directory Filtering (Workshops & Counselors Only)
Your **25 upcoming workshops** and **14 certified counselors** are the *only* part of the site with uniform, structured records sharing the same attributes. This is where filtering genuinely saves time:
* **Filter controls:** Three simple dropdowns or toggle chips—**County**, **Language**, and **Format (Virtual vs. In-person)**—plus an optional **Topic** chip on Workshops, a live count (*“Showing 4 of 25 workshops”*), and a **Clear filters** button.
* **Zero infrastructure overhead:** 39 total records is a tiny data payload. Instant **client-side filtering** gives immediate results with no page reloads and no paid external search service.
* **Show everything by default:** Load all 14 counselors (and upcoming workshops sorted by date) immediately rather than hiding them behind a blank search wall.
* **Guard against small-dataset dead ends:** With only 14 counselors across multiple counties and languages, combining 2–3 filters will often return **0 or 1 match**. Prevent dead ends by showing result counts inside options where feasible (e.g., `Spanish (3)`) and giving zero-result states a helpful fallback (*“No in-person Spanish counselors in this county—show Virtual options instead”* plus a phone number).

#### Bonus alternative worth building instead of vendor extras:
* **Homepage “Start here” cards** (4 clear tiles mirroring visitor intent: *Buy a home*, *Behind on mortgage*, *Renter rights*, *Build credit*) and **contextual links at the bottom of each guide** (e.g., linking Down-Payment Assistance directly to `/workshops?topic=homebuyer` and relevant counselors).

---

### 3. What to Leave Out (and Why)

* **3-tier mega-menu:** Mega-menus earn their keep on retail catalogs or university/hospital sites with hundreds or thousands of pages across sprawling departments. On 40 guides, a 3-tier overlay forces you to invent filler subcategories or repeat links just to fill columns. Worse, multi-tier hover menus are notoriously brittle on mobile (where they collapse into tedious deep accordions) and routinely break keyboard and screen-reader navigation.
* **Site-wide faceted search:** Facets require consistent, structured metadata tags on every single page. Maintaining that discipline across 40 prose pages creates ongoing manual overhead for a small staff—and the moment someone edits or adds a guide without filling out every metadata field, that page effectively disappears from filtered results. Combining facets across 40 narrative pages also yields sparse 0–2 result lists that make the site feel thin or broken.
* **Tag cloud:** A dated pattern with two structural flaws for housing counseling:
  1. **Frequency ≠ urgency.** Tag clouds enlarge labels by *page count*, not *human need*. If Hearthstone has 12 homebuyer pages and 3 foreclosure pages, *“First-time buyers”* dominates visually while *“Foreclosure”* shrinks.
  2. **Clutter and synonym drift.** Tags duplicate your 5 core topics, invite messy variants (*“grants,” “DPA,” “assistance”*), generate thin archive pages that dilute SEO, and create noisy, hard-to-tap link walls on mobile and assistive tech.

---

### 4. Tradeoffs Summary (For Pushback)

| Feature | Vendor Pitch | Recommended Approach | Key Tradeoff / Why It Wins |
| :--- | :--- | :--- | :--- |
| **Navigation** | 3-tier mega-menu | Flat top bar (6–7 items) + 1-level dropdowns / topic hubs | Every page still takes 1–2 clicks, with far better mobile, keyboard, and screen-reader reliability. |
| **Site Search** | Site-wide faceted search | Simple keyword search with plain-language synonyms | Lower build/license cost and zero ongoing metadata burden on staff; avoids misleading 0-result pages. |
| **Filtering** | Global across all 50 pages | Client-side filters *only* on 25 workshops & 14 counselors | Focuses complexity strictly where structured data exists (county, language, virtual/in-person). |
| **Topic Discovery** | Tag cloud | Homepage “Start here” cards + contextual cross-links | Guides stressed users by *need and urgency*, not arbitrary tag counts; cleaner SEO and mobile taps. |
| **Staff Upkeep** | High (every page needs taxonomy tags & menu slot) | Low (update prose or add a workshop row—done) | Protects staff capacity so content stays accurate rather than buried by broken tagging. |

---

### 5. When to Revisit (Fair Guardrails)
So the pushback reads as pragmatic rather than defensive, note the concrete thresholds where more complexity *would* earn its keep:
* **Revisit a mega-menu** only if Hearthstone grows past **~150–250+ pages** across distinct programs or regions where 2 levels can no longer fit cleanly.
* **Revisit site-wide faceted search** only if you add a large document library (e.g., **100+ PDFs, local county ordinances, or multilingual forms**) where structured filtering across documents actually saves users time.
* **Skip tag clouds permanently**—explicit topic hubs, related links, and simple search outperform them at any size.

---

### 6. Four Questions for the Director to Ask the Vendor
1. *“Can you wireframe the 3-tier mega-menu using our actual ~50 page titles instead of placeholder text?”* (Quickly reveals empty columns or filler subcategories.)
2. *“Who on our team maintains the metadata tags required for site-wide faceted search, and does the search tool carry a recurring SaaS fee?”*
3. *“Can you demo the 3-tier menu on a mid-size phone and via keyboard-only/screen-reader navigation?”*
4. *“How much of the estimate is tied to the mega-menu, faceted search, and tag cloud—and can we redirect that budget into plain-language editing, accessibility testing, multilingual pages, and resilient zero-result handling in the counselor/workshop directories?”*
