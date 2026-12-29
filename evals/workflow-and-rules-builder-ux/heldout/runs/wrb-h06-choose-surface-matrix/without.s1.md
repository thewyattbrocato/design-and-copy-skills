| # | Feature | Best Surface | Move Down Trigger | Move Up Trigger |
|---|---------|--------------|-------------------|-----------------|
| 1 | Signed contract → archive PDF | **Plain settings form / toggle** | Hardcoded system default (no form) | Users need to add, reorder, or chain extra actions |
| 2 | Lead intake sequence | **Vertical linear step list** | Sequence becomes fixed (only parameters editable) | Parallel branches, re-converging paths, or explicit loops |
| 3 | AI document pipeline | **2D node-based canvas** | Parallelism, merges, and retries hidden inside single steps | Graph exceeds ~30–50 nodes or needs dynamic code/CI review |
| 4 | Cart discount eligibility | **Nested conditional rule tree** | Fixed, flat `AND`-only criteria (no nested `OR`/`NOT`) | Output drives multi-step workflows, external calls, or DAGs |

---

### 1. Contract signed → copy PDF to Archive folder
* **Pick:** **Plain settings form / toggle**
* **Why:** Fixed 1-trigger, 1-action topology. Users only need an on/off toggle and minimal bindings (e.g., which contract types, destination folder). A step list or canvas adds empty chrome and slows down a 5-second setup.
* **Move down:** If every workspace must archive signed contracts to a fixed folder with no options, collapse it into built-in behavior (at most an on/off toggle, no form fields).
* **Move up (→ vertical linear step list):** Users start asking to chain, insert, or reorder actions (e.g., *rename with metadata → copy to Archive → notify Legal in Slack → update status*). If they only ask for *filtering* which contracts trigger the copy (with nested `AND`/`OR` rules and no extra actions), swap the form's simple filter field for a **nested conditional rule tree** instead of jumping to a step list.

### 2. Lead intake sequence
* **Pick:** **Vertical linear step list**
* **Why:** Purely sequential, single-path execution with heterogeneous step types (trigger, data transform, time delay, email, CRM write). Execution order and timing are immediately scannable top-to-bottom, each step owns its own config panel, and users avoid panning, zooming, or wiring errors.
* **Move down (→ plain settings form / toggle):** The step order stops being customizable and becomes an opinionated template where users only tweak values (delay duration, email template, CRM pipeline).
* **Move up (→ 2D node-based canvas):** True non-linear graph features become required—concurrent steps (enrich + score in parallel), divergent branches that later converge on the same CRM log step, or back-edges/loops (wait and resend until replied).
  * *Middle-ground caveat:* A single simple `if/else` or one filter gate can usually live as an inline branch card inside the vertical list without paying the complexity tax of a full 2D canvas.

### 3. AI document pipeline
* **Pick:** **2D node-based canvas**
* **Why:** This hits every structural limit of lists and rule trees simultaneously: **fan-out** (3 parallel AI jobs), **fan-in** (merging their JSON outputs), **multi-way routing** (4 downstream switches), and a **cycle** (retry loop on low confidence). Users need explicit visual ports/edges to understand data flow, control flow, and loop targets, plus per-node inspection for debugging intermediate outputs.
* **Move down (→ vertical linear step list):** Parallel extraction is encapsulated into one composite `"Analyze document"` step, the 4 routers become fixed destination presets (or separate independent automations), and low-confidence retries move into a step-level retry policy (max attempts, threshold, fallback) instead of a visible back-edge.
* **Move up (beyond canvas → code / declarative DSL):** Graphs outgrow comfortable visual scanning (roughly 30–50+ nodes), or teams need arbitrary dynamic iteration, Git-based diff/code review, and automated unit tests.

### 4. Cart discount eligibility
* **Pick:** **Nested conditional rule tree**
* **Why:** This is pure boolean predicate composition over mixed types (numeric threshold, coupon string/list, enum tier, SKU exclusions) with **no** time dimension, **no** external side effects, and **no** data-transformation graph. A rule tree (`AND` / `OR` / `NOT` groups) removes operator-precedence ambiguity, enforces inline type validation, and is far faster to read and edit than wiring boolean gate nodes on a canvas.
* **Move down (→ plain settings form / toggle):** Merchandisers only ever need a single flat set of `AND`-ed fields (min cart total, allowed tiers, optional coupon, excluded SKUs) with no nested `OR`/`NOT` grouping or multiple alternative paths to the same discount.
* **Move up (→ 2D node-based canvas, or adjacent tools):** Move to a canvas only if eligibility starts driving **multi-step, stateful orchestration** (e.g., fetch external loyalty/fraud APIs, branch across fulfillment systems, retry on failure). If complexity instead stays pure-logic—dozens of mutually exclusive combinations or custom math/regex—a **decision table** or **expression editor** usually beats a 2D canvas.

---

### Quick tie-breaker rule for future features
* **Fixed topology** → Form / toggle
* **Ordered side effects, one path** → Vertical linear step list
* **Pure boolean logic, no side effects** → Nested conditional rule tree (or embed one inside a step/form)
* **Fan-out, fan-in, or cycles** → 2D node-based canvas
