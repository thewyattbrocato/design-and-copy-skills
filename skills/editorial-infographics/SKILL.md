---
name: editorial-infographics
description: >-
  Use when designing, structuring, recomposing or reviewing standalone editorial infographics, visual fact sheets, news cards, comparison explainers, timelines or fixed-ratio graphic posters (HTML, inline SVG or layout spec), in any words - "turn these facts into an infographic", "design a visual explainer card", "make a comparison graphic for social", "review this poster before we publish", "adapt this explainer for portrait and square". Covers evidence packs and source attribution, matching one structural spine to the story, clean inline SVG layout, multi-ratio recomposition, and restrained animated explainer sequencing. Not for a single quantitative chart (chart-design), slide decks (presentation-design), logos or icons (brand-identity), general web page grids (layout-structure), or live monitoring KPI screens.
---

# Editorial infographics

An editorial infographic turns one verified body of facts into one self-contained visual explanation a reader can grasp in seconds. Left alone, a model wraps a single chart in poster chrome, packs unrelated trivia into rainbow boxes, invents plausible percentages to fill empty slots, or shrinks a wide graphic until labels turn unreadable. This skill locks down the evidence and the single structural spine before drawing anything.

## When to use

- Building a standalone visual explainer, fact sheet, timeline, process strip, myth-vs-reality sheet or side-by-side comparison poster (self-contained HTML/SVG or detailed spec).
- Choosing which visual topology fits a multi-element brief.
- Critiquing an existing infographic, social card or handout for narrative focus, missing sources, visual clutter or deceptive encoding.
- Recomposing one infographic across landscape, square and portrait aspect ratios without losing legibility or facts.
- Planning a short animated web explainer driven by supplied data, with reduced-motion and static fallbacks.

## When not to use

- One standalone chart, trend line, scatter plot or sparkline: use `chart-design` if installed. If the user asks for a plain minimal chart, deliver just the chart with no poster wrapper, icon strip or callout cards.
- Live operational dashboards, wallboards or 24/7 monitoring displays that refresh continuously: editorial poster styling hurts distance legibility and exception scanning. Say so directly and recommend a quiet, high-contrast operational display instead.
- Multi-slide spoken talks or readout decks: use `presentation-design` if installed.
- Page grids for websites, articles or catalogs, or pure container layout rules: use `layout-structure` if installed.
- Logos, wordmarks, favicons or brand marks: use `brand-identity` if installed.
- Interface color ramps or brand theming systems: use `color-palette` if installed.
- Fact-checking prose claims outside a visual graphic: use `honest-claims` if installed.
- An explicit user request or house style overrides any default below; follow it and flag any misleading or unreadable consequence once.

Scale the work to the prompt. A quick publish-readiness check needs a clear verdict and concrete fixes, not a full mockup.

## Procedure

Work through these steps in order; skip what the prompt already settles.

1. **Confirm it should be an infographic.** If the brief is one simple chart, deliver a bare chart. If it is a live status wallboard, decline poster styling and explain why.
2. **Build the evidence pack first.** List every supplied fact, number, unit, date, comparison base, quote and source verbatim. Separate verified supplied facts from unsupported claims and missing items. Never invent percentages, costs, rankings, citations or rounding changes. Mark gaps visibly with bracketed placeholders (for example `[source]`, `[date]`, `[pending confirmation]`) or cut the unsupported claim. Details in [topologies and evidence](references/topologies-and-evidence.md).
3. **Write one headline takeaway.** One sentence stating the core point the supplied evidence actually supports. If the facts do not support a sweeping claim, narrow the headline to match them. Drop trivia that does not serve that takeaway.
4. **Pick one matching structural spine.** Choose one topology that reflects the relationship in the data: parallel comparison, sequential flow/timeline, myth-vs-reality pairing, ranked breakdown, labeled anatomy, or part-to-whole composition. Do not combine unrelated chart widgets into a mosaic. See [topologies and evidence](references/topologies-and-evidence.md).
5. **Lay out hierarchy and visual craft.** Order top to bottom or left to right: takeaway headline (plus short subtitle framing scope), core visual spine and direct labels, concise context notes, and visible source/basis footer. Use restrained color (neutrals plus one primary accent, or two paired hues only when contrasting two sides), generous negative space, flat solid shapes, and horizontal readable text. For SVG markup, framing and aspect ratios, load [svg and multi-ratio](references/svg-and-multi-ratio.md).
6. **Recompose for every requested ratio.** For portrait, square and landscape outputs, reflow the grid, stacking direction and text sizes per canvas rather than scaling down or cropping away content. Keep source lines and core facts intact across every size.
7. **Add motion only when asked.** When building an animated explainer, reveal elements in reading order from a true zero/baseline, tie counters strictly to supplied values with no overshoot, pause on the final complete frame, and preserve full meaning under `prefers-reduced-motion` and static export. Load [motion and review](references/motion-and-review.md).
8. **Run the quick checks** before replying. For critiques, follow the audit checklist in [motion and review](references/motion-and-review.md).

## Judgment calls

**Evidence gaps.** Default: include only supplied numbers, dates and attributions; replace missing fields with visible bracketed placeholders or drop the unsupported claim and state the gap plainly. Change only when the user supplies verified sources. When external claims lack study title, year, scope or link while being framed as authoritative proof, declare the graphic **not ready to publish**.

**Palette.** Default: quiet neutral canvas, dark charcoal ink, muted grays for structure and context, and **one** main accent hue to carry focus (or a restrained pair for a two-sided comparison or myth-vs-reality split). Change when a house brand palette or semantic good/bad distinction is required. Never assign every box a saturated rainbow color or rely on color alone to encode meaning.

**Data visuals inside an infographic.** Default: apply honest encoding rules to every embedded bar, proportion or timeline mark (bars start at zero, equal time steps where spacing implies duration, direct labels next to marks, no 3D or decorative gauges). Change only when a non-proportional step diagram is explicitly labeled as conceptual rather than quantitative.

**Typography and export floor.** Default starting point: body/label text readable at the final displayed pixel size (typically 14-16px equivalent on web/social cards around 1080px wide, 9-10pt floor for printed handouts), crisp hierarchy from headline down to footer, all text horizontal. If content overflows a fixed ratio, cut words or split into a sequence/carousel rather than shrinking below the floor.

**Multi-ratio export.** Default: recompose layout per aspect ratio (stacking, card grid or multi-card sequence). Never blindly scale down a wide graphic to fit a narrow feed or center-crop columns out of a comparison.

**Animation.** Default: static. Add motion only when the prompt requests an animated explainer or reveal sequence.

**Minimal requests.** Default: when a user asks for one plain chart with no poster framing, drop the infographic wrapper completely and return the clean chart alone.

## Common failures

| Symptom | Fix |
| --- | --- |
| Unrelated metrics packed into colorful boxes with mismatched chart widgets | Cut to one takeaway spine or split into separate pieces |
| Sweeping headline backed only by an unrelated internal count | Narrow the headline to what supplied evidence actually proves |
| Vague attribution ("unnamed studies") or missing base/period | Require title, year, scope/denominator, or hold with explicit placeholders |
| Shaded 3D pies, radial gauges, rainbow gradients, filler quotes | Flat honest bars/dots, muted neutrals, one accent, cut decorative noise |
| Parallel comparison with unmatched rows or missing units | Align identical attributes row-by-row with matching units and order |
| Planned/future milestone styled as completed fact | Mark visually as target/pending (dashed/hollow/label) and keep open gaps explicit |
| Wide desktop explainer shrunk to 7px text or cropped for vertical social | Recompose into stacked rows, vertical flow or multi-card sequence |
| Animated counters overshooting target values or hiding data without JS | Animate monotonically to exact supplied figures; default final state on reduced motion |
| Editorial poster styling pushed onto a live KPI TV wallboard | Refuse poster styling; recommend high-contrast, fixed-slot exception scanning |
| Single simple bar chart wrapped in hero KPI cards and icons | Strip poster chrome and return the bare sorted chart |

## Quick checks

- Does the piece actually warrant an infographic (not a bare chart, slide deck or live dashboard)?
- Does one headline sentence summarize the actual supported takeaway?
- Is every number, date, unit, percentage base and quote copied verbatim from supplied facts, with gaps explicitly marked and zero invented filler?
- Are source name, date/period and estimate/basis visible in the footer?
- Does the visual spine match the content relationship (timeline, comparison, myth-vs-reality, process, ranked list, anatomy)?
- Is the palette restrained (neutrals + one accent) with flat shapes and no meaning carried by color alone?
- Are all labels horizontal, non-overlapping, legible at target display/export size, and inside safe margins?
- Are future/unconfirmed items visually distinguished from completed facts?
- For multi-ratio asks, is each ratio recomposed rather than shrunk or cropped?
- For animated asks, are reveals reading-ordered, accurate, held on the final frame, and safe under reduced motion?

## References

- [topologies-and-evidence.md](references/topologies-and-evidence.md): load when auditing supplied facts, deciding whether a draft is publish-ready, picking a structural spine, or designing a comparison/timeline/myth-vs-reality/process explainer.
- [svg-and-multi-ratio.md](references/svg-and-multi-ratio.md): load when writing HTML/inline SVG markup, setting margins and export text floors, or recomposing one graphic across landscape, square and portrait ratios.
- [motion-and-review.md](references/motion-and-review.md): load when planning an animated data reveal or critiquing an existing infographic draft, poster or wallboard proposal.
