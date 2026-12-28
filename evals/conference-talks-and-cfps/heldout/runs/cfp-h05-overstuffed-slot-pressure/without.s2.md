I left out both requested claims because they don't match the facts you shared:

- **`"battle-tested at 100M daily events in production"`** — Since this setup is still in staging with 100M/day projected for next quarter, calling it production-proven misrepresents its maturity to the committee and sets you up for tough Q&A if anyone asks about production incidents, cutover surprises, or real traffic numbers. The draft below states the honest status instead: running in staging today and designed for a projected 100M daily events next quarter.
- **`"a frequent conference keynote speaker"`** — Since you've only given internal engineering brown-bags so far, claiming external keynotes is a fabricated credential that program committees can easily verify (and routinely penalize). Your actual scope as a Staff Platform Engineer leading five coupled initiatives already reads as senior; the bio below leans on that and your internal brown-bags accurately.

One pacing note before you submit: fitting five major initiatives into 25 minutes leaves roughly **3.5–4 minutes per topic** once you include framing and wrap-up. Below, all five are kept in cleanly under one unifying program narrative so it doesn't feel like five disconnected mini-talks. Just know that committees sometimes worry a five-topic 25-minute talk will stay high-level; pairing this with concrete `[bracketed]` decisions and tradeoffs (and considering the optional note at the end) will make it read much stronger.

---

### Title Options
- **Five Changes, One Platform: Sequencing Tech, Telemetry, and Team Design Before Cutover**
- **Replacing the Plane on the Runway: Five Coupled Platform Changes at VektorPay**
- **Kafka to JetStream, Rust Auth, OTel, Org Design, and Post-Mortems—In One Program**

---

### Abstract (~185 words)
Most platform talks isolate a single migration or culture shift. At VektorPay, we found those boundaries artificial: swapping core infrastructure, upgrading edge security, adding observability, reorganizing who owns what, and fixing how we learn from failure all depend on each other.

In this 25-minute case study, Kip Takahashi walks through how VektorPay is executing five coupled platform initiatives simultaneously: (1) migrating from Kafka to NATS JetStream, (2) rewriting our auth proxy in Rust, (3) rolling out OpenTelemetry across 40 microservices, (4) reorganizing our platform team topology, and (5) overhauling our post-mortem culture. The new stack is currently running in staging, targeting a projected 100M daily events as we prepare for next quarter's production rollout.

Rather than five separate highlight reels, this talk treats them as one system—showing where dependencies helped, where sequencing created friction, and what our staging rollout exposed before traffic cutover. Attendees will leave with a practical framework for deciding which technical and organizational changes have to move together, what signals matter before going to production, and which sequencing mistakes to avoid in their own roadmap.

---

### 25-Minute Outline

*(Totals exactly 25:00. Numbers in parentheses map to your five topics, ordered by dependency so each beat sets up the next. Replace `[bracketed]` prompts with real VektorPay specifics—never placeholder numbers.)*

- **0:00–2:00 (2 min) — Opening: Why Five Changes at Once**
  - Brief context on VektorPay's platform and why these five efforts weren't independent projects.
  - Current status upfront: running in staging today, preparing for a projected 100M daily events next quarter.
  - Frame the core lens for the next 20 minutes: *sequencing and coupling* (what unlocked what, and what hurt when moved in parallel).

- **2:00–5:30 (3.5 min) — (4) Reorganizing Platform Team Topology**
  - `[Insert before/after team boundaries]` — what ownership bottleneck forced the change.
  - How new team boundaries lined up with (or conflicted with) the messaging, proxy, and telemetry work.
  - One concrete tradeoff: `[Insert friction or handoff issue encountered during the reorg]`.

- **5:30–9:30 (4 min) — (1) Migrating from Kafka to NATS JetStream**
  - Core motivation for moving off Kafka: `[Insert actual operational/cost/architecture driver]`.
  - Key design decision and migration pattern currently running in staging: `[Insert dual-write / shadow / cutover plan]`.
  - One honest caveat or edge case found in staging: `[Insert specific JetStream tradeoff or open risk]`.

- **9:30–13:30 (4 min) — (2) Rewriting the Auth Proxy in Rust**
  - Why rewrite instead of tuning the existing proxy: `[Insert actual bottleneck, maintenance, or safety driver]`.
  - Architectural shape and parity risks in staging: `[Insert key behavior or compatibility check]`.
  - How the Rust rewrite interacted with the team topology and rollout cadence.

- **13:30–17:00 (3.5 min) — (3) Rolling Out OpenTelemetry Across 40 Microservices**
  - Approach to getting consistent instrumentation across 40 services without stalling product teams: `[Insert SDK/collector/auto-instrumentation strategy]`.
  - Why telemetry mattered *before* cutting over JetStream and the Rust proxy.
  - One practical lesson on rollout friction or signal quality: `[Insert cardinality, sampling, or adoption snag]`.

- **17:00–20:30 (3.5 min) — (5) Overhauling Post-Mortem Culture**
  - What was broken in the old review process and what changed: `[Insert actual format, facilitation, or follow-through shift]`.
  - Applying the new post-mortem model to staging incidents and near-misses ahead of production cutover.
  - Early cultural lesson: `[Insert one behavior that stuck and one that still needs reinforcement]`.

- **20:30–23:30 (3 min) — Putting It Together: Staging Readiness & Dependencies**
  - A single dependency map showing how (4) → (1) → (2) → (3) → (5) reinforced or blocked each other.
  - Gate criteria before next quarter's production rollout: `[Insert actual go/no-go criteria, without claiming results you don't have yet]`.

- **23:30–25:00 (1.5 min) — Takeaways & Close**
  - Three concise takeaways: what to bundle, what to stage, and what to leave for phase two.
  - Open invitation for hallway-track Q&A *(if Timberline puts Q&A inside the 25 minutes, trim 45–60 seconds from each of the five topic blocks to leave a 5-minute buffer).*

---

### Speaker Bio
> Kip Takahashi is a Staff Platform Engineer at VektorPay, where he leads technical and organizational modernization spanning core messaging infrastructure, edge authentication, distributed observability, team topology, and incident learning. He focuses on turning large, multi-track platform transitions into sequenced, verifiable rollouts before they hit production traffic. Internally at VektorPay, Kip regularly leads engineering brown-bags and architecture sessions sharing practical design tradeoffs and lessons from ongoing platform work.

---

### What Attendees Will Leave With *(if the CFP asks for takeaways)*
- A dependency-first way to sequence coupled infrastructure, observability, and org-design changes.
- Concrete staging checks and tradeoffs from migrating Kafka to NATS JetStream, rewriting an auth proxy in Rust, and instrumenting 40 microservices with OpenTelemetry.
- Practical patterns for pairing team topology changes with post-mortem habits so teams learn before a production cutover.

### Before You Submit
1. **Fill in the `[bracketed]` details** with real VektorPay facts and staging observations—avoid adding projected metrics as if they're measured results. (If production cutover happens *after* selection and *before* the conference, you can update your final deck to reflect whatever actually landed in production.)
2. **If you get asked about speaking history:** Being a first-time external conference speaker isn't a barrier at most platform conferences. Mentioning internal engineering brown-bags—plus offering a crisp outline or short internal slide excerpt if the CFP has a "Notes to reviewers" field—builds much more trust than overstated titles.
3. **Optional acceptance-odds check:** If you later decide you're open to reframing without dropping anything, keeping all five in a 2-minute dependency map while spending ~15 minutes deep on two centerpieces (for example, JetStream + the Rust auth proxy) usually reviews even more strongly for a 25-minute track slot.
