I left out "industry-leading zero-overhead," the unverified 70% Fortune 500 MTTR figure, and the TraceLoom Cloud Enterprise walkthrough—none are backed by published evidence or compatible with Ironwood SRE Day's anti-vendor-pitch rules—and drafted a vendor-neutral 30-minute CFP built to clear practitioner review.

## Public / attendee-facing fields

### Title options

1. **Where "Zero-Overhead" Breaks: Measuring the Real Cost of eBPF Tracing**
2. **Before You Turn On eBPF Tracing Everywhere: Overhead, Blind Spots, and SDK Trade-offs**
3. **eBPF Tracing in Practice: What It Captures, What It Costs, and When to Keep Your SDKs**

### Abstract

"Zero-overhead" observability is easy to promise and rare under real traffic. Teams turn on eBPF tracing expecting instant incident visibility without touching application code, only to hit unexpected CPU spikes, dropped kernel events, missing async context, or trace noise that slows triage instead of speeding it up.

This session breaks down how kernel-level tracing actually behaves in practice, using a vendor-neutral lens any SRE team can apply regardless of tool choice. We will examine where tracer overhead concentrates—high-frequency syscall paths, TLS interception, user-space symbolization, and high-cardinality export—and cover a repeatable test sequence for measuring real cost before enabling capture across a fleet. You will also see where eBPF falls short compared with application-level instrumentation (such as OpenTelemetry SDKs), including context propagation across async boundaries and restricted container or kernel environments, so you can decide where each approach earns its keep.

### Takeaways

- **Measure** eBPF tracer cost in staging and canary rollouts using CPU, memory, tail latency, and dropped-event metrics rather than assuming zero overhead.
- **Pinpoint** high-cost capture paths—such as syscall volume, TLS hooks, symbolization, and attribute cardinality—before rolling tracing out cluster-wide.
- **Decide** where kernel-level tracing replaces SDK instrumentation and where application-level context propagation is still required.
- **Evaluate** whether added trace data actually speeds incident triage by testing against your team's own baseline instead of headline vendor claims.

### Audience and prerequisites

Practicing SREs, platform engineers, and observability engineers (intermediate level) who operate Linux-based services and run production incident triage. Attendees should understand basic distributed tracing concepts (spans, context propagation) and have general familiarity with Linux processes and containers; no kernel-programming or eBPF coding background is required.

### Speaker bio

Gavin Morales is DevRel Lead at TraceLoom, an observability startup working on eBPF-based tracing.

---

## Reviewer-only fields

### Timed outline (30 minutes total, including 5 minutes for Q&A)

- **0–3 min (3 min) — Opening failure mode:** Frame the common rollout gap between "drop-in, zero-overhead tracing" expectations and what operators actually see during load or incident triage (unbudgeted CPU, event drops, incomplete request paths).
- **3–9 min (6 min) — Where eBPF overhead hides:** Map the main cost drivers across kernel capture and user-space processing (syscall frequency, TLS uprobes, ring-buffer pressure, symbolization, and export cardinality), noting how each surfaces in service and host metrics.
- **9–16 min (7 min) — Repeatable pre-rollout measurement:** Walk through a tool-agnostic staging and canary checklist: capturing a no-tracer baseline, isolating tail-latency and CPU deltas, checking lost/dropped event counters, and verifying capture behavior under bursty traffic rather than idle load.
- **16–22 min (6 min) — Blind spots and when SDKs still win:** Compare kernel-level tracing against SDK/OpenTelemetry instrumentation on concrete failure modes—async/thread-pool context loss, encrypted/custom protocol limits, kernel-version constraints, and locked-down container environments—plus when a hybrid setup beats replacing SDKs.
- **22–25 min (3 min) — Tying traces back to triage & wrap-up:** Return to the opening failure mode with a short go/no-go decision rubric for verifying whether a tracing rollout actually helps on-call engineers diagnose incidents faster.
- **25–30 min (5 min) — Q&A:** Reserved inside the 30-minute slot. *(If Ironwood SRE Day schedules Q&A separately, expand the measurement and blind-spot blocks by 2–3 minutes each.)*

### Notes to organizers

- **Disclosure & anti-pitch commitment:** I work as DevRel Lead at TraceLoom, which builds an eBPF tracing product. This talk is strictly vendor-neutral: it contains no TraceLoom Cloud Enterprise walkthrough, no product pitch, and no unverified benchmark claims. Every measurement check and decision rule applies equally to open-source and commercial tracers.
- **Why this matters now:** Practitioner tracks frequently see either introductory "how eBPF works" talks or optimistic vendor demos. This session focuses on the gap SREs hit right after buying into the concept: bounding real runtime cost, spotting dropped events, and knowing when not to drop SDK instrumentation.
- **Evidence & grounding:** `[Insert 1–2 sentences naming the real workload, lab/staging setup, or SRE observations you can personally speak to—keep staging/lab work labeled accurately rather than calling it production scale.]` `[If you plan to include a short capture trace or static output from an open-source sample app, note it here; otherwise confirm the talk is slide-only.]`
- **Format & readiness:** The outline fits cleanly inside 30 minutes with five minutes held for Q&A. I am happy to share a fuller section draft or complete a short dry run if the committee wants to confirm vendor neutrality ahead of selection.

---

### Pre-submit verification checklist

- **Real evidence for reviewer notes & bio:** Replace the bracketed note in *Notes to organizers* with actual trace/testing experience you own (specify lab/staging vs. production). Consider adding one truthful hands-on sentence to the public bio (e.g., prior SRE/engineering work or relevant public writing).
- **If you want to include numbers later:** Only cite MTTR or overhead figures once you have a documented measurement setup (workload, hardware/kernel, sample size, baseline, and methodology). Remove or leave out any internal talking point without a published or reproducible source.
- **Check Ironwood's Q&A & form rules:** Confirm whether the 30-minute slot includes Q&A and check exact character/word limits on each field before pasting—nothing above was trimmed to an unstated cap.
- **Supplemental links:** Add real links (open-source benchmark scripts, sample traces, or prior technical posts) only if you have them; none were fabricated here.
- **Marketing / travel-budget sign-off:** If marketing requires a live TraceLoom Cloud Enterprise walkthrough to fund travel, separate that from the CFP—ask about a sponsored booth/demo slot (if Ironwood offers one) or frame the speaker trip around brand credibility and practitioner feedback rather than turning the track slot into a product demo.
