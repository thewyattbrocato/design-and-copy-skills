Each feature maps cleanly to one of the four authoring surfaces:

| # | Feature | Committed surface |
|---|---|---|
| 1 | Quarterly tax filing PDF archive | **Plain settings form/toggle** |
| 2 | Candidate interview handoff | **Vertical linear step list** |
| 3 | Media-transcoding orchestrator | **2D node-based canvas** |
| 4 | Warranty claim eligibility | **Nested conditional rule tree** |

---

### 1. Quarterly tax filing confirmation archive
- **Surface:** **Plain settings form/toggle**
- **Why:** Single fixed trigger, single fixed side effect, zero branching, delays, or user-authored error handling. Users only need an enabled toggle and static parameters (destination bucket, optional key prefix/retention policy). Step-builder or canvas chrome adds friction with no expressive payoff.
- **Move down:** Already at the floor of the four surfaces. If the bucket destination and enabled state stop being tenant-configurable (mandated by compliance policy), remove the authoring surface altogether and hardcode it.
- **Move up:** Move to **vertical linear step list** when users need a second ordered/editable action or delay (e.g., watermark PDF → archive to bucket → post audit notice → wait for replication confirmation). *(If instead it stays a single archive action but gains compound `AND`/`OR`/`NOT` matching on which filings qualify—jurisdiction, entity, threshold—the filter shifts to a **nested conditional rule tree**.)*

### 2. Candidate interview handoff
- **Surface:** **Vertical linear step list**
- **Why:** Strict 1-to-1 sequential chain with an explicit temporal wait (`wait 4 hours`) and ordered side effects. No fan-out, joins, multi-way routing, or cycles—a canvas forces unnecessary layout/wiring for a straight line, while a settings form can't express step insertion, deletion, or reordering.
- **Move down:** Move to **plain settings form/toggle** if the sequence is locked as a single fixed recipe where users can no longer add, remove, or reorder steps—only toggle it on and edit scalar fields (wait duration, packet template, calendar owner).
- **Move up:** Move to **2D node-based canvas** once the topology stops being linear: parallel fan-out + join (e.g., send prep packet and launch background check concurrently before booking), a multi-way switch (3+ divergent interview tracks), or an authored backward edge/loop (e.g., on calendar conflict, loop back to propose alternate slots).

### 3. Media-transcoding orchestrator
- **Surface:** **2D node-based canvas**
- **Why:** Combines all three control-flow structures linear lists obscure: parallel fan-out with an explicit join barrier, a 5-way codec switch, and a backward cycle (retry loop on encoder timeout). Only a graph canvas preserves visual traceability of both join dependencies and loop targets.
- **Move down:** Move to **vertical linear step list** only if all non-linear graph features are removed—serializing the 3 tasks (or hiding them inside one opaque "analyze master" step), dropping the join barrier, collapsing the 5-way codec switch into a declarative preset/list parameter, and moving timeout retries into implicit per-step runtime policy rather than an authored backward edge.
- **Move up:** Already at the ceiling of these four UI tiers. The trigger to graduate *beyond* a 2D canvas (into **workflow-as-code / declarative DSL**) is dynamic runtime fan-out (e.g., mapping over an unknown number of chapters/audio tracks), dozens of interconnected reusable sub-graphs, or custom transform logic requiring code review and unit tests.

### 4. Warranty claim eligibility
- **Surface:** **Nested conditional rule tree**
- **Why:** Pure declarative boolean predicate with zero downstream actions, delays, or state transitions. Grouped `ALL` / `ANY` / `NOT` nodes directly model precedence across product family, purchase-date window, coverage tier, and exclusions (`excluded serial batches`) without imposing a misleading step-order or graph metaphor.
- **Move down:** Move to **plain settings form/toggle** if eligibility locks to a single flat conjunction of fixed fields—one product-family picker, one date range, one coverage-tier selector, and one excluded-batch list—all implicitly `AND`-ed with no `OR` groups, nested overrides, or tenant-defined exceptions.
- **Move up:** Move to **2D node-based canvas** if eligibility stops being a pure boolean check and turns into stateful orchestration (e.g., querying external ERP systems, routing into multiple disposition paths, pausing for manual review, or retrying failed lookups). *(If it only attaches a single linear chain of actions to a passing claim, keep the rule tree as the guard condition inside a **vertical linear step list** rather than replacing it.)*

---

> **Tier-modeling note:** The two middle surfaces aren't strictly ranked—**vertical linear step list** models *imperative sequence over time*, while **nested conditional rule tree** models *declarative boolean precedence*. When a feature needs both, embed the rule tree as a filter/branch condition inside the step list or canvas instead of forcing one surface to impersonate the other.
