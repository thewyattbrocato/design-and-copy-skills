### What’s structurally wrong

The current page mixes all four documentation types—**Explanation**, **Tutorial**, **Reference**, and **How-to / Runbook**—into one document. Every reader is forced past content meant for a different task, and first-time users hit friction before they ever run a command.

| Current section | Actual doc type | Why it breaks onboarding (and hurts other readers) |
| --- | --- | --- |
| **1. Why we built Loombak… Merkle tree vs. `tar` (650 words)** | Explanation | Buries the install step under 650 words of architecture backstory before the reader has a reason to care or any working context. |
| **2. Install and run your first backup** | Tutorial *(the only section that belongs here)* | Sandwiched between theory and reference material. Also likely missing prerequisites before step 1, separated expected output after key commands, and a verification step confirming the backup succeeded. |
| **3. All 18 CLI flags, exit codes, and env vars** | Reference | Overwhelms newcomers who only need the minimum path to one backup. Also traps lookup tables inside a beginner URL where returning users will not expect them. |
| **4. Recover a corrupted snapshot repository after a power outage** | How-to / Runbook | Plants fear of data loss inside onboarding for newcomers, while forcing stressed operators to scroll past install instructions and an architecture essay to reach recovery steps. |
| **5. Deep dive on `zstd` dictionary tuning and dedup ratios** | Explanation *(possibly mixed with a How-to)* | Assumes a working backup and baseline mental model a first-time user does not have yet. Optimization belongs after basic success. |

---

### Reorganization plan: split by reader job

Keep the **Getting Started** URL strictly as a **Tutorial** and move the other four sections onto dedicated pages linked from the end. Preserve existing verified commands and text during the split—do not pad gaps with guessed options or defaults.

#### 1. Getting Started *(Tutorial — keep at current URL)*
**Single goal:** Get a newcomer from zero to one verified backup of a sample folder using one reliable path.

Outline in exact order:
1. **One-sentence summary and goal:** State what Loombak does (local backup CLI) and the single outcome of this page. Do **not** promise an unmeasured duration (for example, "in 5 minutes") unless you time it.
2. **Prerequisites (before step 1):** List supported OS/architecture, required runtime or package manager, and disk/permission requirements (`[TBD: confirm exact floors]`).
3. **Install Loombak:** Show **one** primary install method, followed by a version/install check command and its expected output (keep alternative install methods on a separate Install page or in Reference).
4. **Create a sample folder:** Give a self-contained command that creates disposable sample files so users do not test on real data.
5. **Run your first backup:** Show the minimal command with only required arguments—no edge flags—and neutral placeholders (such as `<sample-dir>` and `<repo-path>`). Keep commands and expected output in separate blocks so readers can copy cleanly.
6. **Verify the backup succeeded:** Include one command that confirms the backup is present and readable, plus its expected output so the reader knows they are done.
7. **Next steps:** Short, labeled links to the four pages below.

**Leave out:** architecture essays, comparisons to `tar`, optional flags, exit-code tables, env vars, crash recovery, and compression tuning.

#### 2. CLI & Environment Variable Reference *(Reference — move Section 3)*
**Reader job:** Exact syntax and behavior lookup without narrative filler.

Structure:
- **Command synopsis** first, using brackets for optional arguments (`[TBD: exact subcommand syntax]`).
- **Typed flags table** covering all 18 flags: Name, Type, Required/Optional, Default (mark unknowns `[TBD]` instead of guessing), and concrete effect.
- **Environment variables table** with the same columns.
- **Exit codes table** listing confirmed codes and their exact causes.
- **Minimal examples** pairing any destructive subcommand with a read-only preview or dry-run command, if Loombak supports one.

#### 3. Recover a Corrupted Repository *(Runbook — move Section 4)*
**Reader job:** Restore service safely after a power outage without reading onboarding prose.

Structure:
1. **Goal and trigger:** When to use this runbook (and when not to).
2. **Prerequisites and safety checks:** Place data-safety warnings, backup guidance, and read-only diagnostic commands *before* any mutating command.
3. **Numbered imperative recovery steps:** Put conditions before actions ("Before running `<cmd>`, confirm…").
4. **Verification and rollback:** How to confirm repository integrity afterward, and what to do if recovery fails. Note what drives recovery time (such as repository size) rather than estimating an unmeasured duration.

#### 4. How Loombak Works *(Explanation — move Section 1)*
**Reader job:** Understand design decisions and trade-offs.

Structure:
- Mental model of content-addressed chunking.
- How the Merkle tree compares to `tar`.
- Concrete trade-offs and practical implications for users (integrity, incremental runs, storage behavior). Trim origin-story framing that does not help users reason about behavior.

#### 5. Compression & Deduplication *(Split Section 5 by intent)*
Check what Section 5 actually contains before placing it:
- **Conceptual material** (how deduplication ratios behave across workloads) → place in **Explanation** (either a short standalone page or a subsection of *How Loombak Works*).
- **Actionable tuning steps** (`zstd` dictionary training/configuration) → place in a **How-to guide** with goal, prerequisites, trade-offs/conditions before action, numbered steps, and how to measure whether tuning helped.

---

### Before you rewrite the pages

Two quick execution notes:
1. **Preserve links during the split:** If users already bookmark anchors on the Getting Started page, leave short redirects or one-line pointer links only during transition—do not keep the full sections inline.
2. **Confirm these missing facts from the Loombak codebase/docs before drafting Page 1 and the split tables:**
   - Supported OS/architecture, runtime floor, and required permissions for install and backup.
   - Single recommended install command, install-check command, and verbatim expected output.
   - Minimal sequence to initialize (if needed), back up a sample folder, and verify success—plus verbatim expected output for each step.
   - Confirmed types, defaults, required/optional status, and exact exit-code causes for all 18 flags and env vars.
   - Whether Loombak provides a read-only check/dry-run command for recovery and destructive operations.
   - Whether Section 5 is conceptual explanation, a `zstd` tuning procedure, or both.
