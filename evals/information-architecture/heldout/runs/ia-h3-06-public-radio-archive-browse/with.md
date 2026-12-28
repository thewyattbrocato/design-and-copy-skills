WKRV’s 12 years of audio (2015–2026) span 4 distinct formats, 9 original podcasts, and shared cross-cutting attributes (topic, duration, year, genre, production elements, companion materials). That calls for a **large multi-attribute archive** architecture: a shallow, single-axis hierarchy for broad entry points, structured facets to slice across formats, one canonical home and URL per episode, and consistent wayfinding cues on every deep item page.

*(Note: Specific show, series, and episode names below—such as "Great Lakes Dispatch," "Priced Out," "The Rent Trap," and "Cedar Street Trio"—are illustrative examples, not assumptions about WKRV’s actual catalog titles.)*

---

### 1. Navigation Layers & Top-Level Browse Entry Points

Keep each navigation layer focused on one job, and keep **one organizing axis per row** so formats, topics, shows, and dates do not collide as peers.

| Layer | Job | Structure / Items |
| --- | --- | --- |
| **Primary navigation** *(axis: program format)* | Jump directly into one of WKRV’s four core audio types | **Daily News** (`/daily-news`) · **Podcasts** (`/podcasts` — index of the 9 original shows) · **Music Sessions** (`/music-sessions`) · **Investigations** (`/investigations` — index of multi-part series) |
| **Header utility & global search** | Cross-format discovery and live radio actions | **Global Search** (searches all 12 years by default, showing an explicit removable scope chip when opened inside a single format or show) · **Explore All** (`/archive`) · station utilities (*Listen Live*, *Schedule*, *Support*) |
| **Archive hub (`/archive`)** *(separate single-axis browse rows)* | Let listeners start from whichever clue they remember without flattening formats and subjects into one menu | Separate labeled shelves: **By Format** (the 4 types) · **By Topic** (*Great Lakes Shipping*, *Housing*, *Environment & Water*, *Economy & Industry*, *Local Government*, *Arts & Culture*, etc., linking to `/archive?topic={slug}`) · **By Podcast** (alphabetical grid of the 9 shows, linking to `/podcasts/{show-slug}`) · **By Year** (chronological 2015–2026 strip, linking to `/archive?year={year}`) |
| **Secondary / local nav** | Move within the current section or show | On a podcast page: *Episodes* · *About* · *Hosts & Credits* · *Subscribe*. Inside a format landing page (e.g., `/music-sessions`): format-specific facets surfaced first (such as *Music Genre* and *Year*). |
| **Footer** | Reach specialist, operational, institutional, and B2B pages without crowding the header | *Underwriting & Sponsorship* · *Licensing & Syndication* · *Transcript & Bulk Data Requests* · *Press & Media* · *Board & Governance* · *Public File* · *Accessibility* · *Privacy* · *Contact* |
| **Contextual links** | Bridge across formats, series, and topics without duplicating items | *Part of investigative series* callouts, clickable *Topics & details* metadata, *Previous/Next* controls, and *Related episodes* blocks |

**Why this structure solves the three listener journeys immediately:**
- **Format-first listeners** reach `Daily News`, the 9 `Podcasts`, `Music Sessions`, or `Investigations` in one top-bar click.
- **Topic- or attribute-first listeners** (looking across formats for shipping or housing) start from **Explore All** (`/archive`) or **Global Search** without having to guess whether a story ran as daily news, a podcast, or an investigation.
- **No catch-all buckets** (`Resources`, `More`, `Other`) and no org-chart labels (e.g., newsroom desks or production departments).

---

### 2. Multi-Attribute Facets & Boolean Logic

Place structured facets inside `/archive` and inside format-scoped browse views (`/daily-news`, `/music-sessions`, and show episode lists when long enough to warrant narrowing)—never as a heavy sidebar on narrative pages like *About* or *Hosts & Credits*.

#### Facet Rules (Driven by the Data Model)

| Facet | Cardinality & Data-Model Reason | Within-Facet Logic | Example / Values | Visibility |
| --- | --- | --- | --- | --- |
| **Format** | Single-valued (each canonical item has one originating format) | **`OR`** (union) | `Daily News`, `Podcast`, `Music Session`, `Standalone Investigation` | Prominent on `/archive`; locked when inside `/daily-news` or `/music-sessions` |
| **Podcast / Show** | Single-valued (each podcast episode originates from one show) | **`OR`** (union) | The 9 original podcasts (compact list with *Show more* as needed) | Prominent on `/archive` and `/podcasts` |
| **Investigative Series** | Single-valued or independent membership tag (bridges standalone investigations *and* podcast episodes contributing to a series) | **`OR`** (union) | `Any investigative series`, or specific series titles (e.g., `Priced Out`) | Prominent on `/archive` and `/investigations` (prevents podcast-hosted investigative episodes from disappearing when listeners filter for investigations) |
| **Topic** | Multi-valued editorial subjects; checking multiple subjects widens topical discovery | **`OR`** (union) | `Great Lakes Shipping`, `Housing`, `Environment & Water`, `Economy & Industry`, `Local Government`, `Arts & Culture` | Prominent on `/archive`, `/daily-news`, `/podcasts`, `/investigations` |
| **Duration** | Either discrete preset buckets **or** one custom inclusive min–max range (mutually exclusive modes) | **`OR`** across preset buckets; **inclusive range** for custom minutes | Presets: `Under 5 min`, `5–15 min`, `15–30 min`, `30–60 min`, `Over 60 min` — or custom `Min–Max min` (e.g., `18–22`) | Prominent on `/archive` |
| **Year / Air Date** | Either discrete years **or** one inclusive date range | **`OR`** across preset years; **inclusive range** for custom dates | `2026` back to `2015` (most recent years shown first, older years via *Show more* or date-range inputs) | Prominent across all browse views |
| **Music Genre** | Musical style classification for performance recordings | **`OR`** (union) | `Folk`, `Blues`, `Jazz`, `Indie Rock`, `Americana`, `Classical` | Expanded by default on `/music-sessions`; collapsed in `/archive` when unfiltered (hidden only inside `Daily News`) |
| **Great Lakes Sub-region** *(include only if consistently tagged)* | Geographic focus | **`OR`** (union) | `Lake Superior`, `Lake Michigan`, `Lake Huron`, `Lake Erie`, `Lake Ontario`, `Region-wide` | Secondary/collapsed on `/archive` |
| **Episode Contents** *(strictly conjunctive)* | Multi-valued production elements—one episode can contain several at once, and checking more specifies **required ingredients** | **`AND`** (intersection) | `Interview`, `Field reporting`, `Live performance`, `Panel discussion`, `Archival audio` | Visually separated group labeled *Must include all selected* |
| **Access & Companion Materials** *(strictly conjunctive / accessibility)* | Multi-valued availability traits—required by researchers, journalists, and listeners who depend on transcripts or primary docs | **`AND`** (intersection) | `Full transcript`, `Source documents`, `Setlist / credits`, `Downloadable audio` | Visually separated group; **never silently dropped or auto-relaxed** by autocomplete or zero-results recovery |

- **Across different facets:** **Always `AND` (intersection).** Checking values in two or more facets requires items to satisfy every active facet group.
- **Keep sparse names out of checkbox sidebars:** Individual guests, reporters, and band names vary across hundreds of one-off appearances over 12 years; index them for **search** rather than creating long, sparsely populated checkbox facets.
- **Dynamic counts:** Compute counts dynamically from the active query and filter state—never static 12-year totals. For `OR`-within facets, calculate each sibling option’s count against all *other* active facets (excluding its own selection) so listeners see how many items checking another sibling would add. For cross-facet (`AND`-across) and strictly conjunctive (`AND`-within) options, reflect the full active set and mark `(0)` options as disabled with muted text plus a non-color cue (e.g., disabled state) so lists stay stable without tempting clicks into dead ends.
- **Active-filter strip & neutral sort:** Pin a summary bar above results showing the live match total, a plain-language summary when combined logic is active (for example, `(Topic: Housing OR Local Government) AND Episode Contents: Interview`), removable chips naming **both facet and value** (e.g., `Topic: Housing ×`, `Episode Contents: Interview ×`, `Year: 2023 ×`), a *Clear all* link once two or more filters are active, and a **separate Sort control**. Because no listening-volume data is supplied, default Sort to **Relevance** during keyword search and **Air date: Newest first** when browsing (never *Most popular*), alongside *Air date: Oldest first*, *Duration: Shortest/Longest first*, and *Title (A–Z)*.
- **URL query state:** Store temporary filters, sort order, and pagination in query parameters so filtered results are shareable, reloadable, and Back-button-safe without creating duplicate path URLs.

#### How the Three Example Listener Queries Resolve

| Listener goal | Entry path & query URL | Applied Boolean expression |
| --- | --- | --- |
| *"20-minute Great Lakes shipping stories"* | `/archive?topic=great-lakes-shipping&duration=15-30` *(or custom `duration-min=18&duration-max=22`)* | `Topic = Great Lakes Shipping` **AND** `Duration ∈ [15, 30] min` *(or `[18, 22]`)* |
| *"all episodes with interviews about housing"* | `/archive?topic=housing&contains=interview` | `Topic = Housing` **AND** `Episode Contents = Interview` *(captures matching daily news, podcast episodes, and standalone investigations)* |
| *"live folk sessions from 2023"* | `/music-sessions?genre=folk&year=2023` | `Format = Music Session` **AND** `Music Genre = Folk` **AND** `Year = 2023` |

*(Adding `contains=field-reporting` to the housing query narrows further to episodes that contain **both** an interview **and** field reporting—demonstrating `AND` within `Episode Contents`.)*

---

### 3. Handling Dual-Membership Episodes Without Duplicate URLs

Every piece of audio gets **exactly one canonical parent and one canonical URL**, determined by a single editorial ownership rule—its **originating publishing program**:

**Precedence rule for canonical home:**
1. **Regular Podcast** (even if the episode also belongs to an investigative series)
2. **Investigative Series** (only for standalone multi-part series not published inside one of the 9 podcasts)
3. **Music Session**
4. **Daily News**

All URLs are lowercase, ASCII, hyphen-separated, free of team prefixes or file extensions, with a single trailing-slash convention (no trailing slash).

| Item type | Canonical URL pattern | Canonical home |
| --- | --- | --- |
| Podcast episode | `/podcasts/{show-slug}/{episode-slug}` | Originating podcast |
| Standalone investigative episode | `/investigations/{series-slug}/{episode-slug}` | Originating investigative series |
| Live music session | `/music-sessions/{session-slug}` | Music Sessions collection |
| Daily news segment | `/daily-news/{YYYY-MM-DD-segment-slug}` *(date prefix prevents collisions across 12 years of news titles)* | Daily News collection |

*(If a podcast or music title ever collides across 12 years, append its release year once at publication—never change the slug later. If an item’s originating parent ever truly changes, map the old URL with a single-hop permanent redirect.)*

#### Worked Example: Podcast Episode + Investigative Series + Topic

Suppose *The Rent Trap* is published inside the podcast **Great Lakes Dispatch**, serves as **Part 2 of 5** in the investigative series **Priced Out**, carries the topic **Housing**, and includes an **Interview**.

- **Single canonical URL:** `/podcasts/great-lakes-dispatch/the-rent-trap`
- **No `/investigations/priced-out/the-rent-trap` copy** and **no `/topics/housing/the-rent-trap` copy** are ever created.
- **How every secondary context points to it without duplication:**
  - The investigative series hub (`/investigations/priced-out`) displays *Part 2 of 5: The Rent Trap* in reading/listening order and **cross-links directly to** `/podcasts/great-lakes-dispatch/the-rent-trap`.
  - Filtered archive results (`/archive?topic=housing&contains=interview`) and the podcast show page (`/podcasts/great-lakes-dispatch`) both link to that exact same URL.
  - **Partial-episode relevance:** If an investigative series or topic spotlights only *one segment* inside a longer podcast episode, cross-link straight to the matching **chapter or timestamp anchor** on the canonical episode page (e.g., `/podcasts/great-lakes-dispatch/the-rent-trap#chapter-tenant-interview`), never to a duplicate clipped page.
  - **Re-airings / rebroadcasts:** Any rebroadcast listing links back to the original canonical episode URL with a brief note (*"Originally aired on Great Lakes Dispatch"*).

---

### 4. Wayfinding Cues for Deep Archive Exploration

Every episode, session, or series page must orient a listener immediately—even when opened cold from a shared link, bookmark, or external search—answering **What site is this? Where am I? Where can I go next?**

1. **Consistent global shell and active nav state**
   - Keep `WKRV Archive` identity and primary nav items in the same order on every page. Highlight the active primary section (e.g., `Podcasts` stays active while reading `/podcasts/great-lakes-dispatch/the-rent-trap`) and any active local tab.
   - Match each page’s main heading directly to the link label that brought the listener there.

2. **Canonical location breadcrumbs (1:1 with URL segments)**
   - Show location breadcrumbs on all multi-level pages (omit on the home page and flat top-level hubs). Every ancestor segment links to a real parent page; the current item is plain text:
     - `Home / Podcasts / Great Lakes Dispatch / The Rent Trap`
     - `Home / Investigations / Priced Out / Part 1: The Eviction Pipeline`
     - `Home / Music Sessions / Cedar Street Trio`
     - `Home / Daily News / Port Authority Vote`
   - Breadcrumbs always reflect the **single canonical home**—never the listener’s previous click, search query, or active filter set—so they stay identical when shared or bookmarked.

3. **Separate, session-only return link**
   - When a listener clicks into an episode from `/archive`, a filtered format view, or internal search, render a **separate return link** adjacent to (not inside) the breadcrumb—e.g., *`← Back to results: Housing + Interview`* or *`← Back to Music Sessions: Folk, 2023`*.
   - On direct entry (shared link, bookmark, external search), this session-only link simply does not appear, leaving canonical navigation intact.

4. **Clearly separated sequence controls for dual membership**
   - On *The Rent Trap*, place a distinct **secondary-membership callout** directly beneath the player or header: *`Also Part 2 of 5 in Priced Out (Investigative Series)`* with links to **Part 1**, **Part 3**, and the full series hub (`/investigations/priced-out`).
   - Keep **originating-show continuity** in its own labeled strip (*`← Previous in Great Lakes Dispatch` · `Next in Great Lakes Dispatch →` · `All episodes`*) so listeners never confuse stepping through the podcast feed with stepping through the investigative arc.

5. **At-a-glance episode context and archive age cue**
   - Display a compact fact line beside the title: **format badge, full air date, exact duration, host/reporters (or artist), and companion-material indicators** (*Full transcript*, *Source documents*, *Setlist*).
   - Prominent **air dates** matter across a 12-year archive so listeners landing on an older housing or shipping segment never mistake historical reporting for current news; when follow-up coverage exists, surface an *Updated / Follow-up* link beside the date.

6. **Clickable alternate-discovery metadata (outside the breadcrumb)**
   - Place tags (`Topic: Housing`, `Episode Contents: Interview`, `Year: 2023`, `Music Genre: Folk`) in a dedicated *Topics & details* metadata area—each linking to its corresponding `/archive?...` slice—separate from the canonical breadcrumb and from the *Related episodes* block below.

7. **In-episode navigation for long audio and transcripts**
   - For multi-segment podcasts, investigative episodes, and live studio sessions, provide a **chapter or setlist jump list** with timestamps that doubles as shareable deep-links, plus synced transcript anchors so listeners can scan and jump straight to the interview or song they wanted.

*(Avoid history breadcrumbs, which break on direct entry, and avoid attribute breadcrumbs in the main trail—active-filter chips on result pages already handle temporary filter orientation.)*

---

### Before Building: Two Ambiguities & Metadata Check

- **Metadata completeness across 12 years:** Historical daily news segments may lack consistent `Topic`, `Episode Contents`, or `Sub-region` tags compared to newer podcasts. Audit back-catalog tagging before enabling each facet so listeners do not rely on misleadingly incomplete filter results (and keep *Sub-region* off until coverage is consistent).
- **Primary-nav vs. dual-membership expectations:** Check existing logs first (top site searches, zero-result queries, back-and-forth paths, and listener email questions). Two genuine grouping decisions benefit from a lightweight **tree test** using neutral tasks that do not repeat the target labels (e.g., *"Find Part 2 of WKRV’s housing eviction investigation"*): (1) whether listeners look first under **Investigations** vs. **Podcasts** for cross-listed series episodes, and (2) whether keeping **Topics** inside `/archive` outperforms elevating a topic entry link into the primary bar. Set a clear decision rule up front for what first-click directness keeps or adjusts the placement.
