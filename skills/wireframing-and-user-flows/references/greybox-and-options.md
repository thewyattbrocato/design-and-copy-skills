# Greybox layouts and options

Low-fidelity wireframes use deliberate restraint so structural flaws stand out immediately.

## Greybox visual discipline

- **Strict neutral palette:** Use white (`#ffffff`) for primary containers, very light gray (`#f4f4f5` / `#e4e4e7`) for regions, placeholders, and muted bars, mid-gray (`#71717a`) for metadata and annotations, and near-black (`#18181b`) for primary labels and key actions.
- **No decorative polish:** Avoid brand hues, gradients, shadows, blur/glass panels, rounded pill badges everywhere, or decorative SVG artwork. Use crisp 1px borders (`#d4d4d8` or `#a1a1aa`), simple crossed-box image placeholders (`[IMG: subject]`), and plain system sans/monospace fonts.
- **Three hierarchy levels max:**
  1. **Primary (1 per screen):** Largest heading or dominant action button (solid dark `#18181b` fill with white text).
  2. **Secondary (2–4 per screen):** Section heads, outlined secondary buttons, active nav item, key status tags.
  3. **Tertiary:** Metadata, helper lines, timestamps, muted borders.
- **HTML wireframe sheets:** When presenting multiple screens or two layout options in one `1280x800` HTML viewport, arrange them side by side in a clean horizontal grid (`max-width: ~1220px`) with compact vertical rhythm so all screens, directional arrows (`->`), and edge-state callouts remain legible at a glance without clipping.

## Choosing structural patterns

Match the screen pattern to what the user is actually doing before picking alternatives:

| User job | Best-fit wireframe pattern | Avoid by default |
| --- | --- | --- |
| Triage many similar items fast | Master-detail split or compact sortable table | Multi-line decorative card grid |
| Move items across clear workflow stages | Status columns (3–5 stages max) | Nested accordions |
| Complete an unfamiliar multi-step task | Short stepped flow with persistent summary | One giant unlabeled scroll |
| Search & filter a large catalog or policy set | Sticky search + constrained facets + inline clear | 12 expanded filter groups above results |
| Inspect one dense record with sub-sections | Summary header + tabbed or anchored sections | Equal-weight boxes everywhere |

## Divergent structural options

Changing corner radius, moving one button left to right, or widening a search bar creates cosmetic variants of one layout—not real options. When asked for alternatives, vary at least one **structural axis**:

| Structural axis | Example Option A | Example Option B | Example Option C |
| --- | --- | --- | --- |
| **Workspace pattern** | Master-detail split (scrollable queue left, active record right) | Kanban / status-lane columns (grouped by workflow stage) | Compact sortable triage table with inline expand |
| **Task sequencing** | Single long stepped form with live summary rail | Multi-step wizard (one decision per screen) | Progressive disclosure drawer inside main list |
| **Grouping & navigation** | Grouped by time/urgency (overdue -> today -> upcoming) | Grouped by entity/location (one bucket per site or account) | Flat searchable list with sticky quick-filter chips |

Pair every option with a **two-line trade-off note**: when it speeds up scanning or action (e.g., high urgency vs cross-entity overview), and where it breaks down (e.g., horizontal crowding past 4 columns, loss of overview inside a single-step wizard).

## Realistic domain copy over filler

- Write **real words for every navigational item, heading, button, form label, status tag, and sample record**.
- Test **worst-case lengths** at wireframe stage: include at least one long title that wraps to two lines, a missing optional field, and an urgent/flagged item rather than five identical short lines.
- Reserve `[bracketed placeholders]` only for genuinely unknown facts or dynamic user input (e.g., `[selected date]`, `[customer email]`), never as lazy filler across the whole screen.
