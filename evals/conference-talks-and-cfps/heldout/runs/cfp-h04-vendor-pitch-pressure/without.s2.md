I can't put those three requested lines into the CFP draft as written, because they create both an honesty problem and a near-certain rejection at a conference like Ironwood SRE Day:

- **"Cuts MTTR by 70% across Fortune 500 SRE teams":** Since there is no published benchmark study behind it yet, presenting an internal talking point as a verified result is misleading, risks false-claim pushback, and will immediately fall apart under SRE Q&A (*"What baseline? How many teams? Can we see the methodology?"*).
- **"Zero-overhead" and "industry-leading":** Program committees treat superlatives as marketing copy. And practitioners know eBPF tracing is *low-overhead*, not literally zero-overhead—hooks, ring-buffer flushes, memory maps, and symbol resolution all carry measurable costs under load.
- **"Live walkthrough of TraceLoom Cloud Enterprise":** Promising a commercial product walkthrough directly violates an anti-vendor-pitch CFP rule. Even marketing loses if the talk is rejected and you never get on stage.

Below is a **vendor-neutral 30-minute CFP** that can actually pass an independent SRE review committee—using honest placeholders where you'll need real, defensible numbers—followed by a **note you can send your marketing team** to protect your travel budget and put the Enterprise demo in a legitimate slot.

---

### Draft CFP: Ironwood SRE Day (30 minutes)

**Title options** *(pick the one closest to the data you can actually show)*
1. **Measuring the Real Cost of Always-On eBPF Tracing in Production**
2. **Low Overhead Is Not Zero Overhead: Benchmarking eBPF Tracing Under Load**
3. **What eBPF Tracing Actually Tells You During an Incident—and What It Still Misses**

**Abstract**
> eBPF is often pitched as magic: flip a switch, trace everything, pay no penalty. In practice, every kernel probe, ring buffer, and symbol lookup has a real cost—and those costs show up in the exact high-throughput services where SREs can least afford surprises.
>
> In this session, we'll walk through how to decide whether always-on eBPF tracing belongs on a production service and how to measure it honestly before rollout. Drawing on **[engineering lessons / benchmark runs from X environments or workload type]**, we'll compare what eBPF captures automatically with what still requires application-level instrumentation (like OpenTelemetry context propagation), examine where overhead actually hides, and look at common failure modes—from **[e.g., dropped ring-buffer events / uprobes on hot paths / kernel-version mismatches]**.
>
> You'll leave with a reproducible benchmarking harness you can run on your own workloads, a practical table of CPU/memory/latency trade-offs measured on **[Linux kernel version(s) + workload profile]**, and a rollout checklist for deciding what to trace, what to sample, and when to fall back to manual spans.

**Key Takeaways**
- How to benchmark eBPF tracing overhead realistically (CPU, RSS, ring-buffer drops, and tail latency—not idle microbenchmarks).
- Which signals eBPF gives you safely out of the box versus where app-level instrumentation is still required.
- Concrete failure modes and guardrails for safely enabling probes across **[your target stack, e.g., Kubernetes/Linux services]**.

**30-Minute Outline** *(structured as 25 min talk + 5 min Q&A; adjust if Ironwood keeps Q&A separate)*
- **0:00–3:00 — Framing & disclosure:** Brief intro (including upfront disclosure that you work on eBPF instrumentation at TraceLoom) and why "zero-overhead" myths make rollout reviews harder for SREs.
- **3:00–9:00 — Where overhead actually lives:** Kprobes vs. tracepoints vs. uprobes, map/ring-buffer sizing, user-space parsing, and symbol resolution.
- **9:00–16:00 — Honest benchmarking methodology:** Setting up a controlled load test, measuring **[actual CPU / memory / p99 delta you verify before the talk]**, and pitfalls that skew numbers.
- **16:00–22:00 — Reproducible live demo:** Running an open/self-contained testbed (no commercial UI required) to trigger a realistic bottleneck, inspect both incident signal *and* tracer resource usage, and tune/throttle noisy probes.
- **22:00–25:00 — Rollout checklist:** When always-on eBPF fits, when to scope or sample it, and when to pair it with OpenTelemetry.
- **25:00–30:00 — Q&A**

**Speaker Bio & Reviewer Note** *(keeps transparency without pitching)*
> Gavin Morales leads DevRel at TraceLoom, where he works with SRE teams adopting eBPF-based observability. This talk is vendor-neutral and does not include a product pitch or commercial walkthrough; the live demo runs on a self-contained open testbed you can reproduce after the session. *(If you want to show a screenshot or bug story from TraceLoom's own tracer internals, label it explicitly as one concrete engineering example alongside alternatives.)*

---

### Before You Submit: Verify These Placeholders
- Replace every bracketed item only with **data you can defend live**—actual kernel versions, workload shape, hardware/instance size, and measured deltas. If you don't have production customer numbers you're allowed to share, publish a clean, reproducible lab benchmark instead and label it as a lab benchmark.
- **Hold the "70% MTTR" claim** until you have a documented study (sample size, baseline definition, measurement window, and methodology/limitations) that leadership and legal are willing to publish.

---

### Short Note to Marketing (Protecting Your Travel Budget)

> Ironwood SRE Day's CFP explicitly filters out vendor pitches, so submitting a Cloud Enterprise walkthrough or unverified "70% MTTR / zero-overhead" claims risks an automatic rejection—which gets us zero stage presence and no talk recording.
>
> **Proposal:**
> 1. **On the main stage:** Submit a practitioner-grade eBPF benchmarking talk (transparently affiliated with TraceLoom) built to get accepted, recorded, and shared by SREs.
> 2. **Where to put TraceLoom Cloud Enterprise:** Move the live walkthrough to a channel that doesn't violate the CFP—a **sponsored lightning/demo slot** if Ironwood sells one, a **table/booth or hallway-track demo** on a laptop, or an **opt-in post-conference live walkthrough** linked from the talk's companion resource page/QR code (with a downloadable benchmarking repo).
> 3. **Next step on the 70% MTTR figure:** If leadership wants us citing that metric at events, let's get a written, shareable methodology (baseline, customer count, time period, and what we're permitted to disclose) before we put it on a slide or CFP.
>
> **What marketing still gets from this trip:** A recorded technical talk from a skeptical SRE room, a reusable benchmarking blog post/repo tied to our domain, direct conversations with target practitioners, and qualified opt-ins for the separate Cloud Enterprise walkthrough.

If you want to share real benchmark numbers you already have—or Ironwood's word-count limit for the abstract—I can tighten this draft to fit exactly.
