# Linear builders, surface choice, modes, and diagnostics

Choose the simplest authoring surface that honestly represents the user's logic. Adding spatial panning, minimaps, and connector physics to a task that is naturally sequential slows people down and creates layout clutter for zero gain.

## Choosing the authoring surface

Match the surface strictly to topology, not visual flair:

| Surface | Use when the workflow is... | Leave out |
| --- | --- | --- |
| **Plain settings form / toggle** | One trigger producing one fixed action (for example: *when a greenhouse tank drops below 20%, send a pump-refill alert*). | Step cards, `+` insert chains, infinite canvas, minimap, ports, auto-layout. |
| **Vertical linear step list** | Strictly sequential steps (Trigger -> Filter -> Actions -> Delay), optionally with one simple inline branch or condition accordion. | Freeform x/y dragging, pan/zoom HUD, minimap, Bézier wires, port typing. |
| **Nested conditional rule tree** | Pure boolean eligibility or matching logic (combining attributes with `ALL` / `ANY` predicates) with no multi-step orchestration or delays. | Action nodes, execution edges, pan/zoom canvas, runtime scheduler chrome. |
| **2D node-based canvas** | Parallel fan-out/fan-in, multi-way `Switch` routers, explicit retry or iteration loops, error-catch branches, or free spatial grouping. | Giant multi-field forms inside nodes; blocking configuration modals. |
| **Static diagram (`technical-diagrams`)** | Read-only documentation for READMEs, specs, or PRs explaining how components relate. | Drag-and-drop editing, inspector drawers, port rules, diagnostics consoles. |

### Promotion and demotion triggers

Name the concrete structural trigger whenever recommending a lighter or heavier tier:

- **Form -> Linear list:** a single trigger gains a second ordered action, a filter gate, a delay step, or a conditional skip.
- **Linear list -> Node canvas:** the author needs two branches running in parallel and merging back together, a 3+-way router, a retry/iteration loop, or explicit per-step failure-recovery branches that read awkwardly in a tall nested list.
- **Node canvas -> Linear list:** telemetry or user review shows almost all saved flows are 2–6 straight steps with no merges or loops; demote to linear (with an optional advanced toggle) rather than forcing everyone onto a graph.
- **Rule tree -> Node canvas:** matching alone stops being enough and different matching paths must execute multi-step asynchronous actions.

Note that **linear step lists and nested rule trees are composable sibling tiers**: a sequential flow or a node canvas can embed a nested rule tree inside a single filter or condition inspector rather than forcing pure boolean logic onto extra nodes.

## Designing vertical linear step builders

A strong linear builder feels calm, scannable, and effortless to reorder without dragging wires:

- **Ordered role markers.** Tag every card with both a short text role label (`Trigger`, `Filter`, `Delay`, `Action`) and a simple geometric icon—never distinguish roles by border color alone.
- **Compact step cards.** Show the step title and a 1–2 line summary of the active setting (for example, *Episode status equals Mastered · Send feed update to Subscriber Digest*). Keep full inputs inside the side inspector.
- **Explicit `+` insert connectors.** Draw a crisp vertical connector line between consecutive steps carrying a centered `+` insert affordance (reachable by click and keyboard focus). Keep the button calm at rest and clearly outlined on hover/focus.
- **Safe reordering.** Offer drag-to-reorder only when paired with keyboard move-up/move-down controls inside the card menu or inspector, and protect the leading Trigger slot from being buried behind an Action.
- **No canvas chrome.** Do not render dot grids, zoom percentages, `Fit-to-Screen`, or minimaps around a 5-step vertical list. Standard page scrolling plus a compact container width handles navigation naturally.
- **Contextual side configuration.** Selecting a step opens or swaps the right-side inspector drawer (showing that step's fields and upstream output tokens) while the step spine remains visible on the left.

### Worked example (unrelated domain): Podcast episode publishing

A podcast team publishes a finalized recording sequentially:
1. `Trigger` — *Audio master uploaded* (source: Studio Bucket)
2. `Filter` — *Duration is greater than 120 seconds*
3. `Action` — *Generate show-notes draft* (model preset: Concise)
4. `Delay` — *Wait 1 hour* (review buffer)
5. `Action` — *Publish RSS enclosure* (feed: Main Show)

Because there is zero fan-out, merge, or loop, a vertical step spine with `+` connectors, a right-side inspector for the selected step, and a bottom dry-run strip beats a freeform graph on readability and screen real estate.

## Separating Design, Test, and Live modes

Automation builders carry real side-effect risk (sending external messages, updating billing records, paging teams). Separate three states unmistakably with text labels, icons, and distinct surface cues:

- **Design (Draft) mode:** default authoring view. Edits save continuously or explicitly with undo/redo; unsaved vs saved draft state is shown quietly beside the header title.
- **Test (Dry-run) mode:** runs against sample/sandbox payload data without triggering live external side effects. Clearly label the strip `Dry-run · Sample payload` (or equivalent), show per-step pass/skip/error status using icon + text (`Passed`, `Skipped`, `Needs input`), and display sample input/output values so authors verify downstream variables before turning the automation on. Never invent real production execution counts in mockups—mark placeholder samples clearly.
- **Live (Active) mode:** clearly displays active status (`Live` / `Paused` toggle with text label, never just a glowing green dot). Pausing is reversible; editing a live workflow should make clear whether changes apply to a draft version or immediately to running executions.

## Proactive validation and jump-to-node diagnostics

Never make authors press `Activate` and read a fleeting generic toast telling them to fix errors while leaving them to hunt across a dozen nodes or rules.

- **Inline marking at the source.** Flag incomplete or invalid nodes/steps directly on the card face with a persistent badge (icon + short text like `Missing field`, plus border style change) and inline field guidance inside the inspector.
- **Persistent error-count trigger.** Anchor a compact diagnostics badge or collapsed bottom console bar showing the exact count (for example `1 error · 2 warnings`). When zero errors exist, calm the bar down (`All checks passed` or collapsed neutral state).
- **Diagnostics drawer with jump-to-item.** Opening the console lists every issue as an actionable row naming the exact node/step/rule and what is missing (for example: *Publish RSS enclosure — Missing feed URL*). Clicking or pressing `Enter` on an issue smoothly pans and centers the canvas (or scrolls the linear list) to that item, selects it, and opens its inspector focused on the offending field.
- **Keep `Activate` / `Publish` / `Save` pressable.** Never silently disable the primary activation button with no reason (only lock it during an in-flight network request). Clicking `Activate` while issues remain should open the diagnostics drawer and focus the first blocking issue.
- **First-class failure paths (where relevant).** For side-effectful action nodes inside multi-branch canvases, support an explicit optional `On error` / `Fallback` branch edge rather than burying retry/failure policy entirely inside global settings.
