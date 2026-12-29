### Ranking rationale

Defects are ranked by **(1) silent failure and hard task blockage**, **(2) graph readability, context loss, and secret exposure across a 16-node flow**, and **(3) navigation and spatial-precision friction**. Each defect includes its unified fix directly below—covering layout, live feedback, edge-case recovery, and keyboard/non-color access.

| Rank | Severity | Spec defect | Primary failure mode |
| :--- | :--- | :--- | :--- |
| 1 | Critical | 5×5px untyped ports; silent wire disappearance | Breaks core authoring action continuously; fails silently |
| 2 | Critical | 4-second generic `Deploy` error banner | Hard dead-end at publish with no recovery path across 16 nodes |
| 3 | High | All 12 controls embedded on every node card | Destroys graph legibility (192 inline controls) and exposes `auth token` |
| 4 | High | Blocking centered `Configure` modal with dark backdrop | Severs upstream/branch context during editing |
| 5 | Medium-High | Unbounded viewport-center zoom; no readout or Fit-to-Screen | Strands users off-canvas with no recovery |
| 6 | Medium | Infinite blank white plane; no grid or alignment snap | Removes panning optical flow and forces jittery alignment |

---

### Ranked defects and unified fixes

#### 1. 5×5px untyped connection ports with silent wire disappearance *(Critical)*
- **Impact:** 5×5px targets with no hover growth or zoom padding are error-prone at 100% zoom and nearly unclickable when zoomed out. Without live type checking or rejection feedback, dropping a `boolean` output onto an `array` input silently deletes the wire—leaving users unable to tell whether they missed the port or violated a schema rule. Drag-only wiring also excludes keyboard and touch users.
- **Unified fix:**
  - **Flow-aligned, zoom-invariant hit targets:** Place inputs consistently on the left and outputs on the right (matching execution direction). Keep visible port dots crisp (`8–12px`), wrapped in an invisible **screen-space** hit zone of at least `~24×24px` on pointer devices (`~40–44px` on touch) that scales inversely with zoom so zooming out never shrinks ports into specks. Add hover/focus ring expansion and a gentle magnetic snap radius when dragging near a compatible port.
  - **Live, non-color type validation:** While dragging a wire, highlight compatible target ports (distinct ring + type tag + shape cue) and dim/mark incompatible targets (e.g., crossed ring and reduced opacity—never color alone). Style the active wire to reflect compatibility. Enforce cardinality and cycle rules (no input connections into a trigger/source node; no unintended self-loops), and flag downstream schema drift explicitly whenever an upstream output changes.
  - **Never fail silently:** On an incompatible drop (such as `boolean` → `array`), cancel the wire cleanly and show a brief anchored inline rejection message plus a polite screen-reader live-region announcement explaining *why* (e.g., *"Cannot connect boolean output to array input"*).
  - **Smart-drop & edge controls:** Dropping an outgoing wire onto empty canvas opens a compact, pre-filtered **Add node** menu positioned at the drop point showing only nodes that accept that output type; selecting one inserts and auto-wires in one step (`Escape` cancels). Hovering or focusing an edge reveals a midpoint action chip with `+` (insert a step between source and target) and unlink/delete. Label conditional branch outputs directly beside their handles.
  - **Keyboard & undo parity:** Expose upstream/downstream connection pickers inside the node inspector (filtered to type-compatible targets), make edges focusable with descriptive labels (source, target, branch/type) and `Delete`/`Backspace` removal (guarded while typing in form inputs), and group each wire creation or reconnection into one undo step.

#### 2. 4-second generic `Deploy` banner (`Cannot deploy invalid graph`) *(Critical)*
- **Impact:** On a 16-node pipeline with two unconfigured steps, a transient 4-second banner forces a blind manual scan of every node and disappears before the user can act—giving zero clue which nodes failed or which fields are missing.
- **Unified fix:**
  - **Persistent inline markers on nodes:** Mark each invalid or unconfigured node directly on the canvas card with a non-color cue: thickened/dashed border plus an icon and short text badge (e.g., `Unconfigured` / `Missing field`), paired with inline field-level messages inside the inspector.
  - **Persistent diagnostics badge & drawer:** Add a persistent corner or bottom diagnostics bar displaying exact counts (e.g., `2 errors`, calming to `All checks passed` when zero). Expanding it lists every issue as an actionable row naming the exact node and problem (e.g., `<Node name> — Missing auth token`, `<Node name> — Empty SQL query`). Never auto-dismiss blocking deploy errors on a timer.
  - **Jump-to-node recovery:** Clicking or pressing `Enter` on any diagnostics row smoothly pans and centers the viewport on that node (accounting for open inspector/HUD chrome), selects it, opens its inspector, and places focus on the offending field—announcing the jump via a polite live region.
  - **Route pressable `Deploy` straight into diagnostics:** Keep `Deploy` pressable (disabled only while a request is in flight). Clicking it with unresolved issues opens the diagnostics drawer and jumps immediately to the first blocking node.

#### 3. All 12 configuration controls embedded directly on every node card face *(High)*
- **Impact:** Sixteen nodes × 12 controls puts **192 live form controls** directly on the canvas. Cards balloon far beyond screen scale, destroying topology readability. Putting `auth token` on every card leaks secrets in screen shares and screenshots. Repeating pipeline-level controls (`cron schedule`, `dry-run toggle`, `version note`, `SLA target`) on every node conflates step configuration with workflow policy and duplicates the separate `Configure` entry point.
- **Unified fix:**
  - **Compact, glanceable node cards:** Strip all 12 controls off the card face. Display only: (1) category header (icon + short role tag + editable title), (2) status cue (e.g., `Configured`, `Needs input`, `Paused`—icon + text + border style), (3) 1–2 short active-setting summary lines (e.g., table or query target—never raw secrets or full SQL bodies), and (4) labeled directional ports.
  - **Four distinct non-color node states:** Differentiate `default`, `hover`, `selected` (high-contrast ring), and `error` (dashed/thickened border + badge) via border weight/style and text cues, not color alone.
  - **Re-scope all 12 controls without removing capabilities:**
    - *Per-node inspector (grouped into tabs or collapsible sections such as Basics, Execution, Reliability, Notifications/Metadata):* **auth token** (masked secret or vault reference—never plaintext on canvas), **SQL query box**, **concurrency cap**, **backoff curve**, **timeout**, and step-specific overrides only if needed for **owners**, **Slack channel**, and **tag list**.
    - *Pipeline-level settings / header / run bar (with optional node-level override only where truly required):* **cron schedule** (Trigger node or workflow schedule bar, not repeated across 16 steps), **dry-run toggle** (separate dry-run/test trigger rather than a toggle on every card), **version note** (prompted on save/deploy or version history), and **SLA target** (pipeline-level policy with optional per-step override in the inspector).

#### 4. Centered blocking `Configure` modal with dark backdrop *(High)*
- **Impact:** Covering the entire canvas hides upstream node names, branch labels, neighboring edges, and which of the 16 nodes is being configured—forcing authors to configure SQL queries, auth bindings, and routing from memory.
- **Unified fix:**
  - **Contextual right-side slide-over inspector:** Replace the modal and backdrop with a persistent right-side panel (starting desktop width `380–460px`; full sheet only on narrow mobile viewports). Selecting any node updates the inspector in place while keeping the workflow graph visible and interactive on the left. Reserve an expandable wider pane only as an optional toggle for complex `SQL query box` editing—never as the default blocking dialog.
  - **Upstream variable chips with context:** Surface clickable upstream output tokens inside the inspector grouped by source node, each labeled with its data type tag and a sample value placeholder when available so authors do not guess field names.
  - **Focus & shortcut safety:** Return keyboard focus to the selected node when closing the inspector (`Escape`), and disable graph-level `Delete`/`Backspace` shortcuts whenever focus is inside an inspector text input so editing a query or note cannot accidentally delete a node.

#### 5. Unbounded viewport-center zoom with no percentage readout or Fit-to-Screen *(Medium-High)*
- **Impact:** Scrolling pivots around the viewport center, flinging the node under the pointer off-screen. Unbounded zoom lets users lose the graph to microscopic dust or a blank patch, with no percentage readout to reset to `100%` and no `Fit-to-Screen` action (or minimap) to relocate a 16-node flow.
- **Unified fix:**
  - **Pointer-centered, bounded zoom:** Anchor wheel/pinch zoom at the cursor focal point so the node beneath it stays fixed. Clamp zoom to a bounded range (starting range e.g. `15%–250%` or `10%–400%` depending on graph density).
  - **Corner view-controls HUD:** Place a compact HUD in the bottom-left corner (clear of the right inspector and bottom diagnostics bar) containing accessible zoom out (`-`) and zoom in (`+`) buttons, a clickable zoom percentage readout (`100%` resets zoom), and a `Fit to screen` action (`Cmd/Ctrl+0` or `Shift+1`, optional `Shift+2` for fit-selection) that frames the graph inside the **unoccluded canvas region**—subtracting the open inspector, diagnostics bar, and HUD footprint plus breathing margin. Add a concise keyboard-shortcuts trigger and optional lock/read-only toggle.
  - **Auto-hiding interactive minimap:** Show a compact minimap in a free corner once the 16-node flow spans past the viewport (roughly beyond 7–10 branching nodes). Support click-to-recenter and viewport-rectangle dragging, reflect semantic borders (selected/error states, not color flecks alone), hide or collapse when the whole graph fits on screen, and mark decorative minimap SVG `aria-hidden="true"`.
  - **Auto-layout & focus auto-pan:** Provide one-click layered DAG auto-layout (saved as a single undo step) to untangle 16-node flows, and auto-pan the canvas whenever `Tab` / `Shift+Tab` focus lands on an off-screen node.

#### 6. Infinite blank white plane with no background grid or alignment snap *(Medium)*
- **Impact:** Without spatial texture, panning gives zero optical-flow feedback (users cannot judge motion distance or speed), parallel branches lose visual alignment cues, and dragging nodes requires tedious pixel nudging.
- **Unified fix:**
  - **Subtle grounding grid:** Render a quiet dot matrix or fine light grid behind the graph that scales cleanly (stepping or fading at low zoom to prevent clutter) so panning produces immediate motion feedback.
  - **Optional snap & grouped undo:** Provide toggleable grid snapping (starting step `16px` or `20px`) while dragging, with optional alignment guides. Record each complete drag, multi-node move, or arrow-key nudge burst as **one** undo/redo entry rather than one per mousemove pixel.
  - **Pan cues & keyboard nudging:** Support trackpad two-finger pan, `Space`+drag, and middle-mouse drag with clear `grab` / `grabbing` cursors. Let keyboard users select a focused node (`Enter`/`Space`) and nudge with arrow keys (`Shift+Arrow` for larger grid steps).

---

### How these defects compound

- **Bloated cards (#3) × ungrounded navigation (#5, #6):** 192 embedded controls inflate a 16-node graph far beyond one screen; scrolling zooms around the viewport center across a featureless white plane with no grid, readout, minimap, or `Fit-to-Screen` to recover.
- **Unbounded zoom (#5) × tiny untyped ports (#1):** Zooming out to see the bloated graph shrinks 5×5px ports into specks, and silent wire disappearance prevents telling a missed hit from a `boolean` → `array` rejection.
- **Bloated cards (#3) × blocking modal (#4) × 4-second `Deploy` banner (#2):** Users face redundant inline + modal editing paths, lose sight of upstream nodes whenever `Configure` opens, and must hunt blindly across 16×12 fields for two broken nodes after the error banner vanishes.

### What already works and should stay

- **Pressable `Deploy` action:** Keep `Deploy` clickable instead of silently disabling it—just redirect clicks on invalid graphs to the persistent diagnostics drawer and jump to the first broken node.
- **Pre-deploy graph validation:** Blocking deployment of unconfigured steps protects ingestion pipelines; only error visibility and recovery need redesigning.
- **2D node-canvas paradigm:** Keep the canvas for a 16-node ingestion studio (assuming it includes branching, parallel fan-out/fan-in, merges, or retry paths).
- **Dry-run capability:** Keep dry-run execution available as a workflow capability—move it off individual card faces into a pipeline-level run control.
