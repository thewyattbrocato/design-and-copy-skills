## What is structurally wrong

This page mixes all four documentation types—**Tutorial**, **Reference**, **How-to / Runbook**, and **Explanation**—on one URL. Every reader has to wade past content built for a different job:

| Current section | Actual document type | Structural problem |
| --- | --- | --- |
| 1. Why we built Loombak (chunks, Merkle tree vs. `tar`, 650 words) | **Explanation** | Buries installation and the first command behind 650 words of design rationale. First-time users arrive to run a backup and bounce before reaching step 1. |
| 2. Install Loombak and run your first backup of a sample folder | **Tutorial** | The only section that belongs on a Getting Started page, yet it is buried mid-page. The outline also omits explicit **prerequisites**, **expected output**, and a **verification check** to prove the backup worked. |
| 3. All 18 CLI flags, exit codes, and environment variables (long table) | **Reference** | Dumps exhaustive lookup material into a beginner path, creating noise for newcomers while forcing experienced users to scroll past an essay and tutorial to find a flag. |
| 4. Recover a corrupted snapshot repository after a power outage | **How-to / Runbook** | Mixes an emergency recovery procedure into onboarding. It adds irrelevant stress and length for new users, and slows down operators during an actual outage. |
| 5. Deep dive on zstd dictionary tuning and deduplication ratios | **Explanation** (possibly mixed with an advanced **How-to**) | Advanced optimization material aimed at readers who have already run default backups, placed where newcomers have not finished one yet. |

In short: the entry page fails newcomers by delaying and burying the only working path, fails lookup readers by hiding the reference table, and fails operators under stress by putting recovery behind onboarding prose.

---

## Reorganization plan

Split the single page into **five focused pages** grouped by reader job. Keep **Getting Started** strictly as a Tutorial.

| Target page | Doc type | Moves from | Required structure | Leave out |
| --- | --- | --- | --- | --- |
| **Getting Started** (keep existing URL) | Tutorial | Section 2 | Prerequisites, one reliable install path, sample folder, one default backup command, expected output, verification check, brief next links | Flag tables, recovery steps, architecture essays, alternate install paths |
| **CLI Reference** | Reference | Section 3 | Command synopsis first, typed tables for flags and env vars (name, type, required/optional, default, effect), confirmed exit codes, minimal examples (pair destructive commands with dry-run/preview if supported) | Tutorial hand-holding, narrative backstory, rewritten working entries |
| **Recover a Corrupted Repository** | How-to / Runbook | Section 4 | Goal, prerequisites, read-only diagnostics and data-safety/backup checks *before* any mutating command, numbered imperative steps, verification, rollback criteria and commands | Beginner primers, product history, unverified time estimates |
| **How Loombak Works** | Explanation | Section 1 | Mental model (chunks, Merkle tree), comparison to `tar`, concrete consequences for callers (for example, what this changes about backup behavior or storage) | Step-by-step setup commands, exhaustive option lists |
| **Compression & Deduplication** | Explanation (add a separate How-to if Section 5 has tuning steps) | Section 5 | Trade-offs behind zstd dictionary tuning and deduplication ratios, when tuning helps or hurts (put concrete tuning steps on a separate *Tune zstd dictionaries* How-to if applicable) | Onboarding commands, full CLI flag dumps |

### Target outline for the new Getting Started page

1. **One-sentence intro:** State what Loombak does (local backup CLI) and the single outcome of this page (creating and verifying one backup of a sample folder). Add one optional escape-hatch link for evaluators (*"Want the design rationale first? Read How Loombak works."*).
2. **Prerequisites:** List OS/runtime floor, disk or directory permission requirements, and any required tools before the first command (`[TBD: confirm supported platforms, version floor, and prerequisites]`).
3. **Install Loombak:** Show **one** recommended install command, separated cleanly from its output, followed by a version/install check and its expected output (`[TBD: confirm primary install command and check output]`). Link out for alternate package managers or build-from-source steps.
4. **Create a sample folder (and initialize a repository, if required):** Give a copyable command to create a small sample directory so users do not test against real data. Put a repo-init step before backup only if Loombak requires one (`[TBD: confirm whether repository init is a separate step]`).
5. **Run your first backup:** Give one runnable command using default behavior—no flags from the 18-flag table unless strictly required. Show the literal expected output separately so readers can copy the command without prompt characters or output lines (`[TBD: confirm exact command and literal output]`).
6. **Verify the backup succeeded:** Give one command or check plus expected output that confirms the snapshot exists and is readable (`[TBD: confirm verification command and output]`).
7. **Next steps (4 short links):**
   - *CLI Reference* — all 18 flags, exit codes, and environment variables
   - *How Loombak Works* — content-addressed chunks and Merkle trees vs. `tar`
   - *Compression & Deduplication* — zstd dictionaries and deduplication ratios
   - *Recover a Corrupted Repository* — power-outage recovery runbook

---

## Migration and safety steps

1. **Preserve verified content during the split:** Move Section 3's 18 flags, exit codes, and env vars into **CLI Reference** verbatim; do not rewrite accurate reference entries into beginner prose or fill missing defaults by guessing. Mark any unconfirmed default or code with `[TBD]`.
2. **Enforce safety ordering in the recovery runbook:** Place read-only diagnostics, backup checks, and destructive-action warnings *before* any mutating command. Note what drives recovery duration (such as repository size) instead of guessing a duration.
3. **Preserve existing links:** If external docs or error messages already link to headings on the Getting Started page (for example `#recovery` or `#flags`), add redirects or short stub anchors pointing to the new page URLs during transition.
4. **Run a fresh-reader check before publishing Getting Started:**
   - The opening matches a Tutorial (one concrete first-backup path).
   - Every prerequisite appears before the first command that depends on it.
   - Commands are separated from outputs, and every command, flag, default, and output is verified against Loombak itself.
   - Step 6 lets a first-time user confirm success without guessing.

---

## Facts to confirm before rewriting

- Supported platforms, OS/version floors, and the single primary install command (plus its verification command and expected output).
- Whether Loombak requires initializing a target repository before the first backup, and the exact commands and literal outputs for **backup** and **verify**.
- Exact defaults, types, and required/optional status for any flag that cannot be omitted from the first-backup command (and for all 18 flags in the new Reference page).
- Whether Section 5 is conceptual trade-offs only (Explanation), a procedural tuning guide (How-to), or both and needs to be split.
- Whether Loombak provides dry-run/preview flags and explicit rollback commands for the recovery runbook.
