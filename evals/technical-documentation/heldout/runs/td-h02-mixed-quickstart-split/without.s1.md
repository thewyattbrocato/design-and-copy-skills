### What's structurally wrong with the current page

Your Getting Started page is failing because it merges **four different documentation jobs** onto one linear page, with the actual task buried under theory above and intimidation/reference walls below:

1. **Four incompatible reader intents collide (mixed doc types).**
   - **Sections 1 & 5** are *Explanation* (architecture and internals for evaluators or curious power users).
   - **Section 2** is a *Quickstart / Tutorial* (getting a new user to a working backup).
   - **Section 3** is *Reference* (looking up exact syntax, flags, exit codes, and env vars).
   - **Section 4** is *Troubleshooting / How-to* (fixing an urgent failure under stress).
   
   Putting all four on one page hurts everyone: beginners stall, returning users hunting for one exit code have to scroll past onboarding and essays, and panicked users recovering from a power outage have to wade past a `tar` comparison and a flag table.

2. **650 words of architecture gatekeeps `install`.**
   Section 1 forces a brand-new user to read ~3–4 minutes about content-addressed chunks, Merkle trees, and `tar` before they can even verify Loombak runs on their machine. "Why this design beats `tar`" earns attention *after* the user has seen Loombak work (or on your overview/README page)—not before step 1.

3. **The onboarding step stops before the actual payoff.**
   Section 2 ends after *"run your first backup of a sample folder."* For a backup CLI, running the backup isn't the moment trust clicks—**verifying and restoring a file** from that backup is. Without a quick restore step and expected terminal output, new users can't confirm it worked, and moving only a sample folder leaves them unsure what to do next with real files.

4. **Severe post-install whiplash (reference dump, failure anxiety, premature tuning).**
   - **Section 3** (all 18 flags, exit codes, and env vars) breaks reading flow with a dense lookup wall—cognitive overload for someone who only needs the 1–3 flags used in their first run.
   - **Section 4** (corrupted repository recovery after a power outage) plants worst-case fear (*"Wait—does this break on power loss?"*) right when a new user is deciding whether to trust Loombak with their data.
   - **Section 5** (`zstd` dictionary tuning and dedup ratios) optimizes a problem no first-time user has yet.
   
   Just seeing the scrollbar length signals "this is going to take an hour," which drives bounces before users even reach Section 2.

5. **Poor discoverability and high maintenance coupling.**
   Nobody searches "Getting Started" for power-outage recovery or exit codes—yet those sections are trapped inside it without dedicated URLs or search titles. Meanwhile, every new CLI flag forces an edit to your onboarding page instead of updating a standalone (ideally auto-generated) reference page.

---

### Concrete reorganization plan

Split the single page into **five focused pages** grouped by user intent, leaving Getting Started short enough to finish in **3–5 minutes**.

#### 1. Where each current section goes

| Current section | Action | New destination (doc type) | Who needs it & when |
|---|---|---|---|
| **1.** Content-addressed chunks & Merkle tree vs. `tar` (650 words) | **Distill to 2 sentences** on Getting Started; **move full text** | `/concepts/architecture` (*Explanation*) | Evaluators and curious users asking *why* Loombak is designed this way |
| **2.** Install & first backup of a sample folder | **Keep as core** and add expected output + a restore check | `/getting-started` (*Quickstart*) | First-time users getting to a proven first backup |
| **3.** All 18 flags, exit codes, & env vars | **Explain inline** only the flags used in the quickstart; **move full table** | `/reference/cli` (*Reference*, split into anchorable sections: Flags, Exit codes, Environment variables) | Returning users looking up exact syntax or exit codes |
| **4.** Recover a corrupted snapshot repo after power outage | **Remove completely** from Getting Started; **move full text** | `/troubleshooting/recover-repository` (*How-to / Troubleshooting*) | Users actively hitting corruption or checking recovery guarantees |
| **5.** `zstd` dictionary tuning & dedup ratios | **Remove completely** from Getting Started; **move full text** | `/guides/compression-and-deduplication` (*Advanced Guide* — split later if needed into a tuning how-to + dedup ratio explanation) | Power users with large repos and a measured size/speed bottleneck |

#### 2. Proposed outline for the new `/getting-started` page

Keep outbound links **out** of the middle of the tutorial so users don't click into rabbit holes before finishing. Put them only at the end.

1. **Two-sentence opener + prerequisites**
   - One plain-English sentence on what Loombak does (e.g., local backup CLI that stores deduplicated, verifiable snapshots in a repository folder).
   - One goal/time line: *"In ~3 minutes, you'll install Loombak, back up a sample folder, and restore a file to confirm it works."*
   - Short prerequisites line (supported OS, shell/runtime requirements, minimal disk space).
2. **Step 1: Install Loombak**
   - Lead with **one** recommended install method per platform (put secondary package managers or build-from-source options in collapsed tabs or link to a separate install page).
   - Include a version/sanity-check command and its **expected output** so users confirm `loombak` is on `PATH`.
3. **Step 2: Initialize a repository & back up a sample folder**
   - Create a disposable sample directory with 2–3 small files, initialize a local repo, and run the first backup.
   - Show trimmed **expected output** directly beneath each command.
   - Define only the flags that literally appear in these commands—one line each.
4. **Step 3: Verify & restore a file (the payoff)**
   - List or verify the snapshot, then delete one sample file (or restore to a scratch path) and confirm the file comes back intact.
   - *(Optional, 2 lines max)* Re-run the backup command once so users immediately feel deduplication/incremental speed without reading 650 words about Merkle trees.
5. **Next steps (4 goal-labeled links, max)**
   - *Back up a real folder & set exclusions* → *(recommended follow-up How-to page to add if it doesn't exist yet)*
   - *How Loombak works (chunks, Merkle tree, vs. `tar`)* → `/concepts/architecture`
   - *Full CLI reference (flags, exit codes, env vars)* → `/reference/cli`
   - *Tune `zstd` compression & deduplication for large repos* → `/guides/compression-and-deduplication`
   
   *(Keep power-outage recovery **out** of Next steps so you don't end onboarding on disaster framing—give it its own clear sidebar slot under Troubleshooting instead.)*

#### 3. Minimal docs navigation structure

```text
Start Here
  Getting Started (Quickstart)
Guides
  Back up a real folder & exclusions   [add soon if missing]
  Compression & deduplication tuning   [old Section 5]
Troubleshooting
  Recover a corrupted repository       [old Section 4]
Reference
  CLI flags, exit codes, & env vars    [old Section 3]
Concepts
  Architecture & comparison to tar     [old Section 1]
```

*(Optionally also link `/concepts/architecture` from your main README / landing page so evaluators still find the `tar` comparison easily without blocking new users.)*

#### 4. Execution order & cleanup details

1. **Move first, rewrite second (fast, low risk).** Create the four destination pages and paste Sections 1, 3, 4, and 5 as-is so nothing is lost and the split ships quickly.
2. **Add redirects / preserve deep links.** If people already link to headings on Getting Started (e.g., flags or recovery), leave a short redirect note or anchor forwarding to the new URLs.
3. **Trim `/getting-started` to the 5-block outline above**, focusing writing time on expected outputs and the verify/restore step.
4. **Point the CLI directly at the moved docs.** When repository verification detects corruption, print the link to `/troubleshooting/recover-repository`; point `--help` to `/reference/cli`. That makes both pages *more* useful at the exact moment someone needs them.
5. **Maintain Reference separately.** Generate `/reference/cli` from your CLI definitions / `--help` output so flag changes never go stale or touch onboarding.
6. **Optional follow-up polish.** Later, split Section 5 if it mixes actionable tuning steps ("which dictionary size to try and how to benchmark") with conceptual explanation ("how dedup ratios behave across file types").

#### 5. How to verify the fix worked

Watch three simple signals before vs. after the split:
- **Copy/interaction rate** on the install, backup, and restore commands (and scroll depth reaching Step 3).
- **Early exits** leaving `/getting-started` before reaching the install command (should drop sharply once Section 1 moves).
- **Support / search clicks** going directly to `/troubleshooting/recover-repository` and `/reference/cli` rather than bouncing off `/getting-started`.

If you want to paste the actual draft of Section 2 (or your real install/backup/restore commands), I can help rewrite the new Getting Started page word-for-word to match this structure.
