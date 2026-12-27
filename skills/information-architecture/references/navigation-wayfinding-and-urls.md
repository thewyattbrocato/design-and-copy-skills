# Navigation, wayfinding, and URLs

Load only when balancing hierarchy depth, separating navigation layers, choosing between flat links, dropdowns, mega-menus, and sidebars, designing breadcrumbs or search-return links, writing URL conventions, or planning redirect migrations. Examples below are invented illustrations. Keep internal heuristics private; ground recommendations in the client's actual pages and tasks.

## Hierarchy depth and the "three-click" myth

Click count alone is a weak metric. Visitors gladly take several fast, confident clicks when every label unmistakably leads closer to their goal, and abandon after two vague clicks that feel like guesswork.

- **Prefer shallow and unmistakable.** Deep hierarchies usually invent abstract filler folders (`Services > General Support > Forms`) that hide real destinations.
- **Flatten single-purpose filler nodes.** If a parent folder exists only to hold one or two unrelated items, promote the children or merge them onto one clear page—unless the grouping genuinely reflects a broader section with distinct sibling needs.
- **Accept depth when every step is exact and familiar.** Geographic trees (`State > County > City`), strict product lines (`Brand > Model > Manual`), or ordered eligibility flows remain clear even when deeper because visitors rarely misclick.
- **Keep settings and help shallow.** When a settings screen spawns extra nesting layers, check whether an option belongs inline beside the feature it controls instead.

## Five navigation layers

Keep distinct jobs in distinct places so the primary navigation stays calm and scannable.

| Layer | Job | Typical placement | Guidance |
| --- | --- | --- | --- |
| Primary / global | Core destinations shared across the whole site | Top horizontal bar (compact set) or persistent left sidebar (many items or work apps) | Keep a compact, scannable set in the same order and position on every page |
| Secondary / local | Siblings and children inside the current section | Left rail, sub-nav row, or scoped sidebar | Subordinate to primary nav; shows the active branch and clearly separates local pages from cross-links to other sections |
| Utility | Supporting account, visit-planning, session, or meta actions | Far right of header (or top utility strip) | High-frequency visitor utilities such as `Hours`, `Tickets`, `Sign in`, `Account`, workspace switcher, `Cart`, `Language`, `Contact`, `Help`—keep essential utilities visible (not buried in the footer) and out of the primary topic row |
| Footer | Low-frequency reference, specialist/operational, trust, and legal links | Bottom of every page | Compact grouped columns (policies, governance, press, accessibility, operational/specialist/B2B pages, contact); keeps rare-audience links findable without crowding the primary bar |
| Contextual | Related destinations, deep-links, or next steps | Inline links, "Related" blocks, or step-by-step lists | Bridges across sections without inflating the global header; deep-link to the exact matching subsection when context narrows the task |

## Picking the right navigation control

- **Flat links (no menus):** default for genuinely small sites and high-clarity landing hubs where each section has a clear overview page.
- **Simple dropdowns:** fit when each primary item has a modest list of short subpages. Keep only one level of menu; cascading nested hover flyouts fail easily for mouse, touch, and keyboard users.
- **Mega-menus:** earn their place only on broad, multi-category sites where previewing grouped subcategories in columns saves visitors from blind pogo-sticking. Keep columns few and clearly headed, avoid promo clutter blocking scanning, support click and keyboard toggle (not hover-only), and make each top-level label a real hub page when clicked.
- **Left sidebar tree:** default for documentation, help centers, multi-section apps, and complex portals where visitors jump often between adjacent sections. Keep top-level sections visible and expand only the active branch by default.
- **Step-by-step navigation:** for multi-page tasks that must happen in order (such as an application or device setup), show a compact numbered list or sequential sidebar with the current step marked—separate from the global topic bar.

## Wayfinding, breadcrumbs, and return links

Every page should answer three questions at a glance—even when opened from an email reminder, bookmark, or external search result with zero prior context: **What site is this? Where am I inside it? Where can I go next?**

- **Consistent signals:** highlight the active item in primary and secondary navigation, and match the page heading to the link label that brought the visitor there. (In engineering specs or HTML builds, also mark the active link with `aria-current="page"` and use a specific-to-general `<title>` such as `Specific page — Section — Site`.)
- **Location breadcrumbs** (default on multi-level hierarchies): `Home / Cookware / Skillets / Cast-iron skillet`. Always reflect the item's **single canonical hierarchy path**—aligned 1:1 with the canonical URL segments when both are shown—never the visitor's previous click, audience hub, or search query. They stay identical across bookmarks and shares and let visitors climb to broader parent topics. Ancestor levels link to real, existing parent pages; the current page is plain text. (In engineering specs or HTML builds, wrap in `<nav aria-label="Breadcrumb">` with an `<ol>`.)
- **Separate search-return link:** when a visitor arrives from an internal search, keep the canonical location breadcrumb unchanged and render a **separate, session-only return link** nearby (for example, `← Back to search results for "skillet"`). Because it depends on session context, it **disappears cleanly on direct entry** (from an email reminder, bookmark, or shared link) without breaking the page's navigation.
- **Alternate discovery paths:** show cross-cutting tags, related categories, or links to alternate collections in a clearly separate area (for example, labeled metadata or a "Related topics" block)—never folded into the location breadcrumb.
- **Attribute breadcrumbs:** show active facet values (`Cookware / Cast iron / 10-inch`). Use *only* in flat catalogs with no canonical hierarchy; prefer removable active-filter chips above results instead so hierarchy and temporary filtering stay distinct.
- **History breadcrumbs:** avoid; they duplicate the browser Back button and break on direct landing.
- **When to omit breadcrumbs:** on the home page, on flat one- or two-level sites, inside linear checkout or wizard flows (use a progress indicator instead), and never as a replacement for primary navigation.

## URL design and safe migration

Only include this section when the task asks for URLs, permalinks, or a migration/redesign of live paths.

- **Readable and predictable:** lowercase ASCII, words separated by hyphens (`-`, not underscores or spaces), concise, matching navigation nouns (`example.org/cookware/skillets`, not `example.org/cat?id=482&v=2`). Drop file extensions (like `.php` or `.html`) and internal department prefixes.
- **Stable across reorganizations:** do not embed team names, temporary campaigns, or volatile groupings in permanent paths. For items that frequently change categories (such as individual catalog products), pair a flat canonical item path (`/items/10-inch-skillet`) with hierarchical browse paths (`/cookware/skillets`) and point to one canonical URL so search engines and analytics never split credit.
- **Filter, sort, and page state in query parameters:** `/cookware/skillets?material=cast-iron,carbon-steel&in_stock=1&sort=price-asc&page=2`. This keeps filtered views shareable, reloadable, and Back-button-safe without minting endless duplicate path URLs.
- **Normalize consistently:** pick one trailing-slash policy and enforce lowercase consistently.
- **Redirect plan for every changed live path:** map **every old path individually** to its closest live canonical destination using a single-hop permanent redirect (`301`). Avoid redirect chains (`A → B → C`; point `A → C` directly), avoid bulk-redirecting unrelated pages to the homepage (serve a helpful `404`/`410` with links and search if a page is truly retired with no equivalent), and update internal links, XML sitemaps, and canonical tags at launch. When printed materials (guides, signs, brochures) still carry legacy addresses, keep those redirects active indefinitely.
