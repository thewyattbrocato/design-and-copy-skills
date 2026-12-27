Right-size Hearthstone’s site **per surface**, not with one enterprise template stretched across all ~50 pages:

- **Navigation depth:** **2 levels**—a flat primary bar of **6 task-based links** leading to real topic hubs, each with a clean local sidebar listing its child pages (no 3-tier mega-menu).
- **Search:** **Lightweight, forgiving site search** across the whole site (indexing titles, headings, and plain-language synonyms).
- **Filtering:** **3 inline filters limited strictly to the directory** of 25 upcoming workshops and 14 certified counselors (`County`, `Language`, and `Virtual` vs. `In-person`)—not site-wide faceted search across narrative guides.
- **Cut completely:** the 3-tier mega-menu, site-wide faceted search, and the tag cloud.

---

### 1. Recommended Navigation Depth & Structure

With roughly **40 informational pages across 5 topic areas**, each area averages about **8 pages**. A flat 2-level structure matches that size without inventing filler folders just to populate dropdown columns:

| Layer | What goes here | Hearthstone structure |
| --- | --- | --- |
| **Primary bar** (top, every page) | Core visitor tasks only | **6 flat links:** `Homebuyer Guides`, `Down-Payment Assistance`, `Foreclosure Prevention`, `Credit Repair`, `Tenant Rights`, `Workshops & Counselors` |
| **Utility strip** (header right) | High-frequency support actions | `Search` and `Contact` (add a language toggle *only* if the informational pages themselves are translated) |
| **Secondary / local nav** (inside each hub) | Siblings inside the current topic | Left-hand list of that topic’s ~8 guides (with the active page highlighted), keeping local pages separate from cross-links to other topics |
| **Contextual links** (in-page) | Bridges across topics & next steps | Short `Related guides` and prerequisite/next-step blocks (for example, linking a foreclosure timeline page straight to a relevant assistance rule or matching counselors) |
| **Footer** (bottom, every page) | Low-frequency, institutional, and trust links | Agency overview, office hours/address, policies, legal and accessibility notices, press, partner/funder links, and governance info |

**Why this beats nested dropdowns:**
- **Zero filler layers.** Every click moves directly from broad topic (`Down-Payment Assistance`) to a concrete page (~8 choices on one calm hub screen), rather than forcing visitors through vague middle tiers like `Services > Programs > Support`.
- **Works reliably everywhere.** Flat links that open real hub pages behave identically for mouse, touch, and keyboard users, with no hover menus covering page content. *(If stakeholders later want header-level shortcuts into individual guides, the ceiling is a single-level, click- and keyboard-triggered dropdown showing just those ~8 direct links—never nested 2- or 3-tier flyouts.)*
- **Clean wayfinding.** Keep the active nav item highlighted, match every page heading to the link label visitors clicked, and optionally show a simple canonical location breadcrumb on Level 2 guide pages (such as `Home / Tenant Rights / [Guide title]`)—omitting breadcrumbs on the homepage and top-level hubs.
- **One canonical home per page.** Where a page serves two journeys (for example, a credit guide relevant to both first-time buyers and down-payment eligibility), house it in **one** topic area and cross-link from the other rather than duplicating copies.

Inside **`Workshops & Counselors`**, use two unmistakable sibling views—`Upcoming Workshops` (25 records) and `Certified Counselors` (14 records)—so visitors do not mix event scheduling with counselor lookup.

---

### 2. Where Search and Lightweight Filtering Earn Their Keep

Treat the two halves of the site according to their actual data shapes:

#### A. Across the ~40 informational pages → Lightweight forgiving search (no filter sidebar)
- **Why it earns its keep:** Visitors—especially those dealing with foreclosure, credit stress, or tenant disputes—often search using everyday phrasing rather than menu names (for example, behind on rent, late mortgage notice, DPA, or eviction).
- **What to build:**
  - Index page **titles, section headings, body text, and plain-language synonyms/acronyms**, plus workshop titles and counselor names/counties/languages.
  - Group results clearly by type (`Guides & Information`, `Workshops`, `Counselors`) so narrative answers never blur into event listings.
  - Keep **scope visible** if a visitor searches strictly inside the directory, with a one-click option to expand to the full site.
  - Build **forgiving zero-results recovery**: echo the exact query, suggest spelling/synonym alternatives, and link directly to the 5 core topic areas so nobody hits a dead end.

#### B. Inside the Workshops & Counselors directory → 3 structured inline filters
The 25 workshops and 14 counselors are the **only** surface where records share consistent, structured fields that visitors combine to make a choice.

- **Exact filters:** Place 3 compact inline controls directly above the list—`County`, `Language`, and `Format` (`Virtual` vs. `In-person`)—not a heavy multi-accordion enterprise sidebar.
- **Filter logic matched to the data model:**
  - **Within a single filter (`OR`):** Checking both `Virtual` and `In-person` returns sessions that are either virtual **or** in-person (requiring both on a single-format session would always return zero). Likewise, selecting two languages returns options in *either* language.
  - **Across different filters (`AND`):** Combining filters narrows results to items matching `County` **and** `Language` **and** `Format`.
- **Define the virtual-vs-county rule explicitly:** Decide upfront whether `Virtual` workshops and counselors serve *all* counties or remain tied to specific county eligibility rules. Otherwise, selecting a county can silently hide open virtual sessions.
- **Keep results scannable and dead-end-free:**
  - Show **live dynamic match counts** (computed from current selections, never static directory totals) and disable or clearly mark zero-count combinations rather than sending visitors to blank screens.
  - Display an always-visible strip of **removable active-filter chips** naming both field and value (such as `Language: Spanish ×`), plus a `Clear all` link once two or more filters are active.
  - On **zero results**, echo the active filters, pinpoint which single constraint blocks matches, and offer one-click removal of that filter (for example, lifting `In-person` when virtual sessions exist for that county and language).
  - Use a **neutral default sort**: `Upcoming Workshops` by **soonest date first**; `Certified Counselors` by **Name (A–Z)**—not an unverified "Most popular" label.

---

### 3. What to Leave Out—and the Tradeoffs

Use this summary directly with the web vendor to push back on unnecessary scope:

| Vendor Pitch | Why It Hurts Hearthstone | Better Alternative | Pushback Line for the Vendor |
| --- | --- | --- | --- |
| **3-tier enterprise mega-menu** | ~40 narrative pages across 5 topics average ~8 pages each. Splitting 8 pages into 3 tiers forces filler labels just to fill columns. Hover-heavy flyouts also add mouse/touch/keyboard failure points, obscure page content, and slow down stressed readers scanning links. | Flat 6-link primary bar → real hub pages + local sidebar (2 levels total). | *"We have ~40 guide pages across 5 core topics—not a sprawling catalog. A 3-tier mega-menu creates empty wrapper layers and higher build, testing, and maintenance costs for worse usability on mobile and keyboard."* |
| **Site-wide faceted search across all 50 pages** | Informational guides do not share uniform filterable attributes. Forcing facets onto ~40 narrative pages creates sparse, uneven buckets (many 1- or 2-page counts), dead-end filter combinations, and ongoing staff tagging work just to keep pages from disappearing. | Lightweight forgiving site search globally + 3 inline structured filters **only** inside Workshops & Counselors. | *"Structured filters belong where records actually share attributes: our 25 workshops and 14 counselors. Please scope filtering there and keep global search fast, simple, and synonym-friendly."* |
| **Tag cloud** | Dumps flat, redundant labels with no hierarchy, mixes broad topics with incidental mentions, misleads visitors through visual font sizing, and drifts into near-duplicate tags over time (requiring manual cleanup). | Contextual `Related guides` / `Next steps` links on each guide + one canonical parent per page. | *"A tag cloud adds editorial maintenance without guiding anyone to the right next step. Curated related-guide links do that job cleanly."* |

**Two smaller scope-creep items to watch:**
- **Duplicate pages for cross-topic relevance:** Resist creating two separate copies of the same guide in two sections; link across sections instead so staff only update facts (like eligibility limits) in one place.
- **Organizational links in the top bar:** Keep board, governance, press, funder, and policy links in the footer so the primary bar stays focused on housing clients’ tasks.

---

### Quick Practical Check Before Locking Labels
Before approving final page groupings—especially for guides that straddle topics (like a credit-readiness checklist tied to both `Homebuyer Guides` and `Down-Payment Assistance`)—review Hearthstone’s **real intake questions, top existing site searches, and zero-result queries** if available. Redirect the budget saved from cutting the mega-menu, global facets, and tag cloud into plain-language guide writing, accessible navigation, synonym coverage in search, and the county/language/format directory filters.
