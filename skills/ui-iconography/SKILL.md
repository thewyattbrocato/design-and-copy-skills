---
name: ui-iconography
description: >-
  Use when designing, building, choosing, auditing or localizing functional interface icons or inline-SVG icon sets, in any words - "draw a toolbar icon set", "our icons look mismatched", "24px icons blur at 16px", "should these buttons have text labels", "add plus and lock modifiers to icons", "which icons flip in Arabic RTL", "users mix up our nav icons". Covers silhouette distinction and characteristic viewpoints, uniform optical grids and keylines, stroke weight and currentColor consistency, redrawing simplified small-size variants, compositional modifier grammars, bare-icon versus visible-label thresholds, lightweight comprehension testing, and international or RTL mirroring rules. Not for brand logos, wordmarks, app-store icons or favicons (brand-identity), deciding whether decorative marketing icons belong on a landing page (visual-hierarchy), design tokens (design-system-builder), or explanatory diagrams (teaching-interfaces).
---

# UI iconography

Functional icons earn their space when a user can decode them on first sight, distinguish neighboring controls in a split second, recognize a shared modifier grammar across actions, and read them cleanly at small sizes and in other languages. The default draft mixes strokes from two packs, draws five neighboring icons as nearly identical vertical rectangles with tiny lines inside, shrinks detailed 24px SVGs down to 12px where strokes turn muddy, strips labels off specialized domain commands, and blindly mirrors every SVG in Arabic RTL.

## Do not produce

- Mixed icon families on the same screen (thin sharp-corner outlines beside chunky solid fills or mismatched cap/join styles).
- Neighboring navigation or toolbar icons that share the same outer rectangular silhouette with only tiny interior marks telling them apart.
- Detailed 24px SVGs simply CSS-scaled down to 12–16px until strokes blur into grey smudges, instead of simplified small-size variants or cleaner indicators.
- Bare, unlabeled icons for abstract, infrequent, or domain-specific actions (mystery-meat toolbars without visible text labels).
- Visible text labels forced onto universal, high-frequency compact controls (such as Play/Pause, Previous, Next, Mute) that already carry tooltips and accessible names.
- Unpredictable one-off composite drawings when a set needs recurring object + modifier combinations (`+`, `−`, lock, slash).
- Global `transform: scaleX(-1)` applied to every icon in RTL layouts (wrongly flipping checkmarks, clocks, or media playback), or region-specific idioms, hand gestures, and English-letter puns inside international icon sets.
- Hardcoded hex colors inside inline SVGs when `currentColor` lets icons inherit state and theme colors cleanly.

## When to use

- Drawing or specifying coherent inline-SVG functional icon sets for toolbars, navigation bars, lists, and menus.
- Auditing mismatched icon sets, blurry small icons, or confusable neighboring navigation symbols.
- Designing a compositional modifier grammar (base objects combined with actions or states).
- Deciding which controls can stand icon-only versus which require visible text labels, and testing custom metaphors quickly.
- Auditing icons for international localization and right-to-left (RTL) mirroring rules.

## When not to use

- Brand logos, wordmarks, crests, app-store icons or favicons: `brand-identity`, if installed.
- Deciding whether decorative marketing icons belong on a landing page or feature cards: `visual-hierarchy`, if installed.
- Token architecture or component system plumbing: `design-system-builder`. Explanatory diagrams or walkthrough visuals: `teaching-interfaces`. All if installed.
- A narrow question (such as a short word-capped RTL rule) needs only the direct answer, not a full icon-system spec.
- If an existing icon specification already enforces optical keylines, consistent strokes, separate small variants, clean modifier cutouts, disciplined labeling, and opt-in RTL mirroring, say so up front and limit feedback to at most a few optional verification checks.

## When facts are missing

Infer the primary display size (default `24×24` standard, `16×16` compact as starting points), target audience, and localization scope from the brief, and state assumptions in one line. Never invent comprehension-test percentages or usability metrics.

## Decisions, in order

Start at the decision the request touches.

1. **Test every icon against four real user tasks.** Default: check **first-time decoding** (can a newcomer guess it?), **repeat recognition** (distinctive enough to remember?), **fast group scanning** (unique outer silhouette among neighbors?), and **clean activation** (adequate hit target and contrast).
2. **Choose characteristic viewpoints and distinct silhouettes.** Default: draw objects from their most instantly recognizable angle (not literal front views), verify legibility as a solid silhouette at `24px`, and give peer navigation or toolbar icons unmistakably different outer contours (circle, wide horizontal, open shape, diagonal, tall) rather than five vertical rectangles with micro-lines inside. See [silhouettes, grid and sizing](references/silhouettes-grid-and-sizing.md).
3. **Lock one optical grid, stroke grammar, and `currentColor`.** Default: standardize on one `viewBox` (such as `24×24` with `2px` live-area padding as a starting point), balance visual weight using optical keylines (circles and triangles slightly wider than squares so perceived mass matches), lock one stroke width (`1.5px`–`2px` matched optically to adjacent text weight), uniform `stroke-linecap` and `stroke-linejoin`, and `stroke="currentColor"` / `fill="none"` (or consistent fill rules) with zero hardcoded hex colors.
4. **Redraw simplified geometry for small sizes.** Default: when icons appear at `16px` or smaller (dense rows, compact chips, status badges), draw a dedicated simplified `16×16` variant with fewer interior paths and pixel-aligned strokes rather than shrinking a complex `24×24` SVG; below `14px`, replace detailed icons with simple geometric status dots or short text pills.
5. **Use one compositional grammar for object + modifier sets.** Default: keep base objects clean, place recurring action/state badges (`+`, `−`, pencil, lock, alert) in one fixed corner slot (typically bottom-right) with an explicit cutout/halo separating strokes, or use a clean diagonal slash with halo for antithesis/off/blocked; cap complexity at one base + one modifier, and drop baked-in modifiers whenever button text or a live UI status badge communicates the state more clearly. See [modifiers and labeling](references/modifiers-and-labeling.md).
6. **Enforce a strict visible-label threshold and test custom symbols.** Default: allow bare icons ONLY for near-universal conventions (Search, Close, Menu, Back, Settings, Undo/Redo, Play/Pause/Skip/Mute) paired with `aria-label`, fast tooltips, and comfortable hit targets; pair every abstract, infrequent, or domain-specific command with a visible text label (marking the accompanying decorative icon `aria-hidden="true"`). Before removing a label from any custom icon, run a quick 5-person naming/matching comprehension check.
7. **Apply opt-in directional RTL mirroring and avoid cultural traps.** Default: NEVER apply global `scaleX(-1)` to all icons; mirror ONLY icons that encode reading order, directional flow, or alignment (Back, Forward, Reply, Indent/Outdent, Bulleted list, Progress), and leave non-directional objects, checkmarks, analog clocks, and media playback unflipped. Replace region-specific objects, hand gestures, animal idioms, currency bills, and English-letter glyphs (`B`/`I`/`U`) with culturally neutral, clear symbols. See [localization and RTL](references/localization-and-rtl.md).

## Judgment calls

- **Bare icon vs icon + visible label.** Default: show a visible text label beside any domain-specific, abstract, or low-frequency action. Change to bare icon only for universal conventions or compact, high-frequency media/utility bars that already provide tooltips and `aria-label` attributes.
- **Baked-in modifier icon vs separate UI badge or label.** Default: bake a modifier into the SVG only when the action recurs across a compact toolbar or list with a clean bottom-right cutout. Change to a bare base icon inside a labeled button (or a live UI dot/badge for dynamic states like syncing/error) instead of minting dozens of cluttered composite SVGs.
- **Already-clean icon spec.** Default: if the spec already gets optical keylines, consistent strokes, small-size redraws, modifier cutouts, label thresholds, and opt-in RTL right, say it is ready to ship and note at most a couple of optional edge checks.

## Output

- Deliver what was asked first: for inline-SVG HTML builds, render all icons cleanly at their target sizes (e.g., 24px and 16px) with clear labels and context previews inside 1280×800; for critiques, rank defects worst-first with concrete fixes; for choices/layouts, give a decisive split or repeatable spec.
- Strictly honor any word limit with zero filler preamble.

## Quick checks

- Do all icons share one grid, optical keyline balance, stroke width, cap/join style, and `currentColor`?
- Do neighboring icons have clearly different outer silhouettes rather than near-identical boxes?
- Are small icons (`<=16px`) genuinely simplified and pixel-aligned rather than shrunk 24px paths?
- Does every modifier follow one fixed slot and cutout rule without exceeding one base + one modifier?
- Are universal controls kept clean while domain-specific actions carry visible labels, tooltips, and accessible names?
- Is RTL mirroring strictly opt-in for directional icons (keeping checkmarks, clocks, and media play unflipped), with cultural traps removed?
- Were already-clean specs and universal media bars left free of unnecessary over-engineering?

## References

- [silhouettes-grid-and-sizing.md](references/silhouettes-grid-and-sizing.md): load when drawing inline-SVG icon sets, configuring uniform viewBox, optical keylines and strokes, separating peer silhouettes, or creating simplified 16px variants.
- [modifiers-and-labeling.md](references/modifiers-and-labeling.md): load when designing a compositional object-plus-modifier icon grammar, deciding bare icons versus visible labels, or running a 5-person comprehension check.
- [localization-and-rtl.md](references/localization-and-rtl.md): load when checking icons for international localization, replacing cultural or letter-based metaphors, or setting right-to-left (RTL) mirroring rules.
