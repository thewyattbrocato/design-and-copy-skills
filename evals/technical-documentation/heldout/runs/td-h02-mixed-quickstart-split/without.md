### What’s structurally wrong with this page

The page fails because it tries to serve **four incompatible reader needs at once** (learning, task execution, lookup, and deep understanding) while delaying the first working backup behind nearly three minutes of reading and intimidating edge cases.

1. **Four doc types are collapsed into one page (Diátaxis mismatch).**
   - Section 1 is **Explanation** (architecture rationale).
   - Section 2 is a **Tutorial** (first-run walkthrough).
   - Section 3 is **Reference** (flags, exit codes, env vars).
   - Section 4 is **How-to / Troubleshooting** (disaster recovery).
   - Section 5 is **Advanced Explanation / Tuning** (zstd dictionaries, dedup ratios).
   Mixing all four forces first-time users to manually filter out what they don't need yet—and makes the page fail experienced users looking up a single flag or recovery step.

2. **Buried lede / slow time-to-first-value.**
   650 words on content-addressed chunks and Merkle trees vs. `tar` sit *above* the install command. New CLI users want to see the tool work before investing in how it works internally. Reading ~3 minutes before running a single command is a major drop-off cliff.

3. **Intimidating scroll height and cognitive overload.**
   Dumping all 18 flags, exit codes, env vars, and zstd dictionary tuning onto a beginner page signals "this tool is complicated to get running," even if the default command takes zero flags.

4. **Premature trust damage (wrong placement of recovery docs).**
   Section 4 ("recover a corrupted snapshot repository after a power outage") tells a first-time user evaluating a *backup tool* that corruption is front-of-mind. For backup software, reliability anxiety kills adoption fast—recovery instructions belong in Troubleshooting, where users look *after* something breaks.

5. **An incomplete first-run loop (no payoff or proof).**
   Section 2 stops at running a backup of a sample folder. It doesn't show **expected output**, **how to inspect/verify the snapshot**, or **how to restore a file**. Nobody trusts a backup CLI—or feels done—until they see a file come back intact.

6. **Missing prerequisites and branching.**
   There’s no quick summary of what Loombak does, supported OSes/requirements up top, or clear "where to go next" links at the bottom based on what the user wants to do after their first backup.

---

### Where each current section should move

Split the single page into **five focused pages**, preserving the existing material first instead of rewriting everything at once:

| Current section | New page | Doc type | Who it’s for |
| --- | --- | --- | --- |
| **1.** Content-addressed chunks & Merkle tree vs. `tar` (650 words) | **Concepts: How Loombak Works** | Explanation | Curious evaluators and technical decision-makers |
| **2.** Install + first backup | **Getting Started** | Tutorial | First-time users (goal: working backup + restore in <3 min) |
| **3.** All 18 flags, exit codes, env vars | **CLI Reference** | Reference | Returning users and script/CI authors |
| **4.** Recover corrupted snapshot after power outage | **Troubleshooting & Recovery** | How-to | Users facing an interrupted/corrupted repo |
| **5.** zstd dictionary tuning & dedup ratios | **Tuning Compression & Deduplication** | Guide / Explanation | Power users optimizing large backups |

---

### Blueprint for the new Getting Started page

Target **~300–500 words of prose** plus copy-paste commands so a user sees the whole page at a glance and finishes in under 3 minutes:

1. **One-line pitch + prerequisites** (~40–60 words)
   - Plain-English value prop (e.g., fast, deduplicated local backups from the command line—no Merkle tree jargon).
   - Supported OSes and any requirements (e.g., disk space, shell access).
   - *Optional single line:* "Want the architecture details first? See *How Loombak Works*."

2. **Install**
   - One copy-paste install command per supported platform/package manager (tabbed or short labeled blocks).
   - One verification command (`loombak --version`) with expected output so install issues surface immediately.

3. **Run your first backup** (zero optional flags)
   - Create/use a small sample folder (so users don’t hesitate to point a brand-new tool at real data).
   - Run the single happy-path command (plus `init` if required).
   - **Show exact expected output** (truncated if long) so the user knows immediately that it worked.

4. **Verify and restore a file** *(add this—it’s currently missing)*
   - List/inspect the snapshot you just created.
   - Restore one file into a temp directory (or delete the sample file and restore it) and confirm it matches. This closes the loop and earns trust.

5. **Clean up or point at a real folder** (2–4 lines)
   - One command to back up a real directory (or delete the sample repo so users don't leave junk behind).

6. **Next steps** (short link hub matching the split pages)
   - Explore flags, exit codes, and env vars → *CLI Reference*
   - Tune storage size and speed → *Tuning Compression & Deduplication*
   - Understand chunks, deduplication, and how Loombak differs from `tar` → *How Loombak Works*
   - Fix an interrupted backup or corrupted repo → *Troubleshooting & Recovery*

---

### Concrete reorganization plan

1. **Split first, polish second (fastest drop in bounce rate).**
   Create the four new pages and move Sections 1, 3, 4, and 5 verbatim. Add redirects or anchor links if external docs/issues already link to those headings on the old URL.
2. **Tighten Getting Started to the blueprint above.**
   Strip everything except the happy path, add the **expected output**, **restore/verify step**, **prerequisites**, and **Next steps** links.
3. **Keep contributors from re-bloating it.**
   Enforce one rule on the Getting Started page: *no command flags, config knobs, or failure edge cases unless the happy path literally cannot run without them.* Anything else links out to Reference, Tuning, or Troubleshooting.
4. **Tighten the moved pages in a follow-up pass.**
   Once bounce rate improves, turn Section 4 into a calm, symptom-first recovery guide (what error you see → what check/repair command to run → how to prevent data loss) and add a quick TL;DR summary table at the top of Section 1 for people deciding whether to adopt Loombak over `tar`.
5. **Validate the change.**
   Watch **copy-button clicks** on install vs. first-backup vs. restore commands (or scroll depth / time-on-page and exits) to find the exact remaining drop-off step. Better yet, watch 3–5 first-time users follow the page silently without helping them and fix every spot where they pause or ask a question.
