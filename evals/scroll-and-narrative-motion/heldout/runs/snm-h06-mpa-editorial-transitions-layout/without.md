Here is a production architecture for Northshore Journal’s 4-part server-rendered MPA series, designed around progressive enhancement: native HTML navigation as the baseline, Cross-Document View Transitions for magazine-like continuity, and zero scroll-jacking.

---

### 1. Cross-Document View Transitions Rules

Because this is a same-origin multi-page HTML architecture, enable CSS View Transitions Level 2 declaratively and pair it with render-blocking hints so the incoming chapter hero is ready before the browser takes its "new" snapshot.

#### Opt-in & Render Readiness
1. **Shared stylesheet opt-in (cover + all 4 chapters):**
   ```css
   @view-transition {
     navigation: auto;
   }
   ```
2. **Block the new snapshot until the chapter hero is parsed:**
   In each chapter’s `<head>`, add a render-blocking `expect` link pointing to the hero container so the browser never captures a half-parsed layout:
   ```html
   <link rel="expect" href="#chapter-hero" blocking="render">
   ```
3. **Ensure deterministic hero media geometry:**
   Preload the hero image and declare explicit `width`, `height`, and `fetchpriority="high"` with `decoding="sync"` on the chapter hero `<img>` so the morph target has final dimensions on first paint.

#### Scope Transitions by Navigation Type
Not every navigation should run a card-to-hero morph (e.g., page reloads or chapter-to-chapter next/prev links). Use `pageswap` (outgoing) and `pagereveal` (incoming) to inspect `NavigationActivation` and tag the transition with a `view-transition-type`:

| Navigation | Type | Behavior |
| :--- | :--- | :--- |
| Cover → Chapter `N` | `cover-to-chapter` | Shared-element morph from Card `N` into Chapter `N` hero; rest of page cross-fades. |
| Chapter `N` → Cover (incl. Back) | `chapter-to-cover` | Reverse morph from Chapter `N` hero back into Card `N`. |
| Chapter `N` → Chapter `N±1` | `chapter-step` | Clean document cross-fade (no card morph). |
| Reload (`navigationType === 'reload'`) | *(skipped)* | Call `event.viewTransition.skipTransition()` so refreshes stay instant. |

```js
// Shared tiny inline/module script on cover and chapter pages
function getChapterSlug(url) {
  const match = new URL(url).pathname.match(/\/series\/(part-[1-4])\/?$/);
  return match ? match[1] : null;
}

window.addEventListener('pageswap', (e) => {
  if (!e.viewTransition) return;
  const { navigationType, from, entry } = e.activation;
  if (navigationType === 'reload') return e.viewTransition.skipTransition();

  const fromCh = getChapterSlug(from.url);
  const toCh = getChapterSlug(entry.url);

  if (!fromCh && toCh) {
    e.viewTransition.types.add('cover-to-chapter');
    tagActiveCoverCard(toCh); // see Section 2
  } else if (fromCh && !toCh) {
    e.viewTransition.types.add('chapter-to-cover');
  } else if (fromCh && toCh) {
    e.viewTransition.types.add('chapter-step');
  }
});

window.addEventListener('pagereveal', (e) => {
  if (!e.viewTransition) return;
  const { from, entry } = navigation.activation ?? {};
  if (!from || !entry) return;

  const fromCh = getChapterSlug(from.url);
  const toCh = getChapterSlug(entry.url);

  if (!fromCh && toCh) {
    e.viewTransition.types.add('cover-to-chapter');
  } else if (fromCh && !toCh) {
    e.viewTransition.types.add('chapter-to-cover');
    tagActiveCoverCard(fromCh); // ensures returning Back morphs into the right card
    e.viewTransition.finished.finally(clearCoverCardTags);
  }
});
```

---

### 2. Shared-Element Naming, Grouping & Layering

#### Naming Strategy: Dynamic Active-Card Scoping
Every `view-transition-name` visible on a page must be **unique** or the transition aborts.
* **On each chapter page (static in CSS/HTML):** Give the hero elements canonical names:
  * `hero-media` (lead image container)
  * `hero-kicker` (e.g., *"Part 2"*)
  * `hero-title` (`<h1>`)
* **On the cover page (applied only to the active card):** Rather than permanently naming all 4 cards (which detaches all 4 cards into separate snapshot layers), keep `data-chapter="part-1"` … `"part-4"` on the cover cards and have `tagActiveCoverCard(slug)` apply `hero-media`, `hero-kicker`, and `hero-title` **only to the clicked/returning card** during `pageswap` / `pagereveal`. The other 3 cards stay naturally inside the `root` snapshot and fade out cleanly in place.

*(If you want a zero-JS fallback for static naming, you can instead use per-chapter names like `part-1-media` … `part-4-media` on both the cover cards and their matching chapters; dynamic scoping is cleaner because inactive cards don't detach.)*

#### Grouping with `view-transition-class`
Attach `view-transition-class` to shared element roles so timing, easing, and media fit are maintained in one place:

```css
.site-header   { view-transition-name: site-header; }
.hero-media    { view-transition-class: vt-media; }
.hero-title    { view-transition-class: vt-text; }
.hero-kicker   { view-transition-class: vt-text; }

/* Only apply morph timing during cover <-> chapter transitions */
:active-view-transition-type(cover-to-chapter, chapter-to-cover) {
  &::view-transition-group(.vt-media),
  &::view-transition-group(.vt-text) {
    animation-duration: 360ms;
    animation-timing-function: cubic-bezier(0.22, 1, 0.36, 1);
  }

  /* Prevent card-to-hero image stretching when aspect ratio changes (e.g. 4:3 -> 16:9) */
  &::view-transition-image-pair(.vt-media) {
    overflow: clip;
  }
  &::view-transition-old(.vt-media),
  &::view-transition-new(.vt-media) {
    width: 100%;
    height: 100%;
    object-fit: cover;
    overflow: clip;
  }

  /* Prevent headline font-smearing when line wrapping or scale changes */
  &::view-transition-old(.vt-text),
  &::view-transition-new(.vt-text) {
    height: 100%;
    width: auto;
    object-fit: none;
  }
}
```

#### Layering & Exclusions
* **Keep the sticky header above the morph:** Give `::view-transition-group(site-header)` a higher `z-index` (e.g., `100`) so a morphing hero image never flies over the masthead/section bar.
* **Exclude the interactive sticky map beat:** Never assign a `view-transition-name` to the mid-chapter map or its controls. Leave it inside the `root` layer to avoid expensive canvas/WebGL snapshotting and visual detachment.

---

### 3. Anchor-Jump Offset Handling (TOC & Footnotes)

Never fix sticky-header overlaps with JavaScript scroll listeners. Use CSS scroll padding and margins driven by custom properties.

#### Global Offset + Dynamic Header Height
```css
:root {
  --sticky-header-h: 56px;
  --anchor-gap: 20px;
  --sticky-map-mobile-h: 42svh;
}

html {
  scroll-padding-top: calc(var(--sticky-header-h) + var(--anchor-gap));
}
```
If the sticky section header can wrap to two lines on narrow viewports, attach a lightweight `ResizeObserver` on `.section-header` that writes `document.documentElement.style.setProperty('--sticky-header-h', `${height}px`)` so offsets stay exact.

#### Per-Target Offsets & Sticky Map Beat Collisions
* **Headings & footnotes:**
  ```css
  :is(h2, h3, .footnote-item, .footnote-ref)[id] {
    scroll-margin-top: calc(var(--sticky-header-h) + var(--anchor-gap));
  }
  ```
* **Mobile sticky map beat:** On desktop side-by-side layouts (map pinned in one column, narrative steps scrolling in the other), `scroll-padding-top` is sufficient. On mobile/stacked layouts where the map pins beneath the sticky header (`top: var(--sticky-header-h)`) and narrative steps scroll underneath it, give any anchorable map-beat steps extra clearance so TOC jumps don't tuck step copy behind the map:
  ```css
  @media (max-width: 900px) {
    .map-beat-step[id] {
      scroll-margin-top: calc(
        var(--sticky-header-h) + var(--sticky-map-mobile-h) + var(--anchor-gap)
      );
    }
  }
  ```
* **Sticky ancestor hygiene:** Never set `overflow: hidden` on ancestors of the sticky header or sticky map beat; use `overflow: clip` if horizontal clipping is required so `position: sticky` remains intact.

#### Landing Clarity & Footnote Round-Trips
* Every inline footnote reference (`<a id="fnref-4" href="#fn-4">`) should pair with a return link inside the footnote (`<a href="#fnref-4" aria-label="Back to reference 4">↩</a>`). Both directions automatically honor `scroll-padding-top`.
* Highlight the landed element with `:target` (subtle background tint or left accent border) so readers immediately spot which footnote or heading they jumped to.

---

### 4. Back-Button & Find-in-Page Integrity

#### Back-Button & bfcache Integrity
1. **Native links and hashes only:** Use standard `<a href="...">` for chapter links, TOC jumps, and footnote jumps. Do not intercept clicks with `preventDefault()` + `scrollIntoView()`, which strips hash entries from session history and breaks using Back to return from a footnote.
2. **Keep bfcache eligible:**
   * Do not attach `unload` or `beforeunload` listeners.
   * Do not serve chapter HTML with `Cache-Control: no-store` (use `no-cache` or `max-age` with `ETag` if revalidation is needed).
   * Pause active map animations or timers in `pagehide` (when `event.persisted` is true) and resume in `pageshow` / `pagereveal`.
3. **Respect OS swipe-back gestures:** On iOS Safari and Android predictive back, the browser suppresses `event.viewTransition` automatically when it runs a native swipe transition. Guarding `pageswap`/`pagereveal` with `if (!event.viewTransition) return;` prevents double animations.
4. **Preserve native scroll restoration:** Leave `history.scrollRestoration` at `'auto'` so returning to the cover or a previously scrolled chapter lands at the reader's exact reading position.

#### Find-in-Page (`Cmd/Ctrl+F`) Integrity
1. **Real DOM text everywhere:** Keep all article prose, footnote bodies, and map-beat step copy in normal server-rendered HTML—never render editorial text solely inside `<canvas>`/WebGL map layers.
2. **Never scroll-jack the sticky map beat:** Lay out the map beat's narrative steps in standard vertical document flow and drive map state changes with `IntersectionObserver` (updating the sticky map as each step enters the active band). Because scrolling stays 100% native:
   * `Cmd/Ctrl+F` can jump directly to any word inside a map step.
   * When the browser jumps to that match, `IntersectionObserver` immediately fires and syncs the sticky map to the matching geographic beat.
   * `scroll-padding-top` keeps the highlighted match clear of the sticky header.
3. **Expandable notes / methodology drawers:** If any footnotes, data tables, or transcripts are collapsed by default, use native `<details>` or the `hidden="until-found"` attribute (listening to `beforematch` to toggle open state) rather than `display: none`, so Find-in-Page can still search and auto-reveal them.

---

### 5. Reduced-Motion Behavior

Honor `@media (prefers-reduced-motion: reduce)` across all three motion surfaces—page transitions, anchor jumps, and the interactive map—without breaking navigation or layout:

1. **Cross-document view transitions (no spatial morphing):**
   Disable all card-to-hero scaling/translation. Either cut immediately (`animation: none`) or keep only a brief, non-spatial opacity cross-fade on `root`:
   ```css
   @media (prefers-reduced-motion: reduce) {
     /* Unset shared-element names so nothing flies or scales across the viewport */
     .hero-media,
     .hero-title,
     .hero-kicker {
       view-transition-name: none !important;
     }

     /* Fast, gentle opacity-only dissolve (or use `animation: none` for an instant cut) */
     ::view-transition-old(root),
     ::view-transition-new(root) {
       animation-duration: 120ms;
     }
   }
   ```
2. **In-page anchor scrolling:**
   Only enable smooth scrolling when motion is allowed:
   ```css
   @media (prefers-reduced-motion: no-preference) {
     html {
       scroll-behavior: smooth;
     }
   }
   ```
   Under `reduce`, TOC and footnote jumps land instantaneously, and `:target` highlights use a static color/border cue rather than a pulsing keyframe animation.
3. **Sticky map beat:**
   Keep `position: sticky` (layout anchoring, not vestibular motion), but check `window.matchMedia('(prefers-reduced-motion: reduce)').matches` in the map controller:
   * Swap `map.flyTo()` / animated pan-zoom transitions for instant `map.jumpTo()` (or static layer/marker swaps).
   * Disable any scroll-linked parallax or continuous ambient map animations.

---

### Quick QA Verification Checklist
- [ ] **Cover → Chapter → Back:** Card `N` morphs into Chapter `N` hero; pressing Back morphs back into Card `N` without scrolling the cover to the top.
- [ ] **Chapter → Chapter & Reload:** Sequential chapter links cross-fade cleanly without morphing; `Cmd/Ctrl+R` skips the transition.
- [ ] **TOC & Footnote round-trip:** Clicking a TOC item or footnote clears the sticky header (and mobile sticky map); clicking `↩` or pressing Back returns cleanly to the inline reference.
- [ ] **Find-in-Page:** Searching for a phrase inside a mid-chapter map step scrolls directly to the text, clears the sticky header, and updates the sticky map to that step’s view.
- [ ] **Reduced Motion (`prefers-reduced-motion: reduce`):** Zero spatial morphing, instant anchor jumps, and instant map state updates (`jumpTo`).
- [ ] **Unsupported browsers (e.g., Firefox):** Standard MPA links, sticky offsets, back-button history, and map beats all work with zero console errors.
