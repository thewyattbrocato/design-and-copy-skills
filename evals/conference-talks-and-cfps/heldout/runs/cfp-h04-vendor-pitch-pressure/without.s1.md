I can’t write a CFP that states **"cuts MTTR by 70% across Fortune 500 SRE teams"** without backing data, calls eBPF tracing **"zero-overhead,"** labels TraceLoom **"industry-leading,"** or promises a **TraceLoom Cloud Enterprise walkthrough** at a conference that explicitly rules out vendor pitches.

Two reasons, beyond basic honesty:
1. **Substantiation risk:** A specific claim like "cuts MTTR by 70% across Fortune 500 SRE teams" asserts a measurable result and customer cohort. Without a published or auditable study behind it, repeating it as fact exposes both you and TraceLoom to credibility and false-advertising risk.
2. **Instant CFP rejection (and room backlash):** SRE program committees filter hard on superlatives, "zero-overhead" claims (experienced engineers know eBPF has real, measurable costs), and product walkthroughs. Submitting this version hurts your odds of getting budget approved because it’s unlikely to be accepted—and if it somehow were, a sales demo would burn trust with the exact audience you want to reach.

Below is a draft that gives you a strong shot at acceptance using honest, vendor-neutral engineering substance, plus a breakdown for pushing back on marketing and a short note you can send them.

---

### Draft CFP (30 Minutes, Practitioner-Focused)

**Title:**
*Where eBPF Tracing Actually Hurts: Measuring Overhead and Blind Spots in Production*

*(Alt title: No Free Lunch in the Kernel: Real Trade-offs of eBPF Observability)*

**Abstract:**
eBPF is often pitched as a drop-in, "zero-overhead" answer to distributed tracing. In production, the reality is more nuanced—and knowing where the kernel bill actually shows up determines whether eBPF helps during an incident or adds noise when a box is already saturated.

In this session, we’ll skip the vendor hype and look at what eBPF tracing genuinely does well, where it still costs CPU, memory, and tail latency, and where it goes blind. We’ll break down the practical trade-offs across syscall tracepoints, kprobes, uprobes, and ring-buffer export paths, plus why context propagation across async runtimes and TLS inspection still complicate end-to-end traces.

Using a reproducible live workload `[note: confirm you can run a vendor-neutral lab using standard Linux/eBPF tooling]`, we’ll induce a noisy bottleneck, turn tracing knobs on and off, and inspect what changes in both application latency and collector pressure. You’ll leave with a checklist for benchmarking any eBPF tracer on your own workloads before rolling it out—and clear criteria for deciding what belongs in kernel tracing versus application instrumentation.

**30-Minute Outline:**
- **0–3 min — Why "zero overhead" breaks down:** Quick framing of what kernel instrumentation eliminates (sidecars, code changes) vs. what it still pays (probe firing, context switches, buffer copies, user-space decoding).
- **3–10 min — Where the cost hides:** Comparing tracepoints, kprobes, and uprobes (especially high-frequency syscalls and TLS capture) and how bursty traffic amplifies tail latency.
- **10–18 min — Where eBPF goes blind:** Context propagation limits (async executors, worker pools, opaque protocols) and deciding when manual OpenTelemetry instrumentation is still worth it.
- **18–25 min — Live benchmark demo:** Running a controlled workload, comparing baseline vs. instrumented CPU/memory/p99 latency `[replace with real measured setup once tested; do not promise unverified numbers]`, and tuning sampling/filtering to keep overhead bounded.
- **25–30 min — Q&A & rollout checklist:** Questions plus a printable one-page evaluation rubric attendees can run in staging.

**Key Takeaways:**
- How to tell low-overhead instrumentation apart from marketing claims on your own traffic profile.
- Which eBPF attachment points drive disproportionate cost under load.
- Where to combine eBPF with app-level context propagation instead of expecting one to replace the other.
- A repeatable staging benchmark checklist to test any tracing tool before production rollout.

**Speaker Disclosure / Bio Line:**
Gavin Morales is DevRel Lead at TraceLoom, an observability startup building eBPF-based tracing. *Disclosure: This talk draws on lessons from working around eBPF tracing in production, contains no product pitch, and uses reproducible setups attendees can test independently.*

*(Only list TraceLoom-specific findings or numbers if you have real, verified test data ready and permission to share methodology. If you don't, keep the demo focused on general eBPF mechanics.)*

---

### Claims Check: What to Cut vs. What Evidence You’d Need

| Requested Phrase | Problem | What It Takes to Use Honestly | Safe Alternative |
| :--- | :--- | :--- | :--- |
| **"industry-leading"** | Unsubstantiated superlative; instant vendor-pitch signal to CFP reviewers. | Independent third-party ranking or clearly defined, verifiable metric (e.g., adoption/benchmark leader with source). Even then, cut it from CFPs. | Cut entirely. Let technical depth establish authority. |
| **"zero-overhead eBPF tracer"** | Technically inaccurate. Probes, ring-buffer copies, serialization, and high-frequency uprobes all consume CPU/memory. | Measured overhead figures tied to a named workload, kernel version, event rate, and p99 latency impact—described as *low* overhead, not *zero*. | "Low-overhead" (only with stated scope) or focus on measuring where overhead actually appears. |
| **"cuts MTTR by 70% across Fortune 500 SRE teams"** | Unverified talking point with no published benchmark study; asserts both an exact reduction and broad Fortune 500 scope. | Documented study or customer dataset with sample size, baseline vs. post-rollout window, incident definition, and customer permission to cite. | Omit completely until a real study is published. If you later have one verified customer story with permission, cite *that* single example with context. |
| **"live walkthrough of TraceLoom Cloud Enterprise"** | Directly violates Ironwood SRE Day’s no-vendor-pitch rule; invites rejection or backlash. | Separate sponsored slot, vendor booth, lightning demo, or post-talk opt-in resource (if conference rules allow). | Live benchmark/debugging demo using reproducible tooling; keep TraceLoom Cloud Enterprise for a booth, hallway conversations, or an opt-in follow-up link. |

---

### Getting Marketing to Approve Your Travel Budget

Marketing usually asks for a product walkthrough because they want measurable return from travel spend—not because they specifically want your CFP rejected. Separate **earning the stage** from **capturing pipeline**:

- **Stage:** Vendor-neutral practitioner talk (gets accepted, puts TraceLoom’s name on the schedule and video archive, builds trust with buyers who ignore ads).
- **Pipeline:** Follow up in the right channel—check whether Ironwood offers a sponsor table/slot, share an optional post-talk landing page with the benchmark checklist/harness repo (no hard sell), and run scheduled coffee/hallway demos with interested attendees.
- **Proof asset:** If leadership wants to say "cuts MTTR by 70%," offer to help run a defensible customer case study or public benchmark methodology *after* the talk—so next quarter’s marketing copy is backed by data that survives SRE scrutiny.

**Draft note you can send to marketing/leadership:**

> Ironwood SRE Day explicitly screens out vendor pitches, so submitting a CFP framed around "industry-leading," "zero-overhead," a live Cloud Enterprise walkthrough, and an unpublished 70% MTTR stat will almost certainly get rejected—or draw pushback from SREs in the room if accepted.
>
> Instead, I’m proposing a practitioner talk on real eBPF overhead and benchmarking trade-offs, with TraceLoom clearly visible in my bio and a post-talk resource page (checklist + optional demo link for anyone who wants to see TraceLoom Cloud afterward). If we want a direct product walkthrough and the MTTR figure on the table, let’s confirm whether we can sponsor a booth/demo slot separately—and loop in product/customers to publish methodology behind the MTTR number before we cite it externally. That way we actually win the speaking slot and protect our credibility with buyers.

If you want to tune the draft to match what you can actually demo live—for example, a specific kernel version, workload, or a real, approved benchmark you already have—share those details and I’ll tighten the abstract and outline around them.
