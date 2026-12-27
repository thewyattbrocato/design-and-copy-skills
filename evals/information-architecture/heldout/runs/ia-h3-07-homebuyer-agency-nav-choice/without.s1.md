### Bottom-Line Recommendation

At ~50 pages, Hearthstone has a **small, high-stakes informational site with two tiny directories**—not an enterprise catalog. Push back on all three vendor additions and instead build:

- **A flat 2-level navigation** backed by plain-language hub pages and in-page section links (keeping every page 1–2 clicks from home)
- **Lightweight inline filtering** only on the two structured directories (25 workshops and 14 counselors)
- **One simple keyword search box** across the site, with result labels (`Guide`, `Workshop`, `Counselor`)—no faceted sidebar and no tag cloud

Your visitors are often stressed, on mobile devices, and looking for an urgent answer (e.g., foreclosure risk, eligibility rules, or a Spanish-speaking counselor). Clarity and reliability beat enterprise chrome.

---

### 1. Right-Sized Navigation Depth

**Rule: Maximum 2 levels in the global header, 5–6 top-level links, and hub pages instead of multi-tier flyouts.**

With ~40 guide pages across five topics (averaging ~8 pages each), every topic easily fits on a single hub page or a short, flat dropdown.

| Layer | What belongs here | Example for Hearthstone |
| --- | --- | --- |
| **Level 1: Global header** | 5–6 task-focused links + 1 clear action button + compact utility row | **Buy a Home** · **Foreclosure Help** · **Credit Repair** · **Tenant Rights** · **Workshops** · *(Button)* **Find a Counselor** <br>Utility: *About · Contact · Language switcher · Search* |
| **Level 2: Hub landing page** *(preferred over big dropdowns)* | A short orientation plus scannable links/cards to the 5–12 pages in that section | **Buy a Home** hub introduces first-time buyer guides and down-payment assistance side by side, linking straight to each guide and eligibility page |
| **In-page navigation** *(on guide pages)* | Replaces a 3rd menu tier without bloating the header | Breadcrumb (`Home › Buy a Home › Down-Payment Assistance`), a compact **"In this section"** list (sidebar on desktop, collapsible menu on mobile), and a contextual CTA to a related workshop or counselor |

**Why hub pages beat deep dropdowns here:**
- Grouping *First-Time Homebuyer Guides* and *Down-Payment Assistance* under **Buy a Home** keeps the top bar to one clean row on laptops and tablets (if your team sees down-payment assistance as a top standalone entry point, swap it into the top bar and feature both prominently as homepage quick-action cards).
- Every page stays **1–2 clicks from the homepage**—matching or beating a mega-menu while giving anxious readers a sentence of context instead of a bare 2–3 word menu label.

---

### 2. Where Search and Lightweight Filtering Actually Earn Their Keep

Treat the **40 editorial guides** and the **39 directory records** (25 workshops + 14 counselors) as two different lookup jobs.

#### A. Inline filtering: **YES** on Workshops (25) and Counselors (14)
This is the only place structured filtering pays off, because visitors have hard real-world constraints (location, language, format).
- **Use an inline horizontal filter bar**—not a heavy left-hand facet rail—with exactly the three attributes you have: **County**, **Language**, and **Virtual vs. In-Person** (plus a chronological "soonest first" default sort for workshops, and an optional **Topic** filter if staff reliably tag it).
- **Show everything by default** (don't hide results behind a mandatory "pick your county first" form—14 counselors and 25 workshops are quick to browse).
- **Make filtered views shareable via URL parameters** (e.g., `?county=...&language=spanish&format=virtual`) so staff and community partners can email or text pre-filtered links directly to clients.
- **Design friendly zero-result fallbacks.** Combining 3 filters on 14 counselors or 25 workshops will regularly return 0–1 matches. When that happens, prompt the user to clear one filter—especially switching from in-person to virtual, which lifts the county constraint.

#### B. Search: **Simple keyword search** (no facets)
A single search box (utility header, mobile menu, and 404 page) earns its keep for:
- Visitors searching for specific terms or programs (*"FHA"*, *"forbearance"*, *"income limits"*, *"security deposit"*, *"HUD certificate"*, or a counselor's name)
- Stressed visitors who don't want to guess which menu label covers *"eviction notice"* or *"behind on mortgage"*

At ~89 total records (~50 pages + 25 workshops + 14 counselors), built-in CMS search or a lightweight static search index handles this instantaneously—with **no recurring third-party search licensing fee**. Add simple synonym matching for common crisis phrases (e.g., *"eviction"* → Tenant Rights, *"missed payment"* → Foreclosure Prevention) and show a clear type badge (`Guide`, `Workshop`, `Counselor`) next to each result.

---

### 3. What to Leave Out (and Why)

| Vendor Pitch | Why to Leave It Out |
| --- | --- |
| **3-tier mega-menu** | Built to compress hundreds or thousands of pages. Spreading ~40 guides across 3 tiers creates half-empty columns or invented sub-categories. Hover-based flyouts are fragile on touchscreens and for older adults, keyboard users, and screen-reader users; they collapse into clunky nested accordions on mobile; and they force staff to re-engineer menus every time a guide is added or renamed. |
| **Site-wide faceted search** | Facets help narrow 50–500+ matching items that share standardized fields. On 40 guides, a search typically returns **2–6 results**—facet checkboxes just add clutter and dead-end "0 results" states. Guides, workshops, and counselors don't share the same attributes (a guide has no date or "in-person" flag), so mixing them creates half-broken filters. Worst of all, facets silently degrade unless staff rigorously tag every new or updated page. |
| **Tag cloud** | Variable-size word clouds are hard to scan (no logical or alphabetical order), create cramped mobile tap targets, and read awkwardly on screen readers. On ~40 pages, most tags only link to 1–3 pages—duplicating the main navigation while creating thin archive pages that add maintenance and SEO bloat. Replace with **2–3 curated "Related guides" links** at the bottom of each page. |

---

### 4. Tradeoffs at a Glance

Being honest about the minor downsides of the simpler approach strengthens your pushback with stakeholders:

| Decision | Vendor Approach | Recommended Approach | Real Tradeoff to Acknowledge |
| --- | --- | --- | --- |
| **Navigation** | 3-tier mega-menu | 2-level nav + hub pages + in-page sidebar | Deep guides take one calm click through a hub page instead of a single hover jump—offset by homepage shortcuts for top urgent tasks and far better mobile/accessibility performance. |
| **Site search** | Site-wide faceted search | Plain keyword search + type badges | Users can't multi-filter editorial guides (e.g., by both topic and audience)—rarely needed when a query only yields 2–6 guides. |
| **Directories** | Heavy faceted sidebar | Lightweight 3-filter inline strip + shareable URLs | Less suited to massive catalogs, so it assumes staff keep `county`, `language`, and `format` structured cleanly under the hood in case the catalog grows. |
| **Cross-linking** | Auto-generated tag cloud | Curated "Related guides" links (2–3 per page) | Takes a couple minutes of editorial judgment per page rather than auto-generating from tags—in exchange for every link being genuinely useful. |

---

### 5. How to Push Back With the Vendor

Ask four concrete questions in the next review meeting:

1. *"Can you map our actual ~40 content pages into the 3-tier mega-menu right now—without inventing placeholder pages—and demo it on a phone and using only a keyboard?"*
2. *"What is the ongoing licensing and staff-tagging cost for site-wide faceted search compared to built-in/static search with synonym support?"*
3. *"Will workshops and counselors store `county`, `language`, `format`, `date`, and `topic` as clean structured fields so we can upgrade filtering later if volume grows—without launching heavy facets today?"*
4. *"How does the interface handle zero-result filter combinations on a 14-counselor directory?"*

**Where to redirect the saved budget and effort:** plain-language editing of the 40 guides, fast mobile load times, WCAG accessibility, multilingual navigation/content (if your clients need it), shareable filtered workshop links, and basic search analytics to see what visitors actually type when they can't find something.

---

### 6. When to Revisit This Decision

You aren't painting the agency into a corner. Revisit heavier navigation or faceted search only if real growth triggers it:
- **Deeper navigation:** When informational guides exceed **~150–200 pages** across distinct programs or audiences.
- **Faceted search:** When a single content type exceeds **~75–100 standardized items** (for instance, a county-by-county database of dozens of assistance programs or downloadable forms) *and* staff have capacity to maintain accurate metadata.

Keep taxonomy fields structured quietly inside the CMS from day one; just don't force visitors to wade through enterprise controls built for a site 10× your size.
