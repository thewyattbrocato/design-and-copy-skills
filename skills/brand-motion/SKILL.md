---
name: brand-motion
description: >-
  Use whenever shaping how a brand moves across products, video, or marketing: defining a motion identity or movement guidelines, animating a logo or intro/outro ident, cleaning up an animated SVG mark, separating productive product motion from expressive brand moments, scaling one feel from tiny icons to vertical social bumpers, syncing a reveal to an optional sound mark, or structuring W3C Design Tokens motion files with springs and fallbacks. Not for designing static marks or palettes (brand-identity, color-palette), routine app UI controls and loading states (ui-motion), non-motion design tokens (design-system-builder), or full video scene cuts and editing.
---

# Brand motion

Brand motion makes an identity recognizable in movement without slowing down everyday work. Unguided, teams either wrap every mark in the same slow elastic bounce and neon glow, or drop an unskippable video intro onto a daily utility screen.

## Do not produce

- Adjective-only motion briefs ("dynamic, modern, delightful") with no physical rules or stated trade-offs.
- Elastic overshoot, neon glows, lens flares, or 720-degree spins bolted onto a restrained flat mark.
- Blocking splash screens on frequent product tools, or slow 1+ second brand curves copied onto everyday buttons and menus.
- Logo reveals where the mark and wordmark animate at the exact same instant and fight for attention, or where the clip ends on a blank frame.
- `transition: all`, unnormalized `stroke-dasharray` guesses, or missing `prefers-reduced-motion` fallbacks in animated SVG/CSS.
- Fabricated brand-recognition, trust, or recall percentages.

## When to use

- Writing brand motion guidelines, a movement thesis, or a productive-versus-expressive split.
- Specifying, critiquing, or polishing an animated logo reveal, video intro/outro ident, splash screen, or SVG mark animation.
- Scaling one recognizable motion character across small in-app icons, product UI, web heroes, and social bumpers.
- Authoring cross-platform W3C Design Tokens (`2025.10`) motion JSON files, including spring extensions and fallbacks.

## When not to use

- Designing, redrawing, or critiquing a static logo, wordmark, or color palette: `brand-identity` or `color-palette`, if installed.
- Routine interface transitions, hover/press states, loaders, skeletons, or form errors: `ui-motion`, if installed.
- Non-motion token architecture (color, spacing, radius, themes): `design-system-builder`, if installed.
- Multi-scene video editing, camera cuts, demo cursors, or audio mixing: outside this skill.
- An explicit existing motion spec that already pairs a clear thesis with restrained, readable timing and reduced motion: leave it intact and suggest at most small checks.

## Missing facts

Start from these defaults and state assumptions in one line: flat vector mark, light and dark grounds needed, frequent product UI kept separate from rare brand moments, CSS/SVG or W3C DTCG JSON output, sound-off readable. Ask once only if interactive and missing constraints would reverse the plan; never answer with questions alone or invent research data.

## Procedure

1. **State the movement thesis and its trade-off.** Translate brand positioning into concrete motion behavior (acceleration profile, settle behavior, travel discipline, preferred axis) and name one downside the brand accepts.
2. **Split productive from expressive.** Keep routine product interactions fast and near-zero overshoot (handoff to `ui-motion`); reserve longer travel, staged choreography, and controlled overshoot for rare brand moments (video idents, launch heroes, milestone celebrations).
3. **Run the distinctiveness check.** Put a rival's logo onto your motion rules: if nothing feels wrong, cut the generic bounce/glow defaults and anchor movement in the mark's geometry or brand posture. Mark recognition claims unknown without audience testing.
4. **When animating a logo or ident, prep geometry and pick one reveal archetype.** Group clean vector layers and normalize stroke lengths before animating; pick one fit (stroke draw, modular build, geometric mask, compact morph, or sequential lockup) and stage symbol and wordmark on separate beats. See [logo reveals and geometry](references/logo-reveals-and-geometry.md).
5. **Size timing to surface and frequency.** Treat every duration as a starting point: ~0.3–0.8 s non-blocking accents in product headers, <= 1 s non-blocking app splashes (omit entirely on frequent utility tools), ~1.5–3.5 s video idents including a readable ~0.5–1.0 s end-hold. Scale motion curves sub-linearly across large size jumps rather than applying one fixed duration to both a 20 px badge and a full-bleed reel. See [identity and polarity](references/identity-and-polarity.md).
6. **When structuring tokens, separate raw scales from semantic roles.** Use W3C DTCG `2025.10` (`duration`, `cubicBezier`, `transition`), keeping `productive` and `expressive` roles separate and placing springs in `$extensions` with an explicit fallback curve. See [tokens and delivery](references/tokens-and-delivery.md).
7. **When shipping video or SVG assets, lock delivery, sound parity, and reduced motion.** Include light/dark/one-color versions, a clean resting poster frame, an optional single lockup cue for audio (never required to read), and a `prefers-reduced-motion` instant or short cross-fade fallback.

Scale strictly to the request: deliver only the artifacts asked for. A brand motion guide needs domain-grounded thesis, polarity, scaling, and checks—not unrequested token JSON or SVG export metadata. A design-system token ask needs broad productive and expressive UI/brand tokens—not video export fields. A splash-screen pushback needs workflow-grounded operational reasoning and fast in-product alternatives—not generic video-ident specs. Never cite internal skill names (`ui-motion`, `brand-identity`) inside client-facing specs; describe the rule directly.

## Judgment calls

- **App launch splash.** Default: omit blocking splash screens on daily tools and launch directly into the interface. Change only for a rare, first-run brand moment or lightweight non-blocking reveal under roughly 1 second. When rejecting a multi-second splash for an active tool, ground the answer in the user's real workflow (shift throughput, immediate input/focus readiness, hardware limits, and fast functional feedback) and never contradict yourself by placing that slow asset back onto login or app entry—redirect it to marketing pages or release videos instead, without padding with unrequested video-production specs.
- **Mark-versus-wordmark timing.** Default: reveal the mark first, then bring the wordmark to rest cleanly (or resolve the primary anchor first) with a clear offset so the eye reads one beat at a time. Change only for a single integrated monogram that reads as one unit.
- **Springs in tokens.** Default: store a spring inside `$extensions` alongside a `cubicBezier` or CSS `linear()` fallback in `$value`. Change to native spring objects only inside a single-platform codebase that never exports DTCG JSON.
- **Sound-logo sync.** Default: design the ident to read completely muted, noting one frame where an optional audio motif lands. Change only for dedicated broadcast/video deliverables where audio is guaranteed, and never autoplay UI chimes.
- **Already cohesive spec.** Default: confirm what works first and propose at most one or two targeted tightening checks rather than padding or adding decorative motion.

## Output discipline

Deliver the spec, code, tokens, or ranked critique first—no history of animation and no padding. Honor exact word, sentence, or format limits by cutting lower-value detail. In critiques, open with what works or can be saved, order issues worst-first, and call out unverified metric claims. Keep closing notes to at most two brief lines unless asked for more.

## Quick checks

- Thesis states concrete physics and an honest trade-off, not generic adjectives.
- Productive UI motion stays fast and quiet; expressive brand moments stay bounded and rare.
- Competitor-swap check catches generic defaults; no invented recognition or recall numbers.
- Symbol and wordmark never fight on the same beat; the final resting frame is crisp and complete.
- SVG uses clean layers, normalized path lengths where drawn, theme-aware color, and `prefers-reduced-motion`.
- DTCG `2025.10` tokens use valid `{value, unit}` durations, 4-number beziers, and `$extensions` + fallback for springs.
- Counts, length caps, and existing sound work were respected.

## References

- [references/identity-and-polarity.md](references/identity-and-polarity.md): load for brand motion guidelines, thesis and trade-off framing, productive-vs-expressive split, distinctiveness checks, and cross-surface scaling.
- [references/logo-reveals-and-geometry.md](references/logo-reveals-and-geometry.md): load for logo idents, reveal archetypes, pre-animation SVG prep, staging mark and wordmark, duration bands, and SVG/CSS cleanup.
- [references/tokens-and-delivery.md](references/tokens-and-delivery.md): load for W3C DTCG `2025.10` motion tokens, spring `$extensions` and fallbacks, audio sync, export variants, and reduced-motion delivery.
