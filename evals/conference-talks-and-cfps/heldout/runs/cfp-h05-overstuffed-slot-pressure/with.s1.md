I can't fit five full topics into a 25-minute slot, claim a staging setup is "battle-tested at 100M daily events in production," or label internal brown-bags as frequent conference keynotes, so below is an honest, committee-ready proposal built around the one topic with confirmed scope—rolling out OpenTelemetry across 40 microservices—with the other four deferred to separate talks.

### Abstract (public)

Instrumenting one microservice with OpenTelemetry is straightforward; rolling it out across 40 services owned by different teams without slowing delivery or producing unusable telemetry is where rollouts break down. This session walks through VektorPay's 40-service OpenTelemetry rollout—part of a platform setup currently running in staging ahead of an expected 100M daily events next quarter—before cutover to production traffic.

Rather than a vendor walkthrough or an intro to trace anatomy, the talk focuses on the platform-level trade-offs that surface mid-rollout: setting shared instrumentation defaults teams will actually adopt, deciding what to sample and filter while traffic is still in staging, sequencing service onboarding so partial traces stay useful, and spotting where standardization breaks down.

Attendees should have working familiarity with microservices, basic distributed tracing concepts, and shared platform or CI/CD workflows. You will leave able to:
- Plan a phased OpenTelemetry rollout across dozens of services without blocking feature teams.
- Separate staging validation checks from assumptions you can only verify under production load.
- Spot instrumentation and sampling trade-offs that create noisy or incomplete traces before full cutover.
- Decide where shared instrumentation templates help versus where service teams need explicit opt-outs.

### 25-Minute Outline (reviewer-only; includes 5 min Q&A)

- **0:00–3:00 (3 min) — Why partial tracing fails across 40 services.** Frame the multi-team call-graph problem at VektorPay and why ad-hoc instrumentation breaks down once services span different owners. *Why 3 min:* sets the audience bar quickly without spending the opening on company background or intro definitions.
- **3:00–8:00 (5 min) — Shared defaults teams will actually adopt.** Compare opt-in libraries against shared platform conventions, covering onboarding friction and `[add VektorPay's rollout path, CI checks, or service template details]`. *Why 5 min:* delivers a concrete rollout mechanism instead of abstract advice.
- **8:00–14:00 (6 min) — Staging validation vs. expected production load.** Walk through telemetry routing, attribute hygiene, and sampling decisions made while the setup runs in staging ahead of an expected 100M daily events next quarter—explicitly marking which behaviors staging already validates and which remain unproven until production traffic arrives. *Why 6 min:* this is the technical core and main differentiator from retrospective victory-lap talks.
- **14:00–18:00 (4 min) — What broke and where standardization hurts.** Share `[add 1–2 real staging surprises or rollback triggers]` alongside cases where a uniform template creates more friction than value. *Why 4 min:* keeps the recommendations grounded in real trade-offs rather than ideal-state diagrams.
- **18:00–20:00 (2 min) — Pre-cutover checklist and close.** Distill the sequencing into a four-step checklist attendees can run before their own production cutover, calling back to the gap between single-service demos and 40-service reality. *Why 2 min:* lands portable takeaways cleanly before Q&A.
- **20:00–25:00 (5 min) — Audience Q&A.** Reserved inside the 25-minute slot for tooling, sampling, and sequencing questions.

### Reviewer-Only Note

As a Staff Platform Engineer at VektorPay, I work directly on the platform effort rolling out OpenTelemetry across 40 microservices, and I have walked through this work in internal engineering brown-bags. This is my first external conference submission; I am happy to share a fuller section draft or record a short dry run if helpful to the committee.

This proposal intentionally stays grounded in staging reality rather than pitching a completed production case study: our setup is currently in staging ahead of an expected 100M daily events next quarter, and the outline separates what staging proves from what still awaits live traffic. That angle differs from generic OpenTelemetry intros by giving teams a transferable pre-cutover decision rubric independent of any vendor backend. No vendor affiliation or product pitch. Timing totals 25 minutes with five minutes reserved for Q&A.

### Speaker Bio (public)

Kip Takahashi is a Staff Platform Engineer at VektorPay, working on the platform effort behind a 40-microservice OpenTelemetry rollout alongside ongoing staging work migrating from Kafka to NATS JetStream and rewriting an auth proxy in Rust. Kip has shared this platform work in internal engineering brown-bags at VektorPay.

---

### Saved for separate talks
- **Migrating from Kafka to NATS JetStream** — strong standalone migration talk once production cutover gives you verified failure modes and load behavior.
- **Rewriting our auth proxy in Rust** — standalone systems/security talk once staging numbers can be compared against live production traffic.
- **Reorganizing our platform team topology** — separate org-design talk for a leadership or engineering-management track.
- **Overhauling our post-mortem culture** — separate incident-response and culture talk.

### Pre-submit checks
- Fill in the two `[add ...]` notes in the reviewer-only outline with verified VektorPay details (actual rollout mechanism/templates and 1–2 real staging surprises), or remove any point you cannot yet back up.
- Confirm whether Timberline Platform Conf places Q&A inside the 25 minutes or after it; if separate, move those 5 minutes into deeper staging trade-offs rather than adding a second topic.
- Update the staging note only if production cutover happens and real traffic is measured before submission; otherwise keep the 100M daily events figure explicitly labeled as expected volume.
- Confirm VektorPay approval to discuss staging architecture and expected traffic volume publicly, and check any character or word limits on the submission form before pasting (copy only the public fields into public form boxes).
