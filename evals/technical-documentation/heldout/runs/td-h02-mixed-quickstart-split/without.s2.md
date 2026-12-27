The core problem is that this page tries to serve **four incompatible jobs at once**—onboarding, conceptual explanation, reference lookup, and disaster recovery—while putting the actual first backup *after* 650 words of architecture prose and *without* proving the backup worked.

---

### What's Structurally Wrong

Using the four documentation modes (tutorial, how-to, reference, explanation) as a lens, your single page mixes all of them:

| Current section | Doc type | Why it drives new users away |
|---|---|---|
| **1. Chunks & Merkle trees vs. `tar` (650 words)** | Explanation | Buries the first command behind ~3 minutes of abstract internals. Readers arrive asking *"Will this run on my machine and back up a folder?"*—not *"How does your storage format work?"* |
| **2. Install + first backup of a sample folder** | Tutorial | The *only* section that belongs here, and it stops too early (no prerequisites, expected output, or restore step). |
| **3. All 18 CLI flags, exit codes, and env vars** | Reference | Information overload immediately after step 1. Implies users must memorize options or script exit codes before doing real work. |
| **4. Recovering a corrupted repo after a power outage** | Troubleshooting / How-to | Plants fear (*"Wait, power outages corrupt this?"*) right after install, destroying trust before the user has even trusted Loombak with a real file. |
| **5. zstd dictionary tuning & dedup ratios** | Explanation / Advanced tuning | Premature optimization. Assumes the user already has real snapshots and storage pain; makes a defaults-first CLI look finicky. |

**What's missing altogether:**
- **Prerequisites** (OS, shell, permissions, disk space) so users don't hit avoidable install failures.
- **Expected output** after install and backup so readers know a step succeeded.
- **The trust loop (verify & restore):** Nobody feels done with a backup tool after running `backup`—they feel done after listing the snapshot and pulling a file back out intact.
- **Goal-oriented next steps** that route users to the right follow-up page instead of forcing them to scroll past emergency and tuning guides.

---

### Reorganization Plan

#### 1. Split the single page into 5 focused pages

Keep **only Section 2** on Getting Started. Move the rest out and add redirects/anchors if anything currently links to old headings on the Getting Started page.

| Current section | New page | Doc type | Handling |
|---|---|---|---|
| **2. Install + first backup** | `getting-started` | Tutorial | Rewrite & expand to close the loop (outline below) |
| **1. Chunks, Merkle trees, `tar`** | `concepts/architecture` | Explanation | Move verbatim; link from a single line in Getting Started for skeptical/curious readers |
| **3. 18 flags, exit codes, env vars** | `reference/cli` | Reference | Move verbatim; mention `--help` inline and link from "What's next" |
| **4. Power-outage repo recovery** | `how-to/recover-repository` | Troubleshooting | Move verbatim; keep out of the main onboarding flow (link in footer/troubleshooting only) |
| **5. zstd tuning & dedup ratios** | `guides/compression-tuning` | Advanced guide | Move verbatim; link under "Go deeper" |

*(Optional gap worth filling soon after: two short how-to pages—"Back up a real directory & set excludes" and "Schedule automatic backups"—since those are what users want immediately after the tutorial.)*

#### 2. Rebuild `getting-started` around one goal: first restored file in under 3 minutes

Aim for **~350–500 words of prose**, defaults only, and zero optional flags.

1. **Title + 2-line pitch**
   - One sentence on what Loombak does, one line on the outcome (*"Install Loombak, back up a sample folder, and restore a file in about 3 minutes"*).
   - One optional escape link: *"Want the architecture first? See [How Loombak works](...)."*
2. **Prerequisites** (2–4 short bullets)
   - Supported OS/platforms, required tooling (if any), and note that everything runs in a temporary folder so it's safe to try.
3. **Step 1: Install Loombak**
   - Primary install method first (collapse or tab alternatives), followed immediately by a version-check command and its expected output.
4. **Step 2: Create a sample folder and run your first backup**
   - Exact copy-pasteable commands using **default settings only** (no flags from the 18-flag table).
   - Show trimmed sample output (e.g., snapshot ID, files scanned, size written) so success is unmistakable.
5. **Step 3: List the snapshot and restore a file**
   - Inspect/list the snapshot, then restore one sample file (either to a second folder or after deleting it) and confirm the contents match.
   - This is the real finish line for a backup CLI—now the user trusts the tool.
6. **Step 4: Clean up** (1 command)
   - Delete the temp sandbox so users aren't left with clutter.
7. **What's next** (short bulleted router, 1 line per link)
   - Back up a real folder & exclude paths *(new short how-to, or inline link once written)*
   - Automate backups on a schedule *(optional future how-to)*
   - Browse all CLI flags, exit codes & env vars → `reference/cli`
   - How content-addressed chunks & Merkle trees work → `concepts/architecture`
   - Tune zstd dictionaries & dedup ratios → `guides/compression-tuning`
   - Hit an error or interrupted backup? → `how-to/recover-repository`

#### 3. Rollout & Verification

1. **Re-home first, preserve links:** Create the 4 destination pages and add heading redirects or a small temporary note if external posts link to sections like `#flags` or `#recovery`.
2. **Add guardrails to the new page:** Audit every command on a clean environment (no pre-existing config, env vars, or repo) and verify copy-paste works verbatim. If a step requires explaining a flag or caveat, consider whether the CLI's default behavior—not the doc—needs fixing.
3. **Check whether the reorganization solved the bail-out:**
   - Watch **3–5 first-time users** run the page live without helping; mark the exact line where they hesitate or switch tabs.
   - If you have docs analytics, compare funnel signals before/after: **page scroll/copy on Step 1 (Install) → Step 2 (Backup) → Step 3 (Restore)** and outbound clicks into `concepts/architecture` vs. `reference/cli`. If drop-off shifts to Step 1 or Step 2 specifically, the bottleneck is install friction or confusing CLI output—not page structure.

If you paste the actual Getting Started draft (or Loombak's real install/backup/restore commands), I can rewrite the new page and split the moved sections cleanly.
