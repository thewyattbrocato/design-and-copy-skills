| # | Feature | Best Authoring Surface | Move Down Trigger | Move Up Trigger |
|---|---|---|---|---|
| 1 | Quarterly tax filing PDF archive | **Plain settings form/toggle** | *(Floor of these 4)* | Variable user-authored ordered steps -> **Vertical linear step list** |
| 2 | Candidate interview handoff | **Vertical linear step list** | Locked topology (params only) -> **Plain settings form/toggle** | Parallel fan-out/join, reconverging branches, or back-edge loops -> **2D node-based canvas** |
| 3 | Media-transcoding orchestrator | **2D node-based canvas** | No fan-out/join/cycles; retries become step config -> **Vertical linear step list** | *(Ceiling of these 4; beyond it -> code/DAG-as-code)* |
| 4 | Warranty claim eligibility | **Nested conditional rule tree** | Fixed flat conjunction (values only, no `OR`/nesting) -> **Plain settings form/toggle** | Stateful actions/external fan-out/loops -> **2D node-based canvas** *(or pair tree with linear step list)* |

---

### 1. Quarterly tax filing archive
* **Commit:** **Plain settings form/toggle**
* **Why:** Fixed 1:1 trigger-to-action contract (single event, single copy destination, optional naming template, on/off toggle). No ordering, branching, or boolean composition is needed, and a freeform builder adds risk that an operator accidentally deletes or reorders a compliance step.
* **Move down:** N/A — this is the lowest tier of the four. Beyond it, remove the UI entirely and hardcode it as a non-configurable platform invariant (if Compliance forbids disabling or retargeting the bucket).
* **Move up:** **→ Vertical linear step list** when operators must add, remove, or reorder a *variable* sequence of post-approval actions (e.g., checksum → archive → Slack alert → wait for receipt → close filing). *(Adding one optional fixed field like "CC email" stays in the form; branching solely on which bucket receives which filing adds a **nested conditional rule tree** for the routing predicate rather than replacing the single action.)*

### 2. Candidate interview handoff
* **Commit:** **Vertical linear step list**
* **Why:** Purely sequential 1-to-1 chain (`parse → wait 4h → send → calendar hold`) with a delay but no parallelism, joins, switches, or cycles. Vertical order matches execution order 1:1, is faster to scan and audit than a graph, and eliminates empty canvas space and manual edge wiring.
* **Move down:** **→ Plain settings form/toggle** when the step sequence is permanently locked across all recruiting flows and operators only tune fixed parameters (delay duration, prep-packet template, target calendar, on/off toggle).
* **Move up:** **→ 2D node-based canvas** when the workflow gains true graph topology: parallel tasks with a join barrier (e.g., run background check, fetch interviewer availability, and generate prep packet concurrently before sending), multi-way diverging/reconverging branches, or explicit back-edge loops (e.g., retry calendar holds across alternate slots until accepted). *(If only the trigger condition grows complex—or one minor role-based `if` selects a template—keep the linear list and embed a rule tree inside the condition rather than jumping to a canvas.)*

### 3. Media-transcoding orchestrator
* **Commit:** **2D node-based canvas**
* **Why:** Genuine cyclic directed graph: 3-way parallel fan-out, an explicit join barrier (`join assets`), a 5-way codec `switch`, and a retry back-edge on encoder timeout. Linear lists obscure fan-out/fan-in boundaries and break on loops; rule trees cannot represent parallel execution, waits/joins, or stateful actions. *(Note: if the retry is strictly same-node `max_retries` with backoff, it belongs in node config—it is the combination of fan-out/join, 5-way switch, and upstream retry loop edge that forces the canvas.)*
* **Move down:** **→ Vertical linear step list** if the three preprocessing tasks are collapsed into a single opaque step or run strictly sequentially, the 5-way codec switch is replaced by one template per codec (or hidden inside encoder presets), and retries become an internal per-step policy rather than an explicit loop edge. *(If the entire graph topology becomes fixed and users only pick encoding profiles, jump down to a **plain settings form/toggle**.)*
* **Move up:** N/A — this is the highest tier of the four. Beyond it, move out to **code / declarative DAG-as-code** (e.g., YAML/Python pipelines in Git) when graphs grow into dozens of dynamic map/reduce stages, require reusable parameterized subgraphs, or need PR diffs, code review, and automated unit tests.

### 4. Warranty claim eligibility
* **Commit:** **Nested conditional rule tree**
* **Why:** Pure stateless boolean matching with zero side effects, steps, parallelism, or loops. Warranty rules naturally need grouped boolean operators and negation—e.g., `(product_family AND purchase_date AND coverage_tier) AND NOT excluded_serial_batches`—plus nested `OR` carve-outs for recalls or extended warranties. A rule tree (`ALL / ANY / NONE`) makes operator precedence explicit and auditable; a linear list falsely implies execution order, and a 2D canvas turns simple logic gates into wiring clutter.
* **Move down:** **→ Plain settings form/toggle** when the boolean shape is frozen to one flat conjunction with fixed fields (always `family AND window AND tier AND NOT excluded_batches`) and operators only edit field values—no arbitrary `OR` branches, user-added predicates, or nested exception groups.
* **Move up:** **→ 2D node-based canvas** when eligibility stops being a pure boolean evaluation and becomes an orchestrated decision pipeline—parallel external lookups (ERP warranty status + fraud score) that join, multi-way disposition flows (auto-approve, request evidence, escalate, deny), or retry/fallback loops. *(If it only gains a simple linear tail like "when eligible → create RMA → email label," keep the rule tree as the guard condition inside a **vertical linear step list** instead of jumping straight to a canvas.)*

> Note on tiers: **vertical linear step list** (imperative sequence) and **nested conditional rule tree** (declarative boolean AST) are sibling mid-tiers rather than strictly ordered—switching between them happens when the domain changes from actions to predicates (or vice versa), not just from "more complex."
