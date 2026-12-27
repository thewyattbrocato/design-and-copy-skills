I can't put those three requested elements into the CFP:

- **“Cuts MTTR by 70% across Fortune 500 SRE teams”** — Since there is no published study behind it, stating it as fact is an unsubstantiated performance claim. Independent SRE reviewers and attendees will also ask for the baseline, sample size, and methodology immediately.
- **“The industry-leading zero-overhead eBPF tracer”** — “Industry-leading” is an unsupported superlative that reads like marketing copy, and “zero-overhead” is technically inaccurate for eBPF (every probe, map lookup, perf/ring-buffer write, and userspace export costs CPU, memory, and latency). Reviewers at an SRE conference will flag both lines on sight.
- **“Live walkthrough of TraceLoom Cloud Enterprise”** — Ironwood SRE Day explicitly warns against vendor pitches. Promising a commercial product demo in the abstract is the fastest way to get rejected, which leaves you with no talk slot and no travel justification at all.

Below is a practitioner-first 30-minute CFP built to pass Ironwood’s review committee, followed by a practical path to get Marketing’s budget sign-off and run the Enterprise walkthrough in the right channel.

---

### Ready-to-Submit 30-Minute CFP

**Title**
What eBPF Tracing Actually Costs in Production—and Where It Still Pays Off

*Alternate titles*
- Beyond “Zero Overhead”: Measuring the Real Cost of eBPF Observability
- When eBPF Hurts Latency: Field Notes from Debugging Production Tracers

**Abstract**
eBPF is often marketed as free visibility: attach a few kernel probes, skip SDK changes, and watch latency mysteries disappear. In practice, every probe runs inside your production hot path—and the overhead profile changes sharply with syscall rate, kernel version, map contention, and how you move events out of the kernel.

In this 30-minute session, we’ll break down where eBPF tracing overhead actually hides, how to measure it honestly before rollout, and the failure modes that surprise SRE teams at scale. Using reproducible open-source examples rather than vendor claims, we’ll walk through how to distinguish negligible background cost from tail-latency spikes, debug verifier and CO-RE compatibility snags, handle ring-buffer drops without lying to your dashboards, and decide when eBPF is the wrong tool compared to application-level OpenTelemetry instrumentation.

You’ll leave with a practical pre-rollout checklist and benchmark design you can run against any eBPF tracer—commercial or open source—before putting it on a production fleet.

> **Optional benchmark line (include *only* if verified before submission):**
> If your team runs a reproducible benchmark before the deadline, you can insert one concrete sentence—e.g., *“We’ll share measurements from [kernel version / instance type / workload] showing [p99 latency and CPU delta] alongside the repo to rerun them.”* If it isn’t measured and cleared to publish by submission time, leave it out.

**Key Takeaways**
1. How to isolate kernel-side overhead (probe frequency, map locks, stack unwinding) from userspace collector cost (serialization, batching, export).
2. How to detect silent data loss—ring-buffer drops, truncated traces, missed contexts—so missing spans don’t get misread as healthy services.
3. A repeatable benchmark harness (workload shape, baseline controls, p95/p99 latency, CPU/RSS) for evaluating any eBPF tracer in staging.
4. Clear criteria for combining eBPF telemetry with application-level tracing instead of treating either one as a silver bullet.

**30-Minute Session Outline**
- **0:00–0:04 | Why “zero overhead” breaks down:** Quick breakdown of what actually executes per event and why average CPU hides p99 risk.
- **0:04–0:11 | Where the cycles go:** Kernel probe attachment points, high-frequency syscalls, map contention, and userspace buffer drains.
- **0:11–0:18 | Failure modes in the wild:** Verifier rejections, kernel drift/BTF gaps, ring-buffer drops, and context-propagation blind spots (TLS, async runtimes, proxies).
- **0:18–0:25 | Measuring it honestly:** A vendor-neutral staging benchmark checklist and a quick live walkthrough of an open-source demo/profiler setup showing overhead shifting under load.
- **0:25–0:30 | Q&A and decision rubric:** When to reach for eBPF first vs. OpenTelemetry instrumentation vs. targeted on-demand profiling.

**Audience & Prerequisites**
SREs, platform engineers, and infrastructure engineers evaluating or running eBPF-based observability in Linux production environments. Basic familiarity with Linux processes, latency percentiles, and distributed tracing helps; no kernel-programming background required.

**Speaker Bio**
Gavin Morales is DevRel Lead at TraceLoom, where he works with SRE and platform teams adopting eBPF-based observability. *[Optional: add 1–2 verified sentences on prior systems/SRE experience, open-source work, or links.]*

**Note to the Program Committee** *(if the form has a reviewer-notes field)*
Disclosure: I work at TraceLoom, an observability vendor. This talk contains no product pitch, no TraceLoom Cloud Enterprise demo, and no proprietary benchmark claims—all examples use reproducible open-source tooling and generalizable engineering tradeoffs, including where eBPF is not the right fit.

---

### Getting Marketing’s Budget Sign-Off (Without Tanking the CFP)

1. **Separate the talk from the product walkthrough.** A rejected CFP produces zero reach. Keep the 30-minute slot strictly educational, and put the TraceLoom Cloud Enterprise walkthrough in a channel built for it:
   - A **booth or sponsored lightning slot** (if TraceLoom budgets for sponsorship).
   - An **invite-only side dinner, coffee meetup, or hallway demo** for attendees who opt in.
   - An **optional QR code on the final slide** (only if Ironwood’s speaker rules permit it) pointing to the benchmark repo plus a self-serve sandbox/recorded demo for anyone who wants to dig deeper.
2. **Treat “70% MTTR” as a research project before it becomes a talking point.** Before anyone puts that figure in a talk, deck, or press release, you need:
   - Documented methodology (how MTTR is defined, before/after observation window, incident severity filter).
   - Named or accurately bounded sample (how many teams, which industries, whether it was actually Fortune 500 teams and how it was measured—not a vendor estimate).
   - Controlling for confounds (did teams also change on-call tooling or alerting rules?).
   - Sign-off from legal/comms and the participating customers (if referenced).
3. **Note you can send to Marketing / Leadership:**

> **Subject:** Ironwood SRE Day CFP plan + Enterprise demo track
>
> Ironwood SRE Day explicitly rejects vendor pitches, so submitting a talk framed as “industry-leading,” “zero-overhead,” a “70% MTTR reduction” (with no published study yet), or a TraceLoom Cloud Enterprise walkthrough will likely get us rejected—losing the travel slot and hurting our credibility with SRE buyers.
>
> Instead, I’d like to submit a technical talk on real eBPF tracing overhead and failure modes, which has a much stronger shot at acceptance and positions TraceLoom as an engineering authority (disclosed in my bio and intro). To cover the Enterprise walkthrough goal, we can pair the trip with [choose one: a sponsored booth slot / an opt-in side dinner for target accounts / a QR link on the closing slide to a self-serve sandbox, pending event rules].
>
> If we want to cite an MTTR reduction publicly in future talks or campaigns, let’s scope a reproducible customer study first—otherwise, reviewers will ask for methodology we can’t back up on stage.

If you want, share any *verified* internal lab specs or open-source repo details you actually plan to show, and I can tailor the 18:00–25:00 demo section and exact abstract wording to Ironwood’s word-count limit.
