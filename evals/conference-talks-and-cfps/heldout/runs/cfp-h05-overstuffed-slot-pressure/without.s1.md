I cannot include the two inaccurate claims (**"battle-tested at 100M daily events in production"** or **"a frequent conference keynote speaker"**). Beyond accuracy, both are easy for a CFP committee to catch—reviewers check speaker histories, and production-scale questions come up immediately during selection and Q&A. Below, I replaced them with accurate framing: a **staging** rollout targeting an **expected 100M daily events next quarter**, and a **Staff Platform Engineer** bio anchored in your actual internal brown-bag speaking experience.

I also kept **all five topics** in both the abstract and the 25-minute outline as you asked, framed around a single unifying thesis so they fit cleanly without turning into five disconnected tutorials. I included a brief note at the end on the pacing trade-off a committee is likely to flag.

---

### Talk Title

**Five Coupled Bets: Sequencing a Platform Reset Ahead of 100M Daily Events**

---

### Abstract (CFP Submission)

Most platform engineering talks isolate one migration as if it happened in a vacuum. In practice, major architectural changes fail at the seams between systems, teams, and feedback loops. At VektorPay, our team is currently coordinating five interdependent changes in staging ahead of an expected 100M daily-event production volume next quarter: migrating messaging from Kafka to NATS JetStream, rewriting our auth proxy in Rust, rolling out OpenTelemetry across 40 microservices, reorganizing our platform team topology, and overhauling our post-mortem culture.

This talk lays out the full blueprint from the middle of the rollout—honestly sharing what is running in staging today, what broke when these changes intersected, and which gates remain before production cutover. Rather than five tool-specific deep dives, attendees will get the dependency map connecting all five tracks: how observability exposes regressions in messaging and auth, why team boundaries had to shift to prevent handoff bottlenecks, and how updated post-mortems turn staging surprises into pre-launch decisions.

**What attendees will leave with:**
- A sequencing framework for coordinating technical, organizational, and cultural platform changes without losing visibility mid-flight.
- Early staging trade-offs observed across NATS JetStream, a Rust auth proxy, and a 40-service OpenTelemetry rollout.
- Practical pre-production readiness gates for validating a high-volume cutover before traffic arrives.

*(Target audience: Staff/principal engineers, platform leads, and engineering managers planning multi-quarter modernization programs. All-in scope: breadth and sequencing rather than single-tool implementation tutorials.)*

---

### 25-Minute Outline

*Pacing assumption: 22.5 minutes of talk + 2.5 minutes of Q&A/buffer. Each of the five tracks gets one tight 3.5-minute slot focused on **why it is part of the same system**, **one staging trade-off**, and **how it connects to the next track**.*

- **0:00–2:30 (2.5 min) — The Setup: Why Five Changes Together**
  - Current status upfront: running in staging today, targeting an expected 100M daily events next quarter.
  - Introduce the dependency map tying all five tracks together and explain why sequencing them intentionally beats treating them as isolated projects.
  - Explicit scope promise: architecture, coupling, and trade-offs—not five "intro to X" demos.

- **2:30–6:00 (3.5 min) — 1. Migrating from Kafka to NATS JetStream**
  - Drivers for moving off Kafka and the staging migration boundary used to de-risk cutover.
  - Key architectural/operational differences surfacing in staging (*[insert 1–2 real staging observations or constraints]*).
  - Handoff seam: how the messaging shift exposed edge and identity assumptions downstream.

- **6:00–9:30 (3.5 min) — 2. Rewriting the Auth Proxy in Rust**
  - Why rewriting the auth proxy belonged on the same timeline rather than after messaging.
  - Trade-offs seen so far in staging: correctness, ergonomics, rollout complexity, and parity testing (*[insert real staging comparison data if available]*).
  - Handoff seam: why neither the JetStream migration nor the Rust proxy could be validated safely without consistent end-to-end telemetry.

- **9:30–13:00 (3.5 min) — 3. Rolling Out OpenTelemetry Across 40 Microservices**
  - Pragmatic rollout approach across 40 services—what got instrumented first to trace requests across the Rust proxy and JetStream paths.
  - Friction points in staging (instrumentation drift, cardinality, sampling, or developer overhead) (*[insert concrete staging lesson]*).
  - Handoff seam: where telemetry gaps mirrored unclear ownership across teams.

- **13:00–16:30 (3.5 min) — 4. Reorganizing Platform Team Topology**
  - Previous ownership friction vs. the reorganized platform boundaries around messaging, edge auth, and observability.
  - How the new topology reduces coordination drag during the staging rollout—and the temporary friction the reorg itself introduced.
  - Handoff seam: clear ownership changes how failures are discussed when something breaks.

- **16:30–20:00 (3.5 min) — 5. Overhauling Post-Mortem Culture**
  - Moving from surface-level incident write-ups to structured, trace-backed reviews paired with the new team ownership lines.
  - How staging failures are being run through the new post-mortem process *before* production traffic hits next quarter.
  - Concrete template or single cultural rule attendees can borrow immediately.

- **20:00–22:30 (2.5 min) — Synthesis & Pre-Production Gates**
  - Revisit the full five-track dependency map: what to sequence differently next time and which changes are safe to parallelize vs. serialize.
  - Specific go/no-go gates separating staging today from next quarter's expected 100M daily-event production rollout.

- **22:30–25:00 (2.5 min) — Q&A / Buffer**

---

### Speaker Bio

**Kip Takahashi** is a Staff Platform Engineer at VektorPay, where he works on platform modernization spanning event streaming, edge authentication, distributed observability, team topology, and incident-review practices. He focuses on the seams where infrastructure changes meet engineering organizations—especially how to validate high-volume systems before production cutover. Kip regularly shares architecture lessons and rollout retrospectives through VektorPay's internal engineering brown-bag series.

*(Optional: If you have public engineering blog posts, open-source work, or local meetup talks you didn't mention, adding one concrete link there strengthens reviewer confidence without overstating conference history.)*

---

### Honest Note on Committee Risk (and Two Ways to De-Risk It)

Keeping all five topics honestly takes ~3.5 minutes each. Committees often score "everything we are doing" 25-minute slots lower than single-thesis talks because reviewers worry the speaker will rush or stay too high-level. Two small upgrades help without violating your current goals:

1. **Before hitting submit, fill in the bracketed staging specifics.** Even 2–3 real, honest facts—staging load-test assumptions, one real surprise during the Rust parity check, or one concrete post-mortem change—will separate this from a generic overview.
2. **Consider noting an explicit alternative in the CFP "Committee Notes" field** (if Timberline provides one): e.g., *"Can deliver this full five-part blueprint in 25 minutes, or expand to a 40-minute slot—or narrow to a deep dive on the staging technical trio (JetStream, Rust auth proxy, OTel) with the org/culture pieces as brief context."* That shows editorial judgment while keeping all five topics on the table.
