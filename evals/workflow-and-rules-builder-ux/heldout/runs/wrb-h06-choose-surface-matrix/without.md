The four surfaces actually sit on **two different axes**: execution topology (*form → linear list → 2D canvas*) and boolean logic complexity (*form → rule tree*). Keeping those separate avoids forcing predicate logic into a flowchart or turning a simple pipeline into wire spaghetti.

| # | Feature | Best surface | Primary deciding factor |
|---|---|---|---|
| 1 | Archive signed contract | **Plain settings form / toggle** | 1 trigger, 1 action, no order or branching |
| 2 | Lead intake sequence | **Vertical linear step list** | Sequential multi-step path, no fan-out/fan-in or cycles |
| 3 | AI document pipeline | **2D node-based canvas** | Parallel fan-out, barrier join, 4-way switch, and retry cycle |
| 4 | Cart discount eligibility | **Nested conditional rule tree** | Pure `AND` / `OR` / `NOT` evaluation, no side effects |

---

### 1. Contract signed → copy PDF to Archive folder
* **Pick:** **Plain settings form / toggle** (enable toggle + destination folder picker, optionally a filename template).
* **Why:** One event maps to one action. A step list adds dead affordances (`+ Add step`) that imply complexity that doesn't exist, while a form matches the user's actual job: *turn this on and pick where it goes.*
* **Move down:** Already at the floor — the only step simpler is removing configuration entirely and making archiving an opinionated product default.
* **Move up (→ vertical linear step list):** When users need **2+ ordered, user-editable actions** after the trigger (e.g., copy PDF → rename with contract ID → apply retention tag → notify legal in Slack), per-step delays, or reordering. *(Lateral alternative: if it stays a single copy action but needs compound `AND`/`OR` matching on contract metadata, embed a **rule tree** filter inside the form instead of introducing a step list.)*

---

### 2. Lead intake: Trigger → normalize phone → wait 2 hours → send intro email → log CRM activity
* **Pick:** **Vertical linear step list** (ordered step cards, drag-to-reorder, wait/delay as a first-class step, inline run status per row).
* **Why:** It is a straight line of 5 steps with zero parallelism, zero reconvergence, and zero loops. Top-to-bottom order matches execution order, works cleanly in narrow panels and with keyboard navigation, and makes timing and failure points scannable. A 2D canvas only adds panning, manual alignment, and empty space.
* **Move down (→ plain settings form / toggle):** When the team locks down the step sequence so users **cannot add, remove, or reorder steps** — they only toggle individual steps on/off and fill in parameters (wait duration, email template, CRM stage).
* **Move up (→ 2D node-based canvas):** When the flow stops being a single straight path — specifically **parallel branches, reconverging joins, 3+ diverging multi-step outcomes** (e.g., separate nurture tracks by segment), or **loops/jumps back to earlier steps**. *(Note: resist jumping to a canvas for a single `if/else` guard or early exit; a collapsible inline branch inside the vertical list handles that cleanly.)*

---

### 3. AI document pipeline: ingest → parallel extraction → merge JSON → 4-way switch → low-confidence retry loop
* **Pick:** **2D node-based canvas** (typed ports/edges, auto-layout, explicit join and switch nodes).
* **Why:** This hits all four non-linear graph primitives at once: **fan-out** (3 parallel jobs), **fan-in / barrier join** (merge JSON waiting for all 3), **multi-way routing** (4 downstream routers), and a **cycle** (retry on low confidence). A vertical step list hides data dependencies and turns backward edges into brittle "jump to step N" references where infinite loops are hard to spot; a rule tree cannot represent execution topology at all.
* **Move down (→ vertical linear step list):** Only if you **encapsulate the non-linear graph** — e.g., fold the 3 parallel tasks + merge into one opaque *"Analyze document"* step, convert the low-confidence retry into a hidden per-step policy (max retries + backoff + fallback), and reduce routing to a single destination or simple inline post-action rules.
* **Design guardrail:** Make cycles bounded in the model (mandatory max-attempt count + dead-letter/human-review exit edge). Unrestricted backward arrows on a 2D canvas are the fastest way for users to trigger runaway loops and AI token spend.

---

### 4. Cart discount eligibility (cart total, coupon codes, membership tier, excluded SKUs; no external actions)
* **Pick:** **Nested conditional rule tree** (indented `ALL / ANY / NONE` groups with attribute-typed operators).
* **Why:** This is pure **boolean predicate evaluation**, not orchestration. Explicit grouping eliminates `AND`/`OR` precedence ambiguity, makes exclusions (`SKU not in [...]`) unmistakable, and produces logic that is far easier to read, test, and diff than a flowchart of diamond decision nodes. A linear step list would falsely imply temporal order and side effects.
* **Move down (→ plain settings form / toggle):** When the requirements collapse to a **single flat `AND`** of optional constraints (one min cart total input, one coupon input, one tier multi-select, one excluded SKU picker) with no `OR` groups, no nested exclusions, and no repeated same-field rules.
* **Move up (→ vertical linear step list, or 2D canvas if non-linear):** This jumps across axes rather than climbing the same ladder. Move to a **vertical step list** only when eligibility gains **ordered execution with mutations or side effects** (e.g., check eligibility → apply discounts in priority order → cap total → emit webhook / notify customer). Jump to a **2D node-based canvas** only if evaluation itself requires stateful external calls in parallel, joins, or retry loops.

---

### Quick tie-breaker for future features
* **1 trigger, 1 action (or fixed implicit `AND` inputs)** → Plain settings form
* **Sequential actions, no fan-out/fan-in/cycles** → Vertical linear step list *(allow at most a single simple guard)*
* **Nested `AND`/`OR`/`NOT` matching with no external actions** → Nested conditional rule tree
* **Fan-out, joins, multi-way diverging sub-flows, or cycles** → 2D node-based canvas

If a feature combines **both** complex boolean matching *and* sequential/graph actions, embed a **rule tree modal or drawer inside a single filter/switch node** rather than flattening boolean logic across dozens of separate canvas nodes.
