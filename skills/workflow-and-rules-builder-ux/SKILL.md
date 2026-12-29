---
name: workflow-and-rules-builder-ux
description: >-
  Use when designing, building, choosing, or reviewing interactive automation
  and rule authoring interfaces: node-based workflow canvases, linear
  trigger-filter-action step builders, and nested AND/OR conditional rule
  editors. Covers picking a form, linear list, rule tree, or node canvas by
  topology; spatial grids, bounded pointer-centered zoom, Fit-to-Screen HUDs,
  and auto-hiding minimaps; compact nodes with contextual slide-over
  inspectors; padded typed ports, smart-drop menus, edge insertion, and
  auto-layout; diagnostics drawers with jump-to-node links; dry-run vs live
  modes; and grouped boolean rule trees with type-matched inputs and live
  plain-language summaries. Not for static documentation diagrams
  (technical-diagrams), low-fidelity screen sketches
  (wireframing-and-user-flows), storefront filter sidebars or site taxonomy
  (information-architecture), data charts (chart-design), or standalone
  general forms (form-design).
---

# Workflow and rules builder UX

Interactive automation builders fail in two opposite ways: either they force a sprawling node canvas onto a tiny sequential task, or they ship a fragile infinite plane where inputs crowd every card, wires snap blindly, errors vanish in a toast, and boolean logic leaves precedence ambiguous. Match the editor surface to the actual branching topology, keep the graph readable while people edit, make connections and diagnostics forgiving, and make nested boolean rules unmistakable without color alone.

## When to use

- Designing, prototyping, or auditing interactive node-based workflow, pipeline, or automation canvases.
- Building or reviewing vertical linear trigger-filter-action builders.
- Designing or fixing nested `AND`/`OR` conditional rule and eligibility editors.
- Choosing between a plain form/toggle, linear step list, nested rule tree, and 2D node canvas.
- Specifying wiring, port hit targets, pan/zoom HUDs, minimaps, inspectors, dry-run modes, diagnostics drawers, or keyboard accessibility for an automation studio.

## When not to use

- Static or read-only architecture, sequence, state, or schema diagrams for docs and READMEs: use `technical-diagrams` if installed (do not add drag handles, inspectors, minimaps, or builder chrome to documentation diagrams).
- Low-fidelity greybox screen exploration before visual polish: use `wireframing-and-user-flows` if installed.
- Quantitative charts, funnels, or Sankey graphics: use `chart-design` if installed.
- General form fields, checkout flows, or standalone settings screens outside workflow/rule authoring: use `form-design` if installed.
- Storefront faceted catalog filters or site-wide navigation taxonomy: use `information-architecture` if installed.
- Broader app-wide undo, save, and mode conventions: use `interface-behavior` if installed.
- Explicit product requirements, existing design-system components, or platform conventions override defaults here. When a submitted builder or rule editor already works well, say so plainly and limit tweaks to at most one or two concrete notes.

## Do not produce

- An infinite pan/zoom node canvas, minimap, or Bézier wire graph for a single trigger-to-action rule or a strictly sequential workflow with no merges, loops, or multi-way splits.
- Multi-field configuration forms crammed directly inside canvas node cards.
- Centered blocking modals that obscure the workflow graph while configuring a step.
- Tiny unpadded connection dots, silent wire rejections, or color-only indicators for node type, port compatibility, combinators, or errors.
- Flat per-row `AND`/`OR` dropdowns with ambiguous precedence, or raw text boxes for numeric, boolean, date, or enum rule values.
- Silently disabled `Activate` or `Save` buttons, or fleeting toasts that fail to identify or jump to the broken node or rule.
- Invented metrics, SLA numbers, or fake runtime telemetry; use realistic labeled placeholders when data is unsupplied.

## Procedure

Scale to the task: a surface-choice question stops at step 1; a rule-editor task runs steps 1 and 4; a canvas build covers steps 1–3 and 5–6; a focused audit covers only the defects present in the supplied artifact—do not pad an audit with surface-choice lectures or unrelated mode sections the brief never asked for.

1. **Pick the lightest authoring surface by topology.** Choose between a plain settings form/toggle, vertical linear step list, nested rule tree, or 2D node canvas, and name what complexity change would move the feature up or down a tier. Load [references/linear-and-surface-choice.md](references/linear-and-surface-choice.md).
2. **Ground the canvas and keep editing contextual.** For 2D canvases, add a subtle dot or fine line grid, pointer-centered bounded zoom, a corner HUD with Fit-to-Screen, and an auto-hiding minimap. Keep node cards compact and glanceable; open step settings in a right-side slide-over inspector that leaves upstream nodes visible. Load [references/canvas-and-wiring.md](references/canvas-and-wiring.md).
3. **Make connections, branches, and cleanup forgiving.** Align directional ports with layout flow, pad invisible hit targets beyond the visible dot, validate port types live with plain rejection reasons, open a pre-filtered add-node menu when a wire drops on empty space, reveal midpoint edge actions (`+` insert, delete), label every conditional branch explicitly, and offer one-click auto-layout. See [references/canvas-and-wiring.md](references/canvas-and-wiring.md).
4. **Scope boolean rules visually and match controls to types.** Default to group-level `Match ALL` / `Match ANY` containers (never ambiguous flat per-row combinators), indent with a rail or subtle alternating tint, pair distinct text/badge cues with any color shift, match every value input to its field's data type, cap nesting cleanly, handle empty/ungroup/type-change edge cases explicitly, and show a live plain-language summary marking incomplete clauses honestly. Load [references/rule-builders.md](references/rule-builders.md).
5. **Separate modes and wire actionable diagnostics.** Distinguish Design, Test (dry-run with sample payloads), and Live modes visibly. Mark broken nodes or rules inline and surface a persistent error-count badge plus a diagnostics drawer (or inline error jump-links) that pans/focuses straight to the failing item. Keep `Activate`, `Publish`, or `Save` pressable so clicking reveals exact errors instead of leaving a dead button.
6. **Verify keyboard, grayscale, and undo paths.** Confirm non-drag keyboard routes exist for node traversal, adding, and connecting; group drags into single undo steps; announce edits and errors to assistive technology; and check that category, branch, combinator, and error states read clearly without color alone.

## Judgment calls

- **Surface selection.** Default to a plain card/toggle for one trigger and one action, a vertical linear step list for straight sequences (or a single minor inline condition), a nested rule tree for pure boolean matching with no external actions, and a 2D node canvas only when users need parallel fan-out/fan-in, multi-way switches, loops, or free spatial grouping.
- **Inspector vs modal.** Default to a contextual right-side slide-over inspector (starting width around 380–460px on desktop) so upstream labels and variable chips remain visible; change to a full view only on narrow mobile screens or when a code editor genuinely demands full width.
- **Minimap visibility.** Default to showing an interactive minimap when the graph spans beyond one screen or exceeds roughly 7–10 nodes with branching; collapse or hide it whenever the entire workflow fits comfortably in the viewport.
- **Combinator model.** Default to group-level combinators (`Match ALL` / `Match ANY` per container) so parentheses match visual nesting; change to independent row combinators only for legacy expression compatibility where explicit precedence brackets are still drawn around every sub-expression.
- **Save and Activate availability.** Default to keeping primary `Save`, `Apply`, or `Activate` buttons pressable (except while a request is in flight) and routing clicks with unresolved issues straight into the diagnostics drawer or first incomplete row; never strand users with a silently disabled button.
- **Non-color encoding.** Default to pairing every semantic color (node category, port type, `ALL`/`ANY` badge, live/test/error state) with a text label, icon, shape, or border style so grayscale and color-blind scanning stays reliable.

## Output discipline

- Lead directly with the requested mockup, spec, surface recommendation, or ranked audit findings—no preamble lecture.
- For **audits/critiques**, state the severity-ranking rationale briefly upfront, note how compounding defects interact, keep each defect's fix unified (do not split core fixes into a trailing appendix), and call out what already works and should stay.
- For **surface-choice questions**, deliver one compact table or crisp per-item verdict—do not duplicate promotion/demotion triggers across both a table and repeated prose.
- For **HTML mockups**, build a single self-contained file with inline CSS/SVG, system fonts only, zero external requests, and exact user-supplied node/rule labels with zero invented rules or thresholds. Render all primary structure and initial state directly in static semantic HTML/SVG so a script error can never blank the screen (add JavaScript only for optional progressive interactivity). Budget height explicitly for `1280x800` (`min-height: 0` on flex/grid panes, compact padding) so no card, inspector field, or summary bar clips or overlaps.
- For **interaction specs**, describe observable behaviors and edge-case recovery without dumping unneeded CSS.
- For **surface pushback**, answer concisely, recommend the lighter right-fit interface, and name the exact topology change that would justify upgrading later.

## References

- [references/linear-and-surface-choice.md](references/linear-and-surface-choice.md): load when picking between a form, linear step list, rule tree, or node canvas; designing linear trigger-filter-action builders; separating Design/Test/Live modes; or designing validation drawers and jump-to-node diagnostics.
- [references/canvas-and-wiring.md](references/canvas-and-wiring.md): load when building or reviewing 2D node canvases: spatial grids, pan/zoom bounds, Fit-to-Screen HUDs, minimaps, compact node anatomy, slide-over inspectors, variable chips, port hit targets, typed wiring, smart-drop menus, edge insertion, auto-layout, undo grouping, and keyboard/ARIA accessibility.
- [references/rule-builders.md](references/rule-builders.md): load when designing, building, or auditing nested `AND`/`OR` conditional rule editors: group scoping, type-matched inputs, nesting caps, negation handling, ungroup vs delete, empty-group cleanup, field-type switches, and live plain-language summaries.
