# Logo reveals and geometry prep

Load this when specifying or polishing an animated logo reveal, video ident, or inline SVG/CSS mark animation.

## Pre-animation geometry prep

Clean artwork before writing keyframes:

- **Group by visual part:** Separate symbol primitives and wordmark paths into clean named layers/groups so independent parts can enter on distinct beats without moving unintended siblings.
- **Normalize stroke paths:** For CSS/SVG stroke-draw animations, add `pathLength="1"` on stroked paths and animate `stroke-dashoffset` from `1` to `0` (`stroke-dasharray: 1`), instead of guessing pixel lengths that break if scaled. Set `stroke-linecap` and `stroke-linejoin` intentionally (`round` vs. `butt`/`miter`) and avoid messy self-intersecting overlaps.
- **Preserve mark integrity:** Keep proportions locked (never squash or distort a geometric mark to force stretch unless the brand rules explicitly call for rubbery character motion). Never blur raster fallbacks or shrink fine hairlines below readable width.
- **Set transform origins cleanly:** In SVG, declare `transform-box: fill-box; transform-origin: center;` before any rotation or scale so elements pivot around themselves instead of the top-left `viewBox` origin. Keep rotations small and purposeful; avoid multi-turn (360–720°) spins that hurt legibility.

## Five reveal archetypes

Pick the single archetype that matches the mark's structure rather than stacking effects:

1. **Stroke draw-on:** Best for monoline marks, emblems, signatures, or route/contour symbols. Draw primary structural strokes in reading or construction order; keep draw speed crisp so the viewer never waits on slow tracing.
2. **Modular build-on:** Best for multi-part marks (bars, tiles, geometric assemblies). Bring parts in from a shared grid, baseline, or center axis using brief staggered offsets (~40–90 ms in expressive video idents) rather than random directions.
3. **Geometric mask / clip reveal:** Best for solid flat marks, architectural badges, and crisp wordmarks. Slide or wipe content cleanly out from behind an invisible mask (`clip-path` or `<clipPath>`) with zero layout shift.
4. **Compact shape morph:** Best when two simple, related primitives transform (such as a dot resolving into a geometric emblem). Match point counts and keep the morph brief (~250–450 ms) so intermediate frames never look broken.
5. **Kinetic lockup:** Governs how symbol and wordmark meet. Establish the primary anchor (usually the symbol) first, then resolve the wordmark smoothly from beside or behind a clean mask—never start both from `opacity: 0; transform: scale(0.2)` on the exact same beat.

## Starting duration bands by format

All numbers are starting points—adjust to mark complexity and beat pacing:

| Format | Total budget | End-hold | Notes |
|---|---|---|---|
| **In-app header micro-accent** | ~0.3–0.8 s | Stays resting | Non-blocking; subtle entrance or hover state only |
| **Non-blocking app splash** | ~0.5–1.0 s | Transitions cleanly | Omit on frequent daily tools |
| **Video intro/outro or social bumper** | ~1.5–3.5 s | ~0.5–1.0 s | Ensure full lockup is legible during hold |
| **Full title opener** | ~3.0–5.0 s | ~1.0+ s | Rare event/film headers only |

## Common SVG/CSS bugs to fix

- **Disappearing end state:** Removing fade-outs or `animation-fill-mode: backwards` traps that leave the SVG invisible at `t = end`. Always end with `forwards` on the crisp, complete lockup.
- **`transition: all`:** Replace with explicit composited properties (`transform`, `opacity`, `stroke-dashoffset`, `clip-path`).
- **Hardcoded colors:** Use `currentColor` or CSS custom properties (`--mark-fg`, `--mark-bg`) so light, dark, and one-color contexts work from the same vector asset.
- **Missing reduced-motion branch:** Provide `@media (prefers-reduced-motion: reduce)` that disables transforms, stroke offsets, and spins, landing immediately (or via a brief <= 150 ms opacity cross-fade) on the finished lockup.
