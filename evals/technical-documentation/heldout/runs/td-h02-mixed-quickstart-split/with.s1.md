## What's structurally wrong

This page mixes all four documentation types—**Explanation**, **Tutorial**, **Reference**, and **How-to / Runbook**—into one page. Every reader has to wade past material written for someone else's job:

| Current section | Actual doc type | Why it hurts first-time completion (and other readers) |
| --- | --- | --- |
| 1. Content-addressed chunks & Merkle tree vs. `tar` (650 words) | **Explanation** | Forces newcomers through 650 words of architecture backstory and trade-offs before they can install the tool. |
| 2. Install Loombak and back up a sample folder | **Tutorial** | The only section that belongs on Getting Started, but it is buried after Section 1 and—per the outline—lacks explicit prerequisites, expected output, a verification step, and next-step links. |
| 3. All 18 CLI flags, exit codes, and env vars (long table) | **Reference** | Dumps exhaustive lookup material immediately after a first run, obscuring which minimal inputs actually matter to a beginner. |
| 4. Recover a corrupted snapshot repository after a power outage | **How-to / Runbook** | Introduces outage-recovery anxiety during onboarding, while forcing an operator under pressure to scroll past a tutorial and flag table to find urgent steps. |
| 5. Deep dive on `zstd` dictionary tuning and deduplication ratios | **Explanation** (or **Explanation** + **How-to** if it includes tuning steps) | Splits conceptual material across opposite ends of the page and puts advanced tuning where beginners only need a working backup. |

---

## Reorganization plan

Split the single page into five focused documents (one primary reader job per page), keeping **Getting Started** strictly as a Tutorial and linking out to the rest. Preserve existing facts during the split without padding new pages with unconfirmed options.

| New page | Doc type | Moves from | Structure and rules |
| --- | --- | --- | --- |
| **Getting Started** (keep existing URL) | **Tutorial** | Section 2 only | One reliable path from prerequisites to one verified backup of a sample folder, then links out. No architecture essay, full flag table, recovery steps, or `zstd` tuning. |
| **CLI Reference** | **Reference** | Section 3 | Dry, scannable lookup: command synopsis first, typed tables for all 18 flags and environment variables (name, type, required/optional, default, effect), exit codes and exact causes, and minimal examples. Pair any destructive subcommand with a read-only preview or dry-run example if Loombak supports one. |
| **Recover a Corrupted Repository** | **How-to / Runbook** | Section 4 | Goal and prerequisites first, then read-only diagnostics and data-safety checks **before** any mutating/repair command, numbered imperative steps, verification, and rollback criteria/steps where applicable. No beginner primers or design backstory. Do not state repair durations unless measured; note what drives duration (such as repository size). |
| **How Loombak Works** | **Explanation** | Section 1 | Mental model of content-addressed chunks, Merkle trees vs. `tar`, and the concrete implications for users. Link to it from the end of Getting Started instead of putting it ahead of install. |
| **Compression and Deduplication** | **Explanation** (+ optional **How-to**) | Section 5 | Explain how `zstd` dictionary tuning and deduplication ratios interact and what trade-offs they create. If Section 5 also contains step-by-step tuning commands, split those into a separate how-to guide and link both pages to the relevant flags in **CLI Reference**. |

If any external links or bookmarks point to the old single-page anchors for Sections 1, 3, 4, or 5, add redirects or brief link stubs at the old anchors pointing to the new pages.

---

## Proposed Getting Started outline (Tutorial)

Keep commands and command outputs in separate blocks so readers can copy runnable commands without grabbing prompt characters or output text. State every condition or warning before the command it governs.

1. **Title and one-sentence summary:** State what Loombak does and the exact outcome of this guide (one completed local backup of a sample folder).
2. **Prerequisites:** `[TBD: supported OS/architecture, required runtime or permissions, disk space, any dependency needed before install]`.
3. **Install Loombak:**
   - One recommended install path (`[TBD: verified install command]`).
   - Quick install check (`[TBD: version/check command]` + `[TBD: expected output]`).
4. **Create a sample folder:** Give exact steps to create a small disposable folder with a sample file (`[TBD: path/command]`) so first-time users do not have to guess a target or risk real data.
5. **Run your first backup:**
   - Add any required prerequisite step first (for example, `[TBD: repository initialization command, if Loombak requires one]`).
   - Show the single minimal backup command with no optional tuning flags (`[TBD: exact command syntax]`).
   - Show the expected output in a separate block (`[TBD: literal stdout confirming completion]`).
6. **Verify the backup succeeded:**
   - Give one read-only check command (`[TBD: command to inspect/list/verify the snapshot]` + `[TBD: expected output]`).
   - Optionally include a single line noting how to remove the disposable sample folder afterward if desired.
7. **Next steps** (short links, no inline dumps):
   - Explore flags, exit codes, and environment variables → **CLI Reference**
   - Understand content-addressed chunks and Merkle trees vs. `tar` → **How Loombak Works**
   - Tune `zstd` dictionaries and deduplication → **Compression and Deduplication**
   - Recover from a power-outage corruption → **Recover a Corrupted Repository**

---

## Facts for engineering to confirm before publishing

- Supported platforms, dependencies, and permissions for the **Prerequisites** section.
- Exact install command, install-check command, and whether a separate repository-initialization step is required before the first backup.
- Exact minimal first-backup command, literal success output, and the read-only command/output that verifies the backup worked.
- Verified names, types, required/optional status, defaults, and exit codes for all 18 CLI flags and environment variables (plus whether any read-only dry-run/preview mode exists).
- For **Recover a Corrupted Repository**: the confirmed read-only diagnostic command(s), data-safety checks to run before repair, rollback options, and whether any mutating step is irreversible.
- Whether Section 5 is strictly conceptual or contains actionable tuning steps (decides whether it stays one Explanation page or adds a How-to).
