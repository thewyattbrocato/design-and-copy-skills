Here is an information architecture for WKRV Great Lakes Public Radio’s 12-year archive (daily news segments, 9 original podcasts, live studio music sessions, and multi-part investigative series).

---

## 1. Top-Level Browse Entry Points

Keep primary navigation to **six scannable entry points** plus a persistent **global search bar** that suggests both matching items *and* filter chips (e.g., typing `"housing"` offers `Topic: Housing`, `Search transcripts for "housing"`, and top episodes).

| Entry Point | Route | Primary Listener Job | Key Content & Grouping |
| :--- | :--- | :--- | :--- |
| **Daily News** | `/news` | Catch up or look up past regional coverage | Daily broadcast segments, beat filters (Civic, Environment, Economy), date navigator |
| **Podcasts** | `/shows` | Browse by recognizable show brand | Directory of all 9 original podcasts (active and retired/archived clearly separated with run dates) |
| **Investigations** | `/investigations` | Listen to structured, multi-part reporting | Finite series cards showing part count, total runtime, status (*Complete* / *Ongoing*), and recommended listening order |
| **Live Sessions** | `/live-sessions` | Discover in-studio performances | Music sessions with artist, studio date, genre chips, and set length front and center |
| **Topics & Places** | `/topics` | Explore subjects or Great Lakes geography | Curated hierarchical hubs (e.g., *Housing*, *Shipping & Maritime*, *Lake Superior*) combining all audio types |
| **Explore Archive** | `/explore` | Run multi-attribute queries & timeline browsing | Full faceted filter panel, 12-year density timeline histogram, sort controls, and keyword + transcript search |

### Archive Home (`/`) — Task-First Shelves
Instead of defaulting to a reverse-chronological feed, the archive landing page opens with the global search bar and four orientation shelves:
- **By Listening Window:** quick links straight into pre-filtered `/explore` views (*Under 10 min · ~20 min · 45+ min deep dives*).
- **Featured Investigations & Collections:** editorial starting points across the 12-year catalog.
- **By Topic & Waterway:** top-level subject cards plus a Great Lakes basin/region shortcut strip.
- **By Year (2014–2026):** clickable 12-year sparkline/bar chart showing volume per year so listeners feel the archive’s span immediately.

---

## 2. Multi-Attribute Facets & Boolean Filter Semantics

### Core Rule
- **Across different facets:** always **AND** (conjunctive). Every additional facet group narrows the result set.
- **Within a single facet:** **OR** (disjunctive) by default, *except* for explicitly labeled **strictly conjunctive (AND-within)** facets where co-occurrence is the listener's intent.
- **Never mix semantics silently:** the sidebar labels each group’s behavior in plain language (*"matches any"* vs. *"must include all"*), and active filter chips display the actual operator (`OR` / `AND`).

### Facet Taxonomy

| Facet Group | Type & Scope | Within-Facet Logic | Example Values & Notes |
| :--- | :--- | :--- | :--- |
| **Content Type** | Flat enum (always visible) | **OR** *(matches any)* | `Daily News`, `Podcast`, `Investigative Series`, `Live Studio Music`. Multi-select lets listeners widen (e.g., `Podcast OR Investigative Series`). |
| **Show / Series** | Grouped list (always visible; expands to active/archived) | **OR** *(matches any)* | The 9 podcasts + named investigative series (e.g., *"The Shoreline"*, *"Rust and Water"*). Useful when comparing across 2+ shows. |
| **Duration** | Preset buckets + optional custom min–max slider | **OR** *(matches any)* | `Under 5 min`, `5–15 min`, `15–25 min` *(captures "~20 min")*, `25–45 min`, `45+ min`. Custom slider overrides buckets as a single inclusive range. |
| **Publication Date / Year** | Year histogram + custom range picker | **OR** *(for discrete years)* / **Range** | Individual years (`2023`, `2022`) or start/end dates. Defaults to *Original Air Date*; Live Sessions also expose *Recording Date* when they differ. |
| **Topic** | 2-level hierarchy (broad → sub-topic) | **OR** *(default)* with explicit **`Match: Any / All` toggle** | e.g., *Housing* → `Affordable Housing`, `Renters & Evictions`, `Zoning & Development`; *Maritime & Trade* → `Shipping & Freight`, `Ports & Locks`. Selecting a parent automatically includes its children. |
| **Region / Place** | Hierarchical geography | **OR** *(matches any)* | `Great Lakes Basin`, individual lakes (`Lake Michigan`, `Lake Superior`, …), metro areas/cities. Separated from Topics so *"Great Lakes"* works as scope without cluttering subject lists. |
| **Music Genre** | 2-level hierarchy (**contextual**: prominent when `Live Studio Music` is selected; collapsed under *More filters* otherwise) | **OR** *(matches any)* | `Folk` → `Indie Folk`, `Americana`, `Acoustic`; `Jazz`, `Rock`, `Classical`, `Hip-Hop`. OR-within reflects discovery intent (*"folk or bluegrass"*). |
| **Contains (Audio Elements)** | Multi-label production tags | **AND** *(strictly conjunctive)* | `Interview`, `Field Recording`, `Archival Tape`, `Q&A / Panel`, `Listener Call-In`, `Live Performance`, `Transcript Available`, `Companion Data/Article`. |
| **People / Voices** | Typeahead entity list (guests, interviewees, hosts, reporters, artists) | **AND** *(strictly conjunctive, with optional `Any` toggle)* | Selecting two people defaults to **co-appearances** (*"episodes featuring both Guest A and Guest B"* or musical duos). Switching to `Any` handles *"either expert."* |

### Why Only These Two Are Strictly Conjunctive
1. **`Contains (Audio Elements)`** represents required properties of an item. If a listener checks `Interview` **and** `Transcript Available` (or `Interview` **and** `Archival Tape`), returning items that have *only* one violates their mental model.
2. **`People / Voices`** naturally expresses collaboration/co-appearance when two names are chosen on the same query. Making it **AND-within** by default (clearly labeled *"Includes all selected"*, with a subtle `All | Any` pill) satisfies that without forcing boolean syntax.
3. **`Topic`** stays **OR-within** by default to prevent accidental zero-result dead ends for casual browsers, while exposing an opt-in **`Match: All selected (AND)`** toggle for researchers wanting exact intersections (e.g., *both* `Housing` AND `Climate Adaptation`).

### Chip Grammar & Dead-End Prevention
- Active chips group by facet and show explicit operators:
  - `[Content: Podcast OR News]` · `[Topic: Housing]` · `[Contains: Interview AND Transcript]`
- Every unselected facet value displays its live **post-filter hit count** `(n)` computed under the *current* selection.
- Values that would yield `0` results remain visible at the bottom of the group, muted as `(0)` (non-blocking if clicked via a saved URL, otherwise disabled by default) so listeners understand what exists before clicking into emptiness.

### Mapping Your Three Listener Queries

| Listener Need | Applied Filter State | Effective Boolean Expression | Example URL |
| :--- | :--- | :--- | :--- |
| **"20-minute Great Lakes shipping stories"** | Duration: `15–25 min` *(centered on 20 min, avoiding brittle exact-minute matching)* · Topic: `Shipping & Freight` · Region: `Great Lakes Basin` · Type: narrative formats | `(Type = News OR Podcast OR Investigation) AND (Duration = 15–25 min) AND (Topic = Shipping & Freight) AND (Region = Great Lakes Basin)` | `/explore?type=news,podcast,investigation&duration=15-25&topic=shipping-freight&region=great-lakes` |
| **"all episodes with interviews about housing"** | Contains: `Interview` *(AND-within)* · Topic: `Housing` *(auto-includes child sub-topics)* · Type: spoken-word default, with one-click chip counts showing `Podcasts`, `News`, `Investigations` separately | `(Contains = Interview) AND (Topic = Housing OR its sub-topics) AND (Type = Podcast OR News OR Investigation)` | `/explore?elements=interview&topic=housing&type=podcast,news,investigation` |
| **"live folk sessions from 2023"** | Content Type: `Live Studio Music` *(surfaces `Music Genre`)* · Genre: `Folk` *(auto-includes sub-genres or exact toggle)* · Year: `2023` *(Original Air Date)* | `(Type = Live Studio Music) AND (Genre = Folk) AND (Year = 2023)` | `/explore?type=live-session&genre=folk&year=2023` |

*(If a listener searches `"20-minute Great Lakes shipping stories"` in the global search bar instead of clicking facets, the parser proposes converting recognized phrases into editable chips above the results—leaving a visible `"Remove chips and search exact text instead"` link in case they meant a literal title.)*

---

## 3. Polyhierarchy & Canonical URLs (No Duplicate URLs)

### Core Principle: Flat, Type-Agnostic Canonical Item URLs
Never embed a show name, series name, content type, or topic inside an episode’s canonical URL. If an episode moves into a retrospective series, a show rebrands or retires, or a story carries four topics, its permalink must never break or fork.

```text
Canonical playable item (single source of truth):
  /listen/{immutable-id}/{current-slug}
  e.g. /listen/48219/great-lakes-freight-bottlenecks

Curated collection & taxonomy hubs (reference canonical items; never duplicate them):
  /shows/{podcast-slug}            -> e.g. /shows/the-shoreline
  /series/{series-slug}            -> e.g. /series/rust-and-water
  /topics/{topic-slug}             -> e.g. /topics/housing
  /places/{place-slug}             -> e.g. /places/lake-michigan
  /live-sessions/{genre-slug}      -> e.g. /live-sessions/folk

Dynamic browse views:
  /explore?type=...&topic=...&...
```

- **Immutable ID wins:** `/listen/48219/old-headline-slug` permanently `301`-redirects to `/listen/48219/new-headline-slug`.
- **Single record, many-to-many memberships:**
  - `audio_item`: one canonical row per distinct recording (`id`, `slug`, `content_type`, `duration_sec`, `original_air_date`, `recording_date`, `primary_collection_id`, `transcript_status`, `audio_asset_url`).
  - `collection`: shows, investigative series, daily news programs (`id`, `slug`, `kind`, `status`: `active | complete | archived`).
  - `collection_membership`: join table assigning an item to **any number of collections** with `role` (`primary` vs. `secondary`), `season_number`, `episode_number`, and `part_label` (e.g., *Ep. 48* inside the podcast, *Part 3 of 6* inside the investigative series).
  - `item_taxonomy`: join tables linking the item to Topics, Regions, Genres, Audio Elements, and People (with role: `host | reporter | guest | artist`).

### Handling Contextual Entry Without Minting Duplicate URLs
When a listener clicks Episode 48 from `/series/rust-and-water` (instead of `/shows/the-shoreline`), preserve the browsing context *without* creating a second indexable URL:
1. Pass an **ephemeral route state** (History API) or non-canonical query hint (`?from=series:rust-and-water`).
2. Output `<link rel="canonical" href="https://wkrv.org/listen/48219/great-lakes-freight-bottlenecks" />` on every render, stripping `?from=` and playback timestamp hints (`?t=`).
3. **Share / Copy Link** copies the clean canonical URL by default (with an explicit *"Include current timestamp"* toggle for `?t=`).
4. **Structured data & syndication:** emit `JSON-LD` (`PodcastEpisode` / `RadioEpisode` / `MusicRecording` + `AudioObject`) keyed to the canonical `@id`, listing the primary `partOfSeries` and any secondary `isPartOf` collections. Podcast RSS feeds use stable, non-URL-dependent GUIDs (`wkrv-item-48219`) and point `<link>` to the canonical `/listen/...` URL.
5. **Search-engine crawl hygiene:** curated hubs (`/shows/*`, `/series/*`, `/topics/*`, `/places/*`, `/live-sessions/*`) and `/listen/*` pages are indexed; arbitrary multi-facet `/explore?...` permutations carry `noindex, follow` (canonicalizing to `/explore` or the single matching curated hub when applicable) to avoid index bloat.

### Same Recording vs. Derived Audio Cuts
Distinguish true polyhierarchy from editorial repackaging via an `item_relations` table:
- **Same audio in two places** (podcast episode also part of an investigative series): **one** `audio_item`, two `collection_membership` rows, one URL.
- **Different edited cut** (e.g., a 4-minute daily news excerpt cut from a 42-minute investigative podcast, or a later "best-of" broadcast): **two** distinct `audio_item` records linked with `derived_from` / `excerpt_of` / `full_version_of` so runtime filters, transcripts, and playback stay accurate while cross-linking the listener between versions.

---

## 4. Wayfinding Cues for Deep Archive Exploration

### A. Before Clicking In (Browse & Results Orientation)
- **Plain-English Result Summary:** above the list, echo the active query and count (e.g., *"Showing 14 items · Shipping & Freight · Great Lakes · 15–25 min · sorted by Most Relevant"*), paired with removable boolean-grouped chips and a single *Clear all* action.
- **12-Year Timeline Histogram:** compact bar chart embedded in the Year facet showing where matches cluster from 2014 to 2026 (with the selected year highlighted), orienting listeners in time before they open an item.
- **Consistent, Type-Coded Result Cards:** every card uses a distinct icon + badge and predictable metadata slots so formats never blur together:
  - *Daily News:* Air date · Beat · Reporter · Runtime
  - *Podcast:* Show badge · `S# E#` · Original date · Runtime
  - *Investigative Series:* `"Part X of Y"` progress badge · Series name · Runtime
  - *Live Studio Music:* Artist · Primary genre · Studio/recording date · Set length
- **Explicit Sort Control:** defaults to *Relevance* with a keyword query, *Newest First* when browsing facets, *Oldest First* or *Series Order* inside investigative arcs, plus *Shortest / Longest* for duration-conscious listeners.

### B. Moving Deep and Coming Back
- **URL-Backed Browse State:** every filter, sort, and pagination state lives in the URL, so browser Back/Forward restores the exact result set and scroll position.
- **Persistent Mini-Player:** a docked footer audio bar stays alive as listeners traverse `/explore`, `/topics/*`, and `/listen/*`. It displays item title, type badge, active collection context, remaining time, playback controls, and a one-click link back to the playing item’s full page—so listening never competes with exploring.

### C. Inside a Deep Archive Item Page (`/listen/{id}/{slug}`)
1. **Dual-Layer Header Orientation:**
   - **Stable canonical breadcrumb** always reflects the item’s `primary_collection` home (e.g., `Archive / Podcasts / The Shoreline / Ep. 48`), ensuring listeners arriving directly from external links or search always know where the item lives.
   - **Contextual return link** appears above/beside the breadcrumb when arriving from a secondary path or browse query (e.g., `← Back to "Rust and Water" (Part 3 of 6)` or `← Back to filtered results (14 matching)`).
2. **"Part Of" Membership Strip:** explicitly lists every collection this item belongs to, with its position in each (e.g., *Episode 48 of The Shoreline* · *Part 3 of 6 in Rust and Water*).
3. **Context-Aware Prev/Next Steppers (with Switcher):** stepping through an investigative series defaults to `← Part 2` / `Part 4 →`, whereas entering from the podcast steps `← Ep. 47` / `Ep. 49 →`. When an item has multiple ordered collections, a compact toggle (`Order: Podcast | Investigative Series`) lets listeners switch tracks directly.
4. **Temporal & Archival Context Stamps:** clearly separates `Original air date` from `Recorded date` (crucial for studio sessions) and flags older material transparently:
   - Relative age/era tag on older items (e.g., `Archive · 2016 (10 yrs ago)`)
   - Collection lifecycle badges (`Retired show · 2015–2020`, `Completed series`)
   - Editorial/context notices where relevant (e.g., *Updated/corrected*, *Shorter broadcast version available*)
5. **In-Audio Depth Cues:** clickable **chapter/segment markers** with timestamps (vital for 40+ min shows), **synchronized searchable transcript** highlighting matched keywords and jumping audio to that line, and **version cross-links** (e.g., *"Hear the 4-min daily news cut"*).
6. **Clickable "Pivot Out" Metadata Chips:** every Topic, Region, Genre, Audio Element, Person, Year, and Duration band on the item page links directly back to `/explore?...` pre-filtered to that attribute, turning any deep item into a lateral discovery hub.

### D. Dead-End Recovery, Legacy Gaps & Accessibility
- **Guided Zero-Results States:** never leave listeners on a blank page. Name the constraining filters and propose one-click relaxations with live counts (e.g., *"No 15–25 min Live Folk Sessions from 2023. Try: Any duration (11) · 2022–2024 (4) · Include Americana (2)"*).
- **Legacy Metadata Transparency:** older segments (e.g., early years of a 12-year archive) often have sparser tagging or missing transcripts. Surface a subtle coverage note inside `Contains` and `Topic` filters (e.g., *"Transcripts are complete from 2019–present; earlier items show partial coverage"*) and mark items without transcripts so listeners understand omissions rather than assuming a story didn't exist.
- **Accessible State Updates:** announce live result-count changes via an `ARIA` live region when facets update, keep `<nav aria-label="Breadcrumb">` distinct from the contextual back-link, support full keyboard traversal across filter groups and chapter markers, and pair type/status color cues with text labels and icons.
