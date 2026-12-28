### Bottom line

Use a **shallow, 2-level navigation**, **forgiving keyword search** across the site, and **lightweight 3-attribute filtering only inside the Workshops and Counselors directories**. Decline the 3-tier mega-menu, site-wide faceted search across the guide pages, and the tag cloud.

With **~50 total pages**—roughly **40 narrative guides across 5 topics** (an average of **~8 pages per topic**), plus **~10 remaining hub and agency pages** alongside a structured directory of **25 upcoming workshops and 14 certified counselors**—the vendor’s pitch adds enterprise maintenance and mobile/accessibility friction to solve a scale problem Hearthstone doesn’t have.

*(Assumptions: Visitors are residents making high-stakes or urgent housing decisions—often from a phone, across multiple languages, or arriving directly from a search engine, referral, or flyer rather than the homepage. Confirm these against your intake questions and any existing site logs before finalizing labels.)*

---

### Vendor pitch vs. recommended approach

| Vendor pitch | Recommendation | Why (based on your site's actual size & content) | Budget / effort redirect |
| --- | --- | --- | --- |
| **3-tier mega-menu** | **Skip.** Use a 6-item top bar + 1-level dropdowns (or direct hub pages) + a local section sidebar. | ~40 guides across 5 topics averages **~8 pages per topic**. Adding 3 tiers splits ~8 pages into tiny **2–3-page buckets** behind filler labels, increasing guesswork and hover/touch failures. | Invest in clear landing hub pages, mobile menu usability, and plain-language labels. |
| **Site-wide faceted search (all ~50 pages)** | **Split by surface.** Keep **keyword search** site-wide; put **structured filters only** on Workshops (25) and Counselors (14). | The ~40 narrative guides do not share uniform filterable fields like a product catalog. Forcing checkboxes onto prose creates sparse, confusing filters and ongoing tagging chores. | Invest in search **synonyms** (e.g., “eviction” → Tenant Rights, “behind on mortgage” → Foreclosure Prevention), typo tolerance, and dead-end recovery. |
| **Tag cloud** | **Skip.** Use one canonical home per guide + curated “Related guides” and direct directory cross-links. | Tag clouds size links by page count, not urgency—making a critical topic with fewer guides look less important than a broad topic with many. They clutter pages and offer weak scent on what clicking will show. | Invest in short, human-curated next-step links at the bottom of each guide (including links straight to matching workshops/counselors). |

---

### 1. Recommended navigation depth and structure

Aim for **2 levels below the homepage** (`Top-level section → Individual guide or directory page`) with **separate layers** so the header stays calm and scannable:

| Layer | What lives here | Why |
| --- | --- | --- |
| **Primary top bar (6 items)** | `Buying a Home` · `Down-Payment Assistance` · `Foreclosure Prevention` · `Credit Repair` · `Tenant Rights` · `Workshops & Counselors` | Covers all 5 guide topics directly—never burying a high-priority entry like `Down-Payment Assistance` under another topic just for symmetry. `Workshops & Counselors` avoids vague catch-all labels like `Resources` or `Services`; clicking it opens a hub linking both, and a single-level dropdown exposes `Workshops` and `Counselors` directly. |
| **Secondary / local navigation** | Section sidebar (or clean sub-nav list) inside each of the 5 topic areas | Lists all ~8 sibling guides in the current topic right on screen so visitors can jump between related guides without reopening a header menu. Keep the active page highlighted. |
| **Utility strip (top right)** | `Search` · `Language` switcher (if translated) · `Contact` | Keeps high-frequency actions visible without crowding the topic row. |
| **Footer** | Supporting agency/institutional pages (About, partners, disclosures, governance, privacy, accessibility, legal) + compact repeat of the 5 core topics and directory links | Keeps rare-audience and operational pages reachable without competing with urgent resident tasks. |

**Handling overlapping topics without duplicating pages**
Homebuyer education, down-payment assistance, credit repair, and foreclosure prevention naturally overlap. Keep **one canonical home** for every guide instead of copying it into multiple menus, then add a short, clearly separated **Related guides** block (and direct links to matching upcoming workshops or counselors) on the page itself.

**Why skip a mega-menu (and keep breadcrumbs minimal)**
- **Click depth isn’t the problem—vague labels are.** Visitors happily take 2 clear clicks when each label matches their situation, and abandon after 2 vague clicks through filler tiers like `Programs > Homeowner Services > Support > Guides`.
- **Touch, keyboard, and editing costs.** Multi-tier cascading flyouts are notoriously finicky on phones and for keyboard/screen-reader users. On a 2-level site, showing the active state in the top bar and local sidebar keeps visitors oriented on direct landings (from flyers, emails, or search) without needing heavy breadcrumb chrome—only add simple location breadcrumbs (`Home / Foreclosure Prevention / [Guide title]`) if a specific section genuinely grows a third level later.
- **No catch-alls.** Avoid `Resources`, `More`, `General`, or `Other` buckets; every page should map to one of the 5 resident tasks, the directory, or the footer.

---

### 2. Where search and lightweight filtering actually earn their keep

Treat narrative guides and structured directories as **two different surfaces**, each matched to its own job:

#### Narrative guides (~40 pages): forgiving keyword search, **no filters**
- **Where search earns its keep:** Residents often arrive with a symptom, not your program name. Index titles, headings, body text, and everyday synonyms—not just exact title words—plus typo tolerance. Grouping autocomplete suggestions by type (`Guides`, `Workshops`, `Counselors`) lets people jump straight to the right area.
- **Zero-results recovery:** Never show a blank “No results found” screen. Echo what they typed, offer spelling/synonym suggestions, link to all 5 core topics, and surface direct contact options so stressed visitors aren’t stranded.
- **What to skip:** No filter sidebars, no tag checkboxes, and no sort dropdowns on guide pages.

#### Directory sub-tools (25 workshops & 14 counselors): **lightweight 3-attribute filtering**
This is the one part of the site where filtering genuinely saves time, because every record shares three clean, structured attributes: **`County`**, **`Language`**, and **`Format` (`Virtual` vs. `In-person`)**.

- **Simple, predictable filter logic:**
  - **Across different attributes (`AND`):** Picking a county *and* `Spanish` *and* `Virtual` returns only items matching all three.
  - **Multiple picks inside one attribute (`OR`):** Checking two counties returns items in *either* county; checking `Virtual` + `In-person` shows either format. For `Language`, treat multiple selections as “offers *either* checked language” (especially important since a single counselor may speak multiple languages and serve multiple counties, whereas a workshop session is typically tied to one format/language).
- **Prevent dead-end clicks (especially important with only 14 counselors and 25 workshops):**
  - Show **dynamic counts** next to each option based on the *other* active filters—keeping sibling choices inside the same group visible so visitors can see how many items checking another county or language would add.
  - **Disable zero-count cross-filter options** (showing `(0)` in muted text rather than letting someone click into an empty screen).
  - Keep an **always-visible strip of active filter chips** above the results naming both field and value (e.g., `Language: Spanish ×`, `Format: Virtual ×`), plus `Clear all` when two or more filters are active.
  - If a combination still hits zero results, state *which* active filter is blocking matches and offer a one-click removal button (e.g., lifting `Format: In-person` to reveal virtual sessions in that language).
- **Neutral default sort:** Keep sort separate from filters and factual—**`Soonest first`** for workshops and **`Name (A–Z)`** for counselors. Do not default to `Most popular` without real usage data.
- **Optional single extra field (only if clean):** A `Topic` filter on **Workshops** *only* if every workshop cleanly maps to one of your 5 core guide topics—don’t invent sparse tags just to fill a sidebar.

---

### 3. Tradeoffs to weigh (what you gain vs. give up)

| Decision | What you gain | Honest tradeoff (when you'd revisit) |
| --- | --- | --- |
| **2-level nav instead of 3-tier mega-menu** | Faster scanning on ~8 guides per topic, far simpler mobile/keyboard UX, and zero header redesign when staff add or retire a guide. | Visitors can’t preview every individual guide from the homepage header without opening a dropdown or clicking a topic hub. Revisit a mega-menu only if topics expand into large, distinct sub-lines where blind hub-hopping becomes real friction. |
| **Directory-only filters instead of site-wide facets** | Clean guide pages, accurate filters where data is actually structured, and no ongoing tagging burden across 40 prose pages. | Visitors can’t filter the 40 guides by audience trait or county via checkboxes (unless a guide itself is county-specific, in which case link county variations plainly inside the `Down-Payment Assistance` hub or cross-link to the directory). |
| **Curated cross-links instead of a tag cloud** | Editorial control over next steps, equal visibility for urgent low-volume topics, and lower visual clutter. | Staff must intentionally add 2–4 related links when publishing a new guide—a tiny, predictable step compared to policing free-text tags over time. |

---

### 4. Practical pushback questions for the vendor

1. **“Walk me through how the 3-tier mega-menu behaves on a phone and with a keyboard—and how ~8 guides per topic justify three levels.”**
2. **“Which exact shared fields would sit in the site-wide faceted filter for our 40 narrative guides, and who maintains those tags every time staff edits a page?”**
3. **“If we drop the mega-menu, guide facets, and tag cloud, can we reallocate that cost to forgiving search synonyms, zero-results recovery, mobile readability, and the 3-filter directory?”**
4. **“What does adding a new guide or retiring an expired workshop look like for our staff without touching the header or site taxonomy?”**

*(One note on scope: if you are also retiring or renaming existing live page addresses during the rebuild, ask the vendor separately for a page-by-page redirect map—especially for URLs printed on flyers or partner handouts.)*
