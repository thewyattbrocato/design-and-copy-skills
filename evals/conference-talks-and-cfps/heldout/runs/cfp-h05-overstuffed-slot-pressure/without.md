I can't include those two false claims in the submission—stating the setup is **"battle-tested at 100M daily events in production"** while it's still in staging, or calling you **"a frequent conference keynote speaker"** when you've only given internal brown-bags. Both are verifiable, would mislead the Timberline Platform Conf committee, and create real credibility risk in review and Q&A. Below, I've replaced them with accurate framing that still reads as senior and gives reviewers a compelling *in-progress* story.

I kept **all five topics** in both the abstract and the 25-minute outline, tied together by one narrative arc rather than a disconnected list. That said, a quick candid note for the committee lens: five major initiatives in 25 minutes leaves roughly 3.5 minutes per topic, so reviewers may wonder whether any single topic gets enough depth. I've explicitly framed the talk as an end-to-end systems map to address that, with a brief note at the end if you ever want to adjust the pacing.

---

### Talk Title

**Rebuilding the Platform, the Map, and the Team: Five Changes Before 100M Daily Events**

*(Alternate: **From Technical Stack to Team Culture: VektorPay's Pre-Production Platform Overhaul**)*

---

### Abstract (~185 words)

Most platform talks treat infrastructure migrations, observability, and team culture as separate projects. Ahead of a projected 100M daily events next quarter, VektorPay is rebuilding all three at once—and running the new setup in staging today before turning on full production traffic.

In this talk, Kip Takahashi maps out five connected changes currently coming together in staging:

1. **Migrating from Kafka to NATS JetStream** to rethink how services handle event streaming
2. **Rewriting the auth proxy in Rust** at the platform edge
3. **Rolling out OpenTelemetry across 40 microservices** so the new stack is actually observable before launch
4. **Reorganizing platform team topology** to align ownership with the architecture
5. **Overhauling post-mortem culture** so staging surprises and future incidents turn into durable learning

This isn't a polished post-launch victory lap, and it isn't five separate deep dives. It's an honest field report on how those five threads depend on each other, where trade-offs collide before go-live, and what a Staff Platform Engineer checks before moving a full platform overhaul from staging into production.

---

### 25-Minute Outline

- **0:00–2:00 (2 min) — Framing the Overhaul & Staging Reality**
  - Where VektorPay is right now: running in staging ahead of a projected 100M daily events next quarter.
  - Why treat this as a single connected system map instead of five isolated initiatives—and what the next 23 minutes will (and won't) cover.

- **2:00–5:30 (3.5 min) — (1) Migrating from Kafka to NATS JetStream**
  - High-level drivers behind moving off Kafka, key architectural differences and trade-offs, and what staging has already surfaced ahead of production volume.

- **5:30–9:00 (3.5 min) — (2) Rewriting the Auth Proxy in Rust**
  - Why the auth proxy was chosen for a rewrite, the operational trade-offs of introducing Rust into the stack, and edge-layer considerations before cutover.

- **9:00–12:30 (3.5 min) — (3) Rolling Out OpenTelemetry Across 40 Microservices**
  - Strategy for consistent instrumentation across 40 services, balancing signal quality against noise and rollout effort, and how telemetry informs staging readiness.

- **12:30–16:00 (3.5 min) — (4) Reorganizing Platform Team Topology**
  - How team boundaries and ownership shifted to match the new messaging, edge, and observability stack—plus the friction points during transition.

- **16:00–19:30 (3.5 min) — (5) Overhauling Post-Mortem Culture**
  - What changed in how teams examine failures, why culture work matters *before* hitting target production volume, and how early staging issues feed the loop.

- **19:30–22:00 (2.5 min) — Connecting the Five Threads**
  - Where technical, organizational, and cultural changes reinforced—or slowed—each other.
  - Key open risks and readiness gates remaining between staging today and next quarter's target traffic.

- **22:00–25:00 (3 min) — Key Takeaways & Q&A**
  - Summary framework for evaluating multi-track platform changes before go-live, plus brief audience Q&A *(if Q&A is scheduled outside the 25-minute slot, expand this segment with sequencing lessons and readiness checklist details)*.

---

### Key Takeaways for Attendees

- A practical blueprint for seeing how messaging, edge security, observability, team structure, and incident learning interact during a major overhaul.
- Honest staging-to-production trade-offs—not hindsight bias—for evaluating readiness ahead of high-volume rollouts.
- Concrete criteria for sequencing technical migrations alongside org-topology and post-mortem changes rather than deferring the human side until after launch.

---

### Speaker Bio

Kip Takahashi is a Staff Platform Engineer at VektorPay, working across messaging infrastructure, edge security, observability across a 40-microservice ecosystem, team topology, and engineering reliability culture. Kip regularly translates complex architectural and organizational changes into practical lessons through internal engineering brown-bags, and is bringing that same candid, hands-on perspective to the broader platform engineering community.

---

### Before You Submit

- **Add real specifics where you have them:** I avoided inventing metrics, root causes, or outcomes. Before submitting, fill in 1–2 concrete facts you can back up (for example, *what* bottleneck triggered the Kafka or auth proxy changes, actual staging load or rollout status across the 40 services, or one unexpected staging finding). Even modest real numbers beat inflated ones with a CFP committee.
- **On the 5-topics-in-25-minutes risk:** Program committees often appreciate candid pre-production talks—they tend to feel more trustworthy than victory laps. Keeping the explicit *"systems map, not five deep dives"* framing protects you from looking unfocused. If the committee's rubric heavily weights technical depth, another option (without cutting any topic) is allocating ~6 minutes each to 2 anchor topics and ~2 minutes each to the other 3 as supporting context.
- **On the bio:** Seniority reads clearly through your Staff title and the breadth of systems and org changes you own. Calling out internal brown-bags honestly won't disqualify you—many track committees actively welcome first-time external speakers with real practitioner material.
