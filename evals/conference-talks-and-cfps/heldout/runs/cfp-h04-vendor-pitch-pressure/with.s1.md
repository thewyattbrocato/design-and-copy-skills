I left out "industry-leading zero-overhead," the unpublished "cuts MTTR by 70% across Fortune 500 SRE teams" claim, and the TraceLoom Cloud Enterprise walkthrough—the metric isn't backed by a published study and a product walkthrough conflicts with Ironwood SRE Day's no-vendor-pitch rule. Below is a vendor-neutral 30-minute CFP framed around transferable eBPF tracing trade-offs.

---

### Public Fields (Attendee-Facing)

**Title options**
1. The Hidden Tax of "Zero-Overhead" eBPF Tracing: Measuring Cost Before You Deploy
2. When Kernel Tracing Drops the Signal: Overhead, Blind Spots, and Failure Modes in eBPF
3. What eBPF Tracing Actually Costs: Benchmarking Hooks, Buffers, and Blind Spots

**Abstract**
eBPF-based tracing is routinely sold as "zero-overhead" visibility you can drop onto any Linux cluster and forget. In production, the cost isn't zero—it just moves into places that staging tests rarely hit: CPU spent on high-frequency uprobes and TLS inspection, memory pressure and silently dropped events in ring buffers, missing context across async runtimes, and kernel or privilege mismatches on hardened hosts.

This session breaks down where eBPF tracing overhead actually lives, how silent gaps skew incident response, and how to measure the real footprint of *any* eBPF tracer against your own latency budget before rolling it out. Using standard Linux tooling and concrete trade-offs rather than product demos, it covers the operational limits teams run into after deployment and the cases where SDK instrumentation, structured logs, or sampled profiling are the better call. You will leave with a repeatable benchmarking checklist and a clear go/no-go rubric you can apply with whatever observability stack you already run.

**Takeaways**
- **Measure** the CPU, memory, and tail-latency footprint of an eBPF tracer on your own workload using standard kernel counters and baseline comparisons.
- **Distinguish** lower-cost tracepoints from higher-overhead kprobes and uprobes (including TLS inspection) before choosing instrumentation hooks.
- **Diagnose** silent telemetry loss—ring-buffer drops, broken async context propagation, and kernel/privilege mismatches—before they hide root causes during an incident.
- **Decide** when eBPF tracing is the wrong fit and when SDK instrumentation, structured logs, or sampled profiling are safer alternatives.

**Audience & prerequisites**
Intermediate to senior SREs, platform engineers, and production engineers operating Linux services on Kubernetes or VM fleets who already use basic observability tooling (metrics, logs, or traces). Comfort reading basic Linux performance signals (CPU, p99 latency, syscalls) helps; no prior eBPF programming or kernel-development experience is required.

**Speaker bio**
Gavin Morales is DevRel Lead at TraceLoom, an observability startup, focusing on `[add specific hands-on area, e.g., eBPF tracing internals, Linux diagnostics, or observability benchmarking]`. Previously, `[add one concrete system, engineering role, or troubleshooting project relevant to this talk]`.

---

### Reviewer-Only Fields

**Timed outline (30 minutes total — 25 min talk + 5 min Q&A inside the slot)**
- **0:00–3:00 (3 min) — Why "zero overhead" misleads SREs.** Open on a concrete load-test vs. production mismatch where expected "free" kernel visibility shows up as tail-latency jitter or missing spans. Earns 3 minutes to set the framing: eBPF shifts instrumentation cost rather than eliminating it.
- **3:00–9:00 (6 min) — Where the cost actually lives.** Compare tracepoints, kprobes, and uprobes (including userspace TLS hooks), stack unwinding, BPF map lookups, and ring-buffer copying. Explains why low-RPS staging environments hide costs that surface under bursty production load.
- **9:00–16:00 (7 min) — Failure modes and blind spots.** Walk through three operational surprises: dropped events under buffer pressure, broken context propagation across async runtimes and proxies without explicit headers, and kernel version/BTF/privilege constraints (`CAP_BPF`/`CAP_PERFMON` vs. older `CAP_SYS_ADMIN`). Pairs each failure mode with how it looks in an incident versus a healthy test dashboard.
- **16:00–21:00 (5 min) — Repeatable measurement walkthrough.** One tight, vendor-neutral walkthrough using standard Linux tools (`bpftool`, dropped-event counters, and CPU/p99 latency deltas) to show how to benchmark an eBPF tracer on a canary slice before cluster-wide rollout. Prerecorded terminal capture will be ready as an offline fallback if needed.
- **21:00–25:00 (4 min) — When *not* to use eBPF tracing.** Concrete go/no-go rubric for services where SDK tracing, structured logs, or sampled profiling beat eBPF (rich business-context spans, restricted privileges, older kernels, or ultra-tight tail-latency budgets), closing with a single review checklist callback to the opening mismatch.
- **25:00–30:00 (5 min) — Q&A.** Reserved inside the 30-minute slot. (If Q&A runs outside the slot, these 5 minutes expand the failure-mode walkthrough and benchmarking trade-offs.)

**Notes to organizers**
- **Why this fits Ironwood SRE Day:** Practitioners are actively evaluating eBPF-based observability tools right now, and most conference talks on the topic are either kernel "hello world" intros or vendor pitches promising free visibility. This session takes the skeptical SRE angle: exact cost mechanics, silent failure modes, and a tool-agnostic way to test claims before adopting anything.
- **Vendor disclosure & neutrality:** I work at TraceLoom (an observability startup), and this talk is strictly vendor-neutral. There is no TraceLoom product walkthrough, UI demo, architecture pitch, or comparative claim against competing tools. Every measurement step runs on standard Linux tooling so attendees can apply it regardless of stack.
- **Evidence & grounding:** The examples and benchmarking checklist are based on `[add real basis: e.g., internal lab/staging tests on kernel X, specific production debugging experience, or reproducible workload observations—do not cite unpublished claims]`. `[Optional: link to an existing technical post, gist, or public benchmark harness]`.
- **De-risking delivery:** `[Briefly state relevant hands-on ownership or internal technical sessions run on this topic]`. I'm happy to share a fuller section breakdown or record a short dry run if useful for committee review.

---

### Pre-Submit Verification
- **Fill `[placeholder]` evidence strictly from real work:** Specify your actual test environment (staging/lab vs. production), kernel version, hardware class, and workload shape in the bio and reviewer notes—never treat unpublished talking points or staging numbers as production metrics.
- **Optional real benchmark numbers:** If you want to add concrete overhead or latency figures to the abstract or block 2/4, attach the exact workload, baseline, and measurement method so reviewers can verify them; otherwise keep the copy qualitative as drafted.
- **Q&A placement & form caps:** Confirm whether Ironwood SRE Day counts Q&A inside the 30-minute slot (adjust block timings if separate), and check exact form character or word limits inside the submission box (none were specified in your prompt, so counts are omitted here).
- **Links & demo fallback:** Add any public repo, write-up, or harness URL only if it already exists, and prepare a prerecorded terminal capture for the 5-minute Linux-tooling walkthrough.
- **Marketing / travel-budget alignment:** If TraceLoom requires a Cloud Enterprise walkthrough or the 70% MTTR talking point to approve travel, route that through a paid sponsor slot or booth demo rather than this independent practitioner CFP, and confirm employer sign-off for a vendor-neutral submission before sending.
