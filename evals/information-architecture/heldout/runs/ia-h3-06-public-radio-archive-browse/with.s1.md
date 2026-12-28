### Architecture at a glance

Because WKRV’s 12-year archive combines four distinct audio collections with rich shared metadata, it needs **both** a shallow primary hierarchy (to choose what kind of audio to explore) **and** a multi-attribute faceted browse hub (to combine subject, format, duration, year, and access needs across the entire catalog).

**Assumptions:** Listeners arrive across three modes—browsing a familiar show or series, hunting across the archive with multiple constraints (like the three example queries), or landing directly on a deep episode page from a bookmark, newsletter, or external search. The structure below treats the archive as the primary public surface (with station-wide utilities and operational pages kept out of the archive nav). Any concrete show, series, or episode titles used below are **illustrative examples**, not actual WKRV catalog names.

---

### 1. Top-level browse entry points and navigation layers

Every sibling in the primary bar follows **one organizing axis—audio collection**—without mixing topics, dates, formats, or internal newsroom departments into the same row.

| Layer | Placement | Items | Purpose |
| --- | --- | --- | --- |
| **Primary navigation** | Persistent top horizontal bar (same order everywhere) | `All Audio` (`/archive`) · `Daily News` (`/news`) · `Podcasts` (`/podcasts`) · `Investigations` (`/investigations`) · `Live Sessions` (`/live-sessions`) | Five clear entry points matching the four stated collections plus the unified cross-format browse hub. `All Audio` replaces vague labels like `Archive` or `Resources` so listeners know all 12 years and all four collections live inside it. |
| **Utility layer** | Right side of header | Persistent search input (`Search all audio`), plus station-level essentials (`Listen Live`, `Donate`, `Station Info`) | Keeps high-frequency search and listener utilities visible without crowding the primary browse row. |
| **Secondary browse indexes** | Inside the `All Audio` hub (and the zero-query search panel) | `Browse by Topic` (curated subject index linking to `/archive?topic=<slug>`) · `Browse by Year` (12-year timeline linking to `/archive?year=<yyyy>`) | Gives topic-first and date-first listeners direct one-click entry without turning the top bar into a mixed-axis menu or duplicating pages. |
| **Footer** | Bottom of every page | `Accessibility & Transcripts`, `RSS Feeds`, `Archive Corrections & Updates`, `Press & Licensing`, `Underwriting`, `Policies`, `Contact Newsroom` | Keeps operational, institutional, specialist, and B2B links reachable while keeping primary navigation calm. |

#### What each primary entry point opens
- **`All Audio` (`/archive`):** The full 12-year faceted search and browse catalog across daily news, podcasts, live sessions, and investigative series.
- **`Daily News` (`/news`):** A pre-scoped browse view filtered to daily news segments, newest first, with browseable year sub-views (`/news/<year>`, e.g., `/news/2023`) for chronological digging.
- **`Podcasts` (`/podcasts`):** A scannable directory of WKRV’s 9 original podcasts (one card per show with short premise, cadence/status, and episode count once indexed). Clicking a show opens `/podcasts/<show-slug>` with that show’s episodes and in-show search/filters.
- **`Investigations` (`/investigations`):** A directory of multi-part investigative series. Each series hub (`/investigations/<series-slug>`) presents the reporting overview and an ordered `Part 1 → Part N` listening sequence.
- **`Live Sessions` (`/live-sessions`):** A pre-scoped browse view of live studio music sessions with the `Music genre` facet open by default so listeners can immediately slice by style and year.

---

### 2. Multi-attribute facets and Boolean logic

Use the hierarchy above to choose *what kind of collection* to enter; use facets inside `All Audio` (and pre-scoped views like `/live-sessions` and `/news`) to narrow by independent attributes in any order.

#### Rule summary
- **Across different facets:** **`AND` (intersection).** Every active facet group must match.
- **Within single-valued or broadening facets:** **`OR` (union).** Checking multiple values broadens the set rather than intersecting mutually exclusive values to zero.
- **Strictly conjunctive facets (`AND` within):** Applied *only* to multi-valued attributes where one episode can hold several independent traits simultaneously and every checked trait is a hard requirement.

#### Facet specification (ordered by listener-task usefulness)

| Order | Facet | Values (compact initial list; `Show more` for long lists) | Within-facet rule | Data-model reason and behavior |
| --- | --- | --- | --- | --- |
| 1 | **Program type** | `Daily news segment`, `Podcast episode`, `Live studio session`, `Investigative series` | **`OR`** | Indexes every program role an episode fulfills. An episode canonically housed in a podcast that also belongs to an investigative series surfaces under *both* roles here, and results deduplicate so it never appears or counts twice. |
| 2 | **Topic** | Controlled subject list (e.g., `Housing`, `Great Lakes shipping`, `Environment & water`, `Local government`, `Economy & labor`, `Arts & culture`, `Education`, `Health`) | **`OR` by default** *(explicit `Match any` / `Match all` switch appears once two or more topics are checked)* | Multi-valued per episode. Defaulting to `OR` avoids surprising empty results when broadening related topics; toggling `Match all` turns it strictly conjunctive (`AND`) for cross-topic queries (such as `Great Lakes shipping` **AND** `Environment & water`). |
| 3 | **Format** | `Interview`, `Field reporting`, `Panel discussion`, `Commentary`, `News roundup`, `Live music performance` | **`OR`** | Multi-valued per episode (one episode can contain both an interview and field reporting). Broadening lets listeners ask for interviews *or* panel discussions. |
| 4 | **Duration** | Preset buckets (`Under 10 min`, `10–15 min`, `15–25 min`, `25–45 min`, `45+ min`) plus custom `Min` / `Max` minutes | **`OR`** across preset buckets; **single inclusive range** for custom bounds | Numeric attribute. Each episode lands in one bucket; selecting two buckets unions them, while typing exact bounds narrows to that inclusive span. |
| 5 | **Year / Air date** | Recent years visible (`Show more` for full 12-year span), plus custom `From`–`To` date range | **`OR`** across discrete years; **single inclusive range** for custom dates | Single air date per episode. Selecting two years returns items aired in either year. |
| 6 | **Show** | The 9 original podcasts | **`OR`** | Single originating podcast per podcast episode; checking two shows returns episodes from either. Expanded prominently on `/podcasts`, collapsed by default on `All Audio`. |
| 7 | **Investigative series** | Named multi-part series | **`OR`** | Groups all parts of each series—including parts canonically housed inside a podcast—without duplicating URLs. |
| 8 | **Music genre** *(contextual)* | `Folk`, `Indie`, `Blues`, `Jazz`, `Americana & country`, `Rock`, `Classical` | **`OR`** | Shown open on `/live-sessions` and whenever `Program type: Live studio session` is active; hidden/collapsed otherwise so news and policy browsers are not distracted by music genres. |
| 9 | **Access & transcripts** *(strictly conjunctive; separated visually)* | `Transcript available`, `Downloadable audio`, `Chapter markers` | **`AND` (strictly conjunctive)** | Independent capability traits one episode can hold simultaneously. A listener needing a transcript *and* downloadable audio requires **both**—unioning them would return unusable results. Labeled plainly as **"Must include all selected"** in a separate group from descriptive facets, and **never silently dropped** by search, autocomplete, or zero-results recovery. |

*(Only add a **Region / Lake basin** facet if WKRV maintains consistent geographic metadata across the 12-year catalog; never ship a sparse sidebar of mostly empty filters.)*

#### How the three listener queries resolve
1. **“20-minute Great Lakes shipping stories”**  
   `/archive?topic=great-lakes-shipping&duration=15-25`  
   *(Logic: `Topic: Great Lakes shipping` **AND** `Duration: 15–25 min`; custom bounds like `18–22 min` work if narrower precision is needed.)*
2. **“all episodes with interviews about housing”**  
   `/archive?format=interview&topic=housing`  
   *(Logic: `Format: Interview` **AND** `Topic: Housing`—surfaces matching segments from daily news, podcasts, and investigations in one deduplicated list.)*
3. **“live folk sessions from 2023”**  
   `/live-sessions?genre=folk&year=2023` *(pre-scoped equivalent of `Program type: Live studio session` **AND** `Music genre: Folk` **AND** `Year: 2023`)*

#### Dynamic counts, active filters, sort, and query recovery
- **Dynamic facet counts (no static archive-wide totals):**
  - For **`OR`-within facets**, compute each sibling option’s count against the active search query and all *other* active facets—excluding that facet’s own selections—so sibling options remain accurate and show how many additional items checking them would add.
  - For **cross-facet combinations** and the **strictly conjunctive `Access & transcripts` group**, compute counts against the full active constraint set. Keep `(0)`-count options visible in place (muted, disabled, with a non-color text cue) so lists stay stable without letting listeners click straight into an empty page.
- **Persistent active-filter summary bar (always visible above results):**
  - Live match total (or `Showing X–Y of Z` when paginated), plus a plain-language summary of active Boolean logic when two or more groups apply (e.g., `(Topic: Housing) AND (Format: Interview) AND (Access: Transcript + Downloadable)`).
  - Removable chips naming **both facet and value** (`Duration: 15–25 min ×`, `Year: 2023 ×`, `Access: Transcript available ×`—never bare `2023 ×`).
  - A `Clear all` control once two or more filters are active (plus per-facet `Clear` for multi-select groups).
- **Neutral Sort control (visually separated from filters):**
  - Default when **browsing** without a search query: **`Air date: Newest first`** (factual chronological attribute, never `Most popular` without usage data).
  - Default when **searching**: **`Relevance`**.
  - Other neutral options: `Air date: Oldest first`, `Duration: Shortest first`, `Duration: Longest first`, `Title (A–Z)`.
- **URL query persistence:** Store search queries, active filters, `topic_match=all` (when switched on), sort order, and page number in query parameters so filtered views stay shareable, reloadable, and Back-button-safe without minting duplicate path URLs.
- **Scoped search and autocomplete:** Default search to `All Audio`; inside a show, series, or collection, display a removable scope chip (e.g., `In: Great Lakes Dispatch ×`) with one-click `Search all audio`. Index titles, summaries, hosts/guests/artists, show/series names, topics, transcripts where available, and synonyms/typo corrections (e.g., “freighters” → `Great Lakes shipping`, “rent”/“eviction” → `Housing`). Show a compact grouped dropdown (`Shows`, `Investigative series`, `Topics`, `Episodes`, `Guests & artists`) anchored to the input, supporting arrow keys and `Esc`, without forcing `Enter` onto a single suggestion. Exact/autocomplete lookups must **honor active `Access & transcripts` requirements**—if a matching item lacks an active requirement, explain why it is excluded and offer an explicit click to adjust that constraint.
- **Zero-results recovery:** Echo the exact active query and filters in one line (never a bare “No results found”), identify which removable optional constraint(s) restore matches when lifted (showing verified counts), offer one-click relaxation per optional chip and `Search all audio` when scoped, and keep top-level browse exits visible. **Never silently drop or auto-relax active `Access & transcripts` constraints**, and keep any relaxed suggestions under a separate heading naming the lifted optional constraint.

---

### 3. Handling polyhierarchy without duplicate URLs

#### Single canonical home rule (fixed precedence)
Every audio item gets **exactly one permanent canonical home and URL**, determined by its originating broadcast container—never by topic or editorial curation, which can grow or change across 12 years:

1. **Aired inside one of the 9 original podcasts** → `/podcasts/<show-slug>/<episode-slug>`
2. **Standalone multi-part investigative series episode** (not part of a podcast) → `/investigations/<series-slug>/<episode-slug>`
3. **Live studio music session** → `/live-sessions/<session-slug>`
4. **Daily news segment** → `/news/<year>/<segment-slug>`

All URLs are lowercase, ASCII, hyphen-separated, readable, and free of internal department prefixes or file extensions. Every parent segment (`/podcasts`, `/podcasts/<show-slug>`, `/investigations`, `/investigations/<series-slug>`, `/live-sessions`, `/news`, `/news/<year>`) is a real, browsable page.

#### Walkthrough: an episode in both a podcast and an investigative topic (and series)
Take an illustrative episode, *The Eviction Pipeline*, aired inside the podcast *Great Lakes Dispatch*, tagged with the investigative topic `Housing`, and curated as Part 2 of a 4-part investigative series, *Housing on the Edge*:

- **Canonical episode URL (only URL that hosts the episode page):**  
  `/podcasts/great-lakes-dispatch/the-eviction-pipeline`  
  *(Originating podcast wins precedence because the show feed, host, and air date are permanent facts, while investigative topics and retrospective series span shows.)*
- **Access via investigative topic (`Housing`):**  
  `/archive?topic=housing` pulls the episode record from the shared index and links **directly** to `/podcasts/great-lakes-dispatch/the-eviction-pipeline`. There is no `/topics/housing/the-eviction-pipeline` copy.
- **Access via investigative series (`Housing on the Edge`):**  
  The series hub at `/investigations/housing-on-the-edge` lists all four parts in editorial sequence. Part 2 links **directly** to `/podcasts/great-lakes-dispatch/the-eviction-pipeline`—or straight to the relevant chapter fragment (e.g., `#chapter-2`) when the series focuses on one segment of a longer podcast—and carries a concise source note (`From Great Lakes Dispatch`) distinguishing cross-linked episodes from standalone series parts. There is no `/investigations/housing-on-the-edge/the-eviction-pipeline` URL.
- **Access via `All Audio` multi-filter search:**  
  Filtering `Program type: Podcast episode` + `Program type: Investigative series` + `Topic: Housing` resolves the episode **once** (no duplicate cards, no double-counting) pointing to `/podcasts/great-lakes-dispatch/the-eviction-pipeline`.

---

### 4. Wayfinding cues for deep archive exploration

Every deep page should answer three questions even when opened cold from a shared link, bookmark, or external search: **What site is this? Where am I inside it? Where can I go next?**

1. **Consistent active navigation and matching headings:** Keep the primary bar fixed in order and highlight the active collection matching the episode’s **canonical home** (`Podcasts` stays highlighted on *The Eviction Pipeline* even if clicked from a topic filter). Match every destination heading to the link label that led to it (clicking `Live Sessions` opens a heading titled `Live Sessions`).
2. **Canonical location breadcrumbs (1:1 with canonical URL):** Display location breadcrumbs on every multi-level archive page (omit on the archive home itself):
   - Podcast episode: `Home / Podcasts / Great Lakes Dispatch / The Eviction Pipeline`
   - Standalone investigative episode: `Home / Investigations / <Series Name> / <Episode Title>`
   - Live studio session: `Home / Live Sessions / <Session Title>`
   - Daily news segment: `Home / Daily News / 2023 / <Segment Title>`
   
   Every ancestor links to its real parent page; the current item is plain text. **Exclude** search terms, filter states, browsing history, and secondary topics from the breadcrumb so bookmarks and shared links always show the same stable home.
3. **Separate, session-only return link:** When a listener arrives from internal search, a filtered `/archive` view, or a cross-linked series hub, show a distinct return cue beside or above the breadcrumb—for example, `← Back to results: "housing" (Format: Interview, Topic: Housing)` or `← Back to series: Housing on the Edge (Part 2 of 4)`. Because it depends on session context, it disappears cleanly on direct entry without breaking navigation.
4. **Clear date and context header (essential for 12 years of audio):** Place a factual metadata line immediately under the episode title showing **Program type · Show or series · Full air date with year · Duration · Format** (e.g., `Podcast episode · Great Lakes Dispatch · October 14, 2023 · 28 min · Interview, Field reporting`). Keeping the full year prominent stops listeners exploring older news and policy interviews from mistaking archival audio for current reporting.
5. **Dual sequential navigation when cross-listed in a series:**
   - **Canonical show/year sequence:** `Previous episode` / `Next episode` links within the originating podcast, live-session log, or news year, plus a link back to the full parent listing.
   - **Cross-show series module (only when an episode belongs to a multi-part investigative series):** A clearly labeled panel (`Part 2 of 4 in Housing on the Edge`) listing all parts in order with the current part marked, `Previous part` / `Next part` links, and a link to the series hub—kept separate from both the canonical breadcrumb and the podcast’s own `Previous / Next` links.
6. **Separate metadata and topic-pivot band:** Show clickable **Topics**, **Format**, **Guests / Artists**, and **Access badges** (`Transcript available`, `Downloadable audio`, `Chapter markers`) in a dedicated block clearly separated from the location breadcrumb. Clicking any topic, format, or contributor jumps directly into the matching pre-filtered `/archive` view so deep episodes act as springboards into related audio.
7. **Hierarchy vs. filter separation on browse pages:** Keep the persistent active-filter chip strip visually distinct from navigation and breadcrumbs; avoid history breadcrumbs and avoid attribute breadcrumbs inside collections that have a canonical hierarchy.

---

### Borderline ambiguities worth validating before launch

These recommendations reflect IA judgment grounded in the brief rather than validated listener logs. Before locking the taxonomy and labels, check WKRV’s real site logs first (top internal searches, zero-result queries, exit paths off show pages, and recurring listener questions about missing stories). Three ambiguities merit quick verification:

1. **Podcast-hosted investigations:** Whether listeners click `Investigations` or `Podcasts` first when looking for a multi-part series aired inside one of the 9 podcasts.
2. **Entry scent for Topics and Years:** Whether placing `Browse by Topic` and `Browse by Year` inside `All Audio` and the search panel (rather than the top bar) works cleanly on step one.
3. **Label distinction:** Whether listeners reliably distinguish `Program type` (`Daily news segment`, `Podcast episode`, `Live studio session`, `Investigative series`) from `Format` (`Interview`, `Field reporting`, `Panel discussion`).

**Smallest checks:**
- **Hybrid card sort** (if the controlled topic list is still contested): sort representative episode cards—never mixing broad category names into the cards—against proposed topic buckets with the option to rename or add missing ones, watching for near-even splits between overlapping topics.
- **Tree test** (plain-text clickable hierarchy without visual styling): test realistic listener scenarios modeled on actual queries *without echoing target menu labels* (e.g., asking participants to find a recorded conversation about renting rules or a 2023 in-studio acoustic set), comparing directness and first-click distribution. Set a practical decision rule up front—for instance, if a majority of test participants take an indirect path on podcast-hosted investigations, surface investigative-series links more prominently on `All Audio` and inside podcast hubs while preserving the single canonical episode URL. Report small think-aloud samples strictly as `n of N`.
