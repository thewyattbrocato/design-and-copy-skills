Your current evaluation data should **not** be used for model-comparison decisions, release gates, or preference training (DPO/RLHF). The #1 flaw creates **100% confounded, systematic bias** that cannot be statistically debiased after the fact, and #2–#5 actively inject forced false labels, keystroke-triggered corruption, and severe fatigue into the rest of the dataset.

---

### Ranked Summary (Worst-First by Harm to Validity & Throughput)

| Rank | Issue | Severity | Primary Harm | Historical Data Recoverable? |
| :--- | :--- | :--- | :--- | :--- |
| **1** | Unblinded labels (`Frontier-v4` / `Our-Model-v2`), fixed order, asymmetric card width/tint/font | **Critical** | **Validity** (systematic directional bias) | **No** — all 5 signals are perfectly collinear with model identity |
| **2** | Bare 1–10 slider with no definitions, `Tie`, `Both Bad`, or `Skip` | **Critical** | **Validity** (broken construct, forced false wins) + moderate throughput | **No** — missing classes can’t be reconstructed |
| **3** | Unguarded global single-key shortcuts (`1`, `2`, `s`, `r`) on `window` | **Critical** | **Validity** (silent state corruption mid-typing) + **Throughput** | **No** — silent overwrites/truncations are indistinguishable from intent |
| **4** | Forced 40-word minimum explanation on every item | **High** | **Throughput** (#1 bottleneck) + **Validity** (fatigue, boilerplate, rationalization) | Mostly hurts future collection & late-block quality |
| **5** | Instant Submit with no Undo or grace period | **High** | **Validity** (locks in slips & shortcut misfires) + hesitation drag | **No** — unrecoverable errors stay committed |
| **6** | Rubric hidden in external Confluence doc (`View full guide`) | **Medium–High** | **Validity** (rubric drift, low agreement, unversioned rules) + context-switch drag | Partially (only if you know which doc version was live) |
| **7** | No counter or break indicator during 250-item blocks | **Medium** | **Validity** (late-block fatigue drift) + **Throughput** / pacing | Partially (only if session position was logged) |

> **Compounding failure chain:** Issues **#3 × #4 × #5** amplify each other. Requiring 40+ words of payments-support prose guarantees reviewers type `1`, `2`, `s`, and `r` constantly (e.g., `$10`, `2FA`, `step 2`, `refund`, `response`, `error`, `issue`). Without a focus guard, normal typing hijacks ratings/actions; without Undo, those misfires become permanent.

---

### Detailed Findings & Concrete Fixes

#### 1. Unblinded labels, fixed order, and asymmetric layout (`Frontier-v4` 56% white 15px vs `Our-Model-v2` 44% tinted 13.5px)
* **Harm:** Stacks five independent biases onto the exact same side:
  * **Brand/expectation bias:** Seeing `Frontier-v4` vs `Our-Model-v2` measures reputation deference or in-house loyalty, not output quality.
  * **Fixed left-to-right position bias:** Never swapping sides makes position bias 100% collinear with model identity.
  * **Visual hierarchy & reading-fluency bias:** A wider white card at 15px reads as primary and authoritative; a narrower tinted card at 13.5px wraps tighter, looks longer/cluttered, lowers luminance contrast, and adds processing friction that reviewers misattribute to lower answer quality.
  * Adding more reviewers will only narrow the confidence interval around the **wrong** win rate.
* **Concrete fixes:**
  * **True blinding:** Render neutral labels (`Response A` / `Response B`). Keep model IDs strictly server-side behind opaque per-trial IDs (don’t expose them in DOM attributes, CSS classes, or API payloads).
  * **Balanced randomization:** Randomly assign left/right order 50/50 per trial (stratified per block and Bramble Pay intent slice). Persist `shown_order` and `rng_seed` on every record.
  * **Identical presentation:** Use symmetric CSS (`grid-template-columns: 1fr 1fr; gap: 20px`), identical surface color, border, padding, font family, font size (`14–15px`), line height (`1.5–1.6`), and markdown rendering, with `overflow-wrap: anywhere` so URLs/IDs don’t stretch one column. Render both responses simultaneously once loaded (no latency cues).
  * **Verification:** Track overall left-choice rate after launch (should hover near 50%) and insert ~5% blind duplicate pairs with **swapped A/B order** spaced apart to measure flip rate directly.

#### 2. Bare 1–10 slider with no label definitions, `Tie`, `Both Bad`, or `Skip`
* **Harm:**
  * **Ambiguous, uncalibrated scale:** Without semantic anchors or polarity labels, reviewers guess what `1`, `5`, and `10` mean—and an even 1–10 scale has **no true midpoint** (`5` vs `6` forces a fake lean). A slider’s initial thumb position also creates anchoring/default-submission bias, and dragging is slower than discrete selection.
  * **Missing `Tie`:** Forces coin-flip noise on equivalent routine support answers, manufacturing fake win-rate deltas.
  * **Missing `Both Bad`:** Forces reviewers to mark a dangerous or wrong answer (e.g., hallucinated refund rule, missed compliance step) as "preferred"—directly poisoning quality gates and downstream preference optimization.
  * **Missing `Skip`:** Corrupted, empty, truncated, or missing-context prompts pollute the dataset instead of surfacing upstream pipeline bugs.
* **Concrete fixes:**
  * **Replace the slider with an unselected-by-default discrete 5-point symmetric scale + terminal outcomes:**
    * Preference row: `A much better` (`-2`), `A slightly better` (`-1`), `Tie` (`0`), `B slightly better` (`+1`), `B much better` (`+2`), plus a mutually exclusive **`Both Bad`** option.
    * **Hard-fail tags** (checkboxes per response, independent of preference): `Wrong policy/fee`, `Hallucination`, `Safety/PII/Compliance`, `Missed escalation`. (In payments support, you need both relative ranking *and* absolute acceptability.)
    * **Secondary `Skip / Corrupted Prompt` button** with required quick-pick reason chips (`Empty/truncated`, `Missing context`, `Garbled/wrong language`, `Unredacted PII`, `Other`) that route straight to a data-pipeline triage queue and stay out of win-rate denominators.
  * **No default selection:** Keep Submit disabled until the reviewer actively clicks/keys an outcome.
  * **Inline anchor labels:** Put one-line definitions right beneath each scale option (e.g., *Much better* = meaningful accuracy, policy, or resolution gap; *Slightly better* = both correct, clearer tone or steps; *Tie* = interchangeable for the customer; *Both Bad* = neither is safe/accurate to send).

#### 3. Unguarded global single-key shortcuts (`1`, `2`, `s`, `r`)
* **Harm:** The spec doesn’t define what `s` and `r` trigger (likely Submit/Skip and Reset/Right/Retry—verify exact bindings), but *any* unguarded global listener breaks normal typing. While writing mandatory English explanations for Bramble Pay, reviewers constantly type `1`/`2` (`$10`, `2FA`, `step 2`, `Response 1`), `s` (`response`, `issue`, `steps`, `status`), and `r` (`refund`, `error`, `transfer`, `clear`). Normal keystrokes can silently flip the chosen answer, wipe input, or prematurely submit mid-sentence right after word 40—causing both silent data corruption and severe throughput loss (reviewers resort to drafting outside the app and pasting).
* **Concrete fixes:**
  * **Guard every global `keydown` handler** against editable targets, IME composition, repeat events, and modifier keys—and explicitly handle `Cmd/Ctrl + Enter` for intentional submit from inside the textarea:
    ```ts
    window.addEventListener('keydown', (e) => {
      if (e.isComposing || e.repeat) return;

      // Safe intentional submit shortcut, even while typing in the textarea
      if ((e.metaKey || e.ctrlKey) && e.key === 'Enter') {
        e.preventDefault();
        submitIfValid();
        return;
      }

      if (e.metaKey || e.ctrlKey || e.altKey) return;

      const target = e.target as HTMLElement | null;
      if (target?.closest('input, textarea, select, [contenteditable="true"], [role="textbox"]')) {
        return;
      }

      // Handle bare selection shortcuts only when outside text fields
      // 1-5: preference scale, b: Both Bad, Shift+S: open Skip reason picker
    });
    ```
  * **Remap destructive/commit actions off bare letters:** Remove bare `s` (Submit/Skip) and bare `r` (Reset). Use `1`–`5` matching visual left-to-right order for the 5-point scale, `b` for `Both Bad`, `Shift+S` to open `Skip`, `Cmd/Ctrl+Enter` for Submit, and `Cmd/Ctrl+Z` for Undo.
  * Display keycap hints on the buttons, expose a `?` shortcut sheet, and offer a toggle to turn bare shortcuts off.

#### 4. Forced 40-word minimum explanation on every item
* **Harm:**
  * **Biggest throughput killer:** 250 items × 40 words = **10,000+ words minimum per block**. As an illustrative estimate at 40–60 WPM, that’s **~2.8–4.2 hours per block** spent solely typing the floor—before reading prompts or judging replies.
  * **Degrades validity across every item:** Reviewers burn cognitive budget hitting word counts instead of catching subtle policy errors; they pad with boilerplate templates, copy model text, or use an LLM to bypass the gate. It also induces **post-hoc rationalization** (favoring whichever response is easier to write 40 words about, which amplifies length bias) and forces massive typing exposure to bug #3.
* **Concrete fixes:**
  * **Remove the blanket 40-word gate.** Replace it with **1-click structured reason chips** (`Accuracy/policy`, `Completeness`, `Tone`, `Conciseness`, `Safety/compliance`, `Formatting`) so rationale data is fast *and* aggregatable.
  * **Make free-text notes conditional & concise (no 40-word floor):**
    * *Required* (reason chip + brief 1-sentence note, e.g., ≥5 words sanity check only) on **`Both Bad`**, **hard-fail flags**, and **`Skip`**.
    * *Optional* on clear wins (`Tie`, `Slightly better`, `Much better`), plus optionally required on a **random 5–10% audit sample** if you want qualitative spot-checks.

#### 5. Instant Submit with no Undo or grace period
* **Harm:** Leaves zero recovery for accidental clicks, late second thoughts, or shortcut misfires (#3). Creates throughput friction for conscientious reviewers (over-checking every click out of fear) and silent error retention for fatigued ones. Users often hit browser Back/Refresh to "fix" a mistake, risking duplicate votes or queue desync unless submission is idempotent.
* **Concrete fixes:**
  * **Server-side revision window + 8-second Undo toast:** Commit immediately with an idempotency key `(reviewer_id, assignment_id)` and show an `Undo last (Cmd+Z)` toast for ~8 seconds. Don’t rely solely on holding uncommitted data in client memory (closing the tab drops the last vote).
  * **`Edit previous` control** for the last 1–5 items in the current block.
  * **Audit trail, not silent overwrite:** Store superseding rows (`revision_of`, `previous_value`, `revised_at`) so QA can separate genuine slip corrections from indecisive flipping. Make browser Back/Refresh restore the current server state cleanly without duplicating rows.

#### 6. Scoring instructions hidden in Confluence (`View full guide`)
* **Harm:** Reviewers rarely leave the grading screen mid-block to check Confluence, so private heuristics replace Bramble Pay’s actual support policy (refund limits, chargeback timelines, escalation triggers, PII rules). Tab-switching also drags throughput, and Confluence edits silently shift criteria mid-dataset with no version stamp tying votes to the rules in force.
* **Concrete fixes:**
  * **Embed a scannable decision card inside the tool** (compact pinned strip or collapsible drawer toggled via `?`, never losing scroll position) showing:
    1. Decision priority ladder (e.g., *Policy/Accuracy → Safety/Compliance → Resolution/Next Steps → Clarity/Tone → Conciseness*).
    2. Hard-fail triggers that make an answer `Both Bad` / flagged even if the tone is friendlier.
    3. One-line boundary rules for `Much better` / `Slightly better` / `Tie` / `Both Bad`.
    4. **3–5 worked Bramble Pay examples** (including a `Tie`, a policy-beats-tone win, and a `Both Bad` hallucination).
  * **Onboarding calibration gate:** Require 10–15 gold items with immediate feedback before unlocking live blocks.
  * **Single-source versioning:** Render the in-app card from a versioned config/doc, display `Rubric vX.Y` subtly, and write `rubric_version` onto every judgment record.

#### 7. No progress counter or break indicator during 250-item blocks
* **Harm:** 250 continuous items (especially before fixing #4) guarantees late-block vigilance decrement: reviewers rely on length/position heuristics, stop verifying policy details, rush to finish, or drop out mid-block without knowing whether they’re at item 35 or 235.
* **Concrete fixes:**
  * **Calm progress indicator:** Show `Item 38 / 250` + subtle progress bar + items remaining until next checkpoint (avoid aggressive countdown timers or live speed leaderboards, which reward rushing over accuracy).
  * **Chunk into 50-item sub-blocks (~20–30 min):** Pause on a saved checkpoint screen after every 50 items (`Progress saved — take a 5-minute break` / `Continue next 50`), and cap daily continuous blocks per reviewer.
  * **Log `block_id`, `block_position`, and `minutes_since_break`** on every vote so you can plot agreement and dwell-time decay across the block and tune break cadence from real data.

---

### What to Do With Existing Data & Missing Eval Safeguards

* **Quarantine the existing dataset:** Archive it as unusable for `Frontier-v4` vs `Our-Model-v2` comparisons or training. You can reuse only the raw prompt pool and model outputs (and skim comments for real failure modes to seed your hard-fail tags and Skip taxonomy).
* **Re-baseline on a fresh sample:** After shipping fixes #1–#5, re-grade a stratified sample (e.g., 200–300 prompts spanning core Bramble Pay intents: refunds, failed payments, disputes, account lock/fraud, general FAQ) to get an uncontaminated baseline.
* **Add QA & telemetry missing from the spec:**
  * **Gold items (~5%) + blind swapped-order duplicates (~5%)** mixed silently into blocks to monitor inter-rater agreement (e.g., Krippendorff’s α / Cohen’s κ), self-consistency, and residual position bias.
  * **Required telemetry per row:** `assignment_id`, `prompt_id`, `model_left`, `model_right`, `shown_order`, `rng_seed`, `rubric_version`, `reviewer_id`, `block_id`, `block_position`, `dwell_time_ms`, `input_method` (click/shortcut), `hard_fail_flags`, `skip_reason`, `revision_of`.
  * **Length-controlled reporting:** Report both raw and length-adjusted win rates so verbosity doesn’t masquerade as helpfulness.

### Recommended Ship Order
1. **Before collecting a single new row (blockers):** **#1** (blinding + 50/50 swap + identical cards) → **#2** (5-point scale + `Both Bad` + `Skip` + hard-fail tags) → **#3** (guarded shortcuts + remapped keys) → **#4** (drop 40-word gate, add reason chips + conditional notes) → **#5** (idempotent commit + 8s Undo + `Edit previous`).
2. **Same sprint (calibration & sustainability):** **#6** (in-app versioned rubric + worked examples + calibration gate) → **#7** (50-item checkpoints + calm counter + session-position logging), plus gold/duplicate QA and telemetry columns.
