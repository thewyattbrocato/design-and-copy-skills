# Taxonomy and labeling

Load only when designing or reorganizing categories, choosing an organizing scheme, naming labels, breaking up catch-all buckets, or deciding between audience hubs, polyhierarchy, and cross-links. Examples below are invented illustrations.

## Exact versus ambiguous schemes

Every group needs one predictable rule so a reader can tell where an item belongs without opening every folder.

| Scheme kind | Examples | Works best when | Watch out for |
| --- | --- | --- | --- |
| Exact: alphabetical | Glossary, staff directory, brand index | Visitors already know the exact name | Fails when people only know the problem or feature they need |
| Exact: chronological | Release notes, board minutes, archive, upcoming classes | Recency or date is the primary lookup cue | Buries evergreen reference items behind newer posts |
| Exact: geographical | Store locator, regional rules, service zones | Availability or law varies by place | Useless when offerings are identical everywhere |
| Ambiguous: topic or object | Cookware, Knives, Bakeware, Storage | Visitors browse a domain of distinct things | Fails when two labels overlap (such as `Pans` and `Skillets`) |
| Ambiguous: task or goal | Apply, Renew, Pay, Report a problem, Track status | Visitors arrive to finish a concrete job | Weak for pure exploratory browsing |
| Ambiguous: audience | Beginners vs Pros, Individuals vs Teams | Content or eligibility genuinely diverges | Most visitors overlap across roles; risks duplicate maintenance |

**One axis per level:** keep sibling labels at the same level on the same scheme. Do not mix a task (`Billing`), a format (`Guides`), an audience (`Enterprise`), and a department (`Engineering`) in one row. Expose any secondary axis (such as format or audience) as a facet, a lower-level filter, or a separate entry-hub section—not as a peer bucket in the same list.

## Escaping the org chart and catch-alls

Org-chart menus fail because visitors do not know which internal team owns a policy or feature.

1. **Inventory every leaf item** (pages, forms, tools, policies) as plain user tasks or objects, stripped of team names. Confirm every single supplied destination is placed in the final tree.
2. **Cluster by the user's end-to-end task.** Group the information needed to complete one job together (for example, keeping eligibility, rules, fees, and logistics inside one clear "How it works" or "How to apply" task section rather than scattering them across separate abstract buckets).
3. **Break up dumping grounds.** Open `Resources`, `More`, `General`, `Misc`, and `Other` and move each item into the topic or task it supports (a sizing chart belongs with `Tents`, not exiled to `Resources`). Keep a cross-cutting hub (such as `Help` or `Guides`) only when its contents genuinely serve the whole site.
4. **Demote specialist, operational, and B2B pages.** Reserve the primary public navigation bar for the primary audience's high-frequency tasks. Move internal-facing, operational, institutional, governance, researcher/specialist, and B2B items (such as policies, press, board minutes, sponsorships, or back-of-house operations) into a clearly structured footer or secondary hub so they stay findable without crowding the main menu.
5. **Test exclusivity with borderline items and flag ambiguities.** Ask where a newcomer would click first for each awkward item. If two buckets tie repeatedly, tighten their boundaries, merge them, or pick a cleaner primary axis—and explicitly flag genuine remaining ambiguities (along with a brief card-sort or tree-test recommendation) when auditing a messy hierarchy.

## Audience hubs without duplicated trees

When a site serves two distinct groups (such as newcomers and returning members, or short-term visitors and annual subscribers) who share core services:

- **Default to shared canonical pages** for every service both groups use. Never build two duplicated trees with separate copies of hours, rates, or policies.
- **When to add audience entry hubs:** if each group has distinct starting tasks, permissions, or landing needs (for example, printed links, confirmation emails, or a stakeholder request for distinct group views), commit decisively to **dedicated, concise audience entry hubs** (for example, `/visiting` and `/members`) that hold brief group-specific guidance and link straight to the shared canonical service pages. Keep the primary navigation consistent with that one chosen hierarchy—never offer two competing launch structures.
- **When only one detail differs by group** (such as guest payment vs. member billing on the same service), keep one canonical page and use clearly labeled subsections on that page.

## Polyhierarchy, cross-links, and canonical homes

Some items honestly fit more than one category (such as a cast-iron roasting pan under both `Roasting` and `Cast iron`).

- **One canonical home:** assign every page one primary parent and one canonical URL so breadcrumbs, editors, search indexing, and analytics agree on a single source of truth.
- **Cross-links for occasional overlap:** link to the canonical page from the secondary category or related-items block. When linking from a specific context (such as one program or plan) into a shared multi-part reference page (such as requirements or fees), **deep-link straight to the matching subsection or anchor** and visually separate local section links from cross-links to other sections.
- **Facets for systematic overlap:** when many items belong to multiple buckets along two predictable dimensions (like `Category` and `Material`), turn the second dimension into a facet rather than cloning nodes across the tree.
- **Watch for excessive overlap:** if many items need to sit in three or more branches, the primary top-level axis is probably wrong.

## Labeling rules

Strong labels carry **information scent**: the reader knows what sits behind the link—and what does not—without clicking.

- **Use the visitor's words.** Prefer concrete, everyday terms (`Returns & exchanges`, `Shipping rates`) over internal names (`RMA portal`, `Fulfillment`). If legacy terms remain in printed guides, echo the old phrase naturally inside the page intro so visitors confirm they landed in the right place.
- **Front-load the distinguishing word.** Write `Camping tents` and `Backpacking tents` rather than `Equipment for camping — tents`. Keep top-bar labels short (typically one to three words); slightly longer phrases work well in sidebars and hub cards.
- **Prefer parallel grammar, never over priority.** Using all nouns (`Billing`, `Security`, `Notifications`) or all verbs (`Pay a bill`, `Update address`, `Check status`) scans smoothly when natural, but **user priority and clarity always win**—never demote or bury a top-priority destination just to force strict verb/noun symmetry in a primary bar.
- **Drop empty filler words.** Avoid `Solutions`, `Capabilities`, `Hub`, `Center`, and repeated brand prefixes unless needed to distinguish two products.
- **Match labels to headings and avoid acronyms.** Use the same term in the nav link and the destination `<h1>` (do not write `Plans` in the bar and `Subscriptions` on the page). Spell out or replace acronyms unless the whole audience uses them daily.
