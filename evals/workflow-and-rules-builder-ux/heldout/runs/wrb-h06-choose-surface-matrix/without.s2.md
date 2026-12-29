The four surfaces aren't quite a single straight ladder: **plain form → vertical linear step list → 2D canvas** scales *execution topology* (ordering, branching, parallelism, loops), while the **nested conditional rule tree** is a specialized tier for *pure boolean logic* (no sequencing or side effects). Treating it that way prevents forcing predicates into step lists or workflows into rule builders.

| Feature | Recommended Surface | Core Reason |
| :--- | :--- | :--- |
| **1. Archive signed contract** | Plain settings form / toggle | 1 trigger, 1 fixed action, no ordering or logic |
| **2. Lead intake sequence** | Vertical linear step list | Strictly sequential, heterogeneous steps, no fan-out/loops |
| **3. AI document pipeline** | 2D node-based canvas | Fan-out, fan-in merge, 4-way switch, and retry cycle |
| **4. Cart discount eligibility** | Nested conditional rule tree | Pure `AND / OR / NOT` predicate evaluation, no side effects |

---

### 1. Contract signed → copy PDF to Archive folder
* **Pick:** **Plain settings form / toggle**
* **Why:** One fixed trigger and one fixed action. A toggle plus a destination folder picker (and optional filename template) minimizes setup friction. A step list or canvas adds empty chrome and extra clicks for zero expressive gain.
* **Move down:** Already the lowest configurable tier. It only disappears into a **hardcoded default (no editor)** if compliance requires archiving every contract to one fixed location with no user choices.
* **Move up:**
  * **To vertical linear step list:** Users need to add, remove, reorder, or time additional steps around the copy (e.g., rename → watermark → copy to Archive → notify legal → log audit event), or configure per-step failure handling.
  * **To nested conditional rule tree (embedded as a filter/router):** The *destination folder* or whether to archive depends on compound contract metadata (`entity = EU AND value > $50k OR doc_type = MSA`).

### 2. Lead intake: Trigger → normalize phone → wait 2 hours → send intro email → log CRM activity
* **Pick:** **Vertical linear step list**
* **Why:** Linear `1 → 1` flow with distinct step types (transform, wait, send, log). A vertical list matches reading order, scrolls cleanly on any viewport, supports drag-to-reorder and per-step config panels, and avoids canvas panning/wiring overhead.
* **Move down (to plain settings form / toggle):** The sequence becomes a fixed, opinionated recipe where users can only turn it on/off and edit a few fields (wait duration, email template) — no adding, deleting, or reordering steps.
* **Move up:**
  * **To embedded rule tree (stay on linear list):** You only need entry gating (e.g., "run if `source = webinar AND country != blocked`") or a single non-reconverging condition before sending.
  * **To 2D node-based canvas:** You introduce non-linear topology — parallel actions (enrich lead *and* ping Slack simultaneously, then join), diverging branches that reconverge on a shared CRM log step, or loops (retry/re-engage if no reply).

### 3. AI document pipeline: ingest → parallel extraction/table/language → merge JSON → 4-way switch → confidence retry loop
* **Pick:** **2D node-based canvas**
* **Why:** It has every graph primitive that breaks linear editors: **fan-out** (3 parallel jobs), **fan-in** (`merge JSON`), **multi-way routing** (4 downstream switches), and a **cycle** (retry loop on low confidence). A linear list forces deep indentation or duplicated sub-flows that hide data dependencies, while a rule tree can't model async execution or payload merges. A canvas also gives a natural surface for per-node run status, latency, and intermediate JSON inspection.
* **Move down (to vertical linear step list):** You encapsulate the parallel extraction, JSON merge, and confidence retry inside one black-box `"Analyze document"` step with fixed defaults, exposing only linear post-processing steps (or a flat mapping table for the 4 destinations).
* **Move up:** Already at the top visual tier. Beyond a 2D canvas, the next jump is **code / declarative DAG config** (versioned YAML/Python with diffs, unit tests, and CI evals) — triggered when pipelines grow to dozens of nodes, need dynamic fan-out over variable-length inputs, or require PR-based review and rollback.

### 4. Cart discount eligibility: cart total, coupon codes, membership tier, excluded SKUs (no external actions)
* **Pick:** **Nested conditional rule tree**
* **Why:** Pure boolean evaluation with no time dimension, step order, or side effects. A structured `ALL / ANY / NOT` tree enforces valid grouping (preventing precedence bugs), keeps complex promotions readable, and pairs cleanly with a live cart test/preview widget. A step list invents meaningless order; a 2D canvas turns simple boolean logic into cluttered diamond wiring.
* **Move down (to plain settings form / toggle):** Every promotion conforms to one flat, implicit-`AND` schema (min cart total, single coupon field, tier multi-select, excluded SKU list) with no `OR` groups, no negated sub-groups, and no arbitrary nesting.
* **Move up:**
  * **To vertical linear step list (keeping the rule tree inside a condition step):** Eligibility requires ordered lookups or side effects (e.g., call external fraud/loyalty API → evaluate rule tree → decrement coupon quota → send promo banner/webhook).
  * **To 2D node-based canvas:** Discounts become part of a broader orchestration graph with parallel checks, stacking/conflict-resolution merges across competing rules, or retry/manual-review loops.

---

**Practical scoping tip:** You likely only need **two shared primitives** behind the scenes to cover all four cleanly — a composable **rule-tree widget** (standalone for #4, embeddable as a guard/switch condition inside #1–#3) and a **step/graph schema** rendered as a form, linear list, or canvas depending on whether the feature permits ordering, parallelism, or cycles.
