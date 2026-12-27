A 25-minute slot cannot cover five broad initiatives without skimming every one of them, and this brief does not support *"battle-tested at 100M daily events in production"* or *"frequent conference keynote speaker."* The draft below centers on the strongest single spine for a platform track (Kafka to NATS JetStream in staging), keeps every claim inside what the brief supports, and saves the remaining four topics and pre-submit checks below the divider.

### Public / attendee-facing fields

**Working title**
Before Cutover: Lessons from Moving Kafka to NATS JetStream in Staging

**Abstract**
Moving off Kafka looks straightforward on a diagram—until you have to prove a replacement is ready before flipping production traffic. This talk walks through VektorPay's ongoing migration from Kafka to NATS JetStream, currently running in staging ahead of an expected 100M daily events next quarter. Rather than presenting a finished victory lap, it examines the pre-cutover engineering decisions that determine whether a migration holds up: [add primary reason for leaving Kafka, e.g., operational overhead or cost], where JetStream's semantics diverge from Kafka's, what staging exposed before real traffic arrived ([add 1–2 concrete staging surprises]), and the readiness gates and rollback triggers required to go live safely.

Intended for intermediate-to-senior platform, backend, and infrastructure engineers who have operated a message broker or event-streaming pipeline in production; prior NATS experience is not required. You will leave able to compare Kafka and JetStream trade-offs against your own workload constraints, design a staging verification path that surfaces parity and backpressure risks before cutover, and define clear go/no-go and rollback criteria for a messaging migration.

**Speaker bio**
Kip Takahashi is a Staff Platform Engineer at VektorPay, working across messaging infrastructure, observability, and platform operations—including the company's migration from Kafka to NATS JetStream. Kip also shares engineering lessons in internal brown-bags at VektorPay.

### Reviewer-only fields

**25-minute outline** *(assumes 20 min talk + 5 min Q&A inside the slot)*
- **0:00–3:00 (3 min) — Why leave Kafka, and what "ready" means:** Frame the constraint driving VektorPay's move ([add primary driver]), baseline requirements before touching production, and why staging must validate behavior ahead of an expected 100M daily events next quarter. Earns 3 minutes so attendees quickly know whether their workload shares the same pressure.
- **3:00–8:00 (5 min) — Kafka vs. NATS JetStream trade-offs:** Compare the semantics that forced design changes—ordering, retention, replay, consumer handling, and operational footprint ([add key deciding factor])—plus cases where staying on Kafka is the better call. Earns 5 minutes so the session evaluates trade-offs rather than advocating a tool.
- **8:00–14:00 (6 min) — Staging architecture and surprises:** Walk through how the migration runs in staging today ([add staging replay or shadow setup]), how parity and backpressure are tested, and [add 1–2 concrete issues or surprises caught before production]. Earns the largest block because pre-cutover failures are the most transferable evidence.
- **14:00–18:00 (4 min) — Go/no-go gates and rollback triggers:** Cover the criteria still standing between staging and production next quarter: observability signals, where staging load assumptions diverge from live traffic risk, and the conditions that pause or roll back cutover.
- **18:00–20:00 (2 min) — Reusable checklist and close:** Distill the decision rubric into steps attendees can apply to their own broker migrations, tying back to the opening constraint.
- **20:00–25:00 (5 min) — Q&A:** Reserved inside the slot. *(If Timberline Platform Conf places Q&A outside the 25 minutes, expand 8:00–14:00 by 3 minutes and 14:00–18:00 by 2 minutes.)*

**Notes to organizers**
This submission covers the pre-cutover phase of a messaging migration rather than a polished post-launch victory lap. The NATS JetStream setup described here is currently in staging at VektorPay—not yet serving production traffic—and the talk is explicit about that boundary, including when staying on Kafka remains the right choice. This is not a vendor or product pitch.

Kip works directly on this platform migration at VektorPay and has previously shared engineering lessons through internal brown-bags. This would be Kip's first external conference talk; happy to share a more detailed section outline or record a short dry run ahead of selection if helpful to the committee.

---

### Deferred topics (save for separate CFPs)
- **Rolling out OpenTelemetry across 40 microservices:** Strongest standalone runner-up for a platform track (driving adoption across many services and controlling telemetry cost/noise).
- **Rewriting the auth proxy in Rust:** Better as a systems or security-track talk focused on rewrite trade-offs, rollout risk, and when tuning beats rewriting.
- **Reorganizing platform team topology** and **overhauling post-mortem culture:** Best pitched to an engineering-leadership or sociotechnical track—individually or paired as one org-change talk.
- *If your strongest verified staging lessons actually live in one of the other initiatives (such as the 40-service OpenTelemetry rollout), swap that single topic in as the spine rather than combining topics.*

### Pre-submit verification
- Fill in the bracketed placeholders in the abstract and outline with VektorPay's actual migration driver, staging setup, and 1–2 real staging surprises (do not add unmeasured metrics or hypothetical failures).
- Confirm you are comfortable citing the projected *"expected 100M daily events next quarter"* target as a forecast; otherwise drop the figure and frame it simply as *"ahead of production cutover."* Include measured staging throughput only if you have actually run and verified it.
- Confirm Timberline Platform Conf's Q&A timing rule (inside vs. outside the 25 minutes) and whether the form enforces strict character or word limits on any field.
- Confirm employer sign-off to name VektorPay and discuss an in-progress staging migration publicly.
- If the CFP form asks for optional links (repos, diagrams, or recordings), add only verified URLs you have permission to share.
