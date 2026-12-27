---
name: wireframing-and-user-flows
description: >-
  Use whenever you explore structure, screen flows, or low-fidelity wireframes before visual polish, in any words or language - "wireframe this", "map the user flow", "sketch a greybox layout", "show me a couple of layout options", "what happens when this fails", "how do we annotate this for devs", "review this wireframe", "they keep arguing about colors in our wireframe review". Covers fidelity discipline, flow and wireflow mapping, divergent structural options, realistic placeholder content, edge/error/empty state coverage, review framing, and developer handoff annotations. Not for finished styled pages (generated-ui-restyle), final grid/CSS mechanics (layout-structure, responsive-layout), scored visual critiques (design-critique), or full product behavior specs (interface-behavior).
---

# Wireframing and user flows

A wireframe exists to test structure, task order, and missing paths while changes are still cheap. Models routinely miss the point in two opposite directions: either they dress an early exploration in brand palettes, gradients, and drop shadows that trick reviewers into debating aesthetics, or they fill grey rectangles with Latin placeholder text and skip every branch where things fail, wait, or start empty. Keep the fidelity intentionally rough, map the flow before detailing screens, use realistic domain words, and make every transition and non-happy state explicit.

## Do not produce

- Brand colors, decorative gradients, drop shadows, glass effects, or stock/custom illustrations inside a low-fidelity wireframe.
- Lorem ipsum, repeated identical rows ("Item 1", "Item 2"), or toy names that hide line wrapping, long titles, and real domain choices.
- Multiple layout "options" that share the same skeleton and only tweak corner radii, button positions, or search-box width.
- Happy-path-only flows with dead-end buttons or no path back to edit earlier choices.
- Developer handoff notes filled with arbitrary pixel redlines, hex codes, or font families that belong to visual design or CSS.
- Aesthetic nitpicks ("try a warmer header") when critiquing a low-fidelity wireframe, or manufactured defects when a flow already works cleanly.

## When to use

- Mapping a multi-step user flow or wireflow before building screens.
- Drawing low-fidelity greybox wireframes (text or self-contained HTML) to test screen structure, hierarchy, and edge states.
- Generating genuinely distinct structural layout options to compare before picking one direction.
- Reviewing an early wireframe, reframing stakeholder feedback toward structure, or annotating screens for engineering handoff.

## When not to use

- **Explicit request for a finished, brand-ready, or styled UI:** deliver the polished design requested; never strip explicit colors, brand styling, or high-fidelity polish back down into a greybox wireframe.
- Restyling an existing generic screen into a branded UI: `generated-ui-restyle`. Final grid, measure, and responsive CSS mechanics: `layout-structure` and `responsive-layout`.
- Scored or comprehensive visual/accessibility audits of shipped screens: `design-critique` and `ui-polish-pass`.
- Deep interaction rules, undo/save semantics, or settings behavior across an app: `interface-behavior`. Journey maps with emotions and backstage teams: `journey-and-service-mapping`. All if installed; otherwise use ordinary judgment.
- Small single-widget tweaks on an already settled screen: answer directly without forcing a full flow map.

## Procedure

Scale to the ask: a single flow question needs steps 1–2; an HTML wireframe needs steps 1, 3, and 4; a handoff or review request starts at step 5.

1. **Check the fidelity gate.** Confirm whether the task calls for low-fidelity exploration (default when structure, flow, or options are undecided) or finished visual UI (yield immediately if requested). Keep low-fidelity work strictly grayscale (`#ffffff`, `#f4f4f5`, `#e4e4e7`, `#71717a`, `#18181b`) with crisp structural boxes and system fonts.
2. **Map the flow and edge states first.** Before detailing boxes, trace entry point -> user decisions -> system branches -> success end state -> back/edit loops. Load [flows and states](references/flows-and-states.md) for wireflow structure and the required non-happy states (empty, loading, validation error, unavailable/denied, partial failure).
3. **Diverge on structure when exploring options.** If asked for alternatives, change the underlying mental model (navigation layout, task sequence, primary workspace pattern, or grouping axis), and add a brief structural trade-off note under each. Load [greybox layouts and options](references/greybox-and-options.md).
4. **Block screens with real domain words.** Give every region a clear job, establish at most three hierarchy levels in grayscale weight/size/spacing, and write realistic labels and worst-case lengths for headings, buttons, statuses, and table/list samples.
5. **Annotate for handoff or frame for review.** Pair screens with numbered behavior notes answering "what happens when..." (triggers, conditions, limits, errors, mobile stacking) without prescribing CSS styling. For reviews, state fidelity explicitly and convert vague taste remarks into structural decisions. Load [review and handoff](references/review-and-handoff.md).

## Judgment calls

- **Wireflow vs screen-only wireframe.** Default: show connected screens with labeled arrows and branch notes whenever a task spans two or more steps or conditional states. Change to a single annotated screen when one dense workspace (like a triage inbox or search portal) is the entire scope.
- **How many structural options.** Default: two to four genuinely different architectures when exploring an unsettled layout, with one pragmatic recommendation tied to the user's workload. Change to a single clear layout when the task specifies the screen pattern or asks to execute one flow.
- **HTML wireframe presentation.** Default: when building an HTML wireframe sheet, show the connected screens or side-by-side options cleanly inside a `1280x800` desktop frame with visible flow arrows, state callouts, and realistic sample data so a reviewer grasps the entire flow at a glance without scrolling past giant blocks. Change when the user asks for an interactive multi-tab prototype.
- **Critique proportionality.** Default: lead with structural blockers (premature visual polish, placeholder copy hiding layout risk, missing branches/states, unlinked actions), then name what works. Change when the submitted wireframe is already well-scoped, grayscale, realistic, and covers its failure states: say plainly that it is ready for review/handoff and offer at most two optional edge checks.

## Output discipline

- Lead directly with the requested artifact (HTML wireframe, flow diagram, option comparison, critique, or annotation spec)—no methodology lecture or preamble.
- Honor exact counts, format constraints (text-only vs HTML), and length caps.
- When building text wireframes or specs, separate screen regions, transitions, and edge states cleanly so an engineer or PM can scan each screen independently.

## Quick checks

- Fidelity matches the ask: grayscale structure for wireframes; full visual polish when explicitly asked for a finished branded page.
- Zero lorem ipsum or generic numbered filler in interactive controls, headings, or sample records.
- Every flow includes backward/edit routes and explicit empty, loading, error, and blocked/unavailable states.
- Layout options differ in architecture and include workload-grounded trade-offs, not cosmetic tweaks.
- Handoff notes cover behavior, data bounds, and failure recovery while leaving visual styling to downstream design/CSS.

## References

- [references/flows-and-states.md](references/flows-and-states.md): load when mapping multi-screen user flows, wireflows, branching recovery paths, and empty/loading/error/permission states.
- [references/greybox-and-options.md](references/greybox-and-options.md): load when generating HTML or text wireframes, building divergent layout options, choosing standard UI patterns, or writing realistic sample content.
- [references/review-and-handoff.md](references/review-and-handoff.md): load when preparing stakeholder wireframe reviews, translating subjective visual feedback into structural questions, or writing developer handoff annotations.
