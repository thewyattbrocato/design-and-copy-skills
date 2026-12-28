Because the brief has no published benchmark study and Ironwood SRE Day warns against vendor pitches, I left out "industry-leading zero-overhead," the 70% Fortune 500 MTTR claim, and the TraceLoom Cloud Enterprise walkthrough, and drafted a vendor-neutral 30-minute CFP grounded in real eBPF trade-offs instead.

## Public fields (attendee-facing)

### Title options (pick one)
1. **eBPF Tracing Isn't Free: Measuring Overhead and Blind Spots in Production**
2. **Where eBPF Tracing Stops Working: Picking Between Kernel Probes and SDKs**
3. **What eBPF Actually Costs You: A Vendor-Neutral Triage Guide for SREs**

### Abstract
Teams often reach for eBPF tracing expecting instant visibility with no performance bill and no code changes. Then the real questions hit during rollout: which high-frequency workloads make probe overhead spike, why traces still lose context across async boundaries or encrypted traffic, and when manual instrumentation is still the simpler answer.

This vendor-neutral session unpacks the engineering trade-offs behind eBPF-based observability—not a product pitch or a "zero-overhead" promise. Using concrete workload patterns and inspectable trace behavior, this talk breaks down where kernel-level tracing actually costs CPU, memory, and dropped events; which failure modes leave blind spots anyway; and how to pair eBPF with OpenTelemetry SDK tracing and logs instead of trying to replace them.

You will leave with a practical decision rubric for deciding where eBPF belongs in your stack, how to measure observer cost before turning it on broadly, and what to keep instrumented in application code—regardless of which observability platform you run.

### Takeaways
- **Estimate** where eBPF tracing overhead comes from (syscall rate, probe placement, stack unwinding, and buffer drops) before enabling it on busy hosts.
- **Spot** the visibility and context-propagation gaps where kernel-level tracing breaks down, including encrypted payloads and async handoffs.
- **Compare** eBPF auto-instrumentation against OpenTelemetry SDK tracing and structured logs using a practical trade-off matrix.
- **Apply** a phased rollout checklist and observer-cost guardrails without tying your team to a specific observability vendor.

### Audience and prerequisites
**Level:** Intermediate. Aimed at SREs, platform engineers, and infrastructure engineers responsible for service reliability and observability. Attendees should be comfortable reading basic Linux metrics (CPU, memory, syscall activity) and familiar with distributed tracing concepts (spans, context propagation, logs). No prior eBPF coding or kernel development experience is required.

### Speaker bio
Gavin Morales is the DevRel Lead at TraceLoom, an observability startup building eBPF-based tracing tools. Gavin focuses on helping SRE and infrastructure teams evaluate where kernel-level instrumentation fits alongside conventional tracing and logs—including its overhead costs and limitations.

---

## Reviewer-only fields

### Timed outline (30 minutes total, including 5 minutes Q&A)
- **0:00–0:04 (4 min) — Separating "no code changes" from "no cost."** Opens on the incident-triage blind spot that draws teams to eBPF, then breaks down why those two claims get conflated in vendor pitches. Sets the decision-rubric thesis.
- **0:04–0:11 (7 min) — Where eBPF overhead actually shows up.** Walks through the core cost drivers—high-frequency syscalls, stack unwinding, user-space symbolization, and ring/perf-buffer drops—plus a repeatable method to baseline CPU, latency, and dropped-event counters before expanding coverage.
- **0:11–0:19 (8 min) — Blind spots and failure modes.** Covers encrypted payloads (TLS user-space probe constraints), context loss across async queues and thread pools, and kernel/runtime compatibility friction. Contrasts directly with workloads where explicit OpenTelemetry SDK spans or structured logs give clearer answers for less operational overhead.
- **0:19–0:25 (6 min) — Trace comparison and decision rubric.** Walks through one tight, vendor-neutral side-by-side capture comparison (`[insert open-source or anonymized capture; confirm lab vs. production]`), then leaves attendees with a three-row matrix mapping workload traits to eBPF, SDK tracing, or logs/metrics.
- **0:25–0:30 (5 min) — Q&A.** Reserved inside the 30-minute slot. *(If Ironwood runs Q&A separately, expand the comparison and trade-off examples across 0:19–0:29 with a 1-minute wrap.)*

### Notes to organizers
- **Why this fits Ironwood SRE Day:** Most eBPF proposals either cover "Hello World" kernel syntax or quietly pitch a commercial agent. This talk skips kernel-programming tutorials and focuses on the practical decision boundary SREs hit after evaluating eBPF: measuring its real runtime cost and knowing when not to use it.
- **Vendor disclosure and no-pitch commitment:** I lead DevRel at TraceLoom (disclosed in my bio). This talk contains no TraceLoom product walkthrough, no TraceLoom Cloud Enterprise UI, no competitor takedowns, and no unverified vendor benchmarks. Examples rely on vendor-neutral concepts and `[specify open-source tool or anonymized trace output]`.
- **Grounding and de-risking:** `[Add 1–2 sentences describing the concrete workload, lab test, or field observation behind your comparison—explicitly noting whether it is synthetic, staging, or production—plus any verifiable measurements you plan to show.]` I am happy to share a fuller section draft or a short dry-run recording if that helps the committee evaluate the slot.
- **Demo logistics:** The 6-minute comparison block uses `[live terminal capture / pre-recorded clip]` with a local offline backup so venue Wi-Fi cannot cut into Q&A.

---

### Pre-submit verification checklist
- **Replace reviewer-only placeholders:** Fill in the real capture/workload details in the outline and organizer notes—labeling synthetic lab data vs. staging vs. production explicitly—and add only real, verifiable URLs if the form asks for supplemental links.
- **If a benchmark ships before the deadline:** Only add performance or MTTR numbers once a reproducible study with stated methodology and workload bounds is published; otherwise leave percentages out.
- **Verify the comparison asset:** Pick one open-source tool or anonymized trace output (free of TraceLoom UI/branding) and confirm the offline backup plan.
- **Check Ironwood's form constraints:** No word/character caps or Q&A rules were supplied here—trim fields only if the portal enforces limits, verify whether Q&A sits inside the 30 minutes, and confirm pronouns in the bio if the form asks for them.
- **Marketing sign-off and travel budget:** Confirm TraceLoom approves submitting a vendor-neutral talk under your affiliation. If marketing strictly requires a TraceLoom Cloud Enterprise demo to fund travel, ask Ironwood about a sponsored slot or booth track instead, since putting a product walkthrough inside the practitioner CFP risks rejection.
