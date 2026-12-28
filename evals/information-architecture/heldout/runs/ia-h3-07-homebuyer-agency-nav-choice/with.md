**Bottom line:** Push back on all three enterprise add-ons. A ~50-page housing counseling site with 39 directory records works best with a **2-level navigation**, **one lightweight keyword search bar** across the site, and **targeted 3-attribute filtering built solely inside the Workshops and Counselors directories**. Adding a 3-tier mega-menu, site-wide faceted search, and a tag cloud increases build and maintenance costs while making urgent help harder to find—especially on phones.

---

### 1. Recommended Navigation Depth & Structure

Commit to **two levels maximum**: a calm top-level bar pointing to real hub pages, backed by either a single-level dropdown or a simple in-section link list.

**Why 3 tiers break down on Hearthstone’s numbers:**
- **40 guide pages ÷ 5 topic areas = ~8 pages per topic** on average. Even if one topic has a few more pages than another, a visitor can scan every link in that topic on a single landing page or short dropdown.
- Add a 2nd menu tier (say, 3 sub-groups per topic = 15 sub-groups) and you drop to **~2–3 pages per sub-group**. Add a 3rd tier (even just 2 buckets under each = 30 leaf folders) and you average **~1–2 pages per leaf**—meaning you have to invent abstract filler labels just to keep columns populated.

**One clean navigation layout by layer:**

| Layer | What belongs here | Why |
| --- | --- | --- |
| **Primary top bar** (7 items) | `First-Time Homebuyers` · `Down-Payment Assistance` · `Foreclosure Prevention` · `Credit Repair` · `Tenant Rights` · `Workshops` · `Counselors` | Keeps all five core resident tasks (including high-urgency foreclosure and tenant issues) plus both directories one click away—no digging through catch-all labels like “Resources” or “Services.” |
| **Secondary / local nav** (level 2) | Each top-level link opens its own hub page listing its ~8 guides (optionally paired with a single-level dropdown or a left-side section list once inside a guide). | One dropdown level only—no nested hover flyouts. Clicking any top-level label opens a real overview page. |
| **Utility strip** | Compact site search bar, `Contact` / urgent help line, and language toggle (if the site is bilingual). | High-frequency practical actions stay visible on every page without crowding the topic row. |
| **Footer** | Institutional and specialist pages (the remaining non-guide pages such as About, staff/governance, funder or partner info, policies, privacy, and accessibility). | Keeps low-frequency organizational links findable without competing with resident tasks. |
| **Contextual links** | Inline “Next steps” and “Related guides” links at the bottom of individual guides (plus plain location breadcrumbs on 2-level guides, such as `Home / First-Time Homebuyers / [Guide]`). | Bridges overlapping topics without duplicating pages. Keep one canonical home per guide and link to it from elsewhere; people arriving from search engines or email reminders immediately see where they are. |

---

### 2. Where Search and Lightweight Filtering Actually Earn Their Keep

Match findability tools to **each surface’s actual content** rather than forcing one blanket template onto the whole site.

| Surface | What to build | How it should behave |
| --- | --- | --- |
| **~40 informational & guide pages** | **Lightweight, forgiving site search** (no filter sidebar) | Index titles, headings, and everyday plain-language synonyms—so typing “eviction” surfaces Tenant Rights guides, “behind on mortgage” surfaces Foreclosure Prevention, and “DPA” surfaces Down-Payment Assistance, with typo tolerance. Group autocomplete suggestions by type (`Guides`, `Workshops`, `Counselors`) so visitors immediately know what they are clicking. On zero results, echo what they typed and point straight to the 5 topic hubs and direct counselor contact info instead of a dead end. |
| **25 upcoming workshops** & **14 certified counselors** (39 structured records total) | **Dedicated inline filter bar inside each directory** | Filter strictly by the three shared attributes visitors actually combine: **County**, **Language**, and **Format (Virtual vs. In-person)**. Keep all three controls compact and visible above the results—no heavy enterprise sidebar or hidden drawer on desktop. |

**Key rules for keeping the two small directories dead simple and frustration-free:**
- **Predictable filter logic:** Checking multiple options *within* one attribute broadens results using **`OR`** (for example, `Spanish` or `English` shows sessions in either language; selecting two nearby counties shows records serving either). Combining *across* attributes narrows results using **`AND`** (for example, County **AND** Language **AND** Virtual).
- **Prevent dead ends:** Display live match counts next to filter options based on what is currently selected, disable combinations that would yield `(0)` instead of letting someone click into an empty screen, and keep a persistent strip above the list showing removable active-filter chips (naming both attribute and value, such as `Language: Spanish`) plus `Clear all`.
- **Neutral default sort:** Order **Workshops** by `Soonest date` and **Counselors** by `Name (A–Z)`. Avoid arbitrary “Most popular” sorting without real usage data.
- **No heavy pre-filtering on eligibility guides:** On Down-Payment Assistance explainers, show eligibility rules plainly on the page rather than forcing visitors to pick output criteria before they have even learned what applies to them.

---

### 3. What to Leave Out — and the Tradeoffs

Here is how to weigh each vendor proposal honestly so you can acknowledge the grain of truth in it while declining the unnecessary machinery.

| Vendor pitch | What it tries to solve | Why it backfires for Hearthstone | Honest tradeoff you accept | Lighter replacement |
| --- | --- | --- | --- | --- |
| **3-tier mega-menu** | Shows all pages from the homepage in a single hover panel. | With ~8 guides per topic, a 3rd tier creates sparse 1–2 page buckets or abstract filler labels that hide real guides. Multi-level hover flyouts fail easily on touch screens, keyboards, and assistive technology—disproportionately hurting stressed residents on phones. Columns also require redesign whenever programs are added or renamed. | Visitors cannot see every guide title in one homepage overlay. They take one clear click into a topic hub (or scan a single-level dropdown) to see its ~8 links. | Real hub pages + optional single-level dropdowns, with clean local navigation inside each topic. |
| **Site-wide faceted search (all 50 pages)** | Gives a unified “catalog” experience across the entire site. | Only the 25 workshops and 14 counselors share consistent structured fields (`county`, `language`, `format`). Forcing ~40 narrative guides into those same checkboxes creates a catch-22: either staff invent artificial tags forever, or general guides silently **vanish** the moment a visitor checks a county or format filter. | Visitors cannot check “County” once in global search to get a mixed, filtered pile of guides and events together. Keeping results grouped (`Guides` vs. `Workshops` vs. `Counselors`) is actually clearer because people comparing dates want workshops, while people reading rules want guides. | Global synonym-aware keyword search + exact 3-attribute filtering *only* inside Workshops and Counselors. |
| **Tag cloud** | Surfaces cross-cutting themes and promises extra discovery/SEO. | Tag clouds present ungrouped, arbitrarily sized words with no hierarchy or predictable reading order. On ~50 pages, they mostly repeat the 5 top-level topics alongside fragmented variants (e.g., “homebuying,” “first-time buyer,” “buyers”), splitting related guides across competing tags instead of clarifying a next step. Varying word sizes also confuse screen-reader and mobile users. | You give up a visual block advertising secondary themes site-wide. | Curated 2–3 **“Related guides”** cross-links placed directly on relevant guide pages, plus synonyms indexed inside site search. |

---

### 4. Questions to Bring to the Vendor Pushback Call

1. *“Which specific pages fill tiers 2 and 3 of your mega-menu without duplicating links or inventing abstract folder names?”* (Ask to see the actual ~40 guide titles mapped into the columns before approving.)
2. *“If someone filters global search by county and format, what happens to our general credit-repair and tenant-rights guides—do they disappear?”*
3. *“How much ongoing staff time does it take to tag every new guide and retire old tags after launch, versus maintaining just three fields on workshops and counselors?”*
4. *“How does the proposed menu work on a phone screen and by keyboard alone without hover?”*

**Quick pre-launch check worth keeping:** Before locking where overlapping guides live (for example, whether a guide on *building credit to qualify for a mortgage* sits under **Credit Repair** or **First-Time Homebuyers**), review whatever real evidence you already have—existing site-search terms, zero-result searches, and the most common questions counselors hear by phone. If one or two placements remain genuinely contested, run a lightweight plain-text **tree test** using realistic resident prompts (without repeating the menu label in the prompt) comparing the two placements directly, and use the winning home while cross-linking from the other section.
