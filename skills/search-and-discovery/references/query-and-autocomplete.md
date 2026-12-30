# Query entry, scope and grouped autocomplete

Load when designing the search box, scoped search indicators, zero-state focus suggestions, grouped autocomplete menus, or query tolerance for typos, synonyms and partial identifiers.

## Search bar anatomy

A search box that looks empty and unlabelled forces people to guess what syntax it accepts.

- **Name what is searchable.** Use a specific label or placeholder ("Search parts, SKUs, or brands", "Search guides and API reference") rather than bare "Search…". Keep a visible label (or icon + clear accessible label) and avoid shrinking the input so narrow that queries clip after two words.
- **Keep a visible submit button.** Never rely solely on the keyboard Enter/Return key—especially on mobile touchscreens where many people look for a button to tap. Pair the submit button with a clear (`×`) control that appears as soon as the field has text.
- **Expose scope cleanly.** If search is restricted to one category, workspace folder, or documentation version, render the active scope as a removable chip inside or directly next to the input (`In: Power Tools ×`), with a one-click option inside the dropdown to run the same query across the full site.
- **Keyboard access without trapping typing.** In documentation hubs and tools where keyboard search is frequent, binding `/` or `Cmd/Ctrl+K` to focus search is helpful—provided it never hijacks focus while typing in another input, and `Esc` closes the menu and restores focus cleanly.

## Zero-state focus (before the first keystroke)

Focusing an empty search box is a prime discovery moment; do not show an empty dropdown or nothing at all when useful entry points exist.

- Show **Recent searches** (roughly 3–5 items, with an explicit Clear control) for returning users.
- Show **Popular queries or top categories** (3–5 concrete, real starting points) for first-time visitors so they immediately see the vocabulary the catalog understands.
- Never crowd the zero-state menu with promotional banners or long lists; keep the whole dropdown scannable without scrolling inside a tiny box.

## Grouped autocomplete structure

Once the person starts typing, group suggestions into at most **2 to 3 clearly labeled sections** capped at roughly **6 to 8 total rows** (starting range; trim further on mobile so the on-screen keyboard does not hide results):

1. **Query suggestions:** clean completions and scoped shortcuts (for example, `impact driver` and `impact driver in Cordless Kits`). Highlight the **untyped completion** (or match span consistently) so the eye spots how each suggestion differs.
2. **Matching categories or sections:** direct jumps into a browse page or doc section when the query names a broad topic.
3. **Top direct items (2–3 max):** when the query closely matches a specific product, page or SKU, show a compact row with the title, one key identifier (price, section breadcrumb, or part number) and a small thumbnail when visual recognition matters.

End the dropdown with one clear footer action (**"View all results for '[query]'"**) and support full keyboard navigation (`Up` / `Down` arrows, `Enter`, `Esc`).

## Forgiving query handling

Users should not fail because they typed a near-miss spelling or an everyday word instead of internal jargon:

- **Handle typos, plurals, hyphens and units silently** (`1/2 inch` vs `0.5 in`, `workboot` vs `work boot`, singular vs plural).
- **Map common synonyms** to canonical catalog terms rather than returning zero matches.
- **When auto-correcting a typo**, show results for the corrected term right away with a quiet one-click override ("Showing results for **cordless** — search instead for *cordles*") rather than forcing an extra click before showing anything.
